import shutil
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))
import check_dossier as cd
import store

REAL = Path(__file__).resolve().parents[3] / "supporting-material" / "defense"


def copy_dossier(target: Path) -> Path:
    root = target / "defense"
    shutil.copytree(REAL, root, ignore=shutil.ignore_patterns("practice"))
    return root


class Case(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = copy_dossier(Path(tmp.name))
        self.d = store.Dossier(self.root)

    def snapshot(self):
        return {p.relative_to(self.root).as_posix(): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}

    def changed(self, before):
        after = self.snapshot()
        return sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))


class RoundTripTest(Case):
    def test_every_field_is_rewritten_byte_for_byte(self):
        for letter, rel in store.FILES.items():
            text = (self.root / rel).read_bytes().decode("utf-8")
            spans, lines = store.field_spans(text), text.split("\n")
            entries = self.d.entries(letter)
            self.assertTrue(entries)
            for e in entries:
                self.assertEqual(list(spans[e["id"]]), list(e["fields"]))
                for label, value in e["fields"].items():
                    start, end = spans[e["id"]][label]
                    old = "\n".join(lines[start:end]).replace("\r", "")
                    self.assertEqual(store.to_file(label, value), old, f"{e['id']} {label}")

    def test_saving_all_marks_unchanged_changes_nothing(self):
        before = self.snapshot()
        edits = [{"id": e["id"], "field": "Readiness", "value": e["fields"]["Readiness"]}
                 for e in self.d.entries("Q") + self.d.entries("C")]
        self.d.apply(edits)
        self.assertEqual(self.changed(before), [])


class EditTest(Case):
    def test_an_edit_touches_one_field_and_keeps_line_ends(self):
        for ident, label in (("Q-003", "Traps"), ("C-002", "One sentence"), ("T-002", "Produce")):
            rel = store.FILES[ident[0]]
            before = (self.root / rel).read_bytes()
            crlf = b"\r\n" in before
            self.d.apply([{"id": ident, "field": label, "value": "First.\n\nSecond.\n- item | one"}])
            after = (self.root / rel).read_bytes()
            self.assertEqual(self.d.entry(ident)["fields"][label], "First.\n\nSecond.\n- item | one")
            self.assertEqual(after.count(b"\r\n"), after.count(b"\n") if crlf else 0)
            old, new = before.decode().split("\n"), after.decode().split("\n")
            changed = set(new) - set(old)
            self.assertEqual(len(changed), 4, changed)  # three text lines and the Reviewed line

    def test_a_list_value_starts_on_its_own_line(self):
        self.d.apply([{"id": "Q-003", "field": "Traps", "value": "- one\n- two"}])
        self.assertIn("- **Traps:**\n  - one\n  - two\n", (self.root / "questions.md").read_bytes().decode())

    def test_reviewed_line_names_the_entries_once_per_day(self):
        path = self.root / "questions.md"
        path.write_bytes(store.REVIEWED_RE.sub(r"\g<1>2026-12-22 (title)\3", path.read_bytes().decode(), count=1).encode())
        self.d.apply([{"id": "Q-003", "field": "Traps", "value": "x"}])
        self.d.apply([{"id": "Q-004", "field": "Traps", "value": "x"}, {"id": "Q-003", "field": "Traps", "value": "y"}])
        text = (self.root / "questions.md").read_text(encoding="utf-8")
        self.assertIn(f"{date.today()} (Q-003, Q-004 edited in the practice app); 2026-12-22 (title)\n", text)
        self.assertEqual(text.count("edited in the practice app"), 1)

    def test_marks_leave_the_reviewed_line_alone(self):
        old = store.REVIEWED_RE.search((self.root / "questions.md").read_bytes().decode()).group()
        self.d.apply([{"id": "Q-003", "field": "Readiness", "value": "solid"}])
        self.assertIn(old, (self.root / "questions.md").read_bytes().decode())

    def test_refused_edits_write_nothing(self):
        bad = [
            {"id": "Q-003", "field": "Readiness", "value": "ready"},
            {"id": "Q-003", "field": "Tasks", "value": "T-001, T-002"},  # T-002 does not serve Q-003
            {"id": "Q-003", "field": "Traps", "value": "  "},
            {"id": "Q-003", "field": "Traps", "value": "```\nopen"},
            {"id": "Q-003", "field": "Nothing", "value": "x"},
            {"id": "Q-999", "field": "Traps", "value": "x"},
            {"id": "../x", "field": "Traps", "value": "x"},
        ]
        before = self.snapshot()
        for edit in bad:
            with self.assertRaises(store.Rejected, msg=edit):
                self.d.apply([{"id": "Q-004", "field": "Traps", "value": "good"}, edit])
        self.assertEqual(self.changed(before), [])

    def test_headings_and_fields_inside_a_value_stay_inside_it(self):
        self.d.apply([{"id": "Q-003", "field": "Traps", "value": "a\n### Q-004: x\n- **Tier:** C"}])
        self.assertEqual(self.d.entry("Q-003")["fields"]["Tier"], "A")
        self.assertEqual(len(self.d.entries("Q")), len(store.Dossier(REAL).entries("Q")))

    def test_linked_edits_pass_together(self):
        serves = self.d.entry("T-002")["fields"]["Serves"]
        self.d.apply([{"id": "Q-003", "field": "Tasks", "value": "T-001, T-002"},
                      {"id": "T-002", "field": "Serves", "value": serves + ", Q-003"}])
        self.assertEqual(self.d.check()[0], [])

    def test_a_problem_already_there_does_not_block_other_saves(self):
        path = self.root / "talk-notes.md"
        path.write_bytes(path.read_bytes().replace(b"| Q-004 |", b"| Q-999 |", 1))
        self.assertTrue(self.d.check()[0])
        self.d.apply([{"id": "Q-003", "field": "Traps", "value": "x"}])
        self.assertEqual(self.d.entry("Q-003")["fields"]["Traps"], "x")

    def test_conflict_when_the_file_changed(self):
        hashes = self.d.hashes()
        path = self.root / "questions.md"
        path.write_bytes(path.read_bytes() + b"\n")
        before = self.snapshot()
        with self.assertRaises(store.Conflict):
            self.d.apply([{"id": "Q-003", "field": "Traps", "value": "x"}], hashes)
        self.assertEqual(self.changed(before), [])

    def test_dry_run_writes_nothing(self):
        before = self.snapshot()
        self.d.apply([{"id": "Q-003", "field": "Traps", "value": "x"}], dry_run=True)
        self.assertEqual(self.changed(before), [])


