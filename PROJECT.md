# Project onboarding

Fill this in for each game. Keep approved project direction here or link to the files that define it.

| Item | What to record |
| --- | --- |
| Project and director | Game name and the person responsible for creative decisions and acceptance |
| Build spec | Project-relative link covering the intended player experience, scope, approved rules and exclusions |
| Technical baseline | Engine and packages, supported build targets and input, network model if applicable, and launch and test commands |
| Content and evidence | Project-relative locations for editable art, in-engine assets, test fixtures, reports and candidate builds |
| First milestone | A playable action, an observable result and the environment or device needed to verify it |

## Choose your tools

Record the engine, asset formats, available editors and verification commands here. Include any model preferences your agent host supports. Leave unused integrations out of the plan. For installed project skills, record the relevant paths under `.agents/skills/` and check actual capabilities before dispatch. See [tool access](studio/TOOLS.md).

## Show the project roadmap

Add a top-level `roadmap` field to the project's `studio/memory.json`. The map stays hidden until you configure it. Use the same milestone prefixes as the task board. Only add IDs to `accepted` after the director signs off.

```json
{
  "roadmap": {
    "project": "Example project",
    "outcome": "Finish a playable level.",
    "current": "M01",
    "accepted": [],
    "steps": [
      {"id":"M01","title":"Movement","goal":"Navigate the test room.","check":"Reach the exit on controller."},
      {"id":"M02","title":"Level","goal":"Complete the course.","check":"The exit triggers the results screen."}
    ]
  }
}
```

Run `python -B studio/dashboard.py` and open `Dashboard/index.html`. Select a milestone to see its goal, acceptance check and assigned people. An optional `risks` object maps milestone IDs to open memory record IDs.

## Add local artwork

Create `studio/gallery.json` with project-relative file paths. The first available image appears on the overview. Only existing files appear in the gallery. Run `python -B studio/dashboard.py` after adding files.

```json
[
  {
    "title": "First room",
    "category": "Concepts",
    "credit": "Art team",
    "image": "Art/Room.png",
    "files": {"Source": "Art/Room.blend"}
  }
]
```

## Configure acceptance checks

Edit [studio/project.json](studio/project.json). Each milestone ID maps to its required check labels. Give every task in that milestone the same prefix, such as `M01-INTEGRATE`. Milestone IDs start with an uppercase letter and use uppercase letters and digits. Check labels use lowercase words or digits separated by hyphens. The template adds `integration` and `regression` automatically. Use an empty list for a milestone that only needs those two checks.

This fictional configuration illustrates the format.

```json
{
  "milestones": {
    "M01": ["launch-smoke", "initial-interaction"],
    "M02": ["save-and-resume"]
  }
}
```

The build spec defines the observable steps and pass criteria for each label. Add platform or network checks to the milestones that require them. Link open project decisions to affected tasks using their record IDs. Update checklist labels when the director approves a change to required checks.

## Start the studio

Use Python 3.11 or newer. Run the studio tools from the project root.

```text
python -B studio/memory.py
python -B studio/roster.py Mira
python -B studio/memory.py check
python -B studio/toolchain.py check
```

On an existing project, Mira checks current work, approved decisions and live ownership before scheduling. On a new project, populate the first milestone and keep the board empty until the director asks the studio to start. See the phase links in the [studio chart](STUDIO.md).

When the first candidate is ready, generate its evidence form with `python -B studio/review.py template M01`, using the actual milestone ID. Save the result to a project-relative report and follow the [candidate workflow](studio/WORKFLOWS.md#7-candidate-evidence-and-acceptance). Only the director accepts the milestone after playtesting.
