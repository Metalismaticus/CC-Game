"""A game process exiting successfully must not hide failed or incomplete gameplay checks."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT/'plugins/producer/scripts'
sys.path.insert(0, str(SCRIPTS))
from game_scenario import summarize


class ScenarioResults(unittest.TestCase):
    def setUp(self):
        self.state = dict(status='passed', exit_code=0, process_tree_stopped=True)
        self.assessment = dict(assertions={'action_reached_target': True}, scope='One action', pending=[])

    def test_internal_failure_overrides_successful_process(self):
        self.assessment['assertions']['action_reached_target'] = False
        self.assertEqual(summarize(self.state, 0, self.assessment, True)['machine_checks'], 'failed')

    def test_required_visual_check_keeps_result_partial(self):
        self.assessment['pending'] = ['Inspect motion sequence']
        result = summarize(self.state, 0, self.assessment, True)
        self.assertEqual(result['machine_checks'], 'passed')
        self.assertEqual(result['scenario_status'], 'partial')

    def test_failed_or_unfinished_process_cannot_pass_assertions(self):
        for state, code in [({}, 0), (dict(self.state, status='timed_out'), 124),
                            (dict(self.state, process_tree_stopped=False), 0),
                            (dict(self.state, exit_code=1), 0), (self.state, 1)]:
            with self.subTest(state=state, code=code):
                self.assertEqual(summarize(state, code, self.assessment, True)['machine_checks'], 'unverified')

    def test_changed_candidate_cannot_pass(self):
        self.assertNotEqual(summarize(self.state, 0, self.assessment, False)['machine_checks'], 'passed')

    def test_missing_or_truthy_assertions_are_not_success(self):
        for assertions in ({}, {'x': 'false'}, {'x': 1}, None):
            with self.subTest(assertions=assertions), self.assertRaises(ValueError):
                summarize(self.state, 0, dict(self.assessment, assertions=assertions), True)

    @unittest.skipUnless(os.name == 'nt', 'Windows process supervision')
    def test_actual_zero_exit_with_internal_failure_and_no_output_reuse(self):
        with tempfile.TemporaryDirectory(prefix='check-test-', dir=ROOT/'tests') as temporary:
            project = Path(temporary)
            adapter = project/'adapter.py'
            adapter.write_text(
                "def prepare(scenario, project, out, candidate):\n"
                "    return [str(candidate), '/d', '/c', 'echo failures=1'], {}\n"
                "def assess(scenario, log, out):\n"
                "    return dict(assertions={'zero_failures': 'failures=0' in log},"
                " scope='Synthetic game internal counter', pending=[], captures=[])\n", encoding='utf-8')
            command = [sys.executable, str(SCRIPTS/'game_scenario.py'), '--project', str(project),
                       '--adapter', str(adapter), '--scenario', 'synthetic', '--exe', os.environ['COMSPEC'],
                       '--out', str(project/'result'), '--timeout', '5', '--source-state', 'synthetic fixture']
            run = subprocess.run(command, capture_output=True, text=True, timeout=15)
            self.assertEqual(run.returncode, 1, run.stdout + run.stderr)
            result_path = project/'result/result.json'
            data = result_path.read_bytes()
            result = json.loads(data)
            self.assertEqual(result['process']['exit_code'], 0)
            self.assertEqual(result['machine_checks'], 'failed')
            self.assertFalse((project/'__pycache__').exists())
            repeated = subprocess.run(command, capture_output=True, text=True, timeout=15)
            self.assertNotEqual(repeated.returncode, 0)
            self.assertEqual(result_path.read_bytes(), data)


if __name__ == '__main__':
    unittest.main()
