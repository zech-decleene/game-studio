# Phase 5 | Development and review

Mira runs one milestone per session. A task can finish while the milestone remains open. Vera reports the independent QA verdict. The Creative Director plays the candidate and decides whether to advance.

## 1. Select a playable outcome

Mira checks [memory](MEMORY.md), searches for reusable work and reads the exact acceptance line in the build spec linked in [PROJECT.md](../PROJECT.md). Ellis gives the team a player action and an observable result. Vera turns that into checks before inspecting the implementation. Inez identifies host state, client requests, tuning fields, events, test fixtures and the smallest useful integration point. Cleo and Rowan flag visual references, placement and dimensions where relevant.

Use the [existing board](board.json) and [message protocol](COMMUNICATION.md). Prefix IDs with the milestone, for example M01-INTERACTION. Include the owner, reviewer, exact write scope, prerequisite IDs, acceptance check and relevant decision IDs. Reserve shared tools such as `_resources/UnityEditor`. Split tasks when two outputs can be reviewed separately. Keep at most three other agents live, including reviewers.

| Board state | Who acts | Exit condition |
| --- | --- | --- |
| queued | Mira | Prerequisites done, scope free, acceptance understood and board validated |
| active | Assigned builder | Smallest useful change works in isolation. Submit paths, test command, observations and limits. Stop writing. |
| review | Independent reviewer | Pass the frozen change, request a specific correction or identify missing evidence |
| blocked | Mira and relevant lead | Record the unblock condition. Resume only after reconciling scope and dependencies. |
| done | Mira | Independent task review passed and evidence saved. Reopen on relevant changes. |

A failed review returns the same ID to active when resources permit. Before reopening a prerequisite, move affected descendants to blocked or queued in the same board edit. Remove invalid reservations as appropriate. Preserve evidence from the failed attempt.

## 2. Feature development

1. **Specify the behavior.** Pip describes normal use, interruption and recovery. Engineering assigns one state writer. Ask the director through Mira when the intended behavior conflicts with the spec. Continue unaffected tasks.
2. **Make the behavior observable.** Reuse a minimal scene. Add a scripted example that exposes the missing behavior or bug. Capture the baseline. Use a manual baseline for behavior that needs human judgment.
3. **Build one complete action.** Wire input to a validated request, state change and player feedback. For multiplayer, test host validation and replication. Use the approved content and tuning sources. Cover supported input paths, diagnostics and reproducible setup.
4. **Exercise the boundaries.** Test the successful case, invalid requests, interruptions and relevant earlier behavior. Run the smallest relevant automated suite before wider integration. Report any untested case explicitly.
5. **Freeze the handoff.** The builder sends one HANDOFF with the revision or file hashes, changed paths, rerun command, evidence and remaining risks. The reviewer examines the actual change.

**Illustrative interaction.** Niko owns the authoritative state transition. Jules owns the input request and prompt. Max independently prepares the fixture. After they agree on the interface, those tasks can run concurrently. Inez reviews the code and Quinn compares the state on both peers.

## 3. Asset creation

| Stage | Owner | Handoff and review |
| --- | --- | --- |
| Request | World or Design | Search existing kits. Give Cleo a player-facing purpose, dimensions, camera distance, pivot, interaction clearance and reference. |
| Direction | Cleo and Iris | Choose a representative silhouette and materials. Bring genuinely new visual direction to the director before producing a set. |
| Make | Bruno or Petra | Use Blender with Astra 6.3 High for all geometry, including scripted generation. Keep editable source, export, provenance, units and repeatable export instructions together. |
| Validate | Modeler then Cleo | Batch-check scale, origins, transforms, normals, material slots and geometry counts. Compare fixed views against the brief. Record visible defects separately from numeric checks. |
| Import | Ren | Check Unity orientation, PBR materials, pivots, motion, visual cost and reimport stability. Engineering owns colliders and gameplay state. Preserve existing references and metadata. |
| Place and test | World and QA | One scene writer places the approved prefab. Check visibility, traversal clearance and collision on the integrated build. Return source defects to the modeler. |

For UI, Lina supplies focus paths and captures at target resolutions. Dex verifies gamepad navigation. For effects, Echo supplies source records and event mappings. Test repeated triggers, cancellation and listening distance. For procedural poses, Ren tests interrupted transitions and remote players. Keep evidence proportional to the asset. A UI change does not need a mesh audit.

## 4. Independent review

Mira assigns someone who did not author the change. If a lead implemented it, appoint another qualified reviewer. Reviewers report findings without editing the frozen files. The author fixes them. If a reviewer takes over implementation, replace that reviewer.

| Review pass | What the reviewer verifies |
| --- | --- |
| Scope | Inspect the diff against the known baseline. Check generated files, Unity metadata, unrelated edits and asset provenance. |
| Correctness | Follow one example end to end. Inspect authority, validation, duplicate requests, disconnects, timing, cleanup and persistence where relevant. |
| Maintainability | Look for duplicate utilities, hidden setup, hard-coded tuning, dependencies on editor state and unclear component ownership. |
| Verification | Rerun the relevant command independently. Look for a test that would still pass with the bug present. Inspect the result in context for visual or audio changes. |

