# Minimal project documentation

Use this recipe when setup needs to create or update documents. It describes information roles, not mandatory filenames or a requirement to generate empty sections. Reuse existing equivalents, keep each fact in one authoritative place, and link rather than duplicate it.

## README: how to enter the project

Capture the project's purpose and current state, the selected profile or component mapping, actual framework/runtime or engine and language/version evidence, the main project/package path, and links to the brief and relevant instructions. List known prerequisites and real launch/build/test procedures with their working directories and verification status. If no code or commands exist yet, say so; name the agreed first implementation task instead of inventing a working setup.

## Project brief: what to build

For a fresh project without an equivalent brief, use `docs/PROJECT.md`. Keep it proportional to the requested first milestone:

- The intended user/player/caller, problem or experience, main interaction/workflow, platform, and explicit exclusions.
- The next useful outcome and observable acceptance criteria; for a game this can be a playable slice. Separate authorized work from proposed later milestones.
- Confirmed framework/runtime or engine/tool decisions, constraints, reference materials, and their sources. References illustrate intent; do not treat an entire reference product as mandatory scope.
- The current implementation status and remaining product decisions. Unknown information stays explicitly unknown; a proposal is not an owner decision.

Use the selected profile to include only relevant detail: game mechanics, controls, scenes, and saves for games; user flows, API/data contracts, integrations, and runtime behavior for software as needed. A mixed project records the relevant component boundaries. Larger projects can link to existing design and roadmap documents instead. Do not create a full roadmap for a one-off fix or copy archival checkpoints into the active plan.

## Agent entrypoint: where to find the facts

When needed for Claude Code, create or update a compact root `CLAUDE.md`. If another instruction file already holds the shared rules, link it rather than maintaining two competing copies. Include:

- The project/package root and links to the authoritative brief and command reference.
- Non-obvious product constraints, protected data/assets, and relevant local conventions.
- How the next task is selected and where its acceptance criteria live.
- Profile- and stack-specific verification requirements, especially functional or manual checks that compilation cannot establish.

Do not copy the orchestrator or producer's entire policy into `CLAUDE.md`, hard-code a provider/model, or add mandatory full-suite reruns after every edit. Do not replace the owner's unrelated settings or context-management instructions. An instruction file is not a place for credentials or raw session logs.

## Evidence and handoff

For each required procedure, retain enough to distinguish **command exists** from **command was verified**: working directory, invocation or relevant manual steps, expected evidence, and last relevant observed result if available. For missing tools, list the prerequisite and which check remains unverified. Never label an existing project "empty" merely because documentation is absent.

The final handoff can fit in a short message: selected profile(s), detected stack, documentation links, remaining decisions or prerequisites, and the next authorized result with its checks. No separate setup report file is required.
