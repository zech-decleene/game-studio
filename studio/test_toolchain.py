import io
import json
from contextlib import redirect_stdout
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from toolchain import HERE, ROOT, inspect_task, permissions, summarize, validate


class ToolchainTests(unittest.TestCase):
    def setUp(self):
        people = validate((ROOT / "STUDIO.md").read_text(encoding="utf8"),
                          (HERE / "ROSTER.md").read_text(encoding="utf8"))
        self.matrix = permissions(people, json.loads((HERE / "access.json").read_text()))
        self.bea, self.petra = json.loads((HERE / "board.example.json").read_text())

    def test_live_check(self):
        run = subprocess.run([sys.executable, "-B", "studio/toolchain.py", "check"],
                             cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)

    def test_examples(self):
        inspect_task(self.bea, self.matrix)
        inspect_task(self.petra, self.matrix)
        self.assertNotIn("claude-consult", self.matrix["petra"])
        self.assertNotIn("unity-mcp-edit", self.matrix["max"])

    def test_project_model_preference(self):
        roster = (HERE / "ROSTER.md").read_text(encoding="utf8")
        people = validate((ROOT / "STUDIO.md").read_text(encoding="utf8"),
                          roster.replace("Host default", "Custom model | local"))
        matrix = permissions(people, json.loads((HERE / "access.json").read_text()))
        inspect_task(self.petra, matrix)

    def test_model_assignment(self):
        self.petra["owner"] = "Bea"
        with self.assertRaisesRegex(ValueError, "lacks"):
            inspect_task(self.petra, self.matrix)

    def test_exclusive_resource(self):
        self.bea["writes"].remove("_resources/UnityEditor")
        with self.assertRaisesRegex(ValueError, "UnityEditor"):
            inspect_task(self.bea, self.matrix)

    def test_missing_declaration(self):
        self.petra.pop("tools")
        with self.assertRaisesRegex(ValueError, "Declare"):
            inspect_task(self.petra, self.matrix)

    def test_result_parser(self):
        with tempfile.TemporaryDirectory() as directory, redirect_stdout(io.StringIO()):
            report = Path(directory) / "tests.xml"
            case = '<test-case result="Passed"/>'
            report.write_text(f"<test-run>{case}</test-run>")
            summarize(report)
            for data in ("<test-run/>", f'<test-run result="Failed">{case}</test-run>',
                         '<test-run><test-case result="Skipped"/></test-run>'):
                report.write_text(data)
                with self.assertRaises(ValueError):
                    summarize(report)

    @unittest.skipUnless(shutil.which("git"), "Git unavailable")
    def test_lfs_template(self):
        with tempfile.TemporaryDirectory() as directory:
            def git(*args):
                return subprocess.check_output(["git", "-C", directory, *args], text=True)
            git("init", "--quiet")
            shutil.copyfile(HERE / "gitattributes.example", Path(directory) / ".gitattributes")
            attrs = git("check-attr", "filter", "--", "Art/Panel.blend", "Sound/Drop.wav",
                        "Assets/Test.unity", "Assets/Drop.wav.meta")
            self.assertIn("Panel.blend: filter: lfs", attrs)
            self.assertIn("Drop.wav: filter: lfs", attrs)
            self.assertNotIn("Test.unity: filter: lfs", attrs)
            self.assertNotIn("Drop.wav.meta: filter: lfs", attrs)
