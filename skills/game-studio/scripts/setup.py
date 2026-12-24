"""Set up a fresh studio in an existing game folder. Python 3.11+."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys

TEMPLATE = Path(__file__).resolve().parents[1] / 'assets/template'
FILES = (
    'AGENTS.md', 'PROJECT.md', 'STUDIO.md',
    'Dashboard/template.html', 'Dashboard/crew0.png', 'Dashboard/crew1.png', 'Dashboard/crew2.png',
    'studio/ART_BRIEF.md', 'studio/COMMUNICATION.md', 'studio/MEMORY.md', 'studio/ROSTER.md',
    'studio/TOOLS.md', 'studio/WORKFLOWS.md', 'studio/access.json', 'studio/board.example.json',
    'studio/board.json', 'studio/board.py', 'studio/dashboard.py', 'studio/gitattributes.example',
    'studio/memory.json', 'studio/memory.py', 'studio/project.json', 'studio/review.py',
    'studio/roster.py', 'studio/toolchain.py', 'studio/test_board.py', 'studio/test_memory.py',
    'studio/test_review.py', 'studio/test_toolchain.py',
)


def setup(target):
    target = target.resolve()
    if sys.version_info < (3, 11):
        raise ValueError('Use Python 3.11 or newer.')
    if not target.is_dir() or target.is_relative_to(TEMPLATE.parents[1]):
        raise ValueError('Choose an existing game directory outside the skill.')
    copies = []
    for name in FILES:
        src = TEMPLATE / name
        dest = target / name
        if name == 'AGENTS.md' and dest.is_file() and not dest.is_symlink():
            print('Keeping existing AGENTS.md. Follow its project instructions.')
            continue
        if not src.is_file() or src.resolve() != src:
            raise ValueError(f'Invalid skill asset: {src}')
        copies.append((src, dest))
    outputs = [target / 'Dashboard' / name for name in ('index.html', 'data.js', 'snapshot.json')]
    for dest in [d for _, d in copies] + outputs + [p.with_suffix(p.suffix+'.tmp') for p in outputs]:
        if (dest.exists() or dest.is_symlink() or dest.parent.resolve() != dest.parent
                or (dest.parent.exists() and not dest.parent.is_dir())):
            raise ValueError(f'No files copied. Existing or redirected path: {dest}')
    for src, dest in copies:
        dest.parent.mkdir(exist_ok=True)
        with src.open('rb') as read, dest.open('xb') as write:
            shutil.copyfileobj(read, write)
    for args in [('memory.py', 'check'), ('toolchain.py', 'check'), ('dashboard.py',)]:
        subprocess.run([sys.executable, '-B', 'studio/'+args[0], *args[1:]], cwd=target, check=True)
    print('Open', target / 'Dashboard/index.html')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', type=Path)
    try:
        setup(parser.parse_args().target)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.error(str(error))
