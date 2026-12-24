"""Exercise standalone skill bundles without using an installed agent host."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from package_skills import package, ROOT, PACKAGES


class Skills(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.game = self.home / 'My Game'
        self.game.mkdir()

    def run_script(self, script, *args, ok=True):
        proc = subprocess.run([sys.executable, '-B', script, *args], cwd=self.game,
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode == 0, ok, proc.stdout + proc.stderr)

    def test_detached_archives(self):
        package(self.home)
        for name in PACKAGES:
            with ZipFile(self.home / (name+'.zip')) as archive:
                self.assertIsNone(archive.testzip())
                self.assertIn(name+'/SKILL.md', archive.namelist())
                self.assertFalse(any(f.endswith(('data.js','snapshot.json','index.html')) for f in archive.namelist()))
                archive.extractall(self.home)
        script = self.home / 'game-studio/scripts/setup.py'
        instructions = self.game / 'AGENTS.md'
        instructions.write_text('Local rules')
        self.run_script(script, self.game)
        self.assertEqual(instructions.read_text(), 'Local rules')
        self.assertIn('Game Studio', (self.game/'Dashboard/index.html').read_text(encoding='utf8'))
        self.run_script('studio/roster.py', 'Mira')
        board = self.game / 'studio/board.json'
        board.write_text('existing project data')
        self.run_script(script, self.game, ok=False)
        self.assertEqual(board.read_text(), 'existing project data')

    def test_local_install_and_collision(self):
        self.run_script(ROOT/'install.py', '.', '--skills-only', '--skill', 'core', '--skill', 'unity')
        script = self.game/'.agents/skills/game-studio/scripts/setup.py'
        self.assertTrue(script.exists())
        dashboard = self.game/'Dashboard'
        dashboard.mkdir()
        (dashboard/'data.js').write_text('preserve')
        self.run_script(script, '.', ok=False)
        self.assertFalse((self.game/'studio').exists())
        self.assertEqual((dashboard/'data.js').read_text(), 'preserve')
        (dashboard/'data.js').unlink()
        self.run_script(script, '.')
        self.assertTrue((self.game/'AGENTS.md').exists())
        self.run_script('studio/memory.py','check')


if __name__ == '__main__':
    unittest.main()
