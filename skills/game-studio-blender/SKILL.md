---
name: game-studio-blender
description: Inspect Blender mesh sources and prepare scale, pivot and export checks for a Game Studio asset when the project uses Blender.
---

# Blender asset handoff

Use the project's approved Blender version and the assigned source file. Check the task's output paths before editing. For a shared live scene confirm the active file, objects and exclusive editor reservation. If Blender is unavailable, prepare the reference comparison and list the unverified checks.

## Read-only inventory

For a trusted local working copy, pass the absolute path to the bundled [inventory script](scripts/blender_inventory.py). Replace both example paths and use your installed executable.

```sh
blender --background --factory-startup --disable-autoexec "path/to/asset.blend" --python-exit-code 1 --python "path/to/game-studio-blender/scripts/blender_inventory.py"
```

Omit the asset argument to smoke-test the factory scene. Look for STUDIO_INVENTORY in the output. A missing mesh or empty mesh fails the check. Inspect negative scales and missing UV layers in context. Counts describe source geometry before export.

## Review against the project

- Compare units, silhouette and materials to an approved neighboring asset using the same camera and light. Consult studio/ART_BRIEF.md when available.
- Check the origin and local axes at the intended attachment point. For moving parts, test both limits of travel against adjacent geometry.
- If export is assigned, preserve an editable source, record format and axis settings, then reimport the export and compare dimensions and pivots. Separate measured results from remaining in-engine checks.
