# Compact execution record

Use for long-running work or repeated diagnosis, not every trivial edit. Reuse an existing task journal;
otherwise create one `execution.jsonl` in the task-owned evidence directory. No setup interview, service,
telemetry upload or periodic logger. The executor writes it at meaningful decision/run boundaries.

For each diagnostic or verification run, append one start and one finish event with the same run ID:

- Start: `time`, `event: "start"`, `task`, `run`, `source`, `hypothesis`, `check`, `scope`, `reason`,
  `expected_duration_s`, `deadline`, and `job` when available. Use null for unknown estimates; do not invent
  times. `reason` states what changed or what new question justifies this run, especially a repeat or broad
  sweep. Keep descriptions short. Reference the existing supervisor command/result record rather than copy it.
- Finish: `time`, `event: "finish"`, `task`, `run`, `duration_s`, `result`, `evidence`, `next`.
  Result distinguishes passed, failed, stopped and unverified; `next` states the decision enabled by evidence.
  Record wall duration from observed start/finish, or reuse supervisor duration. Do not add overlapping
  run durations to claim total task time. An interrupted run with no finish event remains unverified.
- At a substantive hypothesis/scope change, append one `decision` event naming the evidence and next action.
  No row per status poll, line read, token, or unchanged heartbeat. Progress updates link the latest result.

Do not record credentials, environment dumps, request/response bodies or user documents. Use a short source
identity and safe check label; record paths only where authorized. Keep the journal local and out of product
source commits. Before scratch cleanup, retain the compact record with required evidence and update paths.

The first result names the observable failure/criterion and narrow reproduction. A run is broad when its
actual workload is broad, even if the test runner calls it one test. While that reproduction remains red,
record a specific diagnostic reason or required baseline for any broader run; never claim that writing a
reason waives acceptance, retry limits or authorization. Reuse matching completed evidence where possible.

The lead reads the latest result and next decision, not a duplicate stream of raw logs. Use the record with
existing transcripts for later slowdown analysis; this file is agent-maintained evidence, not an automatic
enforcement mechanism. If writing is unavailable, include the same compact facts in the existing handback.
