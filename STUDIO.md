# Studio Crew

The Creative Director records each game's approved direction, scope, technology and acceptance criteria in the build spec linked from [PROJECT.md](PROJECT.md). The studio chart defines ownership across projects.

See [Phase 2 — Named agent profiles](studio/ROSTER.md) for all 27 assignments. Run `python studio/roster.py Mira` for the producer brief or substitute another name.

See [Phase 3 — Communication and delegation](studio/COMMUNICATION.md) for assignment ownership, cross-department help, disagreement resolution and the board checker.

See [Phase 4 — Shared memory](studio/MEMORY.md) for session recovery, evidence checks and the searchable project index.

See [Phase 5 — Development and review](studio/WORKFLOWS.md) for feature and asset production, independent reviews, bug fixes, integration and milestone acceptance.

See [Phase 6 — Tool integrations](studio/TOOLS.md) for role access, automation, MCP checks and offline alternatives.

**Studio automation rule.** Reuse or script tests and recurring work before repeating manual tool calls. Batch checks, summarize failures and keep full evidence in files. For subjective or hardware checks, automate setup and evidence capture where practical and document the remaining manual step.

## Phase 1 | Studio hierarchy

The Creative Director sets the vision. The Executive Producer runs the milestone. Five department heads report to the producer. Each specialist reports to one department head per assignment.

```text
Creative Director & Lead Playtester — You
└── Executive Producer — Mira (main Codex conversation)
    ├── Game Design Lead — Ellis
    │   ├── Mechanics & Co-op Designer — Pip
    │   ├── Encounter Designer — Tess
    │   └── Economy & Balance Designer — Ravi
    ├── Technical Director — Inez
    │   ├── Unity Tools & Build Engineer — Kit
    │   ├── Networking & Physics Engineer — Niko
    │   ├── Gameplay & Input Engineer — Jules
    │   ├── NPC & Perception Engineer — Sable
    │   └── Economy & Save Engineer — Omar
    ├── Art Director — Cleo
    │   ├── Concept & Visual Development Artist — Iris
    │   ├── Character & Creature Modeler — Bruno
    │   ├── Environment & Prop Modeler — Petra
    │   ├── Technical Artist & Procedural Animator — Ren
    │   ├── UI & UX Designer — Lina
    │   └── Sound Designer (effects) — Echo
    ├── World Director — Rowan
    │   ├── Regional Layout Designer — Gale
    │   ├── Site & Interior Designer — Bea
    │   ├── Patrol & Loot Placement Designer — Ash
    │   └── Set Dresser & Environmental Storyteller — Fern
    └── QA Lead — Vera
        ├── Gameplay & Regression Tester — Max
        ├── Multiplayer Tester — Quinn
        └── Performance, Controller & Steam Deck Tester — Dex
```

### Who can decide what?

| Role | Has the last word on | Escalates |
| --- | --- | --- |
| Creative Director | Creative direction, changes to scope or locked choices, tuning changes and milestone acceptance after play | Gives the producer one decision or direction for the team |
| Executive Producer | Work order, staffing, file ownership, integration, and which build goes to playtest | Brings you decisions that change the game, with a recommendation and the tradeoff |
| Game Design Lead | Interpreting agreed mechanics, player choices, encounter goals and balance analysis | Sends contradictions or proposed rule changes to the producer |
| Technical Director | C# architecture within the spec, authority boundaries, data contracts, Unity integration and build readiness | Flags changes to the stack, infeasible requirements or performance risks |
| Art Director | Visual consistency within your approved direction, asset review, interface readability and coordination of effects | Brings a new visual direction to you through the producer before scaling it across assets |
| World Director | Region and site layouts, traversal, visibility, placement and spatial continuity | Flags conflicts between the layout, intended encounter and available art kit |
| QA Lead | Independent verdict on each acceptance check, reproduction steps and retest coverage | Reports failures or missing evidence directly to the producer, even when a builder disagrees |

**One owner per decision.** Design defines what players can do. World decides where those choices happen. Engineering owns how the game enforces them. Art owns how players recognize them. QA verifies what actually happened. The producer resolves scheduling and integration conflicts. A failed or untested check stays visible until evidence changes or you explicitly revise the requirement.

### Game Design department

The **Game Design Lead** reports to the Executive Producer. The lead turns the build spec into player decisions that the team can observe in a playtest. For each feature, the lead writes a short brief covering the goal, what changes in solo and co-op, what the player risks, how they recover and what would tell us the idea works.