class LogTest(Case):
    ROW = {"date": "2026-12-25", "round": 1, "mode": "questioning", "question": "Q-003", "outcome": "shaky"}

    def test_rows_and_marks_are_saved_together(self):
        self.d.apply([{"id": "Q-003", "field": "Readiness", "value": "shaky"}],
                     log_rows=[{**self.ROW, "note": "said 49 | times\nthe light"}])
        self.d.apply([], log_rows=[{**self.ROW, "round": 2, "note": None}])
        self.assertEqual([(r["round"], r["note"]) for r in self.d.log()], [(1, "said 49 / times the light"), (2, "")])
        self.assertEqual(self.d.check()[0], [])

    def test_bad_row_is_refused(self):
        before = self.snapshot()
        for change in ({"outcome": "fine"}, {"question": "Q-999"}, {"mode": "chat"}, {"date": "today"}):
            with self.assertRaises(store.Rejected):
                self.d.apply([], log_rows=[{**self.ROW, **change}])
        self.assertEqual(self.changed(before), [])


class PracticeTest(Case):
    def test_reading_creates_nothing(self):
        before = self.snapshot()
        self.d.settings(), self.d.my_answers(), self.d.sessions(), self.d.log(), self.d.talk_rows(), self.d.check()
        self.assertEqual(self.changed(before), [])
        self.assertFalse(self.d.practice.exists())

    def test_settings_answers_and_sessions(self):
        self.d.save_settings({"defense_date": "2027-02-01"})
        self.assertEqual(self.d.settings()["checked_commit"], "a467753")
        for bad in ({"defense_date": "soon"}, {"checked_commit": "--all"}, {"examiner_model": "--x"}, {"other": "1"}):
            with self.assertRaises(store.Rejected):
                self.d.save_settings(bad)
        self.d.save_my_answer("Q-003", "Light, not sharpness.")
        self.assertEqual(self.d.my_answers()["Q-003"]["text"], "Light, not sharpness.")
        self.assertEqual(self.d.save_my_answer("Q-003", " "), {})
        self.d.add_session({"mode": "concept", "id": "C-001"})
        with open(self.d.practice / "sessions.jsonl", "a") as f:
            f.write('{"half')
        self.assertEqual([s["id"] for s in self.d.sessions()], ["C-001"])
        self.assertEqual(self.d.check()[0], [])


if __name__ == "__main__":
    unittest.main()
