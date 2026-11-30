# Runnable delivery and scratch cleanup

Use for runnable changes and for any task creating temporary files. Source-only, research and documentation
work needs no packaged application, but still cleans its disposable files at each completed work item.

## Default locations for every project

- Explicit task constraints and established project paths take priority. Otherwise use `<project-root>/build/`
  for owner deliverables and `<project-root>/.tmp/<unique-item-id>/` for disposable checks, logs, captures and
  test saves. The root belongs to the active project, not a parent holding unrelated projects. No setup
  interview is needed for these defaults; create folders only when needed, after inspecting existing contents.
- If `build/` is already a native build/cache directory, use a separate unused `build/delivery/` subtree.
  Never overwrite or repurpose source/configuration, existing owner files or another task's directory. Resolve
  any further collision to an unused dedicated subtree and report the actual path. Concurrent items have
  distinct temporary directories and one coordinated writer to the owner destination.
- Keep native compiler caches/output where the stack expects them; package/copy the usable deliverable into
  the owner destination. Do not relocate existing artifacts or rebuild merely to conform to these defaults.
  Deliver the appropriate artifact for the stack; do not invent an executable for a library or documentation.
- Exclude only generated delivery/scratch paths from commits using existing or narrowly scoped ignore rules.
  Never hide tracked files or ignore an entire mixed-use directory. Keep a compact build/check identity and
  required evidence outside disposable scratch (with the delivery or an existing retained evidence location).

## Candidate and handoff

- Treat local delivery through established paths or these defaults as part of the authorized runnable task.
  Build, check, deliver and smoke-check without requiring the owner to repeat that instruction each chat.
  This does not authorize unrelated publication, push/merge, production deployment or changing owner data.
- Build the relevant current code/assets/configuration and identify the source state, executable, build
  profile and required dependencies. Existing artifacts are reusable only with verified matching inputs.
  A successful type check or unit test does not prove that a runnable candidate was built or launched.
- Exercise the changed behavior on that candidate with isolated test data. For compatibility changes,
  include the matching client/server or other affected components. FPS work needs an affected hot path or
  explicit criterion, comparable workloads and identified candidate/baseline executables.
- After mandatory gates pass, update the designated local owner-build destination with binaries, assets and
  required libraries as a consistent set. Preserve saves, settings and a recoverable last working build;
  do not blindly mirror or delete the destination. Smoke-check the installed result with isolated data.
  If replacement or the installed check fails, keep/restore the previous working build and report the gap.
- A pre-existing failure remains visible and is not an automatic gate waiver. Keep a failed candidate in
  scratch, report partial/blocked, and name the blocker. Do not call an old installed build the new result.
- One agent owns delivery. A delegated implementer may hand it to the lead with the exact candidate and
  evidence; the overall task remains delivery-pending until the owner destination is actually updated and
  checked. Report destination, build identity, checks, remaining acceptance and cleanup status.

## Cleanup after each completed work item

- Stop and confirm termination of task-owned processes before removing their files. Preserve a compact
  record of commands/results/source identity plus required captures and recovery material in the project's
  retained evidence location; scratch cleanup must not invalidate evidence links in the handback.
- Without a separate reminder, remove obsolete task-owned test copies, disposable saves and redundant
  captures after delivery/evidence checks, before moving to the next completed-item handoff. Do not defer
  cleanup until the entire roadmap ends. This is an agent action, not a background timer; the command
  supervisor does not delete logs. Interrupted/failed items retain recovery evidence until resolved.
- Resolve and verify each exact deletion path within the designated scratch root, including symlink/junction
  targets. Use one shell end-to-end and literal paths. Never delete the whole scratch root or another task's
  files. Keep shared/active build caches, unique source work, and evidence needed for unresolved failures.
- If ownership, safe deletion or retention cannot be established, retain those files and state the reason.
  Report removed paths/reclaimed space or why cleanup is pending; do not invent successful cleanup.
