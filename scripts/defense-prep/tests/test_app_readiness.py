import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))
import readiness as r
import staleness as s
import store

REPO = Path(__file__).resolve().parents[3]


def row(ident, rnd, outcome):
    return {"date": "2026-12-25", "round": rnd, "mode": "questioning", "question": ident, "outcome": outcome, "note": ""}


def question(ident, tier="A", readiness="not yet", status="answerable"):
    return {"id": ident, "title": "", "fields": {"Tier": tier, "Readiness": readiness, "Status": status}}


class ReadinessTest(unittest.TestCase):
    def test_solid_needs_the_last_two_rounds(self):
        cases = [([], "not yet"), (["solid"], "shaky"), (["solid", "solid"], "solid"),
                 (["solid", "solid", "shaky"], "shaky"), (["solid", "solid", "stalled"], "not yet"),
                 (["stalled", "solid", "solid"], "solid"), (["shaky"], "shaky"), (["solid", "shaky", "solid"], "shaky")]
        for outcomes, mark in cases:
            log = [row("Q-001", n, o) for n, o in enumerate(outcomes, 1)]
            self.assertEqual(r.mark_for(log, "Q-001"), mark, outcomes)

    def test_twice_in_one_round_counts_once_by_the_worst(self):
        self.assertFalse(r.finished([row("Q-001", 1, "solid"), row("Q-001", 1, "solid")], "Q-001"))
        log = [row("Q-001", 1, "solid"), row("Q-001", 2, "solid"), row("Q-001", 2, "shaky")]
        self.assertEqual(r.mark_for(log, "Q-001"), "shaky")

    def test_order(self):
        qs = [question("Q-001", "B"), question("Q-002"), question("Q-003"), question("Q-004"), question("Q-005"),
              question("Q-006"), question("Q-007", readiness="shaky"), question("Q-008")]
        log = [row("Q-003", 2, "shaky"), row("Q-004", 1, "shaky"), row("Q-005", 2, "stalled"),
               row("Q-006", 1, "solid"), row("Q-006", 2, "solid"), row("Q-008", 2, "solid")]
        self.assertEqual(r.order(qs, log), ["Q-005", "Q-007", "Q-004", "Q-003", "Q-002", "Q-008", "Q-001"])

    def test_concept_is_solid_only_after_the_whiteboard(self):
        self.assertEqual(r.concept_mark("solid", False), "shaky")
        self.assertEqual(r.concept_mark("solid", True), "solid")
        self.assertEqual(r.concept_mark("stalled", True), "not yet")

    def test_talk_counts_only_from_start_to_end(self):
        full = {"mode": "interrupted-talk", "from_start": True, "reached_end": True}
        self.assertTrue(r.talk_done([full]))
        self.assertFalse(r.talk_done([{**full, "from_start": False}, {**full, "reached_end": False}]))

    def test_next_round_counts_talks_without_log_rows(self):
        self.assertEqual(r.next_round([], []), 1)
        self.assertEqual(r.next_round([row("Q-001", 2, "solid")], [{"round": 4}, {"mode": "concept"}]), 5)

    def test_real_dossier(self):
        d = store.Dossier(REPO / "supporting-material" / "defense")
        qs, tasks = d.entries("Q"), d.entries("T")
        p = r.progress(qs, d.entries("C"), tasks, [], [])
        self.assertEqual(p["tier_a"]["total"], sum(q["fields"]["Tier"] == "A" for q in qs))
        self.assertEqual(sorted(p["order"]), sorted(q["id"] for q in qs))
        no = [t["id"] for t in tasks if t["fields"]["Answer stands without it"] == "no"]
        self.assertEqual(set(p["tasks"][:len(no)]), set(no))


class StalenessTest(unittest.TestCase):
    def test_quotes(self):
        text = s.normalize("images per orientation~\\cite{neil1997}, usually\nrepeated for $\\times$ three~orientations")
        found = s.quotes('S (x): "per orientation, usually repeated"; "$N$" then "no such text here"; "usually … orientations"')
        self.assertEqual(found, ["per orientation, usually repeated", "no such text here", "orientations"])
        self.assertEqual([q in text for q in found], [True, False, True])

    def test_real_quotes_mostly_match(self):
        # Not "all": after a thesis edit some are out of date, which is what the check is for.
        d = store.Dossier(REPO / "supporting-material" / "defense")
        qs = d.entries("Q")
        self.assertGreater(sum(len(s.quotes(q["fields"]["Trigger"])) for q in qs), 100)
        self.assertLess(len(s.stale_quotes(qs, s.corpus(REPO))), len(qs) / 4)
        self.assertEqual(len(s.stale_quotes(qs, "")), len([q for q in qs if s.quotes(q["fields"]["Trigger"])]))

    def test_changes(self):
        self.assertTrue(s.changes_since(REPO, "a467753")["known"])
        self.assertFalse(s.changes_since(REPO, "0000000")["known"])
        self.assertFalse(s.changes_since(REPO, "--all")["known"])

    def test_slide_cells(self):
        ids = ["7", "7a", "14b", "14g", "20a", "20d", "23a", "23b", "23c", "23d", "27"]
        cases = {"7 (What we want) and 27 (table)": ["7", "27"], "23a-23c (Gel drop)": ["23a", "23b", "23c"],
                 "20 (First, one shift per view)": ["20a", "20d"], "14b (x and y)": ["14b"], "99 (x)": []}
        for cell, want in cases.items():
            self.assertEqual(s.slides_of(cell, ids), want, cell)

    def test_every_talk_row_finds_its_slide(self):
        slides = s.read_slides(REPO)
        ids = [x["id"] for x in slides]
        self.assertEqual(ids[0], "1")
        self.assertFalse([i for i in ids if i.startswith("B")])
        rows, backups = store.Dossier(REPO / "supporting-material" / "defense").talk_rows()
        self.assertTrue(rows and backups)
        self.assertEqual([x["slide"] for x in rows if not s.slides_of(x["slide"], ids)], [])


if __name__ == "__main__":
    unittest.main()
