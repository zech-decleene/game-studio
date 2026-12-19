"""Copy the clean studio into another folder without replacing existing files."""
from pathlib import Path
import argparse
import shutil
import json

def install(target):
    source = Path(__file__).resolve().parent
    if source == target or not target.is_dir():
        raise ValueError('Choose an existing project folder other than this template.')
    if json.loads((source/'studio/board.json').read_text(encoding='utf8')) != []:
        raise ValueError('Use the clean template, not a working project.')
    files = [Path(p) for p in ('AGENTS.md','PROJECT.md','STUDIO.md')]
    for directory in ('studio','Dashboard'):
        for item in sorted((source/directory).iterdir()):
            if item.is_file() and item.suffix in {'.png','.html','.js','.py','.json','.md','.example'} and item.name!='snapshot.json':
                files.append(item.relative_to(source))
    for rel in files:
        dest = target/rel
        if dest.exists() or dest.is_symlink() or dest.parent.resolve() != dest.parent:
            raise ValueError(f'No files copied. Check existing path: {dest}')
    for rel in files:
        dest = target/rel
        dest.parent.mkdir(parents=True,exist_ok=True)
        with (source/rel).open('rb') as src, dest.open('xb') as out:
            shutil.copyfileobj(src,out)
    print(f'Copied {len(files)} files. Configure PROJECT.md in {target}.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target',type=Path)
    try:
        install(parser.parse_args().target.resolve())
    except (OSError,ValueError) as error:
        parser.error(str(error))
