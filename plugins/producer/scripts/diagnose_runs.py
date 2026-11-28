"""Summarize selected saved check records, without running jobs or reading raw logs.

Accept a collection directory, a run directory, or explicit state.json files.
No writes, network, recursive home/session search, or inference of live status.
"""
import argparse
from collections import Counter, defaultdict
from datetime import datetime
import hashlib
import json
import math
from pathlib import Path

MAX_BYTES = 1024 * 1024
MAX_FILES = 2000
STATUSES = {'starting', 'running', 'passed', 'failed', 'timed_out',
            'unverified_tests', 'interrupted', 'runner_error'}


def timestamp(value):
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value.replace('Z', '+00:00'))
        return parsed.timestamp() if parsed.tzinfo is not None else None
    except (ValueError, OverflowError, OSError):
        return None


def collect(paths):
    files, issues = {}, []
    for requested in paths:
        try:
            root = Path(requested).resolve()
            if root.is_file():
                candidates = [root]
            elif root.is_dir():
                candidates = [root/'state.json'] if (root/'state.json').is_file() else root.glob('*/state.json')
            else:
                issues.append({'evidence': str(root), 'issue': 'missing_input'})
                continue
            for candidate in candidates:
                resolved = candidate.resolve()
                if root.is_dir() and not resolved.is_relative_to(root):
                    issues.append({'evidence': str(candidate), 'issue': 'outside_selected_directory'})
                    continue
                if resolved in files:
                    continue
                if len(files) == MAX_FILES:
                    issues.append({'issue': 'file_limit_reached'})
                    return sorted(files), issues
                files[resolved] = True
        except (OSError, RuntimeError, ValueError):
            issues.append({'evidence': str(requested), 'issue': 'unreadable_input'})
    return sorted(files), issues


def unique_object(pairs):
    result = {}
    for name, value in pairs:
        if name in result:
            raise ValueError('duplicate_field')
        result[name] = value
    return result


def reject_nonfinite(value):
    raise ValueError('nonfinite_json_number')


def read_record(path):
    with path.open('rb') as stream:
        raw = stream.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError('oversized_state')
    data = json.loads(raw.decode('utf-8-sig'), object_pairs_hook=unique_object,
                      parse_constant=reject_nonfinite)
    if (not isinstance(data, dict) or type(data.get('schema')) is not int or data['schema'] != 1
            or not isinstance(data.get('status'), str) or data['status'] not in STATUSES):
        raise ValueError('invalid_state')
    duration = data.get('duration_seconds')
    if duration is not None:
        try:
            valid = type(duration) in (int, float) and math.isfinite(duration) and duration >= 0
        except OverflowError:
            valid = False
        if not valid:
            raise ValueError('invalid_duration')
    start, end = timestamp(data.get('started_at')), timestamp(data.get('finished_at'))
    interval = (start, end) if start is not None and end is not None and end >= start else None
    # A running record remains unverified even if it carries partial timing fields.
    if data['status'] in ('starting', 'running'):
        interval, duration = None, None
    command = data.get('argv')
    comparable = (isinstance(command, list) and bool(command) and all(isinstance(x, str) for x in command)
                  and isinstance(data.get('cwd'), str) and isinstance(data.get('source_state'), str))
    fingerprint = None
    if comparable:
        fields = {name: data.get(name) for name in
                  ('cwd', 'argv', 'source_state', 'build_env', 'require_tests', 'expected_tests',
                   'timeout_seconds', 'completion_mode')}
        fingerprint = hashlib.sha256(json.dumps(fields, sort_keys=True).encode('utf-8')).hexdigest()
    return {'evidence': str(path), 'recorded_status': data['status'],
            'duration_seconds': duration, 'interval': interval, 'fingerprint': fingerprint}


def summarize(paths, top=5):
    files, issues = collect(paths)
    records = []
    for path in files:
        try:
            records.append(read_record(path))
        except (OSError, UnicodeError, ValueError, TypeError, RecursionError):
            # Never echo malformed JSON, command arguments, env values or source labels.
            issues.append({'evidence': str(path), 'issue': 'unreadable_or_invalid_state'})
    intervals = sorted(r['interval'] for r in records if r['interval'] is not None)
    covered, span = 0.0, None
    if intervals:
        left, right = intervals[0]
        for start, end in intervals[1:]:
            if start > right:
                covered += right - left
                left, right = start, end
            else:
                right = max(right, end)
        covered += right - left
        span = max(end for _, end in intervals) - intervals[0][0]
    groups = defaultdict(list)
    for record in records:
        if record['fingerprint']:
            groups[record['fingerprint']].append(record)
    durations = [r for r in records if r['duration_seconds'] is not None]
    total_duration = None
    if durations:
        try:
            total_duration = round(math.fsum(r['duration_seconds'] for r in durations), 3)
        except OverflowError:
            issues.append({'issue': 'duration_total_overflow'})
    repeats = [{'command_input_fingerprint': name, 'count': len(group),
                'evidence': [r['evidence'] for r in group],
                'recorded_statuses': [r['recorded_status'] for r in group]}
               for name, group in groups.items() if len(group) > 1]
    return {
        'schema': 1, 'records_read': len(records), 'issues': issues,
        'recorded_status_counts': dict(sorted(Counter(r['recorded_status'] for r in records).items())),
        'timing': {
            'duration_records': len(durations), 'interval_records': len(intervals),
            'sum_reported_process_seconds': total_duration,
            'covered_interval_seconds': round(covered, 3) if intervals else None,
            'recorded_interval_span_seconds': round(span, 3) if span is not None else None,
            'unexplained_between_intervals_seconds': round(max(0, span-covered), 3) if span is not None else None,
            'total_task_seconds': None,
        },
        'longest_recorded_runs': [
            {k: r[k] for k in ('evidence', 'recorded_status', 'duration_seconds')}
            for r in sorted(durations, key=lambda r: r['duration_seconds'], reverse=True)[:top]],
        'possible_repeated_inputs': sorted(repeats, key=lambda g: (-g['count'], g['command_input_fingerprint'])),
        'limits': [
            'Selected saved process records only; live state and complete session coverage are not established.',
            'Summed durations can overlap; timestamp coverage is not total task time.',
            'Gaps have unknown activity, not proven idle time.',
            'Matching commands and caller labels do not prove unchanged source or unnecessary reruns.',
            'Missing duration fields and unfinished runs are excluded from timing totals.',
        ],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('paths', nargs='+', type=Path)
    parser.add_argument('--top', type=int, default=5)
    args = parser.parse_args(argv)
    if not 1 <= args.top <= 100:
        parser.error('--top must be between 1 and 100')
    report = summarize(args.paths, top=args.top)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report['records_read'] and not report['issues'] else 2


if __name__ == '__main__':
    raise SystemExit(main())
