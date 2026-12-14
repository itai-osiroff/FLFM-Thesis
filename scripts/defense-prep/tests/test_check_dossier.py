import io
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_dossier as cd

README = Path(__file__).resolve().parents[3] / "supporting-material" / "defense" / "README.md"

HEADER = "> **Status:** active\n>\n> **Reviewed:** 2026-12-13\n"

VALID_Q = """### Q-001: Example question title

- **Tier:** A
- **Kind:** weakness
- **Seats:** optics, vision
- **Question:** Why is the first stage needed before the second?
- **Variants:** Could the second stage run alone?
- **Trigger:** Chapter 4, "an example quote".
- **Why it bites:** The answer needs two facts at once.
- **Short answer:** The first stage removes the large offsets.
- **Full answer:** The first stage removes the large offsets.

  The second stage then needs only a small search range.
- **Evidence:** overleaf/main/example.tex, Section 1.
- **Concede or defend:** Concede that it was not ablated; defend the order.
- **Traps:** Do not quote a number that was never measured.
- **Follow-ups:** Is the order fixed? Yes, by construction.
- **Status:** answerable
- **Tasks:** T-001
- **Concepts:** C-001
- **Text note:** none
- **Readiness:** not yet
"""

VALID_C = """### C-001: Example concept

- **One sentence:** A tilt over one pupil segment shifts the view.
- **Whiteboard:** Draw the pupil first, then one segment.
- **Derivation:** The Fourier shift theorem gives the shift.
- **Misconceptions:** The shift is not a blur.
- **Check yourself:** Why does the whole view shift?
- **Questions:** Q-001
- **Readiness:** shaky
"""

VALID_T = """### T-001: Example task

- **Serves:** Q-001
- **Produce:** One image pair from the existing run.
- **Why it helps:** It turns a claim into an observation.
- **Effort:** small
- **Answer stands without it:** yes
- **Decision:** open
"""

VALID_E = """### E-001: Example error

- **Location:** Chapter 3, Eq. 3.1
- **Error:** A factor is missing.
- **Evidence:** The derivation in Appendix B gives the factor.
- **Suggested correction:** Add the factor.
- **Reported:** 2026-12-13
"""

VALID_R = """### R-optics-01: Example raw question

- **Question:** Why is the approximation allowed here?
- **Trigger:** Chapter 3, "an example quote".
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** What breaks when it fails?
"""

MERGE_HEAD = "| Raw | Verdict | Entry | Reason |\n| --- | --- | --- | --- |\n"
LOG_HEAD = "| Date | Round | Mode | Question | Outcome | Note |\n| --- | --- | --- | --- | --- | --- |\n"
TALK_HEAD = (
    "| Slide | Simplification | Question |\n| --- | --- | --- |\n"
    "{simp}\n\n"
    "| Question | Backup slide would show |\n| --- | --- |\n"
    "{backup}\n"
)
MERGE_ROW = "| R-optics-01 | kept | Q-001 | |\n"
LOG_ROW = "| 2026-12-13 | 1 | questioning | Q-001 | solid | fine |\n"


def questions_with(*entries):
    return "# Questions\n\n" + HEADER + "\n## Tier A\n\n" + "\n".join(entries) + "\n## Tier B\n\n## Tier C\n"


def titled(title, body):
    return f"# {title}\n\n{HEADER}\n{body}"


def skeleton():
    return {
        "README.md": titled("Defense preparation dossier", ""),
        "questions.md": questions_with(),
        "concepts.md": titled("Concepts", ""),
        "author-tasks.md": titled("Author tasks", ""),
        "errors-found.md": titled("Errors found", ""),
        "prep-log.md": titled("Preparation log", LOG_HEAD),
        "talk-notes.md": titled("Talk notes", TALK_HEAD.format(simp="", backup="")),
        "panel/merge-record.md": titled("Merge record", MERGE_HEAD),
    }


def make_dossier(root, **overrides):
    """Write a valid empty dossier, then apply overrides.

    Override keys are file names with "__" for "/" and "_" for "-", for example
    author_tasks or panel__merge_record; the value is the whole file text.
    """
    files = skeleton()
    for key, text in overrides.items():
        files[key.replace("__", "/").replace("_", "-") + ".md"] = text
    for rel, text in files.items():
        path = Path(root) / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")


