# Phase 3 | How the studio works together

**Mira assigns work. Specialists talk directly. Leads decide within their discipline. Vera owns test verdicts. You decide changes to the game.**

## One shared assignment list

Mira is the sole editor of the [active milestone board](board.json). Use [the example](board.example.json) as a format reference. Its assignments are fictional. Link the active board from the milestone note. Keep the task list in one place.

1. **Find existing work.** Search the board by outcome, then check current files, scripts and prior decisions. If an existing task answers the request, send the owner the missing input or link the result. Reuse the original task ID on rework.
2. **Delegate an outcome.** A lead proposes a split only when the parts have different outputs or can be independently verified. Mira records a stable ID, short unique deliverable key, owner, reviewer, desired result, write scope, dependencies, relevant references and acceptance check. Use a separate role for review. Leads may do work themselves.
3. **Reserve before dispatch.** Mira checks live owners and unfinished edits, sets a ready task to active, validates the board and sends the brief only after validation passes. An agent starts on receipt. A queued assignment grants no permission to edit. Include generated outputs, asset metadata and any exclusive resources such as the shared editor. Directory entries cover their descendants.
4. **Coordinate changes.** Only the active owner writes. Everyone else may inspect. If scope must change, stop affected writes, tell Mira, then wait for a revised brief. Before reassignment, Mira confirms the old writer has stopped, checks the diff and transfers the current evidence and next action. Silence never releases a live assignment.
5. **Review and close.** The owner sends HANDOFF and stops writing. Mira records review and dispatches the reviewer. A failed check returns the same task to its owner with the reproduction. Mira records done after independent verification against the current revision. This closes one task. Milestone acceptance stays with you.

| State | What happens next |
| --- | --- |
| queued | Wait for prerequisites and a free slot. A dependency means the result is required before work starts. |
| active | One owner works. A read-only assignment has an empty write list. |
| blocked | Stop dependent work and record the precise question and resume condition. Release the slot after stopping. Keep write reservations until Mira explicitly releases them. |
| review | Freeze outputs and reserve the scope. The reviewer checks the named evidence. |
| done | Release the reservation. Reopen if the verified output changes and reassess dependent tasks. |

Mira can coordinate three other agents at once. Count reviewers and advisers while running. Schedule a short consultation when a slot frees up. If an idle agent holds a needed resource, Mira narrows its reservation after checking that writes have stopped. At session restart reconcile live agents, files and test revisions before resuming.

Use uppercase IDs and project-relative paths. For a shared tool, put a logical reservation such as `_resources/SceneEditor` in the write list. This entry creates no file. To release a blocked task's paths, move them to its note and restore them before reactivation.

Declare the owner's [Phase 6 capabilities](TOOLS.md) in `tools` before activating a task. Run `python -B studio/toolchain.py check`. When releasing a reservation on a blocked task, remove the corresponding tool from its declaration until the reservation is restored.

## Use the shortest route to an answer

Send one message to the person who can act. Start with the task ID and type. Put the recipient's next action first. Aim for one to three lines. Add a path, symbol or test ID when evidence matters.

| Type | Route | Include |
| --- | --- | --- |
| ASSIGN | Mira → owner | Task brief, acceptance check and scope. Send the role profile once per fresh agent. |
| ASK | Peer → peer | One factual question about existing work. Reply directly with the answer and reference. |
| HELP | Owner → Mira | Needed deliverable, suggested department, impact, what can continue. Mira consults the receiving lead if needed. |
| BLOCK | Owner → Mira | Stopped step, exact unblock condition, safe remaining work and any reserved resource. |
| DECIDE | Lead → Mira or responsible lead | Shared goal, disputed fact or tradeoff, evidence, recommendation and affected task IDs. |
| HANDOFF | Owner → lead or Mira | Changed paths, revision, rerun command, result, uncertainty and next owner. Forward by reference. |
| REVIEW | Reviewer → Mira | Pass, fail, blocked or untested, evidence and smallest reproduction if failed. Vera records QA verdicts. |

