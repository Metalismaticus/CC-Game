# Windows check supervisor

Read before using `scripts/run_check.py` from the installed Producer root. It needs Windows and Python 3.10+,
standard library only. Keep evidence outside the plugin cache. Equivalent supervision is acceptable; other
operating systems need their own supervisor.

## Launch and ownership

Pass an executable and separate arguments directly after `--`, preserving its exit code. Scripts need their
interpreter. Resolve the helper from the plugin root, not the project's cwd. Executable lookup and relative
PATH entries use `--cwd`.

```text
python <plugin-root>/scripts/run_check.py run --cwd <project> --out <evidence> --id <unique-id> --timeout <seconds> --source-state <revision-and-dirty-label> -- <executable> <arguments>
python <plugin-root>/scripts/run_check.py status <evidence>/<unique-id>
```

The helper uses a kill-on-close Windows Job Object, a finite deadline, per-run `state.json`/`output.log`, and
per-cwd locking. `busy` or `already_exists` means inspect the existing run, not bypass ownership with another
ID. Abnormal supervisor exit is unverified. Status inspection starts no command. Services, WMI, remote
processes, and checks launched outside the helper are not covered.

If different component folders share a build cache, editor, or device, every participating invocation must
also pass the same existing `--lock-root <directory>`. Relative roots resolve from `--cwd`; this supplements
its lock without blocking unrelated resources.

## Completion contract

- Default `--completion tree` waits for all owned descendants, including workers whose launcher exits early.
- Use `--completion root` only when the main process waits for all required work. It preserves that process's
  exit code, terminates remaining owned helpers, and confirms cleanup before releasing locks. This handles
  synchronous toolchains that leave helpers, observed with Cargo/MSVC. For an early-return launcher it would
  cancel required work; choose by actual behavior, not filename.

Both modes retain the deadline and required test-result validation. Evidence records completion mode,
verification scope, and descendant cleanup.

## Test evidence

Built-in parsing supports **Rust libtest only**. For real Rust tests pass `--require-tests` and, for focused
cases, `--expected-test <full-name>` for every target; doctest names include path/line and may contain spaces.
List uncertain names first. Missing summaries/targets, zero passed tests, or reported failures cannot pass
verification.

Ordinary `cargo test`/`cargo t` executes this validation automatically; aliases or indirect launchers need
explicit flags. Build-only (`test --no-run`), help, and listing (`test -- --list`) are process evidence unless
test flags explicitly require more. Neither successful process exit nor root cleanup proves tests ran.

For other formats use native structured results or a verified adapter and confirm actual counts/targets
separately; do not apply Rust flags. Editor/gameplay acceptance needs observed scenarios.

Exit codes: `0` passed its recorded scope, `1` command failed, `2` invalid/unverified, `3` busy/existing ID,
`124` timeout. Source-state labels are caller assertions, not automatic fingerprints or reuse authorization.
Logs include command arguments, paths, selected build settings, and raw output: keep local and inspect before
sharing. The helper neither uploads nor automatically deletes them.
