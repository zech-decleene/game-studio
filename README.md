# Game Studio

A portable, project-local team of 27 named agent profiles for building games. Mira coordinates five departments, each with a lead and specialist roles. The director approves creative changes and accepts milestones.

| Production and design | Engineering and art | World and QA |
| --- | --- | --- |
| ![Team portraits 1](Dashboard/crew0.png) | ![Team portraits 2](Dashboard/crew1.png) | ![Team portraits 3](Dashboard/crew2.png) |

Found a problem or have an idea? [Report a bug or suggest an improvement](https://github.com/zech-decleene/game-studio/issues/new/choose). [Pull requests are welcome](CONTRIBUTING.md).

## Start a project

Use Python 3.11 or later. The studio utilities use the standard library. Game tools such as Unity and Blender are separate installs.

1. Extract a fresh copy of the template into an empty project folder. For an existing project use `python -B install.py PATH_TO_PROJECT` from this template. It checks for collisions and preserves an existing AGENTS.md. Review and merge any conflicting instructions before use.
2. In that project's copy, fill in [PROJECT.md](PROJECT.md) and configure [milestone checks](studio/project.json). Each project keeps an independent board, memory and evidence history.
3. Open the folder in your agent host. Ask Mira to read AGENTS.md, inspect the current brief and plan the first milestone. Explicitly request delegation when you want the studio to run.
4. Run the checks below. Open [Dashboard/index.html](Dashboard/index.html) **locally** in a browser. Keep the watcher running for automatic updates, or omit `--watch` to rebuild once.

```sh
python -B studio/memory.py
python -B studio/toolchain.py check
python -B -m unittest discover -s studio
python -B studio/dashboard.py --watch
```

The dashboard shows recorded assignments, handoffs and reviewer activity. Select a row for the agent's profile. The watcher reads local files and starts no server. It retains the latest 80 observed changes in Dashboard/snapshot.json. Keep project snapshots and local evidence private. The shipped example view starts with an empty board.

## Sidebar dashboard

**Overview** shows the current focus, open work, reviewers and recent handoffs. Select a task to see the people involved. **Roadmap** separates closed tasks from director approval. **Team** filters the roster by department and assignment. **Art** opens local previews and source files. [Configure the roadmap and gallery](PROJECT.md).

Run `python -B studio/dashboard.py --working "Mira=Checking the board"` to report a confirmed session. Repeat the flag for multiple people. Reports expire after three minutes. Use `--quiet` to clear them.

## Operating guide

- [Studio structure](STUDIO.md) and [role profiles](studio/ROSTER.md)
- [Delegation](studio/COMMUNICATION.md) and [session recovery](studio/MEMORY.md)
- [Development and review](studio/WORKFLOWS.md) and [tool integrations](studio/TOOLS.md)
- [Example board](studio/board.example.json) and [access policy](studio/access.json)

Profiles describe assignments for a compatible agent host. They do not start 27 background processes, install models or grant permissions. A human or producer updates the board. Confirm actual tools, reasoning levels and available slots before dispatch. Geometry tasks require Blender with Astra 6.3 High. The illustrated portraits are original AI-generated fictional characters, stored as three local grids of nine.
