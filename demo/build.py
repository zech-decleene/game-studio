"""Build the public demo from the fictional board only. Run from the repo root."""
from pathlib import Path
import json
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'studio'))
from dashboard import roadmap
from board import check, validate

demo = ROOT / 'demo'
out = ROOT / 'docs'
ui = ROOT / 'Dashboard'
data = json.loads((demo / 'lantern.json').read_text(encoding='utf8'))
roster = (ROOT / 'studio/ROSTER.md').read_text(encoding='utf8')
people = validate((ROOT / 'STUDIO.md').read_text(encoding='utf8'), roster)
tasks, _ = check(data['tasks'], people)
data['roadmap'] = roadmap(data, tasks)
# Reuse the public profiles without publishing working tasks, notes or reports.
public, _ = json.JSONDecoder().raw_decode((ui / 'data.js').read_text(encoding='utf8').removeprefix('window.snapshot='))
if public['tasks'] or public['events'] or public['gallery'] or public['activity']:
    raise ValueError('Build from a clean copy of Game Studio.')
data.update(people=public['people'], updated='Demo', activity=[], events=[], gallery=[])
for key, title, category, credit in [
    ('coast', 'Light over the reef', 'Reference', 'Iris · Harbor palette'),
    ('first', 'Pier bell · First pass', 'Concepts', 'Petra · Finish review'),
    ('revision', 'Pier bell · Revision', 'Concepts', 'Petra · Harbor palette')
]:
    image = 'art/' + key + '.svg'
    if not (out / image).is_file():
        raise FileNotFoundError(image)
    data['gallery'].append(dict(image=image, title=title, category=category, credit=credit, files={}))
for i in range(3):
    name = f'crew{i}.png'
    shutil.copyfile(ui / name, out / name)
page = (ui / 'template.html').read_text(encoding='utf8')
def replace(old, new):
    global page
    if page.count(old) != 1:
        raise ValueError(f'Check template marker {old}')
    page = page.replace(old, new)

replace('Game Studio • Studio', 'Lantern Post · Game Studio demo')
replace('/*SNAPSHOT*/', 'window.snapshot=' + json.dumps(data, ensure_ascii=False).replace('<', r'\u003c') + ';')
replace('<div id=overview>', (demo / 'review.html').read_text(encoding='utf8') + '<div id=overview>')
replace("$('overview').hidden=!!view;", "$('overview').hidden=$('exercise').hidden=!!view;")
replace("'Updated '+updated.slice(5,16)", "'Interactive demo'")
replace('<span class=mono id=updated></span>', '<span class=mono id=updated></span><a class=get href="https://github.com/zech-decleene/game-studio#get-started">Get Game Studio ↗</a>')
replace('Local board • Activity comes from session reports. Cards show task ownership. Checks for updates every 5 seconds.',
        'Fictional project · Changes stay in this tab and reset on reload. Concept illustrations are examples.')
page = page.replace('../PROJECT.md', 'https://github.com/zech-decleene/game-studio/blob/main/PROJECT.md')
replace(next(line for line in page.splitlines() if line.startswith('setInterval(')),
        (demo / 'review.js').read_text(encoding='utf8'))
(out / 'index.html').write_text(page, encoding='utf8')
