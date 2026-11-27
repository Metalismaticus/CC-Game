# CC-Game

Claude Code marketplace for **Game Producer** (`game-producer`), a game-development executor that adapts to the project's engine and language, with guided project setup. Version: **0.3.0**.

The agent inherits the session model. It completes the assigned implementation and proportionate verification, reports actual results, and preserves failure history across handoffs. It discovers the real stack instead of defaulting to Rust or Bevy. It does not change provider routing or automatically install engines, SDKs, or dependencies.

## Install

Open Claude Code in the intended project and run these commands separately:

```text
/plugin marketplace add Metalismaticus/CC-Game
/plugin install game-producer@cc-game
```

Choose **local** (only you in this project) or **project** scope. Reload plugins if prompted, then start a new session and confirm the plugin is enabled in `/plugin`. The agent is available as `game-producer:game-producer`.

For the main-session orchestration rules, install [CC-CCR](https://github.com/Metalismaticus/CC-CCR) separately:

```text
/plugin marketplace add Metalismaticus/CC-CCR
/plugin install orchestrator@cc-ccr
```

Keep project documentation and acceptance criteria. Reconcile conflicting legacy workflow instructions before use; installation alone does not edit `CLAUDE.md`, agent profiles, saves, or game code. Disable any previously installed copy of this agent from a local marketplace when switching to this one.

## Set up a new or undocumented project

After installing or updating the plugin, run this in the intended project:

```text
/game-producer:setup
```

This starts a guided conversation in the main session. You can also ask naturally to set up the project and create its missing instructions. It will:

1. Inspect existing code, manifests, documentation, and build scripts to identify the actual stack and current state.
2. Ask only about missing inputs that affect the next task. If documents or references exist elsewhere, request their path, link, or relevant content. If they do not exist, use your answers to draft them instead of demanding uploads.
3. Create or update the minimum useful project documentation. For an empty project, the usual starting set is `README.md`, `docs/PROJECT.md`, and a short `CLAUDE.md`; existing equivalents are reused rather than duplicated.
4. Record the first authorized milestone, acceptance criteria, real verification procedures, and remaining decisions or tool prerequisites.

An empty project needs an intended game/platform and an engine decision or permission to choose one. Existing projects keep their actual stack. Setup preserves useful documentation and owner-maintained context settings, avoids copying the full plugin policy into `CLAUDE.md`, and never treats an unrun build as verified. A routine fix with enough context does not require this interview. Running setup again updates missing or changed facts instead of recreating everything.

Setup is a documentation and requirements workflow, not a software installer. Merely installing the plugin does not trigger it. It does not automatically install an engine, rewrite game code, delete old instructions, or publish project files. If you also authorized implementation, work can continue once the relevant prerequisites are resolved; a setup-only request ends with the documentation handoff.

## Engines and verification

The instructions are engine-agnostic and can guide work in Unity, Unreal, Godot, browser-game frameworks, Rust frameworks, or other stacks. Actual capabilities depend on the host's installed tools and available editor integrations. Source editing, scene editing, native tests, and playable/editor scenarios need different evidence; the agent must report unavailable capabilities rather than pretend to have exercised them.

The Windows supervisor below can run ordinary executable commands from different stacks. Its built-in **test-result parser remains Rust libtest only**. For another test format, the agent uses native runner reports or a verified adapter and confirms actual test execution separately. A zero exit code from the supervisor alone is not a non-Rust test pass.

### Migration from 0.1.0

Version 0.2.0 replaces the old project-specific plugin identifier with `game-producer`. Finish any checks still running under the previous helper before switching versions: its process-ownership namespace also changed. Refresh the `cc-game` marketplace, remove or disable the previous plugin in the Installed tab, and install `game-producer@cc-game` at the same project scope. This is a one-time reinstall; subsequent updates keep the new name. Start a new session after migrating both plugins.

## Windows check helper

`plugins/game-producer/scripts/run_check.py` requires **Windows and Python 3.10+**, with no third-party Python packages. The agent instructions can also be used elsewhere with an equivalent platform-specific supervisor.

The helper launches one command in an owned Windows Job Object. It waits for the process tree, enforces the operation's finite deadline, and terminates the owned tree on timeout or supervisor termination. It serializes helper-owned checks in the same working directory and rejects reused run IDs. It does not coordinate checks launched outside the helper.

Choose a timeout appropriate to the operation and build-cache state; it is not a fixed limit for the whole task. Run the helper by its full path inside the installed plugin or a checkout. Do not assume `scripts/` is relative to the game's working directory. Keep evidence outside the installed plugin cache.

Example from a checkout, using a synthetic Rust-style test result to demonstrate the wrapper without building a game:

```powershell
python .\plugins\game-producer\scripts\run_check.py run --cwd . --out .\check-runs --id example-001 --timeout 10 --source-state synthetic-example --expected-test example::case -- python -c "print('test example::case ... ok'); print('test result: ok. 1 passed; 0 failed; 0 ignored;')"
python .\plugins\game-producer\scripts\run_check.py status .\check-runs\example-001
```

For real Rust tests, pass the actual Cargo command directly after `--`, use `--require-tests`, and add `--expected-test` with each fully qualified target name for focused checks. If uncertain, list the test names first. Zero passed tests, a missing expected test, or a missing summary cannot pass verification. The parser supports standard Rust libtest text output; other runners require an appropriate result parser.

Each run writes local `state.json` and `output.log`, including arguments, paths, timings, exit status, selected build settings, and test results. `--source-state` is a caller-provided revision/dirty-state label, not an automatic fingerprint or permission to reuse old evidence. Raw command output can contain sensitive data: keep these files local and inspect them before sharing. The helper has no upload or telemetry component and does not automatically delete logs.

Exit codes: `0` passed, `1` command failed, `2` invalid/unverified, `3` busy or existing ID, `124` timed out. An abnormal supervisor exit leaves the result unverified. Commands must start a real executable; invoke scripts through their interpreter. Services, WMI launchers, and remote processes are outside this supervisor's scope.

## Updates

In `/plugin`, select the `cc-game` marketplace and choose **Update marketplace**, or select the installed plugin and choose **Update now**. Enable auto-update there if desired; it is off by default for custom marketplaces. Apply a requested plugin reload or start a new session.

With the standalone Claude Code CLI:

```sh
claude plugin marketplace update cc-game
claude plugin update game-producer@cc-game
```

Maintainers should increase `plugins/game-producer/.claude-plugin/plugin.json`'s version when publishing changes. Keep the new plugin and marketplace names stable. Edit the repository rather than the installed cache.

## Verification

From this checkout on Windows:

```powershell
python -B -m unittest discover -s .\tests -p test_run_check.py -v
```

The nine short checks cover exact test selection, zero/wrong tests, command failures, duplicate IDs, overlapping runs, abandoned startup, descendant cleanup after root exit, and supervisor termination. They use temporary synthetic processes, not game builds.

With Claude Code CLI installed:

```sh
claude plugin validate . --strict
claude plugin validate ./plugins/game-producer --strict
```

This repository contains the agent, the setup skill and document recipe, helper source, synthetic tests, and distribution metadata. It excludes users' project documents, session histories, real run logs, credentials, provider configuration, and game assets. Documentation generated by setup stays in the selected project unless the user separately requests publication.

Reference: [Claude Code plugin installation and updates](https://code.claude.com/docs/en/plugins/install).
