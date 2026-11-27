# Choose the relevant profile

These are two specializations of one producer, not separate agents or sets of orchestration rules. The agent's core instructions own scope, process supervision, retries, test ownership, and handoff. Read only the profile relevant to the requested behavior; do not load both as a routine checklist.

## Selection

1. Use an explicit profile choice or component assignment from the owner when it fits the requested behavior. If it conflicts materially with the actual task, resolve the conflict rather than silently changing scope.
2. Otherwise choose by the affected behavior and its acceptance criteria:
   - **Games:** playable mechanics, player controls, game-world behavior, game scenes/assets, in-game presentation, or gameplay/runtime performance. Read [games.md](games.md).
   - **Software:** websites, applications, services/APIs, CLI tools, libraries, automation, data processing, or supporting systems whose acceptance is a software workflow or contract. Read [software.md](software.md).
3. Use the project's documented purpose and relevant source only to resolve remaining uncertainty. Engine or language alone is not the decision: a Rust API is software; a JavaScript platformer is a game. A utility located inside a game repository can still be a software task.

For a mixed project, map each affected component to its profile. An account service for a game uses the software profile; a change spanning that service and the playable client uses both only for those affected parts, plus the necessary contract check. Do not split agents, create extra acceptance documents, or duplicate verification just because two profiles apply.

For an empty project with no established intent, ask what the owner wants to build and the first useful outcome before choosing a profile or stack. If purpose is already clear, do not ask the owner to choose a label. A neutral small task, such as correcting a known README link, can use the core instructions without a profile interview or profile file.

## Setup and continuation

During setup, record the project purpose and the chosen profile or component mapping once in the existing project brief. Treat this as a default, not an immutable global setting: later tasks can concern another component. In a handoff, include the selected profile(s), the reason, and the actual acceptance criteria as a short part of the assignment.

The games profile must not impose game-loop, camera, seed, or engine questions on ordinary software work. The software profile must not invent API, database, authentication, or deployment requirements for a game or a small utility. Both profiles use the project's actual stack and native evidence; neither changes the original acceptance criteria or authorizes additional work.
