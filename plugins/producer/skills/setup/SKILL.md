---
name: setup
description: Set up a new or undocumented software or game project by resolving missing requirements and creating minimal project instructions. Not an onboarding interview for routine fixes with enough context.
---

# Project setup

Run `/producer:setup` or a matching setup request in the main conversation. Installation alone changes
nothing. This prepares documentation and the next authorized task; it does not install software or authorize
an entire roadmap.

## Inspect

- Identify the active root and requested component. Read applicable instructions, relevant docs,
  manifests/lockfiles, scripts/CI, and representative source/assets. Use targeted discovery; exclude generated
  files, caches, large assets, and other projects/home directories.
- Follow [profile selection](../../profiles/selection.md); read only the relevant
  [games](../../profiles/games.md) or [software](../../profiles/software.md) intake. Unknown empty projects
  need product intent first; mixed projects need one component mapping, not two interviews.
- Establish actual stack, pinned versions, platforms, package root, and known commands. A manifest requirement
  is not proof of an installed tool. Do not infer engines from languages, upgrade the stack, or install tools
  during discovery. Consult version-matched official docs only for unresolved facts.
- Reuse documents by purpose, regardless of filename/language. Missing `CLAUDE.md` or `ROADMAP.md` is not
  itself a blocker; missing docs do not make existing code an empty project.
- Reuse existing artifact/scratch paths. Otherwise the plugin's [delivery defaults](../../references/delivery.md)
  apply: `build/` and `.tmp/<unique-item-id>/` under the project root. Record only project-specific exceptions;
  do not duplicate the cleanup policy in project instructions or create empty folders during setup.

## Resolve material gaps

Use existing answers first. Ask one short batch of at most three consequential questions:

1. **Materials:** paths, links, or relevant excerpts of requirements/references. If none exist, the owner can
   describe intent and setup will draft the documents. Never demand credentials, whole-home exports, or full
   chat histories. Identify inaccessible material honestly.
2. **Outcome:** intended user/player/caller, platform, first useful workflow, observable acceptance, and
   exclusions. Apply game questions only to games.
3. **Technical choices:** only unresolved choices needed for that outcome. If delegated, choose
   proportionately and explain; otherwise wait for a material stack decision.

Do not repeat answered questions, interpret silence as approval, or present guesses as decisions. Continue
independent discovery/factual writing while waiting. Minor unresolved details can remain open if they do not
block the next authorized task.

## Write minimal documentation

Read [the document recipe](references/project-docs.md) when writing. Setup authorizes reversible project
documentation edits without another approval round. Reuse existing equivalents; an empty project's usual set
is README, `docs/PROJECT.md`, and a concise `CLAUDE.md`, combined or omitted where redundant.

Use the established documentation language, otherwise the owner's. Separate facts, confirmed decisions,
proposals, and unknowns; record requirement sources. Keep shared docs free of secrets and machine-specific
absolute paths. Merge useful existing content, preserving product constraints, acceptance, context settings,
and unrelated rules. Resolve workflow conflicts within authorized migration; ask only about material
ambiguity. Never automatically delete old docs/profiles or copy the full plugin policy into project
instructions.

## Verify and hand off

Review diff, links, and consistency with the project. Documentation setup alone needs no application
build/full suite. Run an environment/smoke check only if requested or needed for already authorized
implementation.

Label procedures **verified, discovered-but-unrun, unavailable, or undefined**, with cwd, tools, and success
evidence. Preserve native test reports and relevant functional/editor scenarios; process exit alone proves no
behavior. The Windows helper parses Rust libtest only; other stacks need native results or a verified adapter,
not Rust flags.

Return profile/stack evidence, changed docs, material open decisions/prerequisites, and the next authorized
outcome with sufficient checks. Documentation readiness and runtime readiness are separate. Stop when the next
task has enough context: finish a setup-only request, or continue separately authorized implementation without
a routine approval pause. Re-running setup updates changed/missing facts while preserving previous answers.
