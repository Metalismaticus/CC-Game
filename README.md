# Producer

Claude Code marketplace for **Producer** (`producer`): one implementation core with **games** and **software** profiles, guided project setup, and execution diagnosis. Version: **0.5.9**. The repository remains `CC-Game` and the marketplace remains `cc-game`, so existing marketplace connections can be reused.

Version 0.5.9 requires project-specific explanations and recommendations to use the relevant requirements and actual code path, including existing mechanisms, supplied context/state and limits. Distinguish intended, implemented and verified behavior; connect known gaps to existing tasks and label temporary workarounds. The development skill now also covers feature advice and readiness assessments. Reuse applicable evidence instead of surveying the whole repository for each question. This is a prompt refinement, not a proven improvement in model adherence; no runtime helper, routing or project requirements changed.

Version 0.5.8 adds the independently discoverable `/producer:develop` skill for direct work in the main conversation. It reads the same [development policy](plugins/producer/agents/producer.md) as the delegated agent. Orchestrator is optional: disabling it does not remove Producer's implementation, diagnosis, verification, delivery, cleanup, progress or tracking policy. Direct work needs neither a lead nor model setup. This release adds no hook, forced output style, provider change or automatic agent launch.

Version 0.5.7 requires a narrow reproduction before broad defect-checking sweeps, with explicit diagnostic/baseline exceptions and unchanged final acceptance gates. Long or repeated diagnosis uses a compact local execution record. A pending completion notification is not supplemented by repeated shell polling, and delegated workers send intermediate evidence updates. These are agent instructions, not an automatic command interceptor; real-run adherence still needs observation.

Version 0.5.6 strengthens bug-report handling: distinguish the user's observed failure from a proposed cause, revise hypotheses after clarification, and reproduce the relevant workflow from its starting state. An error string or code branch alone does not establish what happened in the user's session. Fix requests should lead to investigation, not repeated usage advice; conclusions still require evidence rather than automatic agreement. No runtime helper or routing code changed.

Version 0.5.5 applies delivery and scratch defaults to games and software: `build/` and `.tmp/<unique-item-id>/` under the active project root, unless the project already specifies paths. Cleanup runs as an agent action after each completed work item, including non-runtime tasks that create temporary files. Native build caches and owner data are preserved; setup records only exceptions.

Version 0.5.4 adds an on-demand [delivery and cleanup contract](plugins/producer/references/delivery.md): verify the actual candidate, deliver it through the established local workflow, check the installed result, and remove obsolete task-owned scratch files after preserving evidence. A source/test handback alone does not complete delivery. Failed mandatory checks preserve the previous working build. Cleanup is performed by the agent, not by a background timer or the command supervisor.

The agent inherits the session model. It completes the assigned implementation and proportionate verification, reports actual results, and preserves failure history across handoffs. It selects the relevant specialization and actual stack instead of treating every project as a game. It does not change provider routing or automatically install engines, SDKs, or dependencies.

Version 0.5.3 trims repeated instructions in the agent, setup, and diagnosis workflows. Windows command details now live in an [on-demand reference](plugins/producer/references/windows-checks.md); profiles remain conditional. The runtime helpers, model inheritance, acceptance gates, and cumulative retry limits are unchanged. Instruction size is assessed by words/characters as well as lines; splitting into automatically loaded imports would not reduce context cost.

## Install

Open Claude Code in the intended project and run these commands separately:

```text
/plugin marketplace add Metalismaticus/CC-Game
/plugin install producer@cc-game
```

Choose **user** scope for all projects, or **local/project** scope for one project. Reload plugins if prompted, then start a new session and confirm the plugin is enabled in `/plugin`. Direct development uses the `producer:develop` skill; delegation uses the `producer:producer` agent.

