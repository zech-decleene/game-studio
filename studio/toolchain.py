"""Local discovery, assignment policy and report checks. Never starts a model or editor."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tomllib
import xml.etree.ElementTree as ET

from memory import ROOT, HERE, load, local, validate

LOCKS = {"unity-edit": "_resources/UnityEditor", "unity-test": "_resources/UnityEditor",
         "unity-build": "_resources/UnityEditor", "git-local": "_resources/GitIndex",
         "lfs-config": "_resources/GitIndex", "blender-live": "_resources/BlenderSession"}


def permissions(people, rules):
    matrix = {name: set() for name in people}
    for action, names in rules.items():
        for name in people if names == "*" else names.lower().split():
            if name not in people:
                raise ValueError(f"Unknown role {name}")
            if action == "blender-model" and "- Model | gpt-6.3-astra | high" not in people[name][1]:
                raise ValueError(f"{name} needs Astra 6.3 high for modeling")
            matrix[name].add(action)
    for name, actions in matrix.items():
        if "unity-read" in actions:
            actions.add("unity-mcp-read")
        if "unity-edit" in actions:
            actions.add("unity-mcp-edit")
        if "blender-read" in actions:
            actions.add("blender-mcp-read")
        if "blender-model" in actions:
            actions.add("blender-live")
    return matrix


def inspect_task(row, matrix):
    requests = row.get("tools", [])
    if not isinstance(requests, list) or not all(isinstance(a, str) for a in requests):
        raise ValueError("tools must be a list of capability names")
    if row["state"] == "active" and not requests:
        raise ValueError("Declare tools before dispatch")
    for action in requests:
        if action not in matrix[row["owner"].casefold()]:
            raise ValueError(f"{row['owner']} lacks {action}")
        lock = LOCKS.get("unity-edit" if action == "unity-mcp-edit" else action)
        if lock and lock not in row["writes"]:
            raise ValueError(f"{action} requires {lock}")
        if action in ("blender-model", "blender-live", "unity-edit", "unity-mcp-edit", "image-generate"):
            if not any(not p.startswith("_resources/") for p in row["writes"]):
                raise ValueError(f"{action} requires assigned output paths")


def version(*command):
    try:
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=10)
        if not result.returncode:
            return result.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        pass
    return ""


def editors(tool, pattern):
    override = os.getenv("STUDIO_" + tool.upper())
    if override:
        return [Path(override)] if Path(override).is_file() else []
    base = Path(os.getenv("ProgramFiles", "C:/Program Files"))
    found = list(base.glob(pattern))
    direct = shutil.which(tool)
    if direct:
        found.append(Path(direct))
    return sorted(set(p for p in found if p.is_file()))


def diagnose():
    print("Python", sys.version.split()[0])
    print(version("git", "--version") or "Git unavailable")
    print(version("git", "lfs", "version") or "Git LFS unavailable")
    repo = version("git", "rev-parse", "--show-toplevel")
    print("Project Git root:", "yes" if repo and Path(repo).resolve() == ROOT.resolve() else "no")
    print("Project LFS attributes:", "file present, verify rules" if (ROOT/".gitattributes").is_file() else "absent")
    for tool, pattern in [("Unity", "Unity/Hub/Editor/*/Editor/Unity.exe"),
                          ("Blender", "Blender Foundation/*/blender.exe")]:
        print(tool, " | ".join(map(str, editors(tool, pattern))) or "not found")
    print("Unity project at root:", (ROOT/"ProjectSettings/ProjectVersion.txt").is_file())
    print("Claude CLI:", "found, unused" if shutil.which("claude") else "not on PATH")
    config = Path(os.environ.get("CODEX_HOME", Path.home()/".codex")) / "config.toml"
    try:
        entries = tomllib.loads(config.read_text(encoding="utf-8-sig")).get("mcp_servers", {})
        for tool in ("unity", "blender"):
            matches = [v for k, v in entries.items() if tool in k.casefold()]
            state = "no matching entry" if not matches else (
                "configured" if any(v.get("enabled", True) for v in matches) else "disabled")
            print(f"{tool} MCP: {state} in user config")
    except (OSError, tomllib.TOMLDecodeError):
        print("MCP config unavailable")
    print("Verify MCP and image tool exposure in the current agent session. No service contacted.")


def summarize(path):
    tree = ET.parse(path)
    cases = list(tree.iter("test-case"))
    bad = [c for c in cases if c.get("result") != "Passed"]
    print(f"{len(cases)} cases | {len(bad)} non-passing | {path.name}")
    for case in bad[:3]:
        print(case.get("result", "unknown"), case.get("fullname", case.get("name", "?")))
    if not cases or bad or any(node.get("result", "Passed") != "Passed"
                               for tag in ("test-run", "test-suite") for node in tree.iter(tag)):
        raise ValueError("Inspect missing, failed, skipped or inconclusive tests")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmd = parser.add_subparsers(dest="action", required=True)
    cmd.add_parser("doctor")
    cmd.add_parser("check")
    cmd.add_parser("access").add_argument("name")
    cmd.add_parser("unity-results").add_argument("path")
    args = parser.parse_args()
    try:
        if args.action == "doctor":
            return diagnose()
        if args.action == "unity-results":
            return summarize(local(ROOT, args.path))
        people = validate((ROOT/"STUDIO.md").read_text(encoding="utf8"),
                          (HERE/"ROSTER.md").read_text(encoding="utf8"))
        matrix = permissions(people, json.loads((HERE/"access.json").read_text(encoding="utf8")))
        if args.action == "access":
            print(args.name, "|", " ".join(sorted(matrix[args.name.casefold()])))
            return
        _, _, _, tasks, _ = load(ROOT, people)
        for key, row in tasks.items():
            try:
                inspect_task(row, matrix)
            except ValueError as exc:
                raise ValueError(f"{key}: {exc}") from exc
        print(f"PASS | {len(matrix)} profiles | {len(tasks)} tasks | declared owner permissions only")
    except (KeyError, ValueError, OSError, ET.ParseError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