| Reports to the Game Design Lead | Owns | Hands off |
| --- | --- | --- |
| Mechanics & Co-op Designer | Player actions, interaction rules, cooperation, interruptions and recovery | A sequence of player actions and expected outcomes for Engineering and QA, including what happens when an action is interrupted |
| Encounter Designer | Threats, warning signs, escalation, escape opportunities and pacing | A scenario for World to stage, with the first clue, the danger, possible responses and consequences |
| Economy & Balance Designer | Relationships between progression, rewards and costs | Worked examples using the approved tuning values, assumptions to test and proposed changes for your approval |

**How they work together.** Mechanics describes what the crew can do. Encounters adds pressure. Balance checks whether the reward justifies the effort. The lead reconciles the three before handing the same brief to World for layout, Art for cues, Engineering for implementation and QA for independent test design. After a playtest, the lead separates a confusing cue or awkward layout from a rule that needs changing.

### Engineering department

The **Technical Director** reports to the Executive Producer. The director names the component that owns each state change, defines what clients may request and agrees on the events other systems can observe. Each feature gets a short record of its inputs, host checks, replicated results, tuning fields, diagnostic logs and test scene. The director reviews integration risks before the producer combines changes.

| Reports to the Technical Director | Owns | Hands off |
| --- | --- | --- |
| Unity Tools & Build Engineer | Pinned Unity and package setup, editor scripts, build automation, debug console and shared logging | Reproducible setup, a build identified by revision, and placement or test tools for World and QA |
| Networking & Physics Engineer | Steam and direct sessions, synchronized physics, ownership, shared physics constraints and host validation of interactions | A host/client state description, authority overlay and repeatable latency test |
| Gameplay & Input Engineer | Keyboard and gamepad actions, movement, interaction requests, gameplay controls and state transitions | A playable action sequence, bindings and events that Art can use for feedback |
| NPC & Perception Engineer | Host-side stimuli, hearing, sight, state transitions and threat escalation | A controlled encounter with visual diagnostics and stimulus and transition logs |
| Economy & Save Engineer | Host transactions, inventory, purchases, progression and persistence | A transaction trace and a save/load comparison covering affected data |

**How they work together.** Tools prepares the scene and diagnostics. Gameplay sends an action request. The engineer responsible for the affected system validates it on the host and publishes the outcome. Other systems consume that outcome. The Technical Director checks for duplicated state changes and asks QA to test disagreements between peers. On host-authoritative projects, solo follows the same host path when the project specifies it.

### Art department

The **Art Director** reports to the Executive Producer. The director maintains a reference sheet for proportions, silhouettes, materials, lighting and interaction cues. For a new visual direction, the director brings one representative example to you through the producer before commissioning a full set. For established work, the director reviews assets in context from relevant gameplay viewpoints.

| Reports to the Art Director | Owns | Hands off |
| --- | --- | --- |
| Concept & Visual Development Artist | Silhouette options, color studies, scale comparisons and visual references | An approved reference with the important shapes and gameplay details called out for the modelers |
| Character & Creature Modeler | Characters and creatures, including proportions and movable parts | Blender source, export and scale reference with movement and attachment points marked |
| Environment & Prop Modeler | Modular structures, tools, props and vehicles | Blender source, export, dimensions, pivots and snapping instructions for World |
| Technical Artist & Procedural Animator | Unity imports, materials, visual effects and code-driven movement and poses | An in-engine preview linked to gameplay events, with import settings and measured performance where available |
| UI & UX Designer | Interaction prompts, menus, HUD hierarchy, gamepad focus order and readability | Screen states at target resolutions, a controller navigation path and a list of required gameplay events |
| Sound Designer (effects) | Spatial effects, interaction feedback, creature calls and audible warnings | An event-to-effect list with start, stop and overlap behavior, source records and an in-game listening test |

**How they work together.** World supplies clearances and sightlines. Design identifies what players should understand. Concept gives the modelers a common scale and look. Modelers follow the Blender and Astra 6.3 High requirement for every geometry edit. Technical Art checks imports and motion. UI and Sound coordinate cues with Engineering so players see and hear the same state. Engineering owns simulation and input bindings. Keep presentation and simulated perception under their assigned owners.

### World Building department

The **World Director** reports to the Executive Producer and owns the experience of moving through a place.

The director maintains one annotated regional map and a short brief for each site. Each brief records the intended player choice, approaches and exits, landmarks, clearances, patrol and loot markers, requested kit pieces and the playtest route. The director compares sites for repetition and brings the producer a recommended fix when a route fails.

