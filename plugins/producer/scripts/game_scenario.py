"""Run one trusted project's game adapter with Producer's Windows supervisor."""
import argparse
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def save(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def summarize(state, code, assessment, candidate_unchanged):
    assertions = assessment.get('assertions')
    pending = assessment.get('pending')
    scope = assessment.get('scope')
    if (not isinstance(assertions, dict) or not assertions
            or any(not isinstance(k, str) or type(v) is not bool for k, v in assertions.items())
            or not isinstance(pending, list) or any(not isinstance(p, str) for p in pending)
            or not isinstance(scope, str) or not scope.strip()):
        raise ValueError('Adapter must return nonempty boolean assertions, scope and a pending list.')
    process_ok = (code == 0 and state.get('status') == 'passed'
                  and state.get('exit_code') == 0 and state.get('process_tree_stopped') is True)
    passed = process_ok and candidate_unchanged and all(assertions.values())
    machine = 'passed' if passed else 'failed' if process_ok else 'unverified'
    return dict(process=state, machine_checks=machine, assertions=assertions,
                candidate_unchanged=candidate_unchanged, scope=scope, pending=pending,
                scenario_status=('partial' if pending else 'checked') if passed else machine)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, required=True)
    parser.add_argument('--adapter', type=Path, required=True)
    parser.add_argument('--scenario', required=True)
    parser.add_argument('--exe', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--timeout', type=float, required=True)
    parser.add_argument('--source-state', required=True)
    args = parser.parse_args(argv)
    project, adapter, exe, out = (p.resolve() for p in (args.project, args.adapter, args.exe, args.out))
    if (not project.is_dir() or not adapter.is_file() or adapter.suffix != '.py'
            or not adapter.is_relative_to(project) or not exe.is_file()
            or not args.source_state.strip() or not math.isfinite(args.timeout) or args.timeout <= 0):
        parser.error('Require a project-local adapter, existing executable, build label and finite positive timeout.')
    if os.name != 'nt':
        parser.error('This supervisor requires Windows; use the project native runner on other platforms.')
    if out.exists():
        parser.error('Output must be a new directory; previous captures cannot verify a new run.')
    out.mkdir(parents=True)
    record = dict(schema=1, scenario=args.scenario, adapter=str(adapter), adapter_sha256=sha(adapter),
                  source_state=args.source_state, source_state_is_caller_label=True,
                  source_match='Confirm separately against build evidence and current assets/configuration.',
                  scenario_status='unverified', machine_checks='unverified')
    try:
        candidate = out / exe.name
        shutil.copy2(exe, candidate)
        record.update(candidate=str(candidate), candidate_sha256=sha(candidate))
        spec = importlib.util.spec_from_file_location('project_game_checks', adapter)
        module = importlib.util.module_from_spec(spec)
        previous_bytecode = sys.dont_write_bytecode
        try:
            sys.dont_write_bytecode = True
            spec.loader.exec_module(module)
        finally:
            sys.dont_write_bytecode = previous_bytecode
        command, overrides = module.prepare(args.scenario, project, out, candidate)
        if (not isinstance(command, list) or not command or command[0] != str(candidate)
                or any(not isinstance(x, str) for x in command)
                or not isinstance(overrides, dict)
                or any(not isinstance(k, str) or not isinstance(v, str) for k, v in overrides.items())):
            raise ValueError('Adapter must launch the copied candidate and supply string environment overrides.')
        record.update(command=command, timeout_seconds=args.timeout)
        save(out/'candidate.json', record)
        env = os.environ.copy()
        env.update(overrides)
        supervisor = Path(__file__).with_name('run_check.py')
        process = subprocess.run([sys.executable, str(supervisor), 'run', '--cwd', str(out),
                                  '--lock-root', str(project), '--out', str(out/'checks'), '--id', 'game',
                                  '--timeout', str(args.timeout), '--source-state', args.source_state,
                                  '--', *command], env=env)
        state = json.loads((out/'checks/game/state.json').read_text(encoding='utf-8'))
        log = (out/'checks/game/output.log').read_text(encoding='utf-8', errors='replace')
        assessment = module.assess(args.scenario, log, out)
        record.update(summarize(state, process.returncode, assessment,
                                sha(candidate) == record['candidate_sha256']))
        captures = []
        for name in assessment.get('captures', []):
            path = (out / name).resolve()
            if not path.is_relative_to(out) or not path.is_file():
                raise ValueError('Reported evidence must exist inside this run directory.')
            captures.append(dict(path=str(path), sha256=sha(path)))
        record['captures'] = captures
        save(out/'result.json', record)
        print(json.dumps({k: record[k] for k in ('scenario', 'machine_checks', 'scenario_status', 'pending')}))
        return 0 if record['machine_checks'] == 'passed' else 1 if record['machine_checks'] == 'failed' else 2
    except Exception as error:
        record.update(scenario_status='unverified', machine_checks='unverified', error=str(error))
        save(out/'result.json', record)
        print(json.dumps(dict(scenario=args.scenario, scenario_status='unverified', error=str(error))))
        return 2


if __name__ == '__main__':
    sys.exit(main())
