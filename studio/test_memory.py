"""Exercise session recovery in an isolated copy of the studio."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from memory import ROOT, checkpoint, digest, read


class MemoryTests(unittest.TestCase):
    def setUp(self):
        sandbox = tempfile.TemporaryDirectory()
        self.addCleanup(sandbox.cleanup)
        self.root = Path(sandbox.name)
        self.studio = self.root / "studio"
        self.studio.mkdir()
        for name in ("STUDIO.md", "PROJECT.md", "studio/ROSTER.md", "studio/roster.py", "studio/board.py",
                     "studio/memory.py", "studio/memory.json", "studio/WORKFLOWS.md", "studio/review.py",
                     "studio/TOOLS.md", "studio/toolchain.py", "studio/blender_inventory.py"):
            shutil.copyfile(ROOT / name, self.root / name)
        self.board = self.studio / "board.json"
        rows = read(ROOT / "studio/board.example.json")
        rows[1]["refs"] = ["D02"]
        self.board.write_text(json.dumps(rows))
        self.report = self.root / "results.txt"
        self.report.write_text("example")
        self.save = ("save", "R2", "--result", "Measured", "--next", "Check snaps",
                     "--rerun", "run fixture", "--files", "results.txt")

    def cli(self, *args, ok=True):
        run = subprocess.run([sys.executable, "-B", "studio/memory.py", *args], cwd=self.root,
                             capture_output=True, encoding="utf8")
        self.assertEqual(run.returncode == 0, ok, run.stderr + run.stdout)
        return run.stdout + run.stderr

    def test_fresh_process(self):
        self.cli(*self.save)
        self.assertIn("Check snaps", self.cli())
        brief = self.cli("brief", "R2")
        for text in ["Measured", "Check snaps", "run fixture", "D02", "results.txt"]:
            self.assertIn(text, brief)
        self.assertNotIn("U01", brief)
        self.assertIn("R2 [active]", self.cli("brief", "R1"))
        self.assertIn("PASS", self.cli("check"))

    def test_changed_then_missing(self):
        self.cli(*self.save)
        self.report.write_text("changed")
        self.assertIn("STALE R2", self.cli("brief", "R1"))
        self.assertIn("STALE", self.cli("check", ok=False))
        self.report.unlink()
        self.assertIn("STALE", self.cli("brief", "R2"))

    def test_failed_save_keeps_original(self):
        before = digest(self.board)
        self.cli(*self.save, "../outside.txt", ok=False)
        self.assertEqual(before, digest(self.board))

    def test_self_reference(self):
        self.assertIn("cannot track itself", self.cli(*self.save, "studio/board.json", ok=False))

    def test_concurrent_edit(self):
        before = digest(self.board)
        tasks = {r["id"]: r for r in read(self.board)}
        self.board.write_text("[]")
        with self.assertRaisesRegex(ValueError, "changed"):
            checkpoint(self.root, self.board, before, tasks, "R2", "x", "y", "z", ["results.txt"])
        self.assertEqual(read(self.board), [])

    def test_search_archive(self):
        index = read(self.studio / "memory.json")
        index["archives"] = ["studio/old.json"]
        (self.studio / "memory.json").write_text(json.dumps(index))
        self.board.rename(self.studio / "old.json")
        self.board.write_text("[]")
        self.assertIn("old.json | R2", self.cli("find", "panel petra"))
        self.assertIn("U04", self.cli("find", "onboarding"))

    def test_superseded(self):
        index = read(self.studio / "memory.json")
        index["records"]["D02"]["kind"] = "superseded"
        (self.studio / "memory.json").write_text(json.dumps(index))
        self.assertIn("updated reference", self.cli("check", ok=False))
