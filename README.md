# Game Studio

[**Try Lantern Post in your browser →**](https://zech-decleene.github.io/game-studio/) · [Download Game Studio](https://github.com/zech-decleene/game-studio/archive/refs/heads/main.zip) · [Quick start](#get-started)

**Run a game project with AI agents and keep the creative decisions in your hands.** Game Studio gives your coding agent 27 specialist profiles, a shared task board and a local dashboard. Open it beside your editor to see who owns each task, what needs review and what to playtest next.

**Try an art review in 30 seconds.** In the [interactive demo](https://zech-decleene.github.io/game-studio/), compare the pier bell with the lighthouse. Request a revision, inspect the new design and approve the concept. Watch the assignment change hands and the board update. No download or sign-in required.

| Overview | Roadmap | Team |
| :---: | :---: | :---: |
| [![Overview showing three of six tasks closed and the next playtest](docs/screenshots/Overview.png)](docs/screenshots/Overview.png) | [![Roadmap showing the night crossing milestone and its acceptance check](docs/screenshots/Roadmap.png)](docs/screenshots/Roadmap.png) | [![Team directory showing assignments for Jules and Bea](docs/screenshots/Team.png)](docs/screenshots/Team.png) |

*Lantern Post is fictional. The demo simulates handoffs in your browser and resets on reload. Your own dashboard starts empty and reads assignments from project files.*

## Install as an agent skill

Start with **[Game Studio](https://github.com/zech-decleene/game-studio/releases/latest/download/game-studio.zip)**. The core skill includes the 27 roles, workflows, shared art brief, Python tools and dashboard. Add [Blender](https://github.com/zech-decleene/game-studio/releases/latest/download/game-studio-blender.zip) or [Unity](https://github.com/zech-decleene/game-studio/releases/latest/download/game-studio-unity.zip) if you use them.

1. Extract each ZIP into your host's skills folder. For a project that uses `.agents/skills/`, check that `.agents/skills/game-studio/SKILL.md` exists.
2. Open the game folder in your agent host. Reload skills if needed. Try this prompt for a plan without writing files.

> Use $game-studio to plan a five-minute prototype about delivering mail by boat. Give me the smallest playable loop, who builds it, who reviews it and how I should playtest it.

3. To start a persistent board, ask **“Use $game-studio to set up this project and open the dashboard. Keep my existing project instructions.”** Setup requires Python 3.11+. The skill works from local files and keeps each game's board separate.

Already have a checkout? Run this from the template folder to install only the core skill into an existing game folder.

```sh
python -B install.py ../MyGame --skills-only --skill core
```

[Browse all three skills](skills) · [Download the release](https://github.com/zech-decleene/game-studio/releases/latest)

## Keep models consistent across a game

Two props can look good on their own and feel out of place together. Give the next artist an approved reference, a scale anchor and a camera view to match. Then ask a reviewer to compare both pieces in the same light.

| Harbor reference | First concept | After review |
| :---: | :---: | :---: |
| ![Lighthouse with a dark roof and a single red stripe](docs/art/coast.svg) | ![Polished violet bell in a square steel frame](docs/art/first.svg) | ![Pier bell with a pitched roof, red stripe and rope pull](docs/art/revision.svg) |

In these concept illustrations, the bell borrows the lighthouse's roof shape, cream paint and red band. The worn rope tells you how to ring it. For a 3D model, the next check is whether those details read from the boat in fog.

[Copy the asset brief](studio/ART_BRIEF.md) for your next prop or [browse the demo gallery](https://zech-decleene.github.io/game-studio/#Art).

## How it works

Imagine you're making a game about delivering mail by boat. You want players to find a pier in fog without opening the map.

1. **You set the goal.** Describe the experience and how you'll test it in [PROJECT.md](PROJECT.md).
2. **Mira plans the work.** The producer breaks the crossing into tasks. Jules handles the lighthouse sweep, Petra builds the pier bell and Cleo reviews it against the harbor reference.
3. **The team records handoffs.** Each task has an owner, a reviewer and a check. The board flags conflicting edits and unmet dependencies. A fresh session can pick up the last result, evidence and next step from the project files.
4. **You play the build.** The board counts closed tasks separately from accepted milestones. You decide whether the crossing works and what needs another pass.

The profiles are instructions for a compatible agent host. Your host runs the agents and controls tool access. Installing the template starts no background agents. The dashboard reads recorded assignments and short-lived session reports.

## Get started

You'll need **Python 3.11+**. The studio scripts use the standard library. For agent-led work, open the project in a coding agent that reads repository instructions such as [AGENTS.md](AGENTS.md).

### 1. Choose a project folder

**Starting fresh?** [Download the ZIP](https://github.com/zech-decleene/game-studio/archive/refs/heads/main.zip) and extract it into a new project folder. Open `Dashboard/index.html` in your browser for an immediate preview.

**Already building a game?** Run these commands from the parent folder of your game, replacing `MyGame` with your existing folder name.

```sh
git clone https://github.com/zech-decleene/game-studio.git
cd game-studio
python -B install.py ../MyGame
cd ../MyGame
```

The installer checks for collisions before copying. If you already have an `AGENTS.md`, it leaves your file in place. Merge the [studio instructions](AGENTS.md) into it manually.

### Optional project skills

The board, dashboard and handoffs work without a game engine, 3D editor or specific AI model. Profiles use your host's default model. Record your own stack and any model preferences in [PROJECT.md](PROJECT.md).

| Skill | When to include it |
| --- | --- |
| [Blender](skills/game-studio-blender/SKILL.md) | Inspect a mesh with a read-only script, compare it with the art brief and check export scale and pivots. |
| [Unity](skills/game-studio-unity/SKILL.md) | Coordinate editor access, check asset imports and review test reports. |

Run **one** of these examples from the downloaded Game Studio folder. Replace `../MyGame` with your project path.

```sh
# Install the studio with Blender guidance
python -B install.py ../MyGame --skill blender

# Add Unity guidance to an existing installation
python -B install.py ../MyGame --skills-only --skill unity

# Enable both in this extracted template
python -B install.py . --skills-only --skill blender --skill unity
```

The installer copies selected skills into the project's `.agents/skills/` folder. It leaves installed tools, global settings and permissions alone. If your host lacks project skill discovery, point it to the selected `SKILL.md` for relevant tasks. Other toolchains can use the same [art brief](studio/ART_BRIEF.md) and review process.

### 2. Plan your first playable milestone

Fill in [PROJECT.md](PROJECT.md) with the game idea, engine, target device and one action you can playtest. The guide includes a sample roadmap for [studio/memory.json](studio/memory.json), acceptance checks for [studio/project.json](studio/project.json) and an optional gallery for the **Art** tab.

Open the game folder in your agent host and try this prompt.

> Mira, read AGENTS.md and PROJECT.md. Propose the smallest playable milestone for my game. Give each task an owner, a reviewer and a way to test it. Show me the dependencies and the first playtest route. Wait for my approval before starting development.

When you're ready, tell Mira to start the approved work and explicitly request delegation if your host supports it.

### 3. Keep the dashboard open

Run these commands from **your game folder**.

```sh
python -B studio/memory.py
python -B studio/toolchain.py check
python -B studio/dashboard.py --watch
```

Open `Dashboard/index.html` locally in a browser or editor sidebar. Leave the watcher running to refresh the dashboard as files change. For a one-time rebuild, omit `--watch`. No web server is required.

<details>
<summary>How to read activity and keep project data private</summary>

An assignment shows responsibility. To report a confirmed working session, run `python -B studio/dashboard.py --working "Mira=Checking the board"`. Repeat the flag for multiple people. Reports expire after three minutes. Use `--quiet` to clear them.

The generated `Dashboard/index.html`, `Dashboard/data.js` and `Dashboard/snapshot.json` can contain project details and recent handoffs. Keep working copies and private evidence out of public pull requests.

</details>

## Studio guides

| I want to… | Start here |
| --- | --- |
| Choose a specialist or coordinate several agents | [Studio structure](STUDIO.md) · [Delegation](studio/COMMUNICATION.md) |
| Resume a session or inspect a task | [Shared memory](studio/MEMORY.md) · [Example board](studio/board.example.json) |
| Check a build before a playtest | [Production and review](studio/WORKFLOWS.md) |
| Connect an engine or art tool | [Tool setup](studio/TOOLS.md) · [Role permissions](studio/access.json) |

The illustrated team portraits depict fictional characters and were generated with AI.

## Contributing

[Open an issue](https://github.com/zech-decleene/game-studio/issues/new/choose) for a bug or an idea. For code or documentation changes, fork the repo and follow the [pull request guide](CONTRIBUTING.md). Please use fictional project data in examples and screenshots.
