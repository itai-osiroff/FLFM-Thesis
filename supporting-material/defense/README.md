# Defense Preparation Dossier

> **Status:** active
>
> **Reviewed:** 2026-12-25 (practice app section; its review, figures and mock exam); 2026-12-22 (title, Section 5.3, Section 6.3 and talk update record); 2026-12-18 (Appendix D update record); 2026-12-14

## Purpose

This folder gathers, in one ranked set of files, the places where the thesis is weakest, vaguest or hardest to explain, with prepared, evidence-backed answers and a practice routine. The aim is that no question at the defense comes as a surprise and that every answer is short, honest and grounded.

The dossier is also what the practice app (below) reads and edits, so its files keep a strict form that a program can read. The format below is the single place that form is defined; `scripts/defense-prep/check_dossier.py` enforces it.

## Files

| File | Content |
| --- | --- |
| `README.md` | Purpose, how to use the dossier, the preparation loop, the format, upkeep, the thesis commit the panel read |
| `questions.md` | The ranked question entries (`Q-`), grouped under `## Tier A`, `## Tier B` and `## Tier C` |
| `concepts.md` | The hard concepts (`C-`) |
| `author-tasks.md` | Evidence and reading tasks for the author (`T-`) |
| `errors-found.md` | Confirmed errors in the thesis (`E-`), each with location, evidence and suggested correction |
| `prep-log.md` | One row per mock-round question: date, round, mode, question ID, outcome, note |
| `talk-notes.md` | The talk's simplifications that may draw fire, and the questions a backup slide could answer, by question ID |
| `panel/<seat>.md` | Each panel seat's raw questions (`R-`), unedited |
| `panel/merge-record.md` | Every raw question and its fate |
| `practice/` | Written by the practice app from the first save on: transcripts (`sessions.jsonl`), your own versions of the answers (`my-answers.json`), the defense date and other settings (`settings.json`) |

Seat keys, used in file names, IDs and the `Seats` field: `optics`, `microscopy`, `vision`, `evaluation`, `prior-art`, `audience`, `seed`. `seed` is Claude's pre-panel list (not named `claude`, because on Windows a file panel/claude.md would load as a CLAUDE.md instruction file).

## How to use it

1. Read tier A first, then B; skim C.
2. Rewrite every tier-A short answer in your own words. The answers are scaffolding, not text to memorize.
3. Explain each hard concept at a whiteboard without notes.
4. Do the author tasks you judge worth it. All are optional.
5. Run mock rounds with Claude playing the panel, in the practice app or in a Claude session, in two forms:
   - Questioning rounds: questions drawn mostly from tier A, each pressed with one or two follow-ups.
   - Interrupted talk: you walk through the talk slide by slide and Claude interrupts as the committee would, so you practise answering mid-talk and getting back to the thread.

   After each round, Claude logs every question asked, how the answer went (solid, shaky, stalled) and what to fix, in `prep-log.md`; you update the readiness marks.

   To run a round without the app, start a Claude session from the repository root and say what you want:
   - Questioning round: "Mock round N, questioning, tier A, skip entries solid in their last two rounds". Claude reads `questions.md` without showing the answers, asks each question, presses with its Follow-ups, then appends one `prep-log.md` row per question.
   - Interrupted talk: "Mock round N, interrupted-talk, from slide X" (X is the design id in the slide footer, for example 14b). Claude interrupts using `talk-notes.md` and logs each interruption the same way.
   - After a round: update the Readiness fields, then run the checker (below).
   - The finish line's "solid in two rounds in a row" is read from the last two `prep-log.md` rows for each Q-ID.
6. Finish line: every tier-A question solid in two rounds in a row, one full interrupted talk that reaches the end, and every concept explained cleanly at the board.

## Practice app

From the repository root:

```powershell
python scripts/defense-prep/app/serve.py
```

It opens a page in the browser that only this computer can reach; Ctrl+C in the terminal stops it. Six pages:

- **Today:** the finish line, every question by its last outcomes, what to practise next, and one button for a 15-minute session.
- **Practise:** a questioning round, a mock exam, an interrupted talk, or explaining a concept. Claude asks, presses, then suggests an outcome; you confirm or change it, and only then is it logged.
  - **Review:** your answer stands beside the prepared one, with the phrases that hit a trap marked in your own text.
  - **Answer it again:** try the same question again right away. The log counts your first answer, because the committee hears only one; the note records the later tries.
  - **Mock exam:** 45 minutes, mostly tier A, no verdict until the end. The report shows what repeats and what to work on first, and you confirm the outcomes there. They are logged with mode `questioning`.
  - **Figures:** the thesis figures open beside the page. Before the review you are offered only figures that the examiner named, since the others can give the answer away.
  - A round you leave or reload can be continued in the same browser.
- **Questions, Concepts, Tasks:** every entry, a box for your own version of each tier-A answer, and the decision on each task.
- **Upkeep:** the checker's result, quotes that no longer match the thesis or the talk, and thesis or talk commits since the last recheck.

To change an entry, say what is wrong and Claude proposes new text, or edit a field by hand. Every change is tried on a copy with the checker first. A change that would add a problem, or that is based on an older version of a file, is refused. A saved content change adds a line to the file's `Reviewed` date. The app never edits the thesis and never commits.

The Markdown files stay the only source. In the app, Readiness follows the log: `solid` after solid outcomes in the last two different rounds, `not yet` after a stall in the latest round, `shaky` otherwise. A concept also needs the "done at the whiteboard" tick to be solid. You can set any mark yourself.

Questions, answers and the thesis passages Claude reads go to Claude through the `claude` command signed in on this computer, and count against its usage. Without it, practise with the prepared questions and rate yourself. Design records: `2026-12-25-defense-practice-app-design.md` and `2026-12-25-defense-practice-app-upgrade-design.md` in `docs/superpowers/specs/`.

The figure pictures are cut from the built thesis. Upkeep says when the thesis has changed since; then rebuild it and run `python scripts/defense-prep/make_figures.py`.

## The format

An entry starts at a level-3 heading `### <ID>: <title>`. The title is optional only for raw panel entries. The entry ends at the next `#`, `##` or `###` heading or at the end of the file. A heading of level 4 or deeper inside an entry is an error; use a bold label instead.

A field is a line at column 0 of the form `- **<Label>:** <value>`. Every following line that is neither a field line nor a heading belongs to the value, blank lines and indented lines included. Inside a value, list items and any line starting with `- **` must be indented by at least two spaces; such lines are continuation lines. A list item or bold label at column 0 is read as a field line, or reported.

Labels appear in the fixed order below, and each appears exactly once. An empty value is an error; write `none`. The checker compares values case-insensitively for `none` and `pending`. IDs carry no tier and are never reused, so moving an entry between tiers never renames it. Cross-references (Tasks, Concepts, Questions, Serves, Entry, and the Question cells of tables) are IDs separated by commas, and must name existing entries.

| File | ID pattern | Fields in order (fixed value sets in brackets) |
| --- | --- | --- |
| `questions.md` | `Q-\d{3}` | Tier [A, B, C]; Kind [weakness, claim, concept, prior-art, scope]; Seats [comma-separated seat keys]; Question; Variants; Trigger; Why it bites; Short answer; Full answer; Evidence; Concede or defend; Traps; Follow-ups; Status [answerable, needs-author-evidence]; Tasks [none or T-IDs]; Concepts [none or C-IDs]; Text note; Readiness [not yet, shaky, solid] |
| `concepts.md` | `C-\d{3}` | One sentence; Whiteboard; Derivation; Misconceptions; Check yourself; Questions [none or Q-IDs]; Readiness [not yet, shaky, solid] |
| `author-tasks.md` | `T-\d{3}` | Serves [Q-IDs, at least one]; Produce; Why it helps; Effort [small, medium, large]; Answer stands without it [yes, no]; Decision [open, do, skip, done] |
| `errors-found.md` | `E-\d{3}` | Location; Error; Evidence; Suggested correction; Reported [YYYY-MM-DD] |
| `panel/<seat>.md` | `R-<seat>-\d{2}`, where `<seat>` is the file's own seat key | Question; Trigger; Kind [as in questions]; Severity [high, medium, low]; Follow-up |

