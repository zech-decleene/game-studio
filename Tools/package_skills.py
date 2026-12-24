"""Build shareable skill archives from an explicit list of clean template files."""
import argparse
import json
from pathlib import Path
import runpy
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / 'skills/game-studio'
FILES = runpy.run_path(str(CORE/'scripts/setup.py'))['FILES']
COMMON = ['SKILL.md', 'agents/openai.yaml']
PACKAGES = {
    'game-studio': COMMON + ['scripts/setup.py'] + ['assets/template/'+f for f in FILES],
    'game-studio-blender': COMMON + ['scripts/blender_inventory.py'],
    'game-studio-unity': COMMON,
}


def package(out, sync=False):
    if json.loads((ROOT/'studio/board.json').read_text()) != []:
        raise ValueError('Package only from a clean template.')
    for name in FILES:
        src, dest = ROOT/name, CORE/'assets/template'/name
        if sync:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(src.read_bytes())
        if src.read_bytes().replace(b'\r\n', b'\n') != dest.read_bytes().replace(b'\r\n', b'\n'):
            raise ValueError(f'Stale skill asset: {name}. Review changes before using --sync.')
    out.mkdir(parents=True, exist_ok=True)
    for skill, files in PACKAGES.items():
        archive = out/(skill+'.zip')
        with ZipFile(archive, 'w', ZIP_DEFLATED) as bundle:
            for name in files:
                path = ROOT/'skills'/skill/name
                if path.resolve() != path:
                    raise ValueError(f'Unexpected link: {path}')
                bundle.write(path, skill+'/'+name)
        print(archive, len(files), 'files')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sync', action='store_true', help='Refresh bundled files from reviewed template sources.')
    parser.add_argument('--out', type=Path, default=ROOT/'Reports/skills')
    args = parser.parse_args()
    package(args.out, args.sync)