A direct question never delegates work. If the recipient is unavailable, send the question to Mira once. For new work Mira first looks for an existing owner. If none exists, she opens one linked task with the receiving lead's suggested specialist. Notify only affected owners when the answer changes a shared assumption. If a dependency would create a cycle, split out the smallest independent decision or fixture first.

## Example conversation | A panel needs a new pivot

These are illustrative messages, with no claim that a scene or test exists.

> **Bea → Petra** · R1 ASK · Does the current kit include a hinged panel? The existing piece pivots at its center.
>
> **Petra → Bea** · R1 ASK · The kit has one pivot. Does the prototype need a left or right hinge?
>
> **Bea → Mira** · R1 HELP · The prototype needs a right hinge. Please check for a reusable panel before commissioning Art. I can finish measuring the swing clearance.
>
> **Mira → Petra** · R2 ASSIGN · Cleo found no reusable piece. Make one right-hinged panel from Bea's measurements. Edit only the kit source and export. Cleo reviews the pivot and snap points.
>
> **Mira → Bea** · R1 BLOCK · Stop panel edits until R2 passes. Keep the measurements linked here. No need to monitor Art.

After Cleo reviews R2, Mira sends Bea the approved asset path and resumes R1. Bea places the instance. Max independently tests the panel's swing and clearance. If the issue returns, Max sends a reproduction on R1. Nobody starts a second panel model.

## Disagreements

First write down the common acceptance check. Compare both proposals against the same build, inputs and evidence. One focused reproduction is usually cheaper than another round of discussion.

| Question | Decision owner | Example |
| --- | --- | --- |
| What happened? | Vera verifies the reproduction with QA | Did both peers see the panel open? |
| What should the existing rule mean? | Ellis, within the approved spec | Which player actions interrupt an interaction? |
| How should it work technically? | Inez | Which component validates the open request? |
| How should it look or sound? | Cleo | Is the panel readable under the scene lighting? |
| Where should it go? | Rowan | Can the panel move without losing the intended route? |
| Who changes what, and when? | Mira | Sequence the kit export and scene import. |
| Does this change a locked rule, creative direction or acceptance check? | Creative Director | Change the interaction rules or acceptance scenario? |

If two leads still disagree after comparing evidence, Mira chooses a reversible implementation within the approved design or brings you one decision with options, consequences and a recommendation. No majority vote. A deadline cannot turn a failed test into a pass. Continue independent work while the disputed step waits.

Record durable decisions once in the [shared index](memory.json) with decision ID, owner, evidence, choice, affected tasks and what would justify reopening it. Link the ID in affected briefs and the milestone note. When a decision changes, mark the old one superseded and rerun affected checks.

## Keep context small

- A fresh agent receives its role, the task, relevant spec excerpts and links. A returning agent receives only changes since the last handoff. Use the same agent for follow-up when available.
- Report on a changed outcome, blocker, decision or handoff. Skip routine acknowledgements, polling and copied discussion threads. Mira summarizes progress for the director.
- Reuse scripts. Share the command, build ID, counts and first relevant failure. Save logs and captures separately. Reuse results only for matching inputs, revision and environment. Independent verification still requires a reviewer.
- At a pause, write one resume line per unfinished task with the last verified result and next action. On completion keep the result and evidence link. Avoid duplicating a transcript in the board.

## Board commands

Run from the repository root. Substitute the real milestone board path when one exists.

```text
python studio/board.py studio/board.example.json
python studio/board.py studio/board.example.json R2
python studio/roster.py Petra
python -B -m unittest discover -s studio -p "test_board.py"
```

The first command validates the list and summarizes availability. The second prints one task. The third supplies the profile for a fresh agent. The checker is read-only. It catches declared conflicts, including duplicate deliverable keys, but cannot detect differently named versions of the same idea, inspect live agents or lock files. Mira still checks those before dispatch.
