"""Build a small, offline roster and refresh it on board changes."""
from pathlib import Path
from datetime import datetime
import argparse
import json
import re
import time
from hashlib import sha256
from urllib.parse import quote

from memory import ROOT, HERE, load, validate, local, read


def roadmap(index, tasks=None):
    plan = dict(index.get('roadmap', {}))
    if 'source' in plan:
        spec = local(ROOT, index['records'][plan.pop('source')]['source']).read_text(encoding='utf8')
        entries = re.findall(r'^([0-9]+)\. \*\*(.+?):\*\* (.+)\n +\- Done when: (.+)$', spec, re.M)
        plan['steps'] = [dict(id=f'M{int(n):02}', title=title, goal=goal, check=check)
                         for n, title, goal, check in entries]
    if plan:
        ids = [s['id'] for s in plan['steps']]
        if len(ids) != len(set(ids)) or plan['current'] not in ids:
            raise ValueError('Invalid roadmap or missing current milestone')
        archived = {}
        for file in index.get('archives', []):
            for row in read(local(ROOT, file)):
                archived[row['id']] = row
        proposals = plan.pop('proposals', {})
        for step in plan['steps']:
            key = step['id']
            def matching(rows):
                return [{k: row[k] for k in ('id','owner','reviewer','goal','state','note','needs')}
                        for row in rows.values() if row['id'].startswith(key+'-')]
            rows = matching(tasks or {})
            origin = 'Current board'
            if not rows:
                rows = matching(archived)
                origin = 'Archived board'
            if not rows:
                origin = 'Proposed'
                rows = [dict(id=key+'-'+code, owner=owner, reviewer=reviewer, goal=goal,
                             needs=[key+'-'+n for n in needs], state='planned', note='')
                        for code,owner,reviewer,goal,needs in proposals.get(key, [])]
            step.update(rows=rows, origin=origin)
            risk = plan.get('risks', {}).get(step['id'])
            if risk and index['records'][risk]['kind'] == 'open':
                step['risk'] = index['records'][risk]['summary']
    return plan


def gallery():
    manifest = HERE / 'gallery.json'
    def link(name):
        return '../' + quote(name) if local(ROOT, name).is_file() else None
    for item in read(manifest) if manifest.exists() else []:
        image = link(item['image'])
        if image:
            yield dict(item, image=image, files={label: url for label, name in item.get('files', {}).items()
                                                if (url := link(name))})


def produce(working=None):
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
    previous = read(state) if state.exists() else {}
    activity = previous.get('activity', [])
    if working is not None:
        activity = []
        for item in working:
            name, sep, action = item.partition('=')
            if not sep or not name.strip() or not action.strip():
                raise ValueError('Expected Name=work description')
            activity.append(dict(name=name, action=action, until=int(time.time()+180)))
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    events = previous.get('events', [])
    for key, row in tasks.items():
        if previous.get('tasks', {}).get(key) != row:
            who = row['reviewer'] if row['state'] == 'review' else row['owner']
            events.append(dict(time=now, who=who, id=key, state=row['state'], note=row['note']))
    events = events[-80:]
    data = dict(people=profiles, tasks=list(tasks.values()), events=events, updated=now, activity=activity,
                focus=index['focus'], next=index['next'], roadmap=roadmap(index, tasks), gallery=list(gallery()))
    js = json.dumps(data, ensure_ascii=False).replace('<', r'\u003c')
    page = (out / 'template.html').read_text(encoding='utf8')
    version = json.dumps(sha256(page.encode()).hexdigest()[:16])
    for file, content in {
        'index.html': page.replace('/*SNAPSHOT*/', 'window.deskVersion='+version+';window.snapshot='+js+';'),
        'data.js': 'window.snapshot='+js+';if(window.deskVersion!=='+version+'){location.reload()}else{window.renderStudio?.()}',
        'snapshot.json': json.dumps(dict(tasks=tasks, events=events, activity=activity))
    }.items():
        temp = out / (file + '.tmp')
        temp.write_text(content, encoding='utf8')
        temp.replace(out / file)
    print(f"Dashboard | {len(profiles)} profiles, {len(tasks)} assignments", flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--watch', action='store_true')
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--working',action='append',metavar='NAME=ACTION',help='Report each current worker. Expires after 3 minutes.')
    group.add_argument('--quiet',action='store_true',help='Clear current work reports')
    args = parser.parse_args()
    files = [HERE/p for p in ('ROSTER.md', 'memory.json', 'board.json')] + [ROOT/'Dashboard/template.html']
    files.extend(ROOT.glob('*spec.md'))
    previous = None
    while True:
        archives = [local(ROOT, n) for n in read(HERE/'memory.json').get('archives', [])]
        current = [p.stat().st_mtime_ns for p in files+archives+list(HERE.glob('gallery.json'))]
        if previous != current:
            try:
                produce([] if args.quiet else args.working)
                args.working=None
                args.quiet=False
            except (ValueError, KeyError, OSError) as error:
                if not args.watch:
                    raise
                print('Last good snapshot retained:', error, flush=True)
            previous = current
        if not args.watch:
            break
        time.sleep(2)