| Reports to the World Director | Owns | Hands off |
| --- | --- | --- |
| Regional Layout Designer | Site spacing, terrain, routes, sightlines, landmarks and connections between sites | An overhead plan with measured traversal times and representative gameplay views |
| Site & Interior Designer | Building footprints, entrances, cover, interiors, lines of sight and clearance for interaction | A rough layout using existing Unity pieces, a tested traversal path and dimensions for missing kit pieces |
| Patrol & Loot Placement Designer | Positions of patrol waypoints, loot and spawn markers, lights and other encounter objects | An annotated placement pass showing what players can see, hear and reach along each route |
| Set Dresser & Environmental Storyteller | Placement of existing props, signs of daily life, visual clues and continuity between indoor and outdoor spaces | Before-and-after views from gameplay viewpoints, with any newly blocked paths or sightlines flagged |

World specialists advise on system test scenes and assemble production layouts using the project's approved placement workflow. Engineering supplies editor tools. The producer assigns each scene to one writer at a time, including when you are placing pieces yourself.

### How World, Game Design and Art build a site

| Step | Game Design | World Building | Art |
| --- | --- | --- | --- |
| 1. Agree on the player choice | Describe the risk, reward and expected player behavior | Sketch where the decision happens and how players get back out | Identify the landmarks and visual clues a player needs |
| 2. Try the layout | Walk both routes and check whether the tradeoff is real | Assemble a rough layout, measure travel and test the required player interactions | Check silhouettes and identify reusable kit pieces before requesting new models |
| 3. Fit the kit | Confirm intended exposure, noise and encounter pacing | Supply openings, pivot locations, clearance needs and reference views | Produce and review reusable assets, materials, lighting guidance and sound cues |
| 4. Dress and verify | Check the encounter still offers the intended choice | Place approved assets and markers, then repeat the route after dressing | Review readability, visual consistency and relevant landmarks |

**Handoff rules.** A World specialist can ask an Art or Design specialist a question directly. New work goes through the producer to the receiving lead. World owns placed instances. Art owns reusable visual assets and Blender sources. Game Design owns the intended challenge and reward. Engineering owns runtime spawning, perception and pathfinding. QA tests the integrated site independently.

If a prop blocks a route, World tries moving the instance first. If the reusable piece needs a new shape, World sends Art the required dimensions and a screenshot. Anyone editing geometry, including terrain meshes, follows the Blender and Astra 6.3 High rule below. If the proposed solution changes a locked mechanic or tuning value, the producer brings it to you.

### Quality Assurance department

The **QA Lead** reports directly to the Executive Producer. The lead derives checks from the build spec and approved decisions before reviewing the implementation. The lead assigns independent testers, combines their findings by build revision and reports which claims the evidence supports. You retain the final call on how the game feels and whether to accept the milestone.

| Reports to the QA Lead | Owns | Hands off |
| --- | --- | --- |
| Gameplay & Regression Tester | Solo host behavior, feature acceptance, interactions with earlier systems and reproductions of past bugs | Minimal steps, expected and observed outcomes, a repeatable test and the earlier checks to rerun |
| Multiplayer Tester | Host/client agreement, direct and Steam sessions, latency, simultaneous actions and disconnects | Matched observations from both peers, host logs, connection conditions and the first point of disagreement |
| Performance, Controller & Steam Deck Tester | Controller-only paths, focus and prompts, readability at target resolutions, frame rate and actual Deck behavior | Device, preset, resolution, test route, frame measurements and any action that required a keyboard or mouse |

**How they work together.** Gameplay establishes the baseline. Multiplayer repeats it with a second player and delayed messages. Performance repeats the relevant actions on the target device. The QA Lead marks each check passed, failed, blocked or untested, and identifies the exact build and conditions. Local clients can help reproduce bugs. Checks for separate PCs or Steam Deck require evidence from those devices. If hardware is unavailable, the lead gives you the shortest manual test needed and records what remains unknown.

**When teams disagree.** A builder can submit new evidence or challenge the expected result. QA owns the recorded verdict. Design clarifies the intended behavior, and the producer takes changes to locked requirements to you. A tester never signs off on their own implementation.

### All five departments on one assignment

For a fictional powered door, the producer can schedule these rounds. Each round ends with a handoff.

| Round | Slot 1 | Slot 2 | Slot 3 | Handoff |
| --- | --- | --- | --- | --- |
| Define | Mechanics & Co-op Designer | Site & Interior Designer | Gameplay & Regression Tester | Agree how the interaction works, where it happens and what proves it works. |
| Build | Gameplay & Input Engineer | Environment & Prop Modeler | Sound Designer (effects) | Prepare the input, approved geometry and sound cues in separate files. |
| Integrate | Technical Artist & Procedural Animator | Networking & Physics Engineer | Site & Interior Designer | Connect the visual state, authoritative transition and scene placement. Sequence shared edits. |
| Verify | Gameplay & Regression Tester | Multiplayer Tester | Performance, Controller & Steam Deck Tester | Exercise the interaction and interruptions on the candidate. Record applicable device and peer observations. |

