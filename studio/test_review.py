import json
import tempfile
import unittest
from pathlib import Path

from memory import digest
from review import audit, load_checklists, template


class ReviewTests(unittest.TestCase):
    def setUp(self):
        sandbox = tempfile.TemporaryDirectory()
        self.addCleanup(sandbox.cleanup)
        self.root = Path(sandbox.name)
        self.evidence = self.root / "test.txt"
        self.evidence.write_text("simulated test log")
        self.index = {"records": {}}
        self.settings = self.root / "studio" / "project.json"
        self.settings.parent.mkdir()
        self.write_checklists({"M01": ["launch-smoke", "open-menu"], "M02": ["peer-sync"]})
        self.milestones = load_checklists(self.root)
        self.prepare("M01")

    def write_checklists(self, milestones):
        self.settings.write_text(json.dumps({"milestones": milestones}), encoding="utf8")

    def prepare(self, milestone):
        key = milestone + "-INTEGRATE"
        self.report = template(milestone, self.milestones)
        self.report["build"] = "b1"
        self.row = {"state": "done", "owner": "Kit", "reviewer": "Inez",
                    "resume": {"files": {"test.txt": digest(self.evidence)}}}
        self.tasks = {key: self.row}
        self.review = {"status": "passed", "reviewer": "Inez", "build": "b1", "evidence": "test.txt"}
        self.report["reviews"][key] = self.review
        for result in self.report["checks"].values():
            result.update(status="passed", tester="Max", build="b1", task=key,
                          evidence="test.txt", observed="simulated pass")

    def issues(self):
        return "\n".join(audit(self.root, self.index, self.tasks, self.report,
                               "b1", {"max", "vera"}, self.milestones))

    def test_all_templates(self):
        for milestone, checks in self.milestones.items():
            self.prepare(milestone)
            self.assertEqual(list(self.report["checks"]), ["integration", "regression", *checks])
            self.assertEqual(self.issues(), "")

    def test_empty_configuration(self):
        self.write_checklists({})
        self.assertEqual(load_checklists(self.root), {})
        with self.assertRaisesRegex(ValueError, "Configure milestone"):
            template("M01", load_checklists(self.root))

    def test_invalid_configuration(self):
        for milestone, checks in (
                ("m01", []), ("M01", "launch-smoke"), ("M01", ["repeated", "repeated"]),
                ("M01", ["integration"]), ("M01", ["invalid label"]), ("M01", [42])):
            with self.subTest(milestone=milestone, checks=checks):
                self.write_checklists({milestone: checks})
                with self.assertRaises(ValueError):
                    load_checklists(self.root)

    def test_review_failure_and_fix(self):
        self.review["status"] = "failed"
        self.assertIn("passing assigned review", self.issues())
        self.review["status"] = "passed"
        self.row["state"] = "active"
        self.assertIn("completed", self.issues())
        self.row["state"] = "done"
        self.assertEqual(self.issues(), "")

    def test_reviewer(self):
        self.review["reviewer"] = "Kit"
        self.assertIn("passing assigned review", self.issues())

    def test_mixed_builds(self):
        self.report["checks"]["integration"]["build"] = "older"
        self.assertIn("current observations", self.issues())
        self.report["build"] = "older"
        self.assertIn("requested build", self.issues())

    def test_stale(self):
        self.evidence.write_text("edited")
        self.assertIn("stale", self.issues())

    def test_independence(self):
        self.row["owner"] = "Max"
        self.assertIn("independent QA", self.issues())

    def test_missing_and_blocked(self):
        del self.report["checks"]["launch-smoke"]
        self.report["checks"]["open-menu"]["status"] = "blocked"
        self.assertIn("launch-smoke missing", self.issues())
        self.assertIn("open-menu blocked", self.issues())

    def test_related_open_decision(self):
        self.index["records"]["OPEN01"] = {"kind": "open"}
        self.row["refs"] = ["OPEN01"]
        self.assertIn("unresolved decision OPEN01", self.issues())

    def test_empty_board(self):
        self.tasks.clear()
        self.assertIn("no assignments", self.issues())
