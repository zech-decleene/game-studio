# Phase 6 | Tool integrations and automation

Mira allocates tool access per assignment. [access.json](access.json) lists the maximum planned capabilities of each role. The assignment narrows them to specific files, resources and actions. These are coordination rules checked before dispatch. They do not install tools, change OS permissions, grant network access or sandbox a running agent.

## Optional integrations

Core planning, handoffs, review and dashboard generation work with Python alone. Choose tools that fit your project. The tables below describe supported integrations when available. To use another engine or editor, document its commands in PROJECT.md and add the relevant role capabilities to access.json. Reserve shared resources on the board.

The template installer accepts `--skill blender` and `--skill unity`. Add `--skills-only` to an existing installation. For applicable assignments read the selected skill at `.agents/skills/game-studio-<name>/SKILL.md` relative to the project. These files provide guidance without installing an editor or granting access.

## Start here

From the project root, use Python 3.11 or newer.

```powershell
python -B studio/toolchain.py doctor
python -B studio/toolchain.py access Petra
python -B studio/toolchain.py check
```

Run doctor once at session start when environment state matters, or after a tool change. It reports local executables and Git project state, and checks the names and enabled flags of Unity or Blender entries in Codex's user configuration. It does not print credentials or contact services. Set STUDIO_UNITY or STUDIO_BLENDER to an exact local executable path for discovery outside PATH and the standard Windows installation directories. Verify the actual editor version before use. Discovery alone never selects the project version.

Before dispatch, Mira adds a `tools` list to the board row, validates the board with `check` and confirms the running agent's actual tools and model. See [example assignments](board.example.json). The checker covers declared owner capabilities, shared reservations and roster defaults. Reviewers use read-only inspection within their role. Assign an explicit task for a test run or any review that needs exclusive tools or writes. A new command, script or MCP call inherits the same limits as the underlying action. Do not invoke external services because they happen to be listed.

## Access by assignment

All 27 roles may inspect relevant images, Git differences and LFS status and use local scripts on assigned inputs. These permissions are called `image-review`, `git-read`, `lfs-read` and `scripts`. All other capabilities are listed below. Unlisted actions go back to Mira. An agent who needs an asset outside its role sends HELP with dimensions, references and the expected result.

| Agents | Unity | Blender | Other specialist access |
| --- | --- | --- | --- |
| Mira | Inspect | — | Local Git integration, coordinate explicitly requested Claude review |
| Ellis, Pip, Tess | Inspect | — | Scenario and trace analysis |
| Ravi | — | — | Python simulations and CSV |
| Inez | Edit, test, build | — | Architecture and package review |
| Kit | Edit, test, build | — | Local Git integration and repository LFS configuration |
| Niko, Jules, Sable, Omar | Edit, test | — | Assigned C# systems and fixtures |
| Cleo | Inspect | Inspect | Image generation and art review |
| Iris | — | — | Image generation and reference preparation |
| Bruno, Petra | Inspect | Model | Character or environment sources and exports |
| Ren | Edit, test | Model | Import, effects and procedural presentation |
| Lina | Edit, test | — | Image generation and UI review |
| Echo | Edit | — | Nonmusical effects and listening checks |
| Rowan | Edit | Inspect | Layout and route analysis |
| Gale | Edit | Model | Terrain meshes and regional layout |
| Bea, Ash, Fern | Edit | — | Placement of existing assets and markers |
| Vera, Max, Quinn, Dex | Inspect, test | — | Independent QA and evidence collection |

These assignments keep routine mesh work with Bruno, Petra, Ren and Gale. Cleo and Rowan can inspect Blender sources. To give either lead a modeling task, Mira must first update the role's capability and verify the chosen editor and export workflow.

### Shared resources

| Capability | Reservation under board writes | Qualification |
| --- | --- | --- |
| unity-edit, unity-test, unity-build, unity-mcp-edit | _resources/UnityEditor | One interactive writer or batch job on this project at a time. Reserve real outputs too. |
| blender-model | Assigned source and export paths | Headless work on isolated inputs. Use one process at a time per agent. |
| blender-live | _resources/BlenderSession and output paths | Live modeling through a verified bridge on the assigned scene only |
| git-local, lfs-config | _resources/GitIndex | Serialize local Git maintenance and staging. Never include unrelated edits. |
| image-generate | Assigned output paths | Use only for the requested visual work. Preserve existing files. |
| claude-consult | No automatic dispatch | Mira checks the director's explicit request and limits each consultation. |

An inspection role can request `unity-read` or `blender-read`. Their MCP equivalents are `unity-mcp-read` and `blender-mcp-read`. A bridge that exposes arbitrary code execution does not make it a read-only tool. Use a dedicated inspection action or a reviewed offline script. Register the underlying action as well when combining capabilities.

## Unity | Inez and Kit

