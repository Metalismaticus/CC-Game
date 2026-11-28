"""Run one Windows check with a real process-tree deadline and local evidence.

run --cwd DIR --out DIR --id NAME --timeout SECONDS --source-state LABEL
    [--lock-root DIR] [--completion tree|root]
    [--require-tests] [--expected-test FULL_NAME ...] -- executable arguments
status PATH_TO_RUN_DIRECTORY

No shell, installs, network collector, auto-retries, or automatic evidence reuse.
Exit: 0 passed, 1 command failed, 2 invalid/unverified, 3 busy/existing, 124 timeout.
"""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import sys
import time
from datetime import datetime, timezone

if os.name == 'nt':
    from win_job import Job, Mutex, inspect_job


def now():
    return datetime.now(timezone.utc).isoformat()


def key(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:32]


def save(path, state):
    temporary = path.with_suffix('.tmp')
    temporary.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding='utf-8')
    temporary.replace(path)


def emit(state):
    print(json.dumps(state, ensure_ascii=False))


def assess_tests(path, expected):
    passed = failed = summaries = 0
    matched = set()
    with path.open(encoding='utf-8', errors='replace') as stream:
        for line in stream:
            line = re.sub(r'\x1b\[[0-9;]*[A-Za-z]', '', line)
            summary = re.search(r'test result: (?:ok|FAILED)\. (\d+) passed; (\d+) failed;', line)
            if summary:
                summaries += 1
                passed += int(summary[1])
                failed += int(summary[2])
            test = re.match(r'^test (.+?) \.\.\. ok\s*$', line.strip())
            if test:
                matched.add(test[1])
    return {'summary_count': summaries, 'passed': passed, 'failed': failed,
            'missing_expected_tests': sorted(set(expected) - matched)}


def is_cargo_test_run(command):
    """Recognize ordinary Cargo test executions, not listings/builds or app args.

    Explicit --require-tests remains necessary for custom aliases/launchers.
    """
    if Path(command[0]).stem.lower() != 'cargo':
        return False
    tokens = iter(command[1:])
    for token in tokens:
        if token.startswith('+'):
            continue  # rustup toolchain selector
        if token in ('--color', '--config', '-C', '-Z'):
            next(tokens, None)
            continue
        if (token in ('--offline', '--locked', '--frozen', '--verbose', '--quiet', '-q')
                or re.fullmatch(r'-v+', token) or token.startswith(('--color=', '--config=', '-Z'))):
            continue
        if token not in ('test', 't'):
            return False
        remaining = list(tokens)
        split = remaining.index('--') if '--' in remaining else len(remaining)
        cargo_args, test_args = remaining[:split], remaining[split+1:]
        return not (set(cargo_args) & {'--no-run', '--help', '-h'}
                    or set(test_args) & {'--list', '--help', '-h'})
    return False


