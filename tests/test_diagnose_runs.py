"""Offline diagnostics must preserve uncertainty and never mutate evidence."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('diagnose_runs', ROOT/'plugins/producer/scripts/diagnose_runs.py')
DIAG = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(DIAG)


class DiagnoseTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='check-test-diagnose-', dir=ROOT/'tests')
        self.folder = Path(self.temp.name).resolve()
        self.assertTrue(self.folder.is_relative_to((ROOT/'tests').resolve()))

    def tearDown(self):
        self.assertTrue(self.folder.is_relative_to((ROOT/'tests').resolve()))
        self.temp.cleanup()

    def record(self, name, start=0, end=10, **changes):
        folder = self.folder/name
        folder.mkdir()
        data = {'schema': 1, 'status': 'passed', 'cwd': 'fixture-project',
                'argv': ['runner', 'test'], 'source_state': 'caller-label',
                'duration_seconds': end-start,
                'started_at': f'2026-01-01T00:00:{start:02d}+00:00',
                'finished_at': f'2026-01-01T00:00:{end:02d}+00:00'}
        data.update(changes)
        path = folder/'state.json'
        path.write_text(json.dumps(data), encoding='utf-8')
        return path

    def test_overlap_and_gaps_are_not_idle_or_total_task_time(self):
        self.record('one', 0, 10)
        self.record('two', 5, 15)
        self.record('three', 20, 25)
        timing = DIAG.summarize([self.folder])['timing']
        self.assertEqual(timing['sum_reported_process_seconds'], 25)
        self.assertEqual(timing['covered_interval_seconds'], 20)
        self.assertEqual(timing['recorded_interval_span_seconds'], 25)
        self.assertEqual(timing['unexplained_between_intervals_seconds'], 5)
        self.assertIsNone(timing['total_task_seconds'])

    def test_repeated_inputs_are_candidates_and_do_not_expose_raw_values(self):
        self.record('one', argv=['runner', 'PRIVATE_FIXTURE_VALUE'])
        self.record('two', argv=['runner', 'PRIVATE_FIXTURE_VALUE'])
        self.record('different-source', argv=['runner', 'PRIVATE_FIXTURE_VALUE'], source_state='another-label')
        report = DIAG.summarize([self.folder])
        self.assertEqual(len(report['possible_repeated_inputs']), 1)
        self.assertEqual(report['possible_repeated_inputs'][0]['count'], 2)
        self.assertNotIn('PRIVATE_FIXTURE_VALUE', json.dumps(report))
        self.assertNotIn('caller-label', json.dumps(report))

    def test_running_records_do_not_establish_live_status_or_final_duration(self):
        self.record('running', status='running')
        report = DIAG.summarize([self.folder])
        self.assertEqual(report['recorded_status_counts'], {'running': 1})
        self.assertEqual(report['timing']['duration_records'], 0)
        self.assertIsNone(report['timing']['covered_interval_seconds'])

    def test_invalid_or_missing_records_are_visible_without_echoing_contents(self):
        path = self.folder/'bad.json'
        path.write_text('PRIVATE_MALFORMED_INPUT', encoding='utf-8')
        report = DIAG.summarize([path, self.folder/'missing'])
        self.assertEqual(report['records_read'], 0)
        self.assertEqual(len(report['issues']), 2)
        self.assertNotIn('PRIVATE_MALFORMED_INPUT', json.dumps(report))

    def test_empty_input_directory_is_insufficient_evidence(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = DIAG.main([str(self.folder)])
        self.assertEqual(code, 2)
        self.assertEqual(json.loads(output.getvalue())['records_read'], 0)

    def test_read_only_bounded_discovery_and_duplicate_paths(self):
        path = self.record('one')
        nested = self.folder/'archive'/'deep'
        nested.mkdir(parents=True)
        (nested/'state.json').write_text('not part of selected run level', encoding='utf-8')
        before = {p: p.read_bytes() for p in self.folder.rglob('*') if p.is_file()}
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = DIAG.main([str(self.folder), str(path), str(path.parent)])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(output.getvalue())['records_read'], 1)
        self.assertEqual(before, {p: p.read_bytes() for p in self.folder.rglob('*') if p.is_file()})


if __name__ == '__main__':
    unittest.main()
