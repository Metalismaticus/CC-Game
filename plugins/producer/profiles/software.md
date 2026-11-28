# Software profile

Use with the producer's shared core for websites, applications, APIs/services, CLI tools, libraries, automation, data processing, and supporting systems. Select the checks below only when the requested change affects that surface; this is not a requirement to add every kind of system or test.

## Intake and implementation

- During setup, establish the intended user or caller, the problem to solve, the first useful workflow, and observable success. Determine the deployment/runtime target and required integrations only to the extent the next task needs them. An engine, playable prototype, camera, or world seed is not a prerequisite for ordinary software.
- Use the actual framework, runtime, languages, package manager, pinned dependencies, and repository conventions. Do not choose a framework from a file extension alone, change the stack to suit this plugin, or add infrastructure unrelated to the request.
- Identify the affected interface and data contract: inputs, outputs, state changes, relevant error behavior, and compatibility constraints. Keep existing user data and settings intact. Do not add authentication, a database, cloud services, or a deployment pipeline unless the requested behavior needs them.

## Verification

- **Web or application UI:** exercise the affected user flow and state changes, not only the successful build. Check the relevant viewport and input mode; verify keyboard/accessibility behavior when the change affects it or acceptance requires it. Capture only the changed visual criteria.
- **Asynchronous UI checks:** wait for the specific state, event, or response needed by the next action using the runner's bounded condition waits; register event waits before triggering them. Visibility or a completed request alone may not mean the UI has settled. Retry read-only readiness checks, not state-changing clicks or submissions. Use isolated data and exact identities/outcomes so stale or duplicate state cannot pass. Arbitrary sleeps are not readiness evidence; timing tests may exercise timing deliberately.
- **First use:** when setup, onboarding, an empty state, or a newly exposed workflow changes, check that the intended user/caller can reach and complete that first useful outcome from representative disposable state. Include relevant failure or recovery behavior. Reuse the affected functional scenario; do not add onboarding tests to unrelated fixes or treat automated interaction as human usability feedback.
- **API or service:** check the affected request/response contract, state changes, and relevant error/authorization behavior. Test impacted consumers or integrations when a shared contract changes. A mock response is not proof that the external integration works.
- **CLI or automation:** verify inputs, exit codes, output/artifacts, and the intended filesystem or process effects in a task-owned location. Check rerun or failure behavior when it is part of the command's contract.
- **Library:** verify the changed public behavior and affected consumers; do not build an application or deployment pipeline just to prove a local library fix.
- **Data or persistence:** check the relevant schema/format compatibility and data-preservation behavior using suitable disposable fixtures. Do not run migrations against owner or production data merely to obtain test evidence.
- Use the project's native test runner, configured reports, relevant functional scenario, and mandatory CI rules. Confirm that selected tests actually executed and passed; distinguish a successful command from verified behavior. Record unavailable external services or tools as an evidence gap, rather than silently replacing the acceptance criterion.

Keep validation proportional to the change. Use a broader gate for affected shared boundaries or explicit delivery requirements, once on the ready candidate. Apply performance measurements only where behavior or an assigned budget requires them. Use existing safe test environments; changes to deployed or shared systems remain subject to the owner's authorization.
