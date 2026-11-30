# Runnable delivery and scratch cleanup

Use for a requested runnable result or an established local owner-build workflow. Source-only, research and
documentation work does not require packaging or deployment. Follow the project's paths and commands;
never invent a machine-specific destination in this plugin.

## Candidate and handoff

- Treat the owner's established local delivery workflow as standing authorization within the assigned task.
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

## Cleanup at task completion

- Stop and confirm termination of task-owned processes before removing their files. Preserve a compact
  record of commands/results/source identity plus required captures and recovery material in the project's
  retained evidence location; scratch cleanup must not invalidate evidence links in the handback.
- Remove obsolete task-owned test copies, disposable saves and redundant captures after delivery/evidence
  checks. This is an agent action, not a background timer; the command supervisor does not delete logs.
- Resolve and verify each exact deletion path within the designated scratch root, including symlink/junction
  targets. Use one shell end-to-end and literal paths. Never delete the whole scratch root or another task's
  files. Keep shared/active build caches, unique source work, and evidence needed for unresolved failures.
- If ownership, safe deletion or retention cannot be established, retain those files and state the reason.
  Report removed paths/reclaimed space or why cleanup is pending; do not invent successful cleanup.
