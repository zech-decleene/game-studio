"""Copy the clean studio into another folder without replacing existing files."""
from pathlib import Path
import argparse
import shutil
import json

SKILLS = ("core", "blender", "unity")


def install(target, skills=(), skills_only=False):
    source = Path(__file__).resolve().parent
    target = target.resolve()
    if not target.is_dir() or (source == target and not skills_only):
        raise ValueError('Choose an existing project folder. For this folder use --skills-only.')
    files = {}
    if skills_only and not skills:
        raise ValueError('Choose at least one --skill with --skills-only.')
    if not skills_only:
        if json.loads((source/'studio/board.json').read_text(encoding='utf8')) != []:
            raise ValueError('Use the clean template, not a working project.')
        for name in ('AGENTS.md','PROJECT.md','STUDIO.md'):
            files[target/name] = source/name
        for directory in ('studio','Dashboard'):
            for item in sorted((source/directory).iterdir()):
                if item.is_file() and item.suffix in {'.png','.html','.js','.py','.json','.md','.example'} and item.name!='snapshot.json':
                    files[target/directory/item.name] = item
    for name in set(skills):
        if name not in SKILLS:
            raise ValueError(f'Unknown skill: {name}')
        folder = source/'skills'/('game-studio' if name == 'core' else f'game-studio-{name}')
        if not (folder/'SKILL.md').is_file():
            raise ValueError(f'Missing skill: {name}. Run from the full template.')
        for item in folder.rglob('*'):
            if item.is_file() and item.suffix in {'.md', '.py', '.yaml', '.json', '.html', '.png', '.example'}:
                files[target/'.agents'/'skills'/folder.name/item.relative_to(folder)] = item
    for dest, item in files.items():
        if (not item.is_file() or item.resolve() != item or dest.exists() or dest.is_symlink()
                or dest.parent.resolve() != dest.parent
                or any(p.exists() and not p.is_dir() for p in dest.parents)):
            raise ValueError(f'No files copied. Check existing path: {dest}')
    for dest, item in files.items():
        dest.parent.mkdir(parents=True,exist_ok=True)
        with item.open('rb') as src, dest.open('xb') as out:
            shutil.copyfileobj(src,out)
    print(f'Copied {len(files)} files to {target}.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target',type=Path)
    parser.add_argument('--skill', choices=SKILLS, action='append', default=[], help='Include a project skill. Repeat for more.')
    parser.add_argument('--skills-only', action='store_true', help='Add skills without copying the studio.')
    args = parser.parse_args()
    try:
        install(args.target, args.skill, args.skills_only)
    except (OSError,ValueError) as error:
        parser.error(str(error))
