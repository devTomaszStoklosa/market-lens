import unittest

from plan import choose, OWNER, REPO
from publish import validate


class TestPlan(unittest.TestCase):
    def setUp(self):
        self.issues = {i: dict(user=dict(login=OWNER), state="open", body="**Zależności** — brak")
                       for i in range(1, 5)}
        self.issues[1]["body"] = "- [x] #2 — A\n- [ ] #3 — B\n- #4 — C"
        self.pulls = []
        self.branches = []

    def result(self):
        return choose(self.issues, self.pulls, self.branches)

    def complete(self, n):
        self.issues[n].update(state="closed", state_reason="completed")
        branch = f"issue-{n}-codex"
        self.branches.append(branch)
        self.pulls.append(dict(state="closed", merged_at="today", base=dict(ref="main"),
                               head=dict(repo=dict(full_name=REPO), ref=branch),
                               body=f"Dowód\n\nCloses #{n}"))

    def test_checkboxes_ignored(self):
        self.assertEqual(self.result(), ("work", 2))

    def test_dependencies(self):
        self.complete(2)
        self.issues[3]["body"] = "**Zależności** — #2, #4"
        self.assertEqual(self.result(), ("work", 4))

    def test_open_pr(self):
        self.pulls.append(dict(state="open"))
        self.assertEqual(self.result(), ("busy", None))

    def test_active_branch(self):
        self.branches.append("issue-3-new")
        self.assertEqual(self.result(), ("busy", None))

    def test_wrong_base(self):
        self.complete(2)
        self.pulls[0]["base"]["ref"] = "work"
        with self.assertRaises(ValueError):
            self.result()

    def test_unmerged(self):
        self.complete(2)
        self.pulls.clear()
        with self.assertRaises(ValueError):
            self.result()

    def test_end(self):
        for n in (2, 3, 4):
            self.complete(n)
        self.assertEqual(self.result(), ("done", None))

    def test_author(self):
        self.issues[3]["user"]["login"] = "other"
        with self.assertRaises(ValueError):
            self.result()

    def test_publication(self):
        proof = "GOTOWE\nTesty python -m pytest przeszły"
        validate(["src/app.py"], proof)
        for path in [".github/workflows/x.yml", ".env", "AGENTS.md"]:
            with self.assertRaises(SystemExit):
                validate([path], proof)
        for report in ["BLOKADA", proof + "\nCloses #23"]:
            with self.assertRaises(SystemExit):
                validate(["src/app.py"], report)
