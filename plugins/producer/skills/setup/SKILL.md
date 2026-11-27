---
name: setup
description: Set up a new or undocumented software or game project. Use when the user asks to onboard a project, create missing project instructions, or gather missing requirements before substantial implementation. Select the relevant specialization, discover the actual stack, and write minimal documentation from existing materials and owner decisions. Do not run an onboarding interview for a routine fix with enough context.
---

# Project setup

Prepare the active project for useful implementation without importing assumptions from another product. Run this conversation in the main session so the owner can supply decisions and materials. The explicit command is `/producer:setup`; relevant natural-language setup requests can also invoke this skill. Installation alone does not run setup or edit project files.

Setup produces a small, factual project handoff. It is not a software installer, a full product-design exercise, or permission to implement the entire roadmap. If implementation was also requested, continue the first authorized task once its prerequisites are resolved.

## 1. Inspect what is already available

- Identify the active project root and, in a monorepo, the component/package actually requested. Inspect applicable instructions, README, nearby documentation, manifests, lockfiles, build scripts, CI definitions, and representative source or relevant assets. Start with targeted file discovery; exclude generated builds, dependency caches, archives, and large assets. Do not scan the user's other projects or home directory.
- Follow [profile selection](../../profiles/selection.md). Read only the selected [games](../../profiles/games.md) or [software](../../profiles/software.md) profile for its intake and evidence criteria. Choose by product intent and the affected behavior, not language or repository name. For a mixed project, map profiles to the relevant components; do not start two setup interviews. If an empty project has no established intent, resolve the intended product first instead of guessing a profile or engine.
- Record the selected profile(s), framework/runtime or engine, language(s), pinned version evidence, target platforms, relevant package root, and existing run/build/test procedures. Distinguish facts from guesses. Rust does not automatically mean Bevy or a game; C# does not automatically mean Unity. Mixed stacks may have different commands for different components.
- A tool version in a project file is a requirement, not proof that it is installed. Use existing scripts and native project metadata before looking up version-matched official documentation. Do not silently choose a different framework or engine, upgrade versions, or install tools while discovering the project.
- Map existing documents to their purpose, regardless of filename or language. Reuse a README, design brief, wiki export, or project-local instruction file that already covers the need. Missing `CLAUDE.md`, `ROADMAP.md`, or any preferred filename is not by itself a blocker.
- Keep a compact list of what is known and what affects the next task. No persistent setup marker, repeated inventory report, or new agent is required.

## 2. Resolve material gaps

Use the conversation and available files before asking. Ask one short batch of at most three questions about unresolved inputs that actually affect the next task. Depending on what is missing, cover:

1. Existing materials: a design brief, requirements, prototype, references, or repository instructions. Ask for a path, link, or the relevant content; an attachment is also acceptable if the chat supports files. Do not request credentials, personal configuration, a whole home directory, or a full chat-history export.
2. Product intent: the user/player/caller, problem or experience, target platform, and smallest first useful outcome, with observable acceptance criteria and important exclusions. Ask gameplay questions only for the games profile; use workflow, interface, and data questions for software when relevant.
3. Technical choice: the framework/runtime, or engine for a game, and constraints, only if they are not established. If the user has delegated this choice, choose a proportionate option and explain it briefly. Otherwise ask before committing the project to a material stack choice. Do not default to a particular stack because the plugin's helper has a parser for it.

For every requested document, make the alternative explicit: **if it does not exist, describe the intent and setup will draft it**. Do not demand that the user write documentation before getting help. If supplied materials are inaccessible, identify the specific missing information and ask for a usable copy or summary; never claim to have read them.

Wait for decisions that determine the product or stack before dependent implementation. Continue independent discovery or factual documentation while waiting. Do not repeatedly ask unanswered questions, interpret silence as approval, invent requirements, or mark unknowns as confirmed. Small unresolved details can remain listed as open questions when they do not affect the authorized next step.

## 3. Create the smallest useful documentation

Read [the document recipe](references/project-docs.md) when writing or updating files. An explicit setup request authorizes reversible documentation work in the selected project; do not add a separate approval round for ordinary file edits.

Use existing documents and conventions first. For an empty project, the default is a short README, a project brief in `docs/PROJECT.md`, and a concise `CLAUDE.md` entrypoint. Combine or omit files when existing material already serves that purpose. A small project does not need a separate design bible, roadmap, command manual, and acceptance report.

Write in the project's established documentation language, or the owner's language when starting fresh. Separate observed facts, owner decisions, proposed options, and unresolved questions. Record where key requirements came from. Keep secrets and machine-specific absolute paths out of shared documentation; use relative paths and configuration variable names.

When instructions already exist, merge relevant facts and links rather than overwriting them. Preserve product constraints, acceptance criteria, owner-maintained context settings, and unrelated rules. Identify workflow conflicts explicitly. Resolve them within the user's migration instruction; if the intended policy is genuinely unclear, ask only about that conflict and continue unaffected work. Do not delete existing documents or old agent profiles automatically.

## 4. Verify and hand off

- Review the documentation diff, links, paths, and consistency with the actual project. Do not build an application or run a full test suite merely to validate documentation setup. A narrow environment check or smoke run belongs here only if requested or necessary for the authorized next implementation step.
- Describe each run/build/test procedure as verified, discovered-but-unrun, unavailable, or not yet defined. Record the working directory, required tools, and how success is observed. Do not present invented commands or a launch exit code as evidence of functional correctness.
- Preserve native verification for the detected stack and selected profile: configured test results, relevant functional scenarios, and appropriate CI artifacts. Use editor or playable checks when the games profile requires them; do not add them to unrelated software. The bundled Windows supervisor controls ordinary executable process trees; its automatic test-result parser is Rust libtest only. For other formats, use native results or a demonstrated adapter and check actual test execution. Do not apply Rust-only flags or claim generic zero-test detection.
- Return the profile(s) and detected stack with evidence, created/updated document paths, any material unanswered questions, and the next authorized task with acceptance criteria and sufficient checks. Documentation readiness and implementation/tool readiness are separate: an unavailable tool or runtime remains an explicit implementation prerequisite, not a reason to invent a successful setup.
- Stop setup once the next task has enough context. If only setup was requested, report completion; if implementation is already authorized, continue it without asking for a routine "continue". Re-running setup updates only changed facts or missing sections and preserves previous answers.