def set_field(text, label, value):
    return re.sub(rf"^- \*\*{re.escape(label)}:\*\*.*$", lambda m: f"- **{label}:** {value}", text, flags=re.M)


def drop_field(text, label):
    return re.sub(rf"^- \*\*{re.escape(label)}:\*\*.*\n", "", text, flags=re.M)


def full_dossier():
    return dict(
        questions=questions_with(VALID_Q),
        concepts=titled("Concepts", VALID_C),
        author_tasks=titled("Author tasks", VALID_T),
        errors_found=titled("Errors found", VALID_E),
        panel__optics=titled("Optics", VALID_R),
        panel__merge_record=titled("Merge record", MERGE_HEAD + MERGE_ROW),
        prep_log=titled("Preparation log", LOG_HEAD + LOG_ROW),
        talk_notes=titled("Talk notes", TALK_HEAD.format(
            simp="| 3 | Simplified view | Q-001 |", backup="| Q-001 | The example |")),
    )


class CheckerTest(unittest.TestCase):
    def check(self, allow_unmerged=False, no_pending=False, **overrides):
        with tempfile.TemporaryDirectory() as tmp:
            make_dossier(tmp, **overrides)
            return cd.check_dossier(Path(tmp), allow_unmerged, no_pending)

    def assertProblem(self, problems, *needles):
        self.assertTrue(
            any(all(n in p for n in needles) for p in problems),
            f"no problem containing {needles}: {problems}")

    def full(self, **changes):
        files = full_dossier()
        files.update(changes)
        return files

    def test_empty_skeleton_passes(self):
        problems, summary = self.check()
        self.assertEqual(problems, [])
        self.assertTrue(summary.startswith("OK: 0 questions"), summary)

    def test_valid_entries_pass(self):
        problems, summary = self.check(**self.full())
        self.assertEqual(problems, [])
        self.assertIn("1 questions (A 1, B 0, C 0), 1 concepts, 1 tasks, 1 E-entries, 1 raw, 1 log rows", summary)

    def test_ok_summary_never_says_errors(self):
        for overrides in ({}, self.full()):
            problems, summary = self.check(**overrides)
            self.assertEqual(problems, [])
            self.assertNotIn("error", summary.lower(), summary)

    def test_missing_field_reported(self):
        problems, _ = self.check(**self.full(questions=questions_with(drop_field(VALID_Q, "Traps"))))
        self.assertProblem(problems, "Q-001", "Traps")

    def test_fields_out_of_order_reported(self):
        swapped = VALID_Q.replace("- **Tier:** A\n- **Kind:** weakness\n", "- **Kind:** weakness\n- **Tier:** A\n")
        problems, _ = self.check(**self.full(questions=questions_with(swapped)))
        self.assertProblem(problems, "order")

    def test_bad_enum_reported(self):
        problems, _ = self.check(**self.full(questions=questions_with(set_field(VALID_Q, "Tier", "D"))))
        self.assertProblem(problems, "Tier", "D")

    def test_empty_field_reported(self):
        problems, _ = self.check(**self.full(questions=questions_with(set_field(VALID_Q, "Variants", ""))))
        self.assertProblem(problems, "Variants", "none")

    def test_malformed_id_reported(self):
        bad = VALID_Q.replace("### Q-001:", "### Q-A07:")
        problems, _ = self.check(questions=questions_with(bad))
        self.assertProblem(problems, "Q-A07")

    def test_duplicate_id_reported(self):
        problems, _ = self.check(**self.full(questions=questions_with(VALID_Q, VALID_Q)))
        self.assertProblem(problems, "duplicate", "Q-001")

    def test_dangling_reference_reported(self):
        problems, _ = self.check(**self.full(questions=questions_with(set_field(VALID_Q, "Tasks", "T-009"))))
        self.assertProblem(problems, "T-009")

    def test_needs_evidence_without_task_reported(self):
        q = set_field(set_field(VALID_Q, "Status", "needs-author-evidence"), "Tasks", "none")
        problems, _ = self.check(**self.full(questions=questions_with(q)))
        self.assertProblem(problems, "needs-author-evidence", "Tasks")

    def test_task_not_standing_requires_needs_evidence(self):
        task = set_field(VALID_T, "Answer stands without it", "no")
        problems, _ = self.check(**self.full(author_tasks=titled("Author tasks", task)))
        self.assertProblem(problems, "Q-001", "T-001", "needs-author-evidence")
        q = set_field(VALID_Q, "Status", "needs-author-evidence")
        problems, _ = self.check(**self.full(questions=questions_with(q), author_tasks=titled("Author tasks", task)))
        self.assertEqual(problems, [])

    def test_needs_evidence_with_only_standing_tasks_allowed(self):
        q = set_field(VALID_Q, "Status", "needs-author-evidence")
        problems, _ = self.check(**self.full(questions=questions_with(q)))
        self.assertEqual(problems, [])

    def test_author_placeholder_requires_needs_evidence(self):
        q = set_field(VALID_Q, "Short answer", "Chosen per run [author: reason].")
        problems, _ = self.check(**self.full(questions=questions_with(q)))
        self.assertProblem(problems, "Q-001", "[author:", "needs-author-evidence")
        q = set_field(q, "Status", "needs-author-evidence")
        problems, _ = self.check(**self.full(questions=questions_with(q)))
        self.assertEqual(problems, [])

    def test_task_and_concept_links_symmetric(self):
        task = set_field(VALID_T, "Serves", "Q-002")
        q2 = VALID_Q.replace("### Q-001:", "### Q-002:").replace("- **Tasks:** T-001", "- **Tasks:** none")
        problems, _ = self.check(**self.full(
            questions=questions_with(VALID_Q, q2), author_tasks=titled("Author tasks", task)))
        self.assertProblem(problems, "Q-001", "T-001")
        self.assertProblem(problems, "T-001", "Q-002")
        concept = set_field(VALID_C, "Questions", "none")
        problems, _ = self.check(**self.full(concepts=titled("Concepts", concept)))
        self.assertProblem(problems, "Q-001", "C-001")
        problems, _ = self.check(**self.full())
        self.assertEqual(problems, [])

    def test_unknown_seat_reported(self):
        q = set_field(VALID_Q, "Seats", "optics, physics")
        problems, _ = self.check(**self.full(questions=questions_with(q)))
        self.assertProblem(problems, "physics")

    def test_raw_seat_must_match_file(self):
        raw = VALID_R.replace("R-optics-01", "R-vision-01")
        problems, _ = self.check(allow_unmerged=True, panel__optics=titled("Optics", raw))
        self.assertProblem(problems, "R-vision-01", "R-optics")

    def test_unmerged_raw_reported(self):
        files = self.full(panel__merge_record=titled("Merge record", MERGE_HEAD))
        problems, _ = self.check(**files)
        self.assertProblem(problems, "R-optics-01", "merge")
        problems, _ = self.check(allow_unmerged=True, **files)
        self.assertEqual(problems, [])

    def test_merge_reason_required(self):
        row = "| R-optics-01 | wrong | none | |\n"
        problems, _ = self.check(**self.full(panel__merge_record=titled("Merge record", MERGE_HEAD + row)))
        self.assertProblem(problems, "R-optics-01", "Reason")

    def test_prep_log_checks(self):
        row = "| 2026-12-13 | 1 | exam | Q-999 | great | note |\n"
        problems, _ = self.check(**self.full(prep_log=titled("Preparation log", LOG_HEAD + row)))
        self.assertEqual(len(problems), 3, problems)
        self.assertProblem(problems, "exam")
        self.assertProblem(problems, "Q-999")
        self.assertProblem(problems, "great")

    def test_talk_notes_ids_checked(self):
        talk = titled("Talk notes", TALK_HEAD.format(simp="| 3 | Simplified view | Q-404 |", backup=""))
        problems, _ = self.check(**self.full(talk_notes=talk))
        self.assertProblem(problems, "Q-404")

    def test_missing_status_header_reported(self):
        problems, _ = self.check(concepts="# Concepts\n\n> **Status:** active\n")
        self.assertProblem(problems, "concepts.md", "Reviewed")

    def test_pending_counted_and_blocked(self):
        files = self.full(questions=questions_with(set_field(VALID_Q, "Short answer", "pending")))
        problems, summary = self.check(**files)
        self.assertEqual(problems, [])
        self.assertIn("pending fields: A 1, B 0, C 0", summary)
        problems, _ = self.check(no_pending=True, **files)
        self.assertProblem(problems, "Short answer", "pending")

    def test_multiline_field_kept(self):
        full = (
            "First paragraph.\n\n"
            "Second paragraph.\n\n"
            "  - **Point:** an indented bold list item\n"
            "  - a plain indented item"
        )
        q = re.sub(r"^- \*\*Full answer:\*\*.*?\n(?=- \*\*Evidence)",
                   "- **Full answer:** " + full + "\n", VALID_Q, flags=re.M | re.S)
        entries, structural = cd.parse_entries(q)
        self.assertEqual(structural, [])
        value = dict(entries[0].fields)["Full answer"]
        self.assertIn("First paragraph.", value)
        self.assertIn("Second paragraph.", value)
        self.assertIn("  - **Point:** an indented bold list item", value)
        problems, _ = self.check(**self.full(questions=questions_with(q)))
        self.assertEqual(problems, [])

    def test_unindented_list_in_value_reported(self):
        q = VALID_Q.replace("  The second stage", "- a plain item\n  The second stage")
        problems, _ = self.check(**self.full(questions=questions_with(q)))
        self.assertProblem(problems, "indented")
        q = VALID_Q.replace("  The second stage", "- **Point:** x\n  The second stage")
        problems, _ = self.check(**self.full(questions=questions_with(q)))
        self.assertProblem(problems, "unexpected field Point")

    def test_heading_inside_entry_reported(self):
        q = VALID_Q.replace("- **Traps:**", "#### Note\n- **Traps:**")
        problems, _ = self.check(**self.full(questions=questions_with(q)))
        self.assertProblem(problems, "heading", "Q-001")

    def test_bom_and_crlf_parse(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_dossier(tmp, **self.full())
            text = questions_with(VALID_Q).replace("\n", "\r\n")
            (Path(tmp) / "questions.md").write_bytes(("﻿" + text).encode("utf-8"))
            problems, _ = cd.check_dossier(Path(tmp))
        self.assertEqual(problems, [])

    def test_non_ascii_output_does_not_crash(self):
        bad = VALID_Q.replace("### Q-001:", "### Q-µ≈:")
        buffer = io.BytesIO()
        stdout = io.TextIOWrapper(buffer, encoding="cp1255")
        with tempfile.TemporaryDirectory() as tmp:
            make_dossier(tmp, questions=questions_with(bad))
            with patch.object(sys, "stdout", stdout):
                code = cd.main([tmp])
                stdout.flush()
        self.assertEqual(code, 1)
        self.assertIn("µ".encode("utf-8"), buffer.getvalue())

    def test_readme_examples_pass(self):
        text = README.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
        examples = re.findall(r"<!-- example: (\S+) -->\n```markdown\n(.*?)\n```", text, flags=re.S)
        self.assertGreaterEqual(len(examples), 8, "expected one example per file type")
        overrides = {}
        for rel, body in examples:
            key = rel.removesuffix(".md").replace("-", "_").replace("/", "__")
            overrides[key] = titled("Example", body + "\n")
        problems, _ = self.check(allow_unmerged=True, **overrides)
        self.assertEqual(problems, [])


class ParserTest(unittest.TestCase):
    def test_parse_tables_returns_header_and_numbered_rows(self):
        text = "x\n\n| A | B |\n| --- | --- |\n| 1 | 2 |\n| 3 |  |\n"
        tables = cd.parse_tables(text)
        self.assertEqual(tables, [(["A", "B"], [(5, ["1", "2"]), (6, ["3", ""])])])


if __name__ == "__main__":
    unittest.main()
