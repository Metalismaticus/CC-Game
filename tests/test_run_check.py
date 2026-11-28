"""Short integration checks for process ownership and truthful test results."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT/'plugins'/'producer'/'scripts'
RUNNER = SCRIPTS/'run_check.py'
sys.path.insert(0, str(SCRIPTS))
from win_job import inspect_job
from run_check import is_cargo_test_run


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='check-test-', dir=ROOT/'tests')
        self.folder = Path(self.temp.name).resolve()
        self.assertTrue(self.folder.is_relative_to((ROOT/'tests').resolve()))

    def tearDown(self):
        # TemporaryDirectory deletes only this verified task-owned directory.
        self.assertTrue(self.folder.is_relative_to((ROOT/'tests').resolve()))
        self.temp.cleanup()

    def command(self, script, job='run', timeout=3, extra=(), cwd=None):
        return [sys.executable, str(RUNNER), 'run', '--cwd', str(cwd or self.folder),
                '--out', str(self.folder/'results'), '--id', job, '--timeout', str(timeout),
                '--source-state', 'synthetic-integration-fixture', *extra, '--',
                sys.executable, '-c', script]

    def launch(self, script, **kwargs):
        result = subprocess.run(self.command(script, **kwargs), capture_output=True, text=True, timeout=15)
        state = json.loads((self.folder/'results'/kwargs.get('job', 'run')/'state.json').read_text())
        return result, state

    def wait_running(self, proc, job='run'):
        state_path = self.folder/'results'/job/'state.json'
        end = time.monotonic()+5
        while time.monotonic()<end:
            if state_path.exists():
                state = json.loads(state_path.read_text())
                if state['status']=='running':
                    return state
            if proc.poll() is not None:
                self.fail(f'Runner exited before starting: {proc.communicate()}')
            time.sleep(.02)
        self.fail('Runner did not start')

    def test_pass_and_exact_test_name(self):
        script = "print('test roads::case ... ok'); print('test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s')"
        result, state = self.launch(script, extra=['--expected-test', 'roads::case'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(state['status'], 'passed')
        self.assertTrue(state['process_tree_stopped'])

    def test_zero_tests_is_not_success(self):
        result, state = self.launch("print('test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 313 filtered out; finished in 0.00s')", extra=['--require-tests'])
        self.assertEqual(result.returncode, 2)
        self.assertEqual(state['status'], 'unverified_tests')

    def test_unrelated_passing_test_is_not_target(self):
        result, state = self.launch("print('test wrong ... ok'); print('test result: ok. 1 passed; 0 failed;')", extra=['--expected-test', 'required'])
        self.assertEqual(result.returncode, 2)
        self.assertEqual(state['tests']['missing_expected_tests'], ['required'])

    def test_doctest_name_with_spaces_is_matched_exactly(self):
        name = r'src\lib.rs - add (line 2)'
        script = f"print({('test '+name+' ... ok')!r}); print('test result: ok. 1 passed; 0 failed;')"
        result, state = self.launch(script, extra=['--expected-test', name])
        self.assertEqual(result.returncode, 0, result.stdout+result.stderr)
        self.assertEqual(state['tests']['missing_expected_tests'], [])

    def test_cargo_detection_separates_execution_from_build_and_listing(self):
        for args in [('test',), ('+stable', 'test', '--offline'), ('--config', 'x=y', 't')]:
            with self.subTest(args=args):
                self.assertTrue(is_cargo_test_run(['cargo.exe', *args]))
        for args in [('test', '--no-run'), ('test', '--', '--list'), ('test', '--help'),
                     ('run', '--', 'test'), ('--config', 'test', 'build')]:
            with self.subTest(args=args):
                self.assertFalse(is_cargo_test_run(['cargo.exe', *args]))

    def test_root_completion_reaps_helpers_and_preserves_root_result(self):
        for code in (0, 7):
            script = ('import subprocess,sys; '
                      'subprocess.Popen([sys.executable,"-c","import time; time.sleep(30)"]); '
                      f'sys.exit({code})')
            result, state = self.launch(script, job=f'root-{code}', timeout=2,
                                        extra=['--completion', 'root'])
            self.assertEqual(result.returncode, 0 if code == 0 else 1, result.stdout+result.stderr)
            self.assertEqual(state['exit_code'], code)
            self.assertTrue(state['descendants_stopped_after_root_exit'])
            self.assertTrue(state['process_tree_stopped'])
            self.assertIsNone(inspect_job(state['job_name']))

    def test_root_completion_does_not_substitute_for_test_evidence(self):
        script = 'import subprocess,sys; subprocess.Popen([sys.executable,"-c","import time; time.sleep(30)"])'
        result, state = self.launch(script, extra=['--completion', 'root', '--require-tests'])
        self.assertEqual(result.returncode, 2)
        self.assertEqual(state['status'], 'unverified_tests')

    def test_process_failure_preserved(self):
        result, state = self.launch('import sys; sys.exit(7)')
        self.assertEqual(result.returncode, 1)
        self.assertEqual(state['exit_code'], 7)
        self.assertEqual(state['status'], 'failed')

    def test_relative_executable_resolves_in_command_cwd(self):
        binary_dir = self.folder/'bin with spaces'
        binary_dir.mkdir()
        shutil.copyfile(os.environ['COMSPEC'], binary_dir/'fixture.exe')
        command = self.command('')[:-3] + [r'.\bin with spaces\fixture.exe', '/d', '/c', 'exit 7']
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=8)
        state = json.loads((self.folder/'results/run/state.json').read_text(encoding='utf-8'))
        self.assertEqual(result.returncode, 1, result.stdout+result.stderr)
        self.assertEqual(state['exit_code'], 7)
        self.assertEqual(state['status'], 'failed')

    def test_shared_lock_blocks_subfolder_and_retains_default_cwd_lock(self):
        component = self.folder/'component'
        component.mkdir()
        first = subprocess.Popen(self.command('import time; time.sleep(5)', timeout=1,
                                 cwd=component, extra=['--lock-root', '..']),
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            state = self.wait_running(first)
            self.assertEqual(set(state['lock_roots']), {str(component), str(self.folder)})
            for job_id, cwd in [('root-check', self.folder), ('same-cwd', component)]:
                second = subprocess.run(self.command("print('must not run')", job=job_id, cwd=cwd),
                                        capture_output=True, text=True, timeout=5)
                self.assertEqual(second.returncode, 3, second.stdout+second.stderr)
                self.assertIn('busy', second.stdout)
                self.assertFalse((self.folder/'results'/job_id).exists())
            first.communicate(timeout=5)
        finally:
            if first.poll() is None:
                first.kill()
                first.communicate(timeout=5)
        self.assertEqual(first.returncode, 124)
        # The timed-out run releases both resources.
        result, state = self.launch("print('after timeout')", job='after')
        self.assertEqual(result.returncode, 0)

    def test_busy_shared_resource_releases_an_already_acquired_cwd_lock(self):
        first_cwd, second_cwd, shared = [self.folder/name for name in ('a-first', 'b-second', 'z-resource')]
        for folder in (first_cwd, second_cwd, shared):
            folder.mkdir()
        first = subprocess.Popen(self.command('import time; time.sleep(30)', timeout=3,
                                 cwd=first_cwd, extra=['--lock-root', str(shared)]),
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            self.wait_running(first)
            blocked = subprocess.run(self.command("print('must not run')", job='blocked', cwd=second_cwd,
                                     extra=['--lock-root', str(shared)]),
                                     capture_output=True, text=True, timeout=5)
            self.assertEqual(blocked.returncode, 3, blocked.stdout+blocked.stderr)
            independent = subprocess.run(self.command("print('cwd released')", job='released', cwd=second_cwd),
                                         capture_output=True, text=True, timeout=5)
            self.assertEqual(independent.returncode, 0, independent.stdout+independent.stderr)
            self.assertIsNone(first.poll())
        finally:
            if first.poll() is None:
                first.kill()
            first.communicate(timeout=5)

    def test_independent_resources_can_run_concurrently(self):
        other = self.folder/'independent'
        other.mkdir()
        first = subprocess.Popen(self.command('import time; time.sleep(5)', timeout=1,
                                 extra=['--lock-root', str(self.folder)]),
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            self.wait_running(first)
            second = subprocess.run(self.command("print('independent')", job='other', cwd=other,
                                    extra=['--lock-root', str(other)]),
                                    capture_output=True, text=True, timeout=5)
            self.assertEqual(second.returncode, 0, second.stdout+second.stderr)
            self.assertIsNone(first.poll())
            first.communicate(timeout=5)
        finally:
            if first.poll() is None:
                first.kill()
                first.communicate(timeout=5)

    def test_completed_id_does_not_rerun_or_reuse(self):
        self.launch("print('first')")
        second = subprocess.run(self.command("raise Exception('must not run')"), capture_output=True, text=True, timeout=5)
        self.assertEqual(second.returncode, 3)
        self.assertIn('already_exists', second.stdout)
        self.assertEqual((self.folder/'results/run/output.log').read_text().strip(), 'first')

    def test_abandoned_start_is_not_reported_as_live(self):
        run_dir = self.folder/'interrupted-start'
        run_dir.mkdir()
        (run_dir/'state.json').write_text(json.dumps({
            'status': 'starting',
            'job_name': 'Local\\GameProducerCheckJob-uncreated-' + self.folder.name,
        }), encoding='utf-8')
        result = subprocess.run([sys.executable, str(RUNNER), 'status', str(run_dir)],
                                capture_output=True, text=True, timeout=5)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(json.loads(result.stdout)['status'], 'unverified_exit')

    def test_duplicate_checkout_job_is_rejected(self):
        first = subprocess.Popen(self.command('import time; time.sleep(10)', timeout=1), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            self.wait_running(first)
            second = subprocess.run(self.command("print('duplicate')", job='second'), capture_output=True, text=True, timeout=5)
            self.assertEqual(second.returncode, 3)
            self.assertIn('busy', second.stdout)
            self.assertFalse((self.folder/'results/second').exists())
            first.communicate(timeout=5)
            self.assertEqual(first.returncode, 124)
        finally:
            if first.poll() is None:
                first.kill()
                first.communicate()

    def test_timeout_kills_descendant_after_root_exits(self):
        child = "import time; from pathlib import Path; time.sleep(1.3); Path('escaped.txt').write_text('bad')"
        script = f'import subprocess,sys; subprocess.Popen([sys.executable,"-c",{child!r}])'
        result, state = self.launch(script, timeout=.4)
        self.assertEqual(result.returncode, 124, result.stdout+result.stderr)
        self.assertTrue(state['process_tree_stopped'])
        self.assertIsNone(inspect_job(state['job_name']))
        time.sleep(1.4)
        self.assertFalse((self.folder/'escaped.txt').exists())

    def test_killing_supervisor_cleans_job_and_status_is_unverified(self):
        child = "import time; from pathlib import Path; time.sleep(1.3); Path('escaped.txt').write_text('bad')"
        script = f'import subprocess,sys,time; subprocess.Popen([sys.executable,"-c",{child!r}]); time.sleep(30)'
        first = subprocess.Popen(self.command(script, timeout=10), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            state = self.wait_running(first)
            first.kill()
            first.communicate(timeout=5)
            time.sleep(1.4)
            self.assertFalse((self.folder/'escaped.txt').exists())
            self.assertIsNone(inspect_job(state['job_name']))
            result = subprocess.run([sys.executable, str(RUNNER), 'status', str(self.folder/'results/run')], capture_output=True, text=True, timeout=5)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout)['status'], 'unverified_exit')
        finally:
            if first.poll() is None:
                first.kill()
                first.communicate()


if __name__ == '__main__':
    unittest.main()