At setup, verify the approved Unity editor version and pin the editor and packages. Use the [Unity release archive](https://unity.com/releases/editor/archive) to check releases. The detected installation is only a candidate. Use the render pipeline and architecture in the approved project spec. Use Unity editor scripts for repeatable scene setup and preserve authored placement. Keep source art outside the import tree and bring reviewed exports into Unity with their metadata.

1. Verify the intended project path and editor revision. Reserve the editor. If the same project is open, use its verified live connection or wait for it to be free. Never force-close an editor.
2. Kit runs a focused Edit Mode suite for logic or Play Mode suite for interactions. The following is a future PowerShell template once the pinned test package, project and assigned output directory exist. Use unique paths per run.
3. Read both process status and fresh XML. Report the first failures and link the log. A successful process with missing evidence leaves the check incomplete. Use a separate device for required hardware checks.

```powershell
& $Unity -batchmode -projectPath $Project -runTests -testPlatform EditMode -testResults $Xml -logFile $Log
if ($LASTEXITCODE -ne 0) { throw "Unity run failed. Inspect $Log" }
python -B studio/toolchain.py unity-results Reports/M01/EditMode.xml
```

Use the project-relative path corresponding to the same absolute XML file. Check flags against the pinned [Unity Test Framework command reference](https://docs.unity3d.com/Packages/com.unity.test-framework@1.4/manual/reference-command-line.html). The summary rejects empty, skipped, inconclusive and failed runs. It cannot verify coverage. Kit owns the future C# build entry point. Do not claim a build from an XML summary.

## Blender | Cleo and Ren

The optional Blender skill includes a read-only background inventory under its scripts folder. Use the skill for source checks and export handoffs. Compare scale, silhouette and materials against the shared art brief in any asset editor.

## Git and Git LFS | Mira and Kit

At setup, inspect the actual repository root before initialization. Check existing ignore rules, attributes and hooks. Kit proposes repository-local LFS setup using `git lfs install --local` and merges the [attribute template](gitattributes.example) before staging binary work. Review asset formats and storage budget first. Preserve existing hooks. See [Git LFS](https://git-lfs.com/).

- Keep code, studio records, Unity scenes, text prefabs and .meta files in normal Git. Pair assets with their metadata. The sample routes common binary formats to LFS using lowercase extensions. Check uppercase and additional formats before adding them.
- Exclude Unity caches, local builds, temporary files, credentials and scratch logs. Keep durable evidence referenced by accepted records available to future sessions.
- Before local integration inspect `git status --short`, `git diff --check`, `git check-attr filter -- PATH`, `git lfs status` and the exact staged diff. Stage named paths only when the task includes staging. Confirm actual LFS pointers after staging. An attribute match does not demonstrate a remote upload.
- Shared workspace tasks use one index writer. Local commits require an authorized integration assignment. No default push, publish, remote setup, history rewrite, force operation or automatic migration of existing files.

## Claude Code | Mira

Use this optional integration for an explicitly requested second opinion. Prefer one narrow question where another model could change the outcome. Check the local CLI help for supported controls at use time. Supply only the relevant, approved excerpt or scoped files. Exclude credentials, private logs and unrelated content. Prefer one read-only invocation, no edits, no shell, no broad MCP access and a short response with evidence. Never automatically retry on a quota error. Route findings to the responsible lead for local verification. Claude is optional and cannot approve a task or milestone.

## Image generation | Iris, Cleo and Lina

Use an available, approved image tool for requested concepts, references or UI studies. Check whether the assigned session exposes it first. Iris proposes a representative view, Cleo reviews direction and Lina checks UI use at target resolution. Gather the intended view, palette, scale cues, source references and transparency needs once. Ask for variants only when they answer a design question. Use the image tool for edits, preserve transparency and keep approved project outputs in the workspace under versioned names. Record source, intended use and approval state. Automate inventory, filename and dimension checks. No automatic paid API fallback or upload to an outside service.

## MCP connections | verify on every new session

Use scoped Unity and Blender connections where they offer a useful live view. Prefer local scripts for deterministic batches and local Git for version control. No generic filesystem, shell or Git MCP is required for these workflows.

1. Inspect the tools exposed to the selected agent. Distinguish configuration, available calls and a successful read against the intended project. Do not install bridges, change authentication or enable arbitrary code execution as a side effect of discovery.
2. **Unity.** Choose the intended instance, inspect editor state, scene and capability groups. For a compatible bridge, read `mcpforunity://editor/state` before mutation. Locate targets by stable identity and validate the schema. Batch independent actions. Wait for compilation, inspect errors and verify the resulting objects.
3. **Blender.** Verify scene and object identity through available inspection tools. Save a separate working copy before live modifications. Use a single short idempotent operation and inspect from multiple views. If the bridge cannot safely run the operation, use a headless working copy.
4. After a timeout, reconnect and inspect the actual state before retrying. If the requested live feature is unavailable, report the limitation and continue with safe offline work. Keep secrets and complete server configuration out of logs.

## Rehearse tool use

Use a temporary workspace to rehearse tool assignment, a conflicting editor reservation, a read-only Blender inventory, one intentionally failed XML result and a corrected rerun. Validate a handoff and restore it in a new process. Keep any actual Unity project setup, LFS remote verification and paid or quota-consuming calls distinct from simulated evidence.