For ordinary development requests, the host can select the development skill automatically from its description. You can explicitly invoke `/producer:develop` when needed. It runs in the current conversation and reads the shared policy on demand, without switching the model or requiring Orchestrator. Skill selection is model-driven, not a command interceptor or a guarantee of adherence; see [Claude Code skills](https://code.claude.com/docs/en/skills). Keep the core policy in `plugins/producer/agents/producer.md` and specialized detail in its linked references/profiles, so both execution modes use the same source.

For the main-session orchestration rules, install [CC-CCR](https://github.com/Metalismaticus/CC-CCR) separately:

```text
/plugin marketplace add Metalismaticus/CC-CCR
/plugin install orchestrator@cc-ccr
```

Keep project documentation and acceptance criteria. Reconcile conflicting legacy workflow instructions before use; installation alone does not edit `CLAUDE.md`, agent profiles, saves, or game code. Disable any previously installed copy of this agent from a local marketplace when switching to this one.

Producer can also serve an existing Claude Code development team without the companion orchestrator. Ask the lead to delegate implementation to `producer:producer` with the project's authorized model selector, scope, relevant instructions, and acceptance checks. Keep the existing PM, reviewers, task queue, and native test tools. The agent inherits the session model by default; a role label alone does not select another model. Host-supported model selection and any gateway routing still need to match the project's policy. Installing Producer does not change them or prove that another application's own runtime supports Claude Code plugins. See [Claude Code subagents](https://code.claude.com/docs/en/sub-agents).

## One core, two profiles

The same development policy governs direct and delegated implementation, process supervision, retry limits, and verification. Profiles add only the relevant domain requirements and are read on demand:

- **Games:** playable mechanics, controls, scenes/assets, motion, game performance, and procedural-generation checks where applicable. Existing gameplay acceptance rules are preserved in `plugins/producer/profiles/games.md`.
- **Software:** websites, applications, APIs/services, CLI tools, libraries, automation, data workflows, and their relevant interface/integration checks, in `plugins/producer/profiles/software.md`.

Selection follows the task's affected behavior and acceptance criteria, not its language or repository name. A Rust API uses software; a JavaScript platformer uses games. A game's account service uses software. A change spanning a service and the playable client uses the relevant parts of both, with one verification owner and no duplicated test phase. The rules are in `plugins/producer/profiles/selection.md`.

If an empty project's purpose is unknown, setup asks what to build before choosing a profile or stack. A neutral small change can use the core without a profile interview. Profiles are not separately installed plugins and do not automatically create more agents.

For a non-obvious failure, the core connects an observed symptom to a specific hypothesis and a discriminating check before changing code. Verification focuses on the affected behavior and system boundary, with material blind spots stated. Changes to onboarding or first-use flows include that affected scenario; automated interaction is kept distinct from human feedback. Available specialist skills are checked against the project's pinned versions and loaded only for the relevant topic. These refinements add no routine design interview or full-suite run.

Independent review is required for material security/permission, persistent-data preservation, or public-compatibility changes, and wherever project policy requires it. The lead coordinates a reviewer who did not implement the change; routine low-risk work has no additional reviewer. Review uses existing evidence and targets the risk or missing cases rather than automatically repeating green suites. An unavailable required review leaves acceptance partial while useful source/test work can finish. Explicit project independent-testing gates remain in force.

Regression checks should reject the known defective behavior for the intended reason when practical, reusing an observed failing baseline or a narrow disposable reproduction. Missing baseline evidence is disclosed; no destructive checkout changes or whole-suite red/green cycle is required. Software UI checks use bounded waits for actual readiness, register event waits before the triggering action, avoid retrying state-changing submissions, and assert exact outcomes against isolated data. These rules add no new process, dependency, or automatic reviewer launch.

## Set up a new or undocumented project

After installing or updating the plugin, run this in the intended project:

```text
/producer:setup
```

This starts a guided conversation in the main session. You can also ask naturally to set up the project and create its missing instructions. It will:

1. Inspect existing code, manifests, documentation, and build scripts to identify the relevant profile(s), actual stack, and current state.
2. Ask only about missing inputs that affect the next task. If documents or references exist elsewhere, request their path, link, or relevant content. If they do not exist, use your answers to draft them instead of demanding uploads.
3. Create or update the minimum useful project documentation. For an empty project, the usual starting set is `README.md`, `docs/PROJECT.md`, and a short `CLAUDE.md`; existing equivalents are reused rather than duplicated.
4. Record the first authorized milestone, acceptance criteria, real verification procedures, and remaining decisions or tool prerequisites.

An empty project needs an intended product and first useful outcome. Technical choices are resolved only as needed for that outcome. Existing projects keep their actual stack. Game questions apply to games; software questions concern the relevant workflow, users/callers, interfaces, or data. Setup preserves useful documentation and owner-maintained context settings, avoids copying the full plugin policy into `CLAUDE.md`, and never treats an unrun build as verified. A routine fix with enough context does not require this interview. Running setup again updates missing or changed facts instead of recreating everything.

Setup is a documentation and requirements workflow, not a software installer. Merely installing the plugin does not trigger it. It does not automatically install tools, rewrite application code, delete old instructions, or publish project files. If you also authorized implementation, work can continue once the relevant prerequisites are resolved; a setup-only request ends with the documentation handoff.

## Stacks and verification

The software profile works with the project's real frameworks and runtimes; the games profile retains engine-specific work such as Unity, Unreal, Godot, or other game stacks when the necessary tools exist. Actual capabilities depend on the host's installed tools and integrations. Source editing, UI flows, API contracts, scene editing, and playable scenarios need different evidence. The agent reports unavailable capabilities rather than pretending to have exercised them. This is an instruction architecture, not a bundle of every possible SDK or editor connector.

The Windows supervisor below can run ordinary executable commands from different stacks. Its built-in **test-result parser remains Rust libtest only**. For another test format, the agent uses native runner reports or a verified adapter and confirms actual test execution separately. A zero exit code from the supervisor alone is not a non-Rust test pass.

### Migration from versions before 0.4.0

The plugin identifier is now `producer`, the agent is `producer:producer`, and the setup command is `/producer:setup`. Refresh `cc-game`, disable or uninstall the previous executor in the Installed tab, and install `producer@cc-game` at the same project scope. The previous `game-producer` installation does not automatically become the new identifier. Update the companion orchestrator as well, then start a new session. Keep existing project documents; update explicit references to the old agent or setup command if your instructions contain them.

The 0.4.0 migration changed the plugin directory and test import path. Version 0.5.0 keeps the ownership namespace and existing command interface, fixes executable resolution, and adds an optional shared resource lock. Do not run old and new agents concurrently on the same task.

## Windows check helper

`plugins/producer/scripts/run_check.py` requires **Windows and Python 3.10+**, with no third-party Python packages. The agent instructions can also be used elsewhere with an equivalent platform-specific supervisor.

The helper launches one command in an owned Windows Job Object. It waits for the process tree, enforces the operation's finite deadline, and terminates the owned tree on timeout or supervisor termination. It serializes helper-owned checks in the same working directory and rejects reused run IDs. It does not coordinate checks launched outside the helper.

By default, `--completion tree` waits for every owned descendant. For a **synchronous command whose main process waits for its required work**, `--completion root` preserves its exit code, terminates any remaining owned helpers and confirms cleanup before releasing locks. This avoids false timeouts from toolchain helpers: the 0.5.1 audit observed `vctip.exe` remaining after successful Cargo/MSVC checks. Do not use root mode for a launcher that returns before its background work completes. It does not disable timeouts or test-result validation. Run evidence records the mode, verification scope, and whether descendants were stopped after root exit.

When commands from different folders share a build, editor, or device, pass the same existing directory as `--lock-root` on every participating invocation. Relative lock paths resolve from `--cwd`; for example, a component can use `--cwd ./component --lock-root ..`. This adds a shared lock while retaining the cwd lock, so other same-folder checks still cannot overlap. Separate resources remain independent. There is no automatic global lock or discovery of every build cache, and callers omitting a shared root from other folders are not coordinated.

Executable lookup uses the command's `--cwd`, including relative executable paths and relative PATH entries, and restores the supervisor's directory before launching. Paths with spaces work as separate command arguments. Scripts still need their interpreter.

Choose a timeout appropriate to the operation and build-cache state; it is not a fixed limit for the whole task. Run the helper by its full path inside the installed plugin or a checkout. Do not assume `scripts/` is relative to the game's working directory. Keep evidence outside the installed plugin cache.

Example from a checkout, using a synthetic Rust-style test result to demonstrate the wrapper without building a game:

```powershell
python .\plugins\producer\scripts\run_check.py run --cwd . --out .\check-runs --id example-001 --timeout 10 --source-state synthetic-example --expected-test example::case -- python -c "print('test example::case ... ok'); print('test result: ok. 1 passed; 0 failed; 0 ignored;')"
python .\plugins\producer\scripts\run_check.py status .\check-runs\example-001
```

For real Rust tests, pass the actual Cargo command directly after `--`, use `--require-tests`, and add `--expected-test` with each full target name for focused checks, including the path and line for a doctest. If uncertain, list the test names first. Zero passed tests, a missing expected test, or a missing summary cannot pass test verification. The parser supports standard Rust libtest text output, including names with spaces; other runners require an appropriate result parser. Ordinary `cargo test`/`cargo t` invocations are detected automatically; custom aliases and indirect launchers require explicit test flags. Build-only (`cargo test --no-run`), help, and listing (`cargo test -- --list`) commands are process checks unless test evidence was explicitly required. Their zero exit code never establishes an executed-test pass.

Each run writes local `state.json` and `output.log`, including arguments, paths, timings, exit status, selected build settings, and test results. `--source-state` is a caller-provided revision/dirty-state label, not an automatic fingerprint or permission to reuse old evidence. Raw command output can contain sensitive data: keep these files local and inspect them before sharing. The helper has no upload or telemetry component and does not automatically delete logs.

Exit codes: `0` passed, `1` command failed, `2` invalid/unverified, `3` busy or existing ID, `124` timed out. An abnormal supervisor exit leaves the result unverified. Commands must start a real executable; invoke scripts through their interpreter. Services, WMI launchers, and remote processes are outside this supervisor's scope.

## Repeatable gameplay scenarios

For changed gameplay, Producer reads the project's linked check map (convention: `docs/GAME_CHECKS.md`) and executes the relevant native scenario. The optional [Windows adapter runner](plugins/producer/references/game-scenarios.md) connects a trusted project adapter to existing process supervision and writes separate process, assertion and pending-criterion results. Game commands and assets stay in the project; the plugin contains no project names, coordinates or private evidence. A successful process or machine check never substitutes for required visual review, player actions or delivery gates. No map/adapter is required for unrelated work or engines with adequate native reports.

## Diagnose a slow or repetitive task

In the main conversation, use `/producer:diagnose` and identify the affected task or existing run directory. It reads relevant session evidence exposed by the host and saved check records, explains long commands, repetition, handoff loops and known waits, and cites the evidence. It does not rerun work or alter configuration. A missing transcript or timing event is reported as a gap, not filled with invented thinking time or cost.

An optional read-only helper summarizes selected records on any platform with Python 3.10+:

```sh
python plugins/producer/scripts/diagnose_runs.py ./check-runs
```

You can also supply individual run directories or state files. It reads one level of run folders, up to 2,000 files and 1 MiB per state, and reports skipped/invalid records. Exit `0` means at least one record was read without reported input issues; `2` means insufficient or partial evidence. It prints JSON without writing a report. Raw output logs, command arguments, environment values and source labels are not echoed; evidence paths remain local paths.

The summary separates summed process durations, timestamp interval coverage, and unexplained gaps. Missing duration totals are null rather than zero. Malformed/duplicate fields, nonfinite or unsupported duration values, and input-access failures produce explicit partial-evidence issues; valid selected records are retained. It never labels gaps idle or claims total task time from process records. Matching commands and caller labels only identify possible repeated inputs: changed source or a justified rerun must be checked against session evidence. Timeout and completion mode also distinguish supervision inputs. Saved running states are not proof of current liveness. Diagnosis adds no background collector, uploads, new mandatory logs, or routine implementation gate.

## Updates

In `/plugin`, select the `cc-game` marketplace and choose **Update marketplace**, or select the installed plugin and choose **Update now**. Enable auto-update there if desired; it is off by default for custom marketplaces. Apply a requested plugin reload or start a new session.

With the standalone Claude Code CLI:

```sh
claude plugin marketplace update cc-game
claude plugin update producer@cc-game
```

Maintainers should increase `plugins/producer/.claude-plugin/plugin.json`'s version when publishing changes. Keep the new plugin and marketplace names stable. Edit the repository rather than the installed cache.

## Verification

From this checkout on Windows:

```powershell
python -B -m unittest discover -s .\tests -p 'test_*.py' -v
```

The 33 short checks cover exact/zero/wrong tests and doctest names, Cargo execution versus listing/building, command failures, duplicate IDs, overlapping runs, abandoned startup, both completion modes, descendant cleanup, supervisor termination, relative executables, shared/independent resource locks and partial lock acquisition, read-only diagnostics, and gameplay result interpretation. The six scenario-runner checks include an actual zero-exit process with an internal failure, partial visual evidence, unfinished processes, changed candidates, invalid assertions and refusal to reuse output. They use temporary synthetic processes and records, not game builds or paid model calls. Process-supervisor integration checks require Windows; the ten diagnostic tests run independently on other platforms with `-p test_diagnose_runs.py`. The 0.5.1 audit also exercised a dependency-free Rust crate offline: build-only, test listing, and an exact-name doctest passed under root completion with owned helper cleanup.

With Claude Code CLI installed:

```sh
claude plugin validate . --strict
claude plugin validate ./plugins/producer --strict
```

### Behavior cases for release evaluation

Eleven small cases live in `plugins/producer/evals`: the original eight cover prose, a local bug, setup, undocumented projects, unavailable editors, exhausted retries, overlapping checks and required review. Three game cases add internal failure despite zero exit, successful assertions with missing visuals, and read-only classification of failed/partial/checked reports. They use only fictional fixtures. Inspect actual traces before claiming execution or skill activation; reported success alone is insufficient.

The suite follows the native [Claude Code plugin eval format](https://code.claude.com/docs/en/plugin-evals). Cases and fixture scripts are checked structurally and locally. During the 0.5.1 audit, Claude Code 2.1.316 validated the marketplace/plugin and loaded the diagnosis case with Producer's skills. Its model request returned HTTP 401 authentication errors before any assistant/tool response, so **no live-model behavior pass rate is claimed**. The earlier 0.5.0 note that the CLI was unavailable reflected PATH discovery only; a local executable was subsequently found. These cases are for plugin changes, not a new gate for each user task.

Version 0.5.2 changes instructions and eval fixtures only; the 27 helper checks and offline Rust evidence above belong to the unchanged 0.5.1 helper code. The new permission fixture was exercised locally: its original implementation fails the intended role-boundary assertions, and an exact-match correction passes them. This validates the fixture, not a model's use of the new review policy. No new live-model pass is claimed.

The 0.6.0 audit passed all 33 helper checks and exercised project adapters locally. The two shell-enabled game evals could not start their agents: Claude CLI required a sandbox backend that was inactive on this Windows host. Their generated zero scores are environment failures, not measured model decisions. A separate read-only report-review attempt timed out after 90 seconds without recorded skill activation. No protection was disabled; no successful live-model execution/selection or report-classification result is claimed. Both execution fixtures were exercised locally and returned their intended failed/partial outcomes. Real-game evidence stays outside this repository.

On a compatible, authenticated Claude Code CLI with its required sandbox and Bash available, start with one case from this checkout. On Windows, ensure `bash` on this process's PATH is Git Bash rather than an unconfigured WSL launcher; `CLAUDE_CODE_GIT_BASH_PATH` alone did not select the scaffold shell in the audit. Use the CLI's absolute path when it is not on PATH:

```sh
claude plugin eval ./plugins/producer --case docs-only --runs 1 --ablation none --scaffold --allow-tools Agent Write Edit Bash PowerShell --no-publish
```

Scaffolds create tiny fixtures only in the eval workspace. Eval and judge calls consume the chosen account's usage; run a bounded selection first. Keep model settings fixed when comparing revisions. A single run is exploratory, not a reliability estimate; use repeated comparable cases only when a change or unresolved behavior warrants them. Omitting the case filter selects the suite; requesting the no-plugin comparison needs care because explicitly named Producer agent cases have no corresponding agent in the baseline. Reports stay local with `--no-publish`, and generated eval results are ignored by Git.

## Design references

The compact refinements draw on [Superpowers systematic debugging](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md), its [session diagnosis](https://github.com/obra/superpowers/blob/main/skills/diagnosing-superpowers/SKILL.md), [Game Dev Skills](https://github.com/ThiagoFdaSLopes/game-dev-skills), and [Claude Code Game Studios](https://github.com/Donchitos/Claude-Code-Game-Studios). Producer adapts hypothesis-driven diagnosis, checks at behavior boundaries, first-use scenarios, and evidence-backed reporting to its existing one-owner workflow. It does not import their complete workflows or require those plugins. [Anthropic's evaluation guidance](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) informs the release scenarios and distinction between claimed and observed outcomes.

This repository contains the shared agent, two profiles and selection rules, setup and diagnosis skills, helper source, synthetic tests and behavior fixtures, and distribution metadata. It excludes users' project documents, session histories, real run logs, credentials, provider configuration, and private assets. Documentation generated by setup and local diagnostic evidence stay in the selected project unless the user separately requests publication.

Reference: [Claude Code plugin installation and updates](https://code.claude.com/docs/en/plugins/install).