The answer fields of `questions.md` may hold the value `pending` until they are drafted. These are Why it bites, Short answer, Full answer, Evidence, Concede or defend, Traps, Follow-ups, Status, Tasks, Concepts and Text note. A question with Status `needs-author-evidence` must list at least one task. `Answer stands without it: no` ⇒ every question in its Serves is `needs-author-evidence`; any `[author: …]` placeholder in a Q-entry ⇒ `needs-author-evidence`. The reverse is allowed: a `needs-author-evidence` entry may have only `yes` tasks. Links run both ways: a question lists a task in Tasks exactly when the task lists the question in Serves, and a concept in Concepts exactly when the concept lists the question in Questions.

Tables have a header row, a `| --- |` separator, then the rows:

- `panel/merge-record.md`: `| Raw | Verdict | Entry | Reason |`.
  - Verdict is one of [kept, misreading, wrong, error].
  - Entry is a Q-ID for kept or misreading, an E-ID for error, and `none` for wrong.
  - Reason is required unless the verdict is kept.
  - Every R-ID in `panel/` appears exactly once.
- `prep-log.md`: `| Date | Round | Mode | Question | Outcome | Note |`.
  - Date is YYYY-MM-DD and Round is a positive integer.
  - Mode is one of [questioning, interrupted-talk].
  - Question is an existing Q-ID.
  - Outcome is one of [solid, shaky, stalled].
- `talk-notes.md` has two tables, `| Slide | Simplification | Question |` and `| Question | Backup slide would show |`, separated by a blank line. Every Question cell is one existing Q-ID; repeat the row for a second question.

Every `.md` file in the folder, `panel/` included, contains a `**Status:**` line and a `**Reviewed:**` line.

One example per file type follows. They are consistent with each other and pass the checker; the checker's tests read them from this file. Their content only illustrates the format.

<!-- example: questions.md -->
```markdown
### Q-001: Example question title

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
  - **Point:** an indented list item stays inside the value.
- **Evidence:** overleaf/main/example.tex, Section 1.
- **Concede or defend:** Concede that it was not ablated; defend the order.
- **Traps:** Do not quote a number that was never measured.
- **Follow-ups:** Is the order fixed? Yes, by construction.
- **Status:** answerable
- **Tasks:** T-001
- **Concepts:** C-001
- **Text note:** none
- **Readiness:** not yet
```

<!-- example: concepts.md -->
```markdown
### C-001: Example concept

- **One sentence:** A tilt over one pupil segment shifts the view.
- **Whiteboard:** Draw the pupil first, then one segment.
- **Derivation:** The Fourier shift theorem gives the shift.
- **Misconceptions:** The shift is not a blur.
- **Check yourself:** Why does the whole view shift?
- **Questions:** Q-001
- **Readiness:** shaky
```

<!-- example: author-tasks.md -->
```markdown
### T-001: Example task

- **Serves:** Q-001
- **Produce:** One image pair from the existing run.
- **Why it helps:** It turns a claim into an observation.
- **Effort:** small
- **Answer stands without it:** yes
- **Decision:** open
```

<!-- example: errors-found.md -->
```markdown
### E-001: Example error

- **Location:** Chapter 3, Eq. 3.1
- **Error:** A factor is missing.
- **Evidence:** The derivation in Appendix B gives the factor.
- **Suggested correction:** Add the factor.
- **Reported:** 2026-12-13
```

<!-- example: panel/optics.md -->
```markdown
### R-optics-01: Example raw question

- **Question:** Why is the approximation allowed here?
- **Trigger:** Chapter 3, "an example quote".
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** What breaks when it fails?
```

<!-- example: panel/merge-record.md -->
```markdown
| Raw | Verdict | Entry | Reason |
| --- | --- | --- | --- |
| R-optics-01 | kept | Q-001 | |
```

<!-- example: prep-log.md -->
```markdown
| Date | Round | Mode | Question | Outcome | Note |
| --- | --- | --- | --- | --- | --- |
| 2026-12-13 | 1 | questioning | Q-001 | solid | fine |
```

<!-- example: talk-notes.md -->
```markdown
| Slide | Simplification | Question |
| --- | --- | --- |
| 3 | Simplified view | Q-001 |

| Question | Backup slide would show |
| --- | --- |
| Q-001 | The example |
```

## Running the checker

From the repository root:

```text
python scripts/defense-prep/check_dossier.py supporting-material/defense
python scripts/defense-prep/check_dossier.py supporting-material/defense --allow-unmerged
python scripts/defense-prep/check_dossier.py supporting-material/defense --no-pending
python -m unittest discover -s scripts/defense-prep/tests
```

On success the checker prints a summary such as `OK: 0 questions (A 0, B 0, C 0), 0 concepts, 0 tasks, 0 E-entries, 0 raw, 0 log rows; pending fields: A 0, B 0, C 0` and exits 0. Otherwise it prints one problem per line as `<file>:<line>: <message>` and exits 1.

- `--allow-unmerged` accepts raw panel questions that have no merge-record row yet (while the merge is under way). Without it, a raw question with no row is a problem, so none is dropped silently.
- `--no-pending` makes any `pending` value a problem (use it when the answers are meant to be complete).

## Upkeep

The thesis may still change before the defense. When it does, recheck the triggers and quotes of the affected entries against the new text, and update the recorded thesis commit. Redraft the answers that depended on changed text. Where a chapter changes substantially (new paragraphs or claims, not wording), have the seats whose angle covers it reread that chapter, so that weak points in the new text are examined too.

Optional, when the committee's names become known: give each seat the relevant papers of the examiner closest to its angle, and have the prior-art seat check the Chapter 2 gap sentence against them. Searching the web by a member's name needs the author's approval; otherwise the author supplies the paper list.

## Panel input record

- Date: 2026-12-13.
- Thesis source: commit `8959915`; `git status --porcelain overleaf/` was empty, so the PDF reflects committed text only.
- Build: `cd overleaf && latexmk thesis`; `thesis.log` reports `Output written on thesis.pdf (69 pages)`. Copy at `build/defense-panel/thesis.pdf` (Git-ignored).
- Talk outline: the `## The talk` section (with "Backup slides") of `docs/superpowers/specs/2026-12-06-seminar-talk-design.md` (approved 2026-12-06, last reviewed 2026-12-09), copied to `build/defense-panel/talk-outline.md`. The slides are not built yet.
- Final counts (checker output, 2026-12-14): 62 questions (tier A 18, B 30, C 14), 14 concepts, 17 author tasks (T-001 to T-017), 1 confirmed thesis error (E-001), 155 raw panel questions, all merged. No answer field is pending.

## Update record

- 2026-12-18, Appendix D (validation-camera comparison, added 2026-12-17; working tree, not yet committed at the time of the update). Q-001 and Q-002 rewritten around the validation images (Q-002 retitled), Q-019 and Q-024 updated, Q-059 pointed to Appendix D. New entries: Q-064 (tier A, registration and circularity), Q-063 (tier B, the unresolved pair of Figure D.4), Q-065 (tier C, defocused validation beads), T-018 (refit Figure D.1's scale against $G$), E-002 (Section 5.3 calls the Figure D.4 pair "isolated beads"). T-003 closed as done. Spacings quoted in Q-001, Q-024 and Q-063 were measured on the exported inset images (two brightest local maxima). Checker: 65 questions (tier A 19, B 31, C 15), 14 concepts, 18 author tasks, 2 confirmed thesis errors, 155 raw panel questions; no answer field pending.
- 2026-12-22, thesis and seminar changes of 2026-12-16 to 2026-12-22 (overleaf at commit `a467753`). Title without "2D": Q-004, Q-020 and Q-036. Rewritten Section 5.3: quotes and dependent sentences in Q-001, Q-006, Q-011, Q-024, Q-046 and Q-063. Structured-illumination citations of Section 6.3: new entry Q-066 (tier B), written from the local PDFs of Zhai et al. 2022, Abrahamsson et al. 2017 and Hinsdale et al. 2015. Built deck: `talk-notes.md` re-keyed to the design ids of `seminar.pptx`, talk references in Q-003, Q-007, Q-018 and Q-025 and in E-001 updated. C-007 whiteboard corrected (Figure 4.1 shows two emitters). No panel seat has read the built deck; the panel saw the 2026-12-06 outline. Checker: 66 questions (tier A 19, B 32, C 15), 14 concepts, 18 author tasks, 2 confirmed thesis errors, 155 raw panel questions; no answer field pending.
