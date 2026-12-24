"""Print a milestone QA template or audit a candidate against the live board."""
import argparse
import json
import re
import sys

from memory import HERE, ROOT, load, local, read, stale, validate

BASE_CHECKS = ("integration", "regression")


def load_checklists(root):
    settings = root / "studio" / "project.json"
    config = read(settings)
    if not isinstance(config, dict) or not isinstance(config.get("milestones"), dict):
        raise ValueError("studio/project.json needs a milestones object")
    milestones = config["milestones"]
    for milestone, checks in milestones.items():
        if not re.fullmatch(r"[A-Z][A-Z0-9]*", milestone):
            raise ValueError(f"Invalid milestone ID {milestone!r}")
        if not isinstance(checks, list) or not all(
                isinstance(label, str) and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", label)
                for label in checks):
            raise ValueError(f"{milestone}: use a list of lowercase check labels")
        if len(set(checks)) != len(checks) or set(checks).intersection(BASE_CHECKS):
            raise ValueError(f"{milestone}: check labels must be unique and cannot repeat baseline checks")
    return milestones


def template(milestone, milestones):
    if milestone not in milestones:
        raise ValueError(f"Configure milestone {milestone!r} in studio/project.json")
    labels = [*BASE_CHECKS, *milestones[milestone]]
    return {"milestone": milestone, "build": "", "reviews": {},
            "checks": {label: {"status": "untested", "tester": "", "build": "",
                               "task": "", "evidence": "", "observed": ""}
                       for label in labels}}


def audit(root, index, tasks, report, build, qa, milestones):
    milestone = report["milestone"]
    required = template(milestone, milestones)["checks"]
    if not build.strip() or report["build"] != build:
        yield "report does not match the requested build"
    if not tasks:
        yield "no assignments on the live board"
    reviews = report["reviews"]
    for key in reviews.keys() - tasks.keys():
        yield f"{key} review has no matching assignment"
    for key, row in tasks.items():
        if not key.startswith(milestone + "-") or row["state"] != "done":
            yield f"{key} requires a completed {milestone} assignment"
        for ref in row.get("refs", []):
            if index["records"][ref]["kind"] == "open":
                yield f"{key} unresolved decision {ref}"
        for path in stale(root, row):
            yield f"{key} stale file {path}"
        review = reviews.get(key, {})
        if (review.get("status") != "passed" or review.get("reviewer") != row["reviewer"]
                or review.get("build") != build or not tracked(root, row, review.get("evidence"))):
            yield f"{key} needs a passing assigned review with tracked evidence for {build}"
    checks = report["checks"]
    for label in required:
        if label not in checks:
            yield f"{label} missing"
    for label, result in checks.items():
        row = tasks.get(result.get("task"))
        tester = result.get("tester", "").casefold()
        if result.get("status") != "passed":
            yield f"{label} {result.get('status', 'untested')}"
        elif not row or tester not in qa or tester == row["owner"].casefold():
            yield f"{label} requires an independent QA tester on a known task"
        elif (result.get("build") != build or not result.get("observed", "").strip()
              or not tracked(root, row, result.get("evidence"))):
            yield f"{label} needs current observations and tracked evidence"


def tracked(root, row, name):
    return (bool(name) and name in row.get("resume", {}).get("files", {})
            and local(root, name).is_file() and local(root, name).stat().st_size > 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("template").add_argument("milestone")
    check = actions.add_parser("check")
    check.add_argument("report")
    check.add_argument("--build", required=True)
    args = parser.parse_args()
    try:
        milestones = load_checklists(ROOT)
        if args.action == "template":
            print(json.dumps(template(args.milestone, milestones), indent=2))
            return
        people = validate((ROOT / "STUDIO.md").read_text(encoding="utf8"),
                          (HERE / "ROSTER.md").read_text(encoding="utf8"))
        index, _, _, tasks, _ = load(ROOT, people)
        qa = {name for name, (lead, _) in people.items() if lead == "Vera"} | {"vera"}
        report = read(local(ROOT, args.report))
        issues = list(audit(ROOT, index, tasks, report, args.build, qa, milestones))
    except (KeyError, ValueError, TypeError, AttributeError, OSError) as error:
        parser.error(f"Invalid candidate data: {error}")
    if issues:
        print(f"HOLD | {len(issues)} issues")
        print("\n".join(issues[:8]))
        sys.exit(1)
    print(f"READY FOR DIRECTOR PLAYTEST | {args.build} | evidence records checked only")


if __name__ == "__main__":
    main()
