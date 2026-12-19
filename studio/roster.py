"""Validate studio profiles or print one compact assignment brief."""
import argparse
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
MODELS = {"gpt-6.3-astra", "gpt-6.2-astra", "gpt-6.2-sol", "gpt-6.1-terra"}
FIELDS = ["Reports to", "Model", "Identity", "Instructions", "Tools", "Automate", "Quality"]


def validate(chart, roster):
    expected = {"Executive Producer": None}
    names = {"Executive Producer": re.search(r"^└── Executive Producer — (\w+)", chart, re.M)[1]}
    lead = None
    for level, title, person in re.findall(r"^    (.   )?[├└]── (.+) — (\w+)$", chart, re.M):
        names[title] = person
        if not level:
            lead = title
        expected[title] = lead if level else "Executive Producer"
    if len(expected) != 27:
        raise ValueError("Expected 27 roles in STUDIO.md")
    people, titles = {}, {}
    for block in re.split(r"^### ", roster, flags=re.M)[1:]:
        block = block.split("\n## ")[0].strip()
        header, *lines = block.splitlines()
        name, title = header.split(" — ")
        key = name.casefold()
        if not key or key in people or title in titles or title not in expected:
            raise ValueError(f"Duplicate or unknown profile: {header}")
        fields = dict(line.removeprefix("- ").split(" | ", 1) for line in lines)
        if list(fields) != FIELDS or len(lines) != len(FIELDS) or not all(v.strip() for v in fields.values()):
            raise ValueError(f"{name}: missing, repeated or empty profile field")
        model, effort = fields["Model"].split(" | ")
        if model not in MODELS or effort not in {"medium", "high"}:
            raise ValueError(f"{name}: unexpected model or effort")
        if ("Modeler" in title or "Blender" in fields["Tools"]) and (
            "Blender" not in fields["Tools"] or (model, effort) != ("gpt-6.3-astra", "high")
        ):
            raise ValueError(f"{name}: modeling requires Blender and Astra 6.3 high")
        titles[title] = name
        people[key] = (fields["Reports to"], block)
    missing = expected.keys() - titles.keys()
    if missing:
        raise ValueError(f"Missing profiles: {sorted(missing)}")
    for title, boss in expected.items():
        name = titles[title]
        if names[title] != name:
            raise ValueError(f"{title}: name differs from STUDIO.md")
        manager = titles[boss] if boss else "Creative Director (you)"
        if people[name.casefold()][0] != manager:
            raise ValueError(f"{name} must report to {manager}")
    return people


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", nargs="?")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    roster = (HERE / "ROSTER.md").read_text(encoding="utf-8")
    try:
        people = validate((HERE.parent / "STUDIO.md").read_text(encoding="utf-8"), roster)
    except ValueError as error:
        parser.error(str(error))
    if args.name:
        key = args.name.casefold()
        if key not in people:
            parser.error("Choose from " + ", ".join(people))
        print(roster.split("## Shared instructions\n", 1)[1].split("\n## ", 1)[0].strip())
        print("\n" + people[key][1])
    else:
        print(f"PASS | {len(people)} profiles | fields, reporting lines, model defaults and Blender assignments")
