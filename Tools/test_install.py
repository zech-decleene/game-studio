"""Check optional project skills against disposable installation targets."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Installation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.target = Path(tmp.name)
        self.skills = self.target / '.agents/skills'

    def install(self, *args, ok=True):
        result = subprocess.run([sys.executable, '-B', ROOT / 'install.py', self.target, *args],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr)

    def test_core_then_skill(self):
        self.install()
        self.assertFalse(self.skills.exists())
        self.assertFalse((self.target / 'studio/blender_inventory.py').exists())
        for script, args in [('memory', ['check']), ('toolchain', ['check']), ('dashboard', [])]:
            subprocess.run([sys.executable, '-B', f'studio/{script}.py', *args],
                           cwd=self.target, check=True)
        board = self.target / 'studio/board.json'
        board.write_text('existing work')
        self.install('--skills-only', '--skill', 'blender')
        self.assertEqual(board.read_text(), 'existing work')
        self.assertTrue((self.skills / 'game-studio-blender/scripts/blender_inventory.py').is_file())
        self.assertFalse((self.skills / 'game-studio-unity').exists())

    def test_both(self):
        self.install('--skill', 'unity', '--skill', 'blender')
        for name in ('unity', 'blender'):
            self.assertTrue((self.skills / f'game-studio-{name}/SKILL.md').is_file())

    def test_collision_before_copy(self):
        dest = self.skills / 'game-studio-unity/SKILL.md'
        dest.parent.mkdir(parents=True)
        dest.write_text('mine')
        self.install('--skill', 'unity', ok=False)
        self.assertEqual(dest.read_text(), 'mine')
        self.assertFalse((self.target / 'studio').exists())

    def test_missing_skill(self):
        self.install('--skills-only', ok=False)
        self.install('--skill', '../other', ok=False)
        self.assertEqual(list(self.target.iterdir()), [])


if __name__ == '__main__':
    unittest.main()