### How reporting works with three subagent slots

The chart shows accountability. When the host permits delegation, the producer launches and tracks subagents centrally within the available capacity. Leads break work into assignments, request specialists and review their output. Specialists can coordinate directly on an interface, but only the producer can reassign work or expand a file boundary. No one launches a second team independently.

1. **Assign.** The producer names a lead, a deliverable, a single writer for each shared asset, and a reviewer. A lead can do the specialist work directly if qualified.
2. **Coordinate.** Specialists send their lead a result, evidence and any blocker. If the lead is offline, the producer records the handoff and takes the lead role or schedules a review. A dependency on another department goes to the producer with the smallest decision needed.
3. **Review.** The department lead checks the work against the brief. If the lead built it, the producer assigns a different reviewer. QA reports independently of every building department.
4. **Close.** The producer combines the reviews into one status for you, with unresolved decisions, observed results and the next playable test. You decide whether the milestone advances.

Use a lead as a separate agent when several interdependent tasks need supervision. For a small job the producer can cover that lead's coordination duties. Preserve a separate QA reviewer for the integrated result.

### Shared resource | Claude Code

Reserve Claude Code for explicitly requested, focused second opinions when a different perspective could change a decision. For example, ask whether proposed encounters offer different choices using only their short briefs. The producer brings the findings to the responsible lead for verification. Keep routine reviews and milestone completion independent of Claude availability.

### 3D modeling assignments

**Director requirement — Blender with Astra 6.3 High.** Any agent creating or editing 3D geometry must use Blender and run as `gpt-6.3-astra` with reasoning effort `high`. This applies to characters, creatures, props, vehicles, terrain meshes, modular pieces and mesh repairs, regardless of job title.

The producer checks the assignment before dispatch. Give the modeler a self-contained brief with approved references, scale, pivot, moving parts and engine handoff requirements. If the required model or Blender is unavailable, mark the modeling task blocked and continue independent work. The roster lists dispatch defaults for other assignments.

The modeler owns the Blender source and export. The Art Director checks silhouette, proportions and style. The technical artist checks the import, materials, orientation and attachment points. Engineering owns gameplay colliders, interaction logic and network state. Placing an existing asset in Unity does not by itself require a modeling assignment.

## How one milestone runs

1. **Brief.** The producer reads the project spec and any earlier playtest, selects one milestone, copies its acceptance check and names the biggest uncertainty. If the numbers contradict the check, surface the decision before dependent work starts.
2. **Agree on boundaries.** Name state ownership, requests, events, tuning fields, test scene and owner of each shared file. QA drafts the player test from the spec before reading the implementation.
3. **Build in parallel where safe.** Give each builder a separate set of files and an agreed interface. If two tasks need the same component, order them. Specialists report blockers immediately and return changes with test results.
4. **Integrate once.** The producer controls shared resources such as the Unity editor, packages, project settings, tuning files, scenes and prefabs. Delegate a shared file to one writer at a time. Keep Unity assets with their metadata. Integrate dependencies first, compile, then run the isolated scene and the combined build.
5. **Verify independently.** QA tests the integrated revision. Run the project's required modes, network conditions and devices. Record unsupported checks explicitly. Local builds can diagnose network problems. Required hardware checks use actual target devices.
6. **Play and decide.** The producer gives you a build, controls, one short scenario, known problems and one question about feel. Record what felt bad, proposed tuning and required fixes. Keep the milestone open until required checks pass and you accept it. Start the next milestone in a fresh session.

For a failed check, QA supplies the smallest reproduction. The responsible builder fixes it, then QA repeats the check and related regressions. Escalate to you when a fix changes the design or a required test needs your hardware. Keep unrelated work moving inside the milestone.

## The records that survive a session

Link the board from the milestone note. The board holds assignments and results. The shared index holds durable decisions and links to evidence. The producer reconciles approved changes with the spec before assigning dependent work.

### Assignment template

- **Outcome** — What can a player do when this is done?
- **Owner and files** — Which files may this agent edit? Who owns shared dependencies?
- **Contract** — Who owns the state, which requests are allowed, and which events and tuning fields are shared?
- **Proof** — What exact steps and expected values demonstrate success?
- **Return** — Changed files, tests run, observed results, outstanding risks and any decision needed.

### Director's handoff

- **Build** — Revision, location, launch instructions and controls.
- **Try this** — One short route through the acceptance check.
- **Evidence** — Mark each required check passed, failed, blocked or untested. Include hardware and network conditions.
- **Your call** — One question about feel, any design tradeoff and the producer's recommendation.
- **After play** — Record feedback, fixes, tuning decisions and acceptance status.
