"""Read a focused studio brief, search earlier work or checkpoint one task."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import tempfile

from board import HERE, check, scope, validate

ROOT = HERE.parent


def local(root, name):
    file = (root / Path(*scope(name).parts)).resolve()
    if not file.is_relative_to(root.resolve()):
        raise ValueError(f"Outside project: {name}")
    return file


def digest(file):
    with file.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read(file):
    return json.loads(file.read_text(encoding="utf-8-sig"))


def load(root, people):
    index = read(root / "studio/memory.json")
    file = local(root, index["board"])
    before = digest(file)
    tasks, slots = check(read(file), people)
    records = index["records"]
    if set(t.upper() for t in records) & tasks.keys():
        raise ValueError("Record ID overlaps a task")
    for key, item in records.items():
        if item["kind"] not in ("decision", "open", "reuse", "superseded"):
            raise ValueError(f"Invalid kind for {key}")
        if not item["summary"].strip() or not local(root, item["source"]).is_file():
            raise ValueError(f"Missing summary or source for {key}")
    for row in tasks.values():
        for key in row.get("refs", []):
            if key not in records or records[key]["kind"] == "superseded":
                raise ValueError(f"{row['id']} needs an updated reference: {key}")
    return index, file, before, tasks, slots


def checkpoint(root, file, before, tasks, key, result, action, rerun, files):
    row = tasks[key]
    if row["state"] == "done":
        raise ValueError("Reopen completed work before replacing evidence")
    if not all(v.strip() for v in (result, action, rerun)) or not files:
        raise ValueError("Supply result, next action, rerun and evidence")
    if any(local(root, name) == file for name in files):
        raise ValueError("The live board cannot track itself")
    hashes = {name: digest(local(root, name)) for name in files}
    row.update(note=result, resume={"next": action, "rerun": rerun, "files": hashes})
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf8", dir=file.parent, delete=False) as temp:
        json.dump(list(tasks.values()), temp, ensure_ascii=False, indent=2)
        temp.write("\n")
    staged = Path(temp.name)
    try:
        if digest(file) != before:
            raise ValueError("Board changed during checkpoint. Reload before retrying.")
        staged.replace(file)
    finally:
        staged.unlink(missing_ok=True)


def stale(root, row):
    for name, expected in row.get("resume", {}).get("files", {}).items():
        file = local(root, name)
        if not file.is_file() or digest(file) != expected:
            yield name


def record(key, item):
    return f"{key} [{item['kind']}] {item['summary']} ({item['source']})"


def task_line(row):
    return f"{row['id']} [{row['state']}] {row['owner']} / {row['key']} | {row['note']}"


def brief(root, index, tasks, key):
    row = tasks[key]
    yield task_line(row)
    yield f"Goal: {row['goal']} | Review: {row['reviewer']} | Check: {row['check']}"
    yield "Writes if dispatched: " + (", ".join(row["writes"]) or "none")
    for ref in row.get("refs", []):
        yield record(ref, index["records"][ref])
    for dep in row["needs"]:
        yield "Needs " + task_line(tasks[dep])
    saved = row.get("resume")
    if saved:
        yield "Next: " + saved["next"]
        yield "Rerun: " + saved["rerun"]
        yield "Tracked: " + ", ".join(saved["files"])
    else:
        yield "No saved checkpoint. Inspect current files before continuing."
    for ident in [key] + row["needs"]:
        for name in stale(root, tasks[ident]):
            yield f"STALE {ident} | verify before reuse: {name}"


def search(root, index, tasks, query):
    terms = query.casefold().split()
    def matches(value):
        return all(term in str(value).casefold() for term in terms)
    for key, item in index["records"].items():
        if matches((key, item)):
            yield record(key, item)
    for name in [index["board"], *index["archives"]]:
        rows = tasks.values() if name == index["board"] else read(local(root, name))
        for row in rows:
            if matches(row):
                yield f"{name} | {task_line(row)}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command")
    subs.add_parser("check")
    subs.add_parser("brief").add_argument("id")
    subs.add_parser("find").add_argument("query")
    save = subs.add_parser("save")
    save.add_argument("id")
    for field in ("result", "next", "rerun"):
        save.add_argument("--" + field, required=True)
    save.add_argument("--files", nargs="+", required=True)
    args = parser.parse_args()
    try:
        people = validate((ROOT / "STUDIO.md").read_text(encoding="utf8"),
                          (HERE / "ROSTER.md").read_text(encoding="utf8"))
        index, file, before, tasks, slots = load(ROOT, people)
        if args.command == "save":
            checkpoint(ROOT, file, before, tasks, args.id.upper(), args.result, args.next,
                       args.rerun, args.files)
            print(f"Saved {args.id.upper()} | status unchanged")
        elif args.command == "find":
            hits = list(search(ROOT, index, tasks, args.query))
            print("\n".join(hits[:10]) or "No indexed matches. Check project files too.")
            if len(hits) > 10:
                print(f"{len(hits)-10} more matches. Narrow the query.")
        elif args.command == "brief":
            print("\n".join(brief(ROOT, index, tasks, args.id.upper())))
        elif args.command == "check":
            for archive in index["archives"]:
                check(read(local(ROOT, archive)), people)
            changed = [(k, v) for k, row in tasks.items() for v in stale(ROOT, row)]
            if changed:
                parser.error(f"STALE {len(changed)} tracked files. First: {changed[0]}")
            print(f"PASS | {len(tasks)} tasks | {len(index['records'])} records | tracked files checked")
        else:
            print(index["focus"], "|", index["board"], f"| scheduled {slots}/3")
            print("Next:", index["next"])
            for key, item in index["records"].items():
                if item["kind"] == "open":
                    print(record(key, item))
            for row in tasks.values():
                if row["state"] != "done":
                    print(task_line(row), "|", row.get("resume", {}).get("next", "no checkpoint"))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
