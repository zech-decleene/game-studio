---
name: game-studio-unity
description: Verify Unity asset imports, editor reservations and Edit Mode or Play Mode evidence for Game Studio projects using Unity.
---

# Unity integration and verification

Check ProjectSettings/ProjectVersion.txt and Packages/manifest.json against the approved editor, render pipeline and test package. Use the editor assigned to this project. Confirm the board reserves _resources/UnityEditor for changes, builds or tests. When another session owns the project, coordinate access before starting a batch job.

## Asset import

- Keep editable art sources outside Assets unless the project deliberately imports them. Preserve existing .meta files and check prefab references after reimport.
- Compare scale, orientation, pivot, material assignments and camera readability against the approved reference. Test moving parts and collider clearance in the target scene.
- Reimport once to detect unstable changes. Record the asset path, editor version and any changes to shared import settings.

## Test evidence

Prefer existing project commands. Use Edit Mode for isolated logic and Play Mode for scene behavior. Supply fresh report and log paths. Check process status, editor errors and the actual test cases. From the project root, inspect a Unity test report with the studio helper.

```sh
python -B studio/toolchain.py unity-results Reports/M01/EditMode.xml
```

The helper flags empty, skipped, inconclusive and failing results. Confirm the intended tests ran on the current revision. Record hardware checks separately and link the build, report and log in the handoff.
