# Minimal project documentation

Use this recipe when setup needs to create or update documents. It describes information roles, not mandatory filenames or a requirement to generate empty sections. Reuse existing equivalents, keep each fact in one authoritative place, and link rather than duplicate it.

## README: how to enter the project

Capture the project's purpose and current state, the actual engine/languages and version evidence, the main project/package path, and links to the brief and relevant instructions. List known prerequisites and the real launch/build/test procedures with their working directories and verification status. If no code or commands exist yet, say so; name the agreed first implementation task instead of inventing a working setup.

## Project brief: what to build

For a fresh project without an equivalent brief, use `docs/PROJECT.md`. Keep it proportional to the requested first milestone:

- The intended player experience, core interaction, platform, and explicit exclusions.
- The next playable outcome and observable acceptance criteria. Separate authorized work from proposed later milestones.
- Confirmed engine/tool decisions, constraints, reference materials, and their sources. References illustrate intent; do not treat an entire reference game as mandatory scope.
- The current implementation status and remaining product decisions. Unknown information stays explicitly unknown; a proposal is not an owner decision.

Larger projects can link to existing design and roadmap documents instead. Do not create a full roadmap for a one-off fix or copy archival checkpoints into the active plan.

## Agent entrypoint: where to find the facts

When needed for Claude Code, create or update a compact root `CLAUDE.md`. If another instruction file already holds the shared rules, link it rather than maintaining two competing copies. Include:

- The project/package root and links to the authoritative brief and command reference.
- Non-obvious product constraints, protected assets/saves, and relevant local conventions.
- How the next task is selected and where its acceptance criteria live.
- Stack-specific verification requirements, especially manual/editor checks that compilation cannot establish.

Do not copy the orchestrator or producer's entire policy into `CLAUDE.md`, hard-code a provider/model, or add mandatory full-suite reruns after every edit. Do not replace the owner's unrelated settings or context-management instructions. An instruction file is not a place for credentials or raw session logs.

## Evidence and handoff

For each required procedure, retain enough to distinguish **command exists** from **command was verified**: working directory, invocation or editor steps, expected evidence, and last relevant observed result if available. For missing tools, list the prerequisite and which check remains unverified. Never label an existing game "empty" merely because documentation is absent.

The final handoff can fit in a short message: detected stack, documentation links, the remaining decisions or prerequisites, and the next authorized result with its checks. No separate setup report file is required.
