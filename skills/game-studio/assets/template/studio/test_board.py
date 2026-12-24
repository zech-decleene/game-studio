import json
import unittest
from board import HERE, check, validate


class BoardTests(unittest.TestCase):
    def setUp(self):
        self.people = validate((HERE.parent / "STUDIO.md").read_text(encoding="utf8"),
                               (HERE / "ROSTER.md").read_text(encoding="utf8"))
        self.rows = json.loads((HERE / "board.example.json").read_text())
        self.route, self.panel = self.rows

    def reject(self, message):
        with self.assertRaisesRegex(ValueError, message):
            check(self.rows, self.people)

    def test_resume(self):
        self.assertEqual(check(self.rows, self.people)[1], 1)
        self.panel.update(state="done")
        self.route.update(state="active")
        self.assertEqual(check(self.rows, self.people)[1], 1)

    def test_cycle(self):
        self.panel.update(needs=["R1"])
        self.reject("Cycle")

    def test_prerequisite(self):
        self.route.update(state="active")
        self.reject("still needs")

    def test_duplicate(self):
        self.route.update(key=self.panel["key"].upper())
        self.reject("unique")

    def test_scope(self):
        self.panel.update(writes=["assets/scenes"])
        self.reject("conflicts")

    def test_unsafe_path(self):
        self.panel.update(writes=["../elsewhere"])
        self.reject("project-relative")

    def test_self_review(self):
        self.panel.update(reviewer="PETRA")
        self.reject("distinct")

    def test_double_booking(self):
        self.route.update(state="review", needs=[], reviewer="Petra")
        self.reject("already assigned")

    def test_capacity(self):
        for name in ("Ash", "Ravi", "Bea"):
            self.rows.append(dict(self.panel, id=name.upper(), key=name, owner=name, writes=[]))
        self.reject("three concurrent")
