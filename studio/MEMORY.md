# Phase 4 | Shared memory and documentation

The project files carry knowledge between sessions. Mira owns the index and board. Each specialist supplies a small, verifiable handoff. A new session can use a different agent in the same role without relying on prior chat history.

## Where each fact lives

| Question | Authoritative location | Maintainer |
| --- | --- | --- |
| What did the director approve? | Current direction and the build spec linked in [PROJECT.md](../PROJECT.md) | Director approves, Mira reconciles |
| Who decides and who is qualified? | [Studio chart](../STUDIO.md), [profiles](ROSTER.md) and [delegation rules](COMMUNICATION.md) | Mira |
| What are we doing next? What already exists? | [Index](memory.json) with current focus, next studio action, decisions, open questions and reusable work | Mira |
| Who owns a task and where did it stop? | [Board](board.json) with a single row per task and its latest handoff | Mira records owner and reviewer reports |
| What actually works? | Current files and revision-specific tests, captures or logs | Builders provide evidence, Vera records the independent verdict |
| What did the director think after playing? | One milestone note with links to the board, decisions and playtest evidence | Mira |

If a summary conflicts with a source, check the source. If implementation conflicts with an approved rule, record the discrepancy. A saved next action cannot authorize a new assignment. Keep private data, credentials, raw transcripts and unrelated files out of shared memory.

## First minute of a session

1. Run `python -B studio/memory.py`. Mira checks the current request, board status and unresolved questions. A previously active task may have lost its worker. Confirm live ownership, inspect changed files and reconcile any unsaved work before assigning edits.
2. Search with `python -B studio/memory.py find "panel petra"`. Search matches all words across each indexed record, active task or archived task. It returns at most ten results. Check relevant files and scripts too. A miss only means the terms were absent from the index.
3. Run `python -B studio/memory.py brief R2` with a real task ID. Load the profile once via `python -B studio/roster.py Petra` for a fresh specialist. Send only the relevant source section, current task and changed decisions. For review, include the acceptance check and evidence.
4. Confirm the recorded revision, environment, inputs and dependencies. Rerun focused checks when those differ, a file is stale or evidence is missing. Resume only with Mira's current assignment. Keep independent work moving if one task is blocked.

R2 is an example from [the fictional board](board.example.json). The live board starts empty. Searching an archive gives the original board path. Inspect a historical row with `python -B studio/board.py PATH ID` before deciding whether the result can be reused.

## Recording a checkpoint

At a meaningful change, handoff or pause, send Mira one concise update. Skip unchanged progress. Keep result and next action to one sentence each where possible.

```text
ID | revision or build + environment | verified result or explicit uncertainty
Next action or unblock condition | rerun command or manual procedure | evidence and input paths
```

Mira updates ownership, state, dependencies and references on the board. Use the existing note for the latest result. The save command replaces that note and the prior checkpoint, so keep unresolved constraints in the next action, goal or linked record. Example syntax for a future task with existing files follows.

```powershell
python -B studio/memory.py save R2 --result "Prototype A, Windows. Pivot verified. Import untested." --next "Verify the in-engine pivot." --rerun "Rotate the imported panel in the sample scene" --files Art/Panel.blend Reports/R2.txt
```

This records a handoff without changing task status or executing the stored command. Review commands before running them. Track small relevant inputs and outputs using project-relative file paths. Do not track the live board itself. Prefer a verified export manifest for large assets. For an untested task with no evidence, write a plain note with the next step and mark it untested. Never fabricate evidence to fill a field.

Run `python -B studio/memory.py check` after edits and before handoff. It validates the roster, board, linked records and saved file fingerprints on the live board. A matching SHA-256 fingerprint means the recorded file contents match. It cannot establish that a result was correct, that all inputs were tracked or that the same device is available. An archived result is historical until rechecked.

If a session ends abruptly, compare the last handoff with current files and any available version-control diff. Preserve unexpected edits. Reconstruct the smallest missing check, rerun it and update the original task. If no handoff exists, report the gap and inspect before rebuilding.

## Keep documentation compact

- **One durable decision per ID.** In `memory.json`, add a short `summary`, a project-relative `source` and a `kind` of `decision`, `open`, `reuse` or `superseded`. For new decisions include owner, evidence, affected tasks and the reason to reconsider. The source holds the detail. Add relevant IDs to a task's optional `refs` list, for example `["D02","U04"]`. Only those summaries enter its brief.
- **Revise without erasing history.** Give a replacement decision a new ID, mark the prior one superseded, link its replacement and update affected tasks. Reopen dependent checks. Never promote a proposal to an approved rule without the appropriate decision owner.
- **Document reusable work once.** Index a tool, asset kit or interface when another task could reuse it. Include searchable words, its path, owner and shortest safe verification command. Keep usage and known limits near the implementation. Skip private diaries for individual agents.
- **Close the milestone after acceptance.** Save a snapshot of the board under `studio/archive/M01.json` using the actual milestone ID. Add its path to `archives`, validate and link the snapshot in the milestone note before starting a fresh live list. Keep evidence paths stable. Use milestone-prefixed task IDs. Preserve unfinished tasks and decisions during transitions.
- **Keep the startup summary short.** Update the focus and studio-level next step when direction changes. Retire resolved questions, archive completed milestones and link long evidence rather than copying it. A returning specialist usually needs only one brief.

## Milestone note template

Create `studio/milestones/M01.md` when that milestone starts. Replace the ID as needed.

```text
Milestone and acceptance check reference
Active board or accepted snapshot path
Build revision, environment and evidence links
Director's playtest observations and acceptance status
Decision IDs, unresolved risks and first action for the next session
```

## Verify the workflow

Run `python -B -m unittest discover -s studio`. Recovery tests use temporary project copies and fresh Python processes. They exercise saved handoffs, changed or missing files, superseded decisions, archived search and failed saves without editing the live board.