def run(args):
    cwd = args.cwd.resolve(strict=True)
    command = args.command[1:] if args.command[:1] == ['--'] else args.command
    if not cwd.is_dir() or not command:
        raise ValueError('A working directory and executable command are required.')
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,79}', args.id):
        raise ValueError('Use a short job ID containing letters, digits, dot, underscore or dash.')
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        raise ValueError('Choose a positive finite operation timeout.')
    if not args.source_state.strip():
        raise ValueError('Provide the source revision/dirty-state label for this candidate.')
    # Always retain the cwd lock; a shared resource supplements it, never replaces it.
    roots = {os.path.normcase(str(cwd)): cwd}
    if args.lock_root is not None:
        shared = (cwd / args.lock_root).resolve(strict=True)
        if not shared.is_dir():
            raise ValueError('The shared lock root must be an existing directory.')
        roots[os.path.normcase(str(shared))] = shared
    mutexes = []
    state_path, state, job = None, None, None
    try:
        for resource, root in sorted(roots.items()):
            mutex = Mutex('Local\\GameProducerCheckResource-' + key(resource))
            mutexes.append(mutex)
            if not mutex.acquired:
                emit({'status': 'busy', 'cwd': str(cwd), 'lock_root': str(root),
                      'message': 'An owned check holds this resource; inspect its existing run.'})
                return 3
        run_dir = args.out.resolve() / args.id
        try:
            run_dir.mkdir(parents=True, exist_ok=False)
        except FileExistsError:
            emit({'status': 'already_exists', 'run_dir': str(run_dir),
                  'message': 'No rerun or reuse performed. Inspect the existing result; use a new ID only for a justified new run.'})
            return 3
        output_path, state_path = run_dir/'output.log', run_dir/'state.json'
        job_name = 'Local\\GameProducerCheckJob-' + key(os.path.normcase(str(run_dir)))
        requires_tests = bool(args.require_tests or args.expected_test or is_cargo_test_run(command))
        state = {'schema': 1, 'job_id': args.id, 'job_name': job_name, 'status': 'starting',
                 'cwd': str(cwd), 'argv': command, 'source_state': args.source_state,
                 'lock_roots': [str(roots[name]) for name in sorted(roots)],
                 'source_state_is_caller_label': True, 'timeout_seconds': args.timeout,
                 'started_at': now(), 'runner_pid': os.getpid(), 'require_tests': requires_tests,
                 'verification_scope': 'rust_tests' if requires_tests else 'process',
                 'completion_mode': args.completion,
                 'expected_tests': args.expected_test, 'output_log': str(output_path),
                 'build_env': {k: os.environ[k] for k in ('CARGO_TARGET_DIR', 'RUSTFLAGS', 'CARGO_ENCODED_RUSTFLAGS') if k in os.environ}}
        save(state_path, state)
        started = time.monotonic()
        job = Job(job_name)
        with output_path.open('wb', buffering=0) as output:
            state['pid'] = job.start(command, cwd, output)
            state['status'] = 'running'
            save(state_path, state)
            emit({'status': 'running', 'job_id': args.id, 'state_path': str(state_path), 'pid': state['pid']})
            sys.stdout.flush()
            code, timed_out = job.run_until(started + args.timeout, completion=args.completion)
        state.update(exit_code=code, finished_at=now(), duration_seconds=round(time.monotonic()-started, 3),
                     process_tree_stopped=True,
                     descendants_stopped_after_root_exit=job.descendants_stopped_after_root_exit)
        state['status'] = 'timed_out' if timed_out else 'failed' if code else 'passed'
        result = 124 if timed_out else 1 if code else 0
        if requires_tests:
            state['tests'] = assess_tests(output_path, args.expected_test)
            tests = state['tests']
            if result == 0 and (tests['passed'] == 0 or tests['failed'] or tests['missing_expected_tests']):
                state['status'], result = 'unverified_tests', 2
        save(state_path, state)
        emit(state)
        return result
    except BaseException as error:
        stopped = False
        if job:
            try:
                job.stop()
                stopped = True
            except Exception:
                pass
        if state is not None:
            state.update(status='interrupted' if isinstance(error, KeyboardInterrupt) else 'runner_error',
                         error=str(error), finished_at=now(), process_tree_stopped=stopped)
            save(state_path, state)
            emit(state)
        if isinstance(error, (Exception, KeyboardInterrupt)):
            return 2
        raise
    finally:
        if job:
            job.close()
        for mutex in reversed(mutexes):
            mutex.close()


def status(directory):
    state = json.loads((directory/'state.json').read_text(encoding='utf-8'))
    if state['status'] in ('starting', 'running'):
        active = inspect_job(state['job_name'])
        state['observed_active_processes'] = active
        if not active:
            state['status'] = 'unverified_exit'
            state['message'] = 'No live job and no final result; do not count this run as passed.'
    emit(state)
    return 0 if state['status'] == 'passed' else 3 if state['status'] in ('starting', 'running') else 2


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest='action', required=True)
    launch = commands.add_parser('run')
    launch.add_argument('--cwd', type=Path, required=True)
    launch.add_argument('--out', type=Path, required=True)
    launch.add_argument('--id', required=True)
    launch.add_argument('--timeout', type=float, required=True)
    launch.add_argument('--source-state', required=True)
    launch.add_argument('--lock-root', type=Path,
                        help='Shared build/resource directory; relative to --cwd. Also keeps the cwd lock.')
    launch.add_argument('--completion', choices=('tree', 'root'), default='tree',
                        help='tree waits for all descendants; root reaps owned helpers after a synchronous launcher exits.')
    launch.add_argument('--require-tests', action='store_true')
    launch.add_argument('--expected-test', action='append', default=[])
    launch.add_argument('command', nargs=argparse.REMAINDER)
    inspect = commands.add_parser('status')
    inspect.add_argument('directory', type=Path)
    args = parser.parse_args()
    if os.name != 'nt':
        parser.error('This helper is for Windows; use a process supervisor appropriate to your platform.')
    try:
        return run(args) if args.action == 'run' else status(args.directory)
    except Exception as error:
        emit({'status': 'runner_error', 'error': str(error)})
        return 2


if __name__ == '__main__':
    sys.exit(main())
