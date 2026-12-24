"""Check a proposed milestone board without dispatching agents or changing files."""
import argparse
import json
from pathlib import Path, PureWindowsPath
from roster import HERE, validate

STATES = ("queued", "active", "blocked", "review", "done")


def scope(value):
    path = PureWindowsPath(value)
    if (path.drive or path.root or not path.parts or ".." in path.parts
            or any(c in value for c in '*?:"<>|') or any(p.endswith((" ", ".")) for p in path.parts)):
        raise ValueError(f"Use an exact project-relative file or directory: {value}")
    return path


def check(rows, people):
    tasks, keys, busy, reserved = {}, set(), {}, {}
    if not isinstance(rows, list):
        raise ValueError("Board must be a list")
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("Each assignment must be an object")
        for field in ("id", "key", "state", "owner", "reviewer", "goal", "check", "note"):
            if not isinstance(row.get(field), str) or not row[field].strip():
                raise ValueError(f"Missing text field {field} in {row.get('id', '?')}")
        for field in ("needs", "writes"):
            if not isinstance(row.get(field), list) or not all(isinstance(v, str) for v in row[field]):
                raise ValueError(f"{row['id']} needs a list of strings for {field}")
        ident, state = row["id"], row["state"]
        key = row["key"].strip().casefold()
        if ident != ident.strip().upper() or ident in tasks or key in keys:
            raise ValueError(f"{ident}: use unique uppercase IDs and unique deliverable keys")
        if state not in STATES:
            raise ValueError(f"{ident}: unknown state {state}")
        tasks[ident] = row
        keys.add(key)
        owner, reviewer = (row[k].casefold() for k in ("owner", "reviewer"))
        if owner not in people or reviewer not in people or owner == reviewer:
            raise ValueError(f"{ident}: choose two distinct roster members")
        if state in ("active", "review"):
            worker = owner if state == "active" else reviewer
            if worker in busy:
                raise ValueError(f"{worker} already assigned to {busy[worker]}")
            busy[worker] = ident
        for value in row["writes"]:
            path = scope(value)
            if state in ("queued", "done"):
                continue
            for existing, other in reserved.items():
                if other != ident and (path == existing or path in existing.parents or existing in path.parents):
                    raise ValueError(f"{ident} conflicts with {other} at {value}")
            reserved[path] = ident
    if len(set(busy) - {"mira"}) > 3:
        raise ValueError("More than three concurrent subagents")
    visited = set()

    def visit(ident, trail):
        if ident in trail:
            raise ValueError("Cycle " + " -> ".join(trail + [ident]))
        if ident not in tasks:
            raise ValueError(f"Unknown dependency {ident}")
        if ident in visited:
            return
        for dep in tasks[ident]["needs"]:
            visit(dep, trail + [ident])
            if tasks[ident]["state"] in ("active", "review", "done") and tasks[dep]["state"] != "done":
                raise ValueError(f"{ident} still needs {dep}")
        visited.add(ident)

    for ident in tasks:
        visit(ident, [])
    return tasks, len(set(busy) - {"mira"})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board", type=Path)
    parser.add_argument("task", nargs="?")
    args = parser.parse_args()
    try:
        people = validate((HERE.parent / "STUDIO.md").read_text(encoding="utf8"),
                          (HERE / "ROSTER.md").read_text(encoding="utf8"))
        tasks, slots = check(json.loads(args.board.read_text(encoding="utf-8-sig")), people)
        if args.task:
            task = tasks.get(args.task.upper())
            if not task:
                parser.error("Unknown ID. Choose from " + ", ".join(tasks))
            print(json.dumps(task))
        else:
            counts = [f"{s}={sum(t['state'] == s for t in tasks.values())}" for s in STATES]
            print(f"PASS | scheduled slots {slots}/3 | " + " ".join(counts))
    except (ValueError, OSError) as error:
        parser.error(str(error))
