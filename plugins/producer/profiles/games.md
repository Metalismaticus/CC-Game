# Games profile

Use with the producer's shared core for work whose acceptance concerns a playable game or its runtime/content. This preserves the game's requirements; it does not make every game task a full playtest or world-generation project.

## Intake and implementation

- During setup, establish the intended player experience, core interaction, target platform/input, and smallest first playable outcome. Ask only about missing decisions that affect the task. Keep the existing engine, languages, versions, and asset workflow; if the project is empty, resolve the engine choice only after the product intent is known.
- Follow the engine's source, scene, and asset conventions. Do not treat opaque scene/asset files as ordinary text or claim editor/connector access that is unavailable. Preserve owner saves, assets, settings, and accepted gameplay constraints.
- Use a representative level, scenario, or input sequence for the affected behavior. Preserve functional and visual acceptance across implementation and handoff. Compilation, asset presence, object counts, and one isolated screenshot do not establish playable behavior or motion.

## Verification

- Check the changed mechanics through the relevant native tests and playable/editor scenario. For controls or interactions, exercise the actual player action and resulting state. For motion, use a short sequence rather than only a still image. An unavailable editor or runtime leaves that criterion unverified; it does not invalidate independent source work.
- If the change affects starting a game, onboarding, controls discovery, or the first encounter with a feature, exercise the affected first-use path from a representative clean state. Preserve owner saves; use disposable state. Check that the player can discover the action, perform it, and observe the intended feedback. Reuse this scenario as the functional check rather than adding another full playthrough. Scripted input demonstrates behavior, not human enjoyment or a completed human playtest; report human feedback separately when available.
- Capture only affected visual criteria, with comparable views, camera/route, and seed where applicable. Keep the shared limit on repeated unsuccessful adjustments; do not create a new allowance by choosing a different view. Optional visual polish ends when the original criteria pass.
- Measure performance only for an affected hot path or an explicit criterion. Use comparable workloads and the project's appropriate build profile; a development build is not automatically valid release-performance evidence.
- Run gameplay checks on the candidate built from the relevant current code/assets/configuration. Identify the executable used for each capture or benchmark; measurements of an older build do not verify the new change. Follow the [delivery contract](../references/delivery.md) for the owner's playable build, including matching client/server binaries when compatibility changed.
- When procedural generation is in scope, a single test can enumerate every standard seed and scan a whole world. Treat it as a broad run. Reproduce the failing seed, location, generator version, and invariant first, using an existing case selector or a focused regression/probe added within the fix. Preserve the full suite and its default seed set. A narrow diagnostic pass is not all-seed acceptance; run the required broader criteria after the fix is stable. Do not add these checks to unrelated games or tasks.
- For networking, save formats, or other shared contracts, expand verification to the affected boundaries. Preserve mandatory delivery checks without repeating them at every subtask handoff. Stop once the assigned behavior and acceptance criteria have sufficient evidence.

Use the native result format for this stack. The bundled Windows helper's automatic parser remains Rust libtest only; other engine runners, editor actions, and manual scenarios require their actual results. Do not convert a successful process exit into a claimed gameplay pass.