Use one line per finding with severity, file and symbol or asset, reproduction, player impact and required outcome. A blocker breaks a requirement, build, data integrity or safety of integration. A suggestion is optional polish. Mira records the disposition. Reviewers use passed, failed, blocked or untested. A suggestion cannot silently change the acceptance check.

## 5. Integration and testing

Mira names one integrator and reserves the shared editor. Kit records a known good revision, pinned packages, target and rerun commands. Preserve the current working tree and unrelated user changes. Integrate approved dependencies in order. For each small batch, compile, import, run the focused tests and smoke-test the combined scene. If a batch fails, isolate the first failing change in a safe copy or restore only the team's affected files from the known baseline with appropriate authorization. Never reset the whole workspace.

| Test layer | Owner | Evidence |
| --- | --- | --- |
| Focused checks | Builder | Edit Mode calculations, Play Mode action, export or import checks and relevant regression |
| Candidate build | Kit or assigned integrator | Unique build ID, source revision, target, setup command, build log and launch result |
| Gameplay regression | Max | Acceptance steps plus earlier systems touched by this change |
| Multiplayer | Quinn | Solo host, two players and simulated slow connection when applicable. Include host/client traces, transport and conditions. Use separate machines when required. |
| Device and feel | Dex and director | Gamepad path, hardware, preset and measured timings where required. Use target devices for their required checks. |

Record unsupported features and devices in the milestone note. Run every required check on the candidate. Preview captures can support UI review. Required hardware measurements need the target device. Automate fixtures and repeated checks. Capture evidence for manual observations. Summarize counts and the first relevant failure.

## 6. Bugs and failed attempts

1. QA records build, conditions, minimal steps, expected versus observed result, frequency and evidence. Search by symptom and component. Reopen the same task for the same defect. Give a distinct defect a linked task.
2. Mira stops promotion for a broken build, lost data, desync or failed acceptance check. Protect saved data and reproduce on disposable fixtures. A cosmetic issue outside required checks can be recorded for later with owner and impact.
3. The builder reproduces first, adds a failing regression where practical and fixes the smallest responsible component. If reproduction fails, record attempts and collect a narrower trace. An intermittent failure stays open until explained or explicitly dispositioned.
4. If the same approach fails again without new evidence, pause it. Send the lead one hypothesis, the failing trace and the cheapest discriminating test. Change the approach or request specialist help. Escalate rule changes through Mira.
5. Another agent reviews the fix. QA repeats the original steps and neighboring regressions. Rebuild with a new ID when contents change. Refresh review confirmations and candidate checks for that build. Never relabel old results as new runs.

## 7. Candidate evidence and acceptance

Use one report per candidate. The board remains the assignment record. The report maps each task review and required test to its evidence. Vera prepares the verdicts. Mira stores the report and checkpoints. Keep failed reports under their original build IDs.

1. Configure the milestone and required checks in [project.json](project.json), following [PROJECT.md](../PROJECT.md). Run `python -B studio/review.py template M01` and save the output to a new report, for example `studio/milestones/M01-b1.json`. Use the actual milestone ID. Add candidate-specific extra checks to the report. Update the project configuration when the director approves a change to the required checklist.
2. Set `build` to the exact candidate identifier. Add one entry under `reviews` for each board task as illustrated below. The assigned reviewer confirms that the reviewed change matches what shipped in the candidate, using the diff and evidence. Re-review changed material.
3. Complete each check with status, independent QA tester, candidate ID, task ID, evidence path and actual observation including conditions. Record blocked and untested checks honestly. A candidate integration task can hold combined test evidence. The review of that task must also be independent.
4. Use [Phase 4 checkpoints](MEMORY.md) to track each task's review evidence and relevant files before marking it done. For a board task already closed, keep its original review record and verify the same change is present. Reopen it if the tracked evidence must change. Track candidate test logs on the integration task. Include all its files in one save. Do not fingerprint the mutable report itself.
5. Run `python -B studio/review.py check studio/milestones/M01-b1.json --build M01-b1`. HOLD means resolve the listed issues and rerun. A clean report permits Mira to present the candidate for acceptance. Earlier diagnostic playtests remain useful.

Illustrative entries for the two report sections, abbreviated to one task and one test.

```json
{
  "milestone": "M01",
  "build": "M01-b1",
  "reviews": {
    "M01-INTEGRATE": {"reviewer":"Inez","status":"passed","build":"M01-b1","evidence":"Reports/M01/review.txt"}
  },
  "checks": {
    "launch-smoke": {"tester":"Max","status":"passed","build":"M01-b1","task":"M01-INTEGRATE","evidence":"Reports/M01/launch.txt","observed":"The candidate reached the start screen on the target device."}
  }
}
```

The checker verifies declared records and fingerprints. It cannot judge evidence content, prove who ran a test, inspect hardware or grant acceptance. Vera reviews coverage and confirms the actual build. Link unresolved decisions to the affected tasks so the checker can flag them.

**Director handoff.** Mira provides the build path and ID, launch instructions, controls, one short route, required results, known issues and one question about feel. Record the director's feedback and explicit verdict against that build in the milestone note. For requested changes, reopen affected tasks and repeat verification. Without a verdict, leave the milestone open. After acceptance, archive the board and report, link the playtest note, update memory and start the next milestone in a fresh session.
