"""Build a small, offline roster and refresh it on board changes."""
from pathlib import Path
from datetime import datetime
import argparse
import json
import re
import time

from memory import ROOT, HERE, load, validate


def produce():
    roster = (HERE / 'ROSTER.md').read_text(encoding='utf8')
    people = validate((ROOT / 'STUDIO.md').read_text(encoding='utf8'), roster)
    index, _, _, tasks, _ = load(ROOT, people)
    profiles = []
    for section in re.split(r'^## ', roster, flags=re.M):
        dept = section.splitlines()[0]
        for block in section.split('### ')[1:]:
            lines = block.strip().splitlines()
            name, title = lines[0].split(' — ')
            fields = dict(line[2:].split(' | ', 1) for line in lines[1:] if line.startswith('- '))
            profiles.append(dict(name=name, title=title, dept=dept, **fields))
    if len(profiles) != len(people):
        raise ValueError("Roster mismatch")
    out = ROOT / 'Dashboard'
    state = out / 'snapshot.json'
    previous = json.loads(state.read_text(encoding='utf8')) if state.exists() else {}
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    events = previous.get('events', [])
    for key, row in tasks.items():
        if previous.get('tasks', {}).get(key) != row:
            who = row['reviewer'] if row['state'] == 'review' else row['owner']
            events.append(dict(time=now, who=who, id=key, state=row['state'], note=row['note']))
    events = events[-80:]
    data = dict(people=profiles, tasks=list(tasks.values()), events=events, updated=now,
                focus=index['focus'], next=index['next'])
    js = json.dumps(data, ensure_ascii=False).replace('<', r'\u003c')
    page = (out / 'template.html').read_text(encoding='utf8')
    for file, content in {
        'index.html': page.replace('/*SNAPSHOT*/', 'window.snapshot='+js+';'),
        'data.js': 'window.snapshot='+js+';window.renderStudio?.()',
        'snapshot.json': json.dumps(dict(tasks=tasks, events=events))
    }.items():
        temp = out / (file + '.tmp')
        temp.write_text(content, encoding='utf8')
        temp.replace(out / file)
    print(f"Dashboard | {len(profiles)} profiles, {len(tasks)} assignments", flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--watch', action='store_true')
    args = parser.parse_args()
    files = [HERE/p for p in ('ROSTER.md', 'memory.json', 'board.json')] + [ROOT/'Dashboard/template.html']
    previous = None
    while True:
        current = [p.stat().st_mtime_ns for p in files]
        if previous != current:
            try:
                produce()
            except (ValueError, KeyError, OSError) as error:
                if not args.watch:
                    raise
                print('Last good snapshot retained:', error, flush=True)
            previous = current
        if not args.watch:
            break
        time.sleep(2)
