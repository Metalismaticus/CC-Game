# Executable game scenarios

Read for affected gameplay verification, not prose edits or every project discovery. The project owns its
commands, fixtures and assertions; Producer owns choosing, executing and interpreting the relevant check.

1. Read the linked game-check map, usually `docs/GAME_CHECKS.md`. Select by the changed behavior and original
   criterion. Confirm current flag/fixture compatibility. Reuse an existing appropriate result only when its
   code/assets/configuration match. A known coverage gap requires a separate check, not a broader pass label.
2. Build the relevant current candidate using the project's build command/profile and existing supervision.
   Record that build and executable identity. Do not rebuild an unchanged verified candidate solely to run a
   second scenario. A copied executable/hash or caller's source label alone does not establish source match.
3. Execute the selected scenario in fresh, disposable state. On Windows, projects with a Python adapter may
   use `scripts/game_scenario.py` below. Otherwise use their native runner; Python/adapters are not mandatory.
   Preserve the scenario's own assertions, exact completion markers and required outputs, not just exit code.
4. Read `result.json` (or native equivalent) and inspect required captures. A machine pass verifies only its
   recorded assertions. Missing/occluded visuals, untested input actions, wrong candidate, timeouts and absent
   completion evidence remain unverified. Report failures directly; do not keep taking pictures until one looks
   acceptable or substitute a simpler scenario. Diagnose a concrete cause before a bounded repeat.
5. Continue affected boundary/required delivery gates once the narrow check passes. Preserve compact evidence
   and clean task-owned scratch under the existing delivery contract. Scenarios do not grant owner acceptance.

## Optional Windows adapter runner

Requires Python 3.10+ and the existing [Windows supervisor](windows-checks.md). Resolve paths from the installed
Producer root, never a hard-coded plugin version. Execute only an inspected, trusted project adapter, just as
you would a project test script. No package installation, background collector or game-specific plugin is needed.

```text
python <plugin-root>/scripts/game_scenario.py --project <project> --adapter <project>/tools/game_checks.py --scenario <id> --exe <current-candidate> --out <new-scratch-directory> --timeout <seconds> --source-state <build-evidence-and-working-state>
```

The runner copies the executable, calls the project adapter, supervises the game, and writes `result.json`.
It neither builds nor deploys. The adapter isolates its assets/saves, supplies arguments/environment overrides,
and checks native results. Review its small `prepare` and `assess` functions before first execution. Adapter
paths must resolve inside the project; arbitrary project code is still trusted code, not sandboxed by Python.

`process.status` is process evidence; `machine_checks` evaluates nonempty boolean assertions. `pending` lists
remaining scenario criteria. Exit 0 means machine checks passed, **not** complete gameplay acceptance; 1 means
an assertion failed; 2 means invalid/missing evidence or runner failure. Even `scenario_status: checked` covers
only the declared scenario, not the whole game. A nonzero game result never becomes a pass. Missing/malformed
reports and unfinished process trees are unverified. Keep actual observations separate from generated results.

Adapters stay in their projects. Their maps should list when to use each case, build/run commands, expected
observable outcomes, evidence locations and material blind spots. Add an adapter only when existing native
reports need interpretation or state isolation; do not create a framework for every engine or preload all maps.
