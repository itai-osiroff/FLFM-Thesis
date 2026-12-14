# Defense Preparation Dossier Implementation Plan

> **Status:** active (awaiting the author's review)
>
> **Reviewed:** 2026-12-13

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the defense dossier in `supporting-material/defense/`. It holds ranked examiner questions with evidence-backed answers, hard-concept explanations, author tasks, a found-errors list and practice logs, all seeded by an independent six-seat mock panel. The files are kept in a fixed, checkable format, so that a later interactive platform can read them.

**Architecture:** First come the format, written once in `README.md`, and a small Python checker that enforces it. Next, the thesis PDF is built at a recorded commit and the panel runs: six subagents that see only what the committee sees. Their raw questions are merged and verified against the thesis, and the concepts are written next. Answers are drafted last, tier A first, from the repository's evidence. The checker runs at the end of every task.

**Tech Stack:** Markdown; Python 3 standard library (`unittest`, `pathlib`, `re`, `argparse`, `dataclasses`); XeLaTeX via `latexmk` for the PDF; the Agent tool for the panel.

**Spec:** `docs/superpowers/specs/2026-12-13-defense-prep-dossier-design.md`

## Global Constraints

- No commits or pushes unless the author asks (`CLAUDE.md`). Leave changes in the working tree.
- Nothing in `overleaf/` changes: the dossier work edits no thesis text.
- Every Markdown file created or edited carries `Status` and `Reviewed` (2026-12-13 or the day of the edit) headers.
- Evidence: statements come from the thesis, inspected primary sources, repository notes (`literature/notes/`, `research-context/`) or provenance records (`research-context/result-provenance/`), with the location named. `literature/writing-guidance/deep-research-report-original.md` is not a source.
- `algo` and `algo_sims` are read-only: nothing is run there. Evidence that needs a reconstruction run becomes an author task.
- A paper's content enters an answer only if it was read in the paper or in a repository note on it; otherwise it is marked unverified and gets a reading task for the author.
- No invented numbers: no runtime, metric or comparison that was never measured.
- Unpublished thesis: the panel runs as local subagents; no thesis text goes to external services; web searches (optional, for locating prior art) carry only paper titles or topic words.
- Answers concede real limitations in one sentence and do not spin.
- Language: English.
- After substantive work, add a row to `planning/writing-log.md` (date, area, change, next step).
- Seat keys, used in file names, IDs and the `Seats` field: `optics`, `microscopy`, `vision`, `evaluation`, `prior-art`, `audience`, `seed` (Claude's pre-panel list; not `claude`, because on Windows `panel/claude.md` would load as a CLAUDE.md instruction file).

## Review Focus

1. **Windows encodings.** The files may be UTF-8 with a BOM, which PowerShell's `Out-File` writes, and may have CRLF line ends. The console may be cp1255, where printing `µ` crashed an earlier script in this repo. Expected: the checker parses all of these and prints without crashing. Tests: `test_bom_and_crlf_parse` and `test_non_ascii_output_does_not_crash` (Task 1).
2. **Multi-line field values.** A full answer runs over several paragraphs and indented lines. Expected: the continuation lines belong to the field and are not reported as stray text. Test: `test_multiline_field_kept` (Task 1).
3. **README and checker drifting apart.** The platform reads the format from `README.md`, but the checker enforces its own copy. Expected: every example entry in the README passes the checker. Test: `test_readme_examples_pass` (Task 1).
4. **Silently dropped raw questions.** The spec forbids losing any. Expected: a raw panel question with no merge-record row is an error unless `--allow-unmerged` is given. Test: `test_unmerged_raw_reported` (Task 1).
5. **An ID reused after renumbering**, or a tier encoded in the ID. Expected: IDs carry no tier (`Q-001`, not `Q-A07`), so moving an entry between tiers never renames it, and duplicates are errors. Tests: `test_malformed_id_reported` and `test_duplicate_id_reported` (Task 1).

## File Structure

| Path | Responsibility | Task |
| --- | --- | --- |
| `scripts/defense-prep/check_dossier.py` | Parses and validates every dossier file; CLI | 1 |
| `scripts/defense-prep/tests/test_check_dossier.py` | Unit tests for the checker | 1 |
| `supporting-material/defense/README.md` | Purpose, use, preparation loop, upkeep, the format (authoritative), panel-input record | 1, 2, 8 |
| `supporting-material/defense/questions.md` | `Q-` entries, grouped under `## Tier A`, `## Tier B` and `## Tier C` | 1, 4, 6, 7 |
| `supporting-material/defense/concepts.md` | `C-` entries | 1, 5 |
| `supporting-material/defense/author-tasks.md` | `T-` entries | 1, 6, 7 |
| `supporting-material/defense/errors-found.md` | `E-` entries | 1, 4 (any later task may add) |
| `supporting-material/defense/prep-log.md` | Mock-round table (empty until practice starts) | 1 |
| `supporting-material/defense/talk-notes.md` | Talk simplifications and backup-slide candidates, by question ID | 1, 8 |
| `supporting-material/defense/panel/<seat>.md` | Raw panel output, one file per seat key | 3, 4 |
| `supporting-material/defense/panel/merge-record.md` | Fate of every raw question | 4 |
| `supporting-material/README.md` | One line for `defense/` | 1 |
| `build/defense-panel/` (Git-ignored) | Panel inputs: `thesis.pdf` copy, `talk-outline.md` | 2 |

`talk-notes.md` is a plan decision. The spec requires a list of talk simplifications and backup-slide candidates but gives them no file.

## The format (implemented by Task 1, written into the README)

An **entry** starts at a level-3 heading `### <ID>: <title>`. The title is optional only for raw panel entries. The entry ends at the next `##` or `###` heading or at the end of the file. A field is a line `- **<Label>:** <value>`. Every following line that is neither a field line nor a heading belongs to the value; this includes blank and indented lines. Labels appear in the fixed order below, and each appears exactly once. An empty value is an error; write `none`. A heading of level 4 or deeper inside an entry is an error. The checker compares values case-insensitively for `none` and `pending`.

| File | ID pattern | Fields in order (fixed value sets in brackets) |
| --- | --- | --- |
| `questions.md` | `Q-\d{3}` | Tier [A, B, C]; Kind [weakness, claim, concept, prior-art, scope]; Seats [comma-separated seat keys]; Question; Variants; Trigger; Why it bites; Short answer; Full answer; Evidence; Concede or defend; Traps; Follow-ups; Status [answerable, needs-author-evidence]; Tasks [none or T-IDs]; Concepts [none or C-IDs]; Text note; Readiness [not yet, shaky, solid] |
| `concepts.md` | `C-\d{3}` | One sentence; Whiteboard; Derivation; Misconceptions; Check yourself; Questions [none or Q-IDs]; Readiness [not yet, shaky, solid] |
| `author-tasks.md` | `T-\d{3}` | Serves [Q-IDs, at least one]; Produce; Why it helps; Effort [small, medium, large]; Answer stands without it [yes, no]; Decision [open, do, skip, done] |
| `errors-found.md` | `E-\d{3}` | Location; Error; Evidence; Suggested correction; Reported [YYYY-MM-DD] |
| `panel/<seat>.md` | `R-<seat>-\d{2}`, where `<seat>` is the file's own seat key | Question; Trigger; Kind [as in questions]; Severity [high, medium, low]; Follow-up |

The answer fields of `questions.md` may hold the value `pending` until they are drafted. These are Why it bites, Short answer, Full answer, Evidence, Concede or defend, Traps, Follow-ups, Status, Tasks, Concepts and Text note. A question with Status `needs-author-evidence` must list at least one task.

Tables (a header row, a `| --- |` separator, then the rows):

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
- `talk-notes.md` has two tables, `| Slide | Simplification | Question |` and `| Question | Backup slide would show |`. Every Question cell is an existing Q-ID.

Every `.md` file in the folder, `panel/` included, contains a `**Status:**` line and a `**Reviewed:**` line. Cross-references (Tasks, Concepts, Questions, Serves, Entry, Question cells) must name existing IDs.

---

### Task 1: Format, checker and empty dossier

**Files:**
- Create: `scripts/defense-prep/check_dossier.py`
- Create: `scripts/defense-prep/tests/test_check_dossier.py`
- Create: `supporting-material/defense/README.md`, `questions.md`, `concepts.md`, `author-tasks.md`, `errors-found.md`, `prep-log.md`, `talk-notes.md`, `panel/merge-record.md` (headers, a title, the empty tables where the file has one)
- Modify: `supporting-material/README.md` (add: "`defense/`: defense preparation dossier (questions, concepts, author tasks, practice log); see its README.")

**Interfaces:**
- Produces, in `check_dossier.py`:
  - `@dataclass Entry(id: str, title: str, fields: list[tuple[str, str]], line: int)`
  - `parse_entries(text: str) -> tuple[list[Entry], list[str]]`: returns the entries and any structural problems.
  - `parse_tables(text: str) -> list[tuple[list[str], list[tuple[int, list[str]]]]]`: returns `(header, [(line, cells)])` for each table.
  - `check_dossier(root: Path, allow_unmerged: bool = False, no_pending: bool = False) -> tuple[list[str], str]`: returns the problems and a summary line.
  - `main(argv: list[str] | None = None) -> int`
- CLI: `python scripts/defense-prep/check_dossier.py <root> [--allow-unmerged] [--no-pending]`.
  - On success it prints a summary such as `OK: 0 questions (A 0, B 0, C 0), 0 concepts, 0 tasks, 0 errors, 0 raw, 0 log rows; pending fields: A 0, B 0, C 0` and exits 0.
  - Otherwise it prints one problem per line as `<file>:<line>: <message>` and exits 1.
  - With `--no-pending`, any `pending` value is a problem.
- Test import pattern, as in `scripts/figure-preparation/tests`: `sys.path.insert(0, str(Path(__file__).resolve().parents[1]))` followed by `import check_dossier as cd`.

- [ ] **Step 1: Write the failing tests**

Build each case in a `tempfile.TemporaryDirectory()`. One helper, `make_dossier(root, **overrides)`, writes valid empty skeletons of every file and then applies the overrides. Write one module-level constant for each entry type (`VALID_Q`, `VALID_C`, `VALID_T`, `VALID_E`, `VALID_R`). They are mutually consistent: `Q-001` lists `T-001` and `C-001`, `T-001` serves `Q-001`, `C-001` lists `Q-001`, and `R-optics-01` is merged as kept into `Q-001`.

```python
def test_empty_skeleton_passes(self):      # problems == [] and summary starts "OK: 0 questions"
def test_valid_entries_pass(self):         # all VALID_* plus merge row -> problems == []
def test_missing_field_reported(self):     # drop "Traps" from VALID_Q -> a problem containing "Q-001" and "Traps"
def test_fields_out_of_order_reported(self):  # swap Tier and Kind -> problem contains "order"
def test_bad_enum_reported(self):          # Tier: D -> problem contains "Tier" and "D"
def test_empty_field_reported(self):       # Variants: (blank) -> problem contains "none"
def test_malformed_id_reported(self):      # "### Q-A07: x" -> problem contains "Q-A07"
def test_duplicate_id_reported(self):      # VALID_Q twice -> problem contains "duplicate"
def test_dangling_reference_reported(self):   # Tasks: T-009 -> problem contains "T-009"
def test_needs_evidence_without_task_reported(self):  # Status needs-author-evidence, Tasks none -> problem
def test_unknown_seat_reported(self):      # Seats: optics, physics -> problem contains "physics"
def test_raw_seat_must_match_file(self):   # R-vision-01 inside panel/optics.md -> problem
def test_unmerged_raw_reported(self):      # R-optics-01 with no merge row -> problem; same input with allow_unmerged=True -> no problem
def test_merge_reason_required(self):      # verdict wrong, Reason "" -> problem
def test_prep_log_checks(self):            # unknown Q-ID, outcome "great", mode "exam" -> three problems
def test_talk_notes_ids_checked(self):     # Question Q-404 -> problem
def test_missing_status_header_reported(self):  # concepts.md without **Reviewed:** -> problem
def test_pending_counted_and_blocked(self):  # Short answer: pending -> summary has "A 1"; no_pending=True -> problem
def test_multiline_field_kept(self):       # Full answer with 2 paragraphs + indented list -> parsed value contains both paragraphs, no problems
def test_heading_inside_entry_reported(self):  # "#### Note" inside Q-001 -> problem
def test_bom_and_crlf_parse(self):         # write VALID_Q with "﻿" prefix and "\r\n" -> no problems
def test_non_ascii_output_does_not_crash(self):  # main() on a dossier whose problem message contains "µ", stdout wrapped as cp1255 TextIOWrapper -> returns 1, no exception
def test_readme_examples_pass(self):       # every "<!-- example: <file> -->" + ```markdown block in supporting-material/defense/README.md, written into a skeleton dossier -> no problems (allow_unmerged=True)
```

- [ ] **Step 2: Run the tests and confirm they fail**

Run: `python -m unittest discover -s scripts/defense-prep/tests`
Expected: an error on `import check_dossier`, because the module does not exist yet.

- [ ] **Step 3: Implement `check_dossier.py` to the format above**

- Read files with `encoding="utf-8-sig"` and normalize line ends to `\n`.
- In `main`, call `sys.stdout.reconfigure(encoding="utf-8", errors="replace")` when the method exists. If it raises, write the output with `errors="replace"` instead.
- Keep the field orders and value sets in module-level tuples, so the README examples and the tests share one source.

- [ ] **Step 4: Write the README and the empty files**

`README.md` has these sections, in this order:

1. **Purpose.** Two sentences taken from the spec's Intent.
2. **Files.** The file table above.
3. **How to use it.** The preparation loop of spec §6, word for word in substance, with both mock-round forms and the finish line.
4. **The format.** The section above, plus one example per file type, each written as `<!-- example: <file> -->` followed by a ```` ```markdown ```` block. These are the `VALID_*` entries, and they must be consistent with each other.
5. **Running the checker.** The commands from Steps 5 and 6.
6. **Upkeep.** Spec §8, plus the optional tailoring step for when the committee's names are known (spec §1, last paragraph).
7. **Panel input record.** Write "not yet run"; Task 2 fills it in.

- [ ] **Step 5: Run the tests and confirm they pass**

Run: `python -m unittest discover -s scripts/defense-prep/tests -v`
Expected: all 23 tests pass, `test_readme_examples_pass` included.

- [ ] **Step 6: Run the checker on the empty dossier**

Run: `python scripts/defense-prep/check_dossier.py supporting-material/defense`
Expected: `OK: 0 questions (A 0, B 0, C 0), 0 concepts, 0 tasks, 0 errors, 0 raw, 0 log rows; pending fields: A 0, B 0, C 0`, exit 0.

---

### Task 2: Panel inputs

**Files:**
- Create: `build/defense-panel/thesis.pdf` (a copy) and `build/defense-panel/talk-outline.md` (both Git-ignored)
- Modify: `supporting-material/defense/README.md` (the "Panel input record" section)

**Interfaces:**
- Produces: the two input paths above, and a record of the commit for Task 3 and the README.

- [ ] **Step 1: Record the source state**

Run: `git rev-parse --short HEAD` and `git status --porcelain overleaf/`
Expected: a short hash, plus a list of uncommitted thesis files (an empty list means the tree is clean). If the list is not empty, record the files, because the PDF then reflects uncommitted text.

- [ ] **Step 2: Build the thesis**

Run: `cd overleaf && latexmk thesis`
Expected: `overleaf/thesis.log` contains `Output written on thesis.pdf (N pages)`. Record N; it is 69 as of 2026-12-13.

- [ ] **Step 3: Copy the inputs**

Copy `overleaf/thesis.pdf` to `build/defense-panel/thesis.pdf`.

Copy the "## The talk" section of `docs/superpowers/specs/2026-12-06-seminar-talk-design.md`, from that heading up to the line before `## Timing`, into `build/defense-panel/talk-outline.md`. Include its "Backup slides" subsection. Add one line at the top: "Slide outline of the seminar talk; the slides are not built yet."

- [ ] **Step 4: Fill in the panel input record**

Record:
- the date;
- the commit and any uncommitted thesis files;
- the page count N;
- the talk-outline source and its date.

Run: `python scripts/defense-prep/check_dossier.py supporting-material/defense`
Expected: `OK: …`, exit 0.

---

### Task 3: Run the panel

**Files:**
- Create: `supporting-material/defense/panel/optics.md`, `microscopy.md`, `vision.md`, `evaluation.md`, `prior-art.md`, `audience.md`

**Interfaces:**
- Consumes: `build/defense-panel/thesis.pdf` and `build/defense-panel/talk-outline.md` (Task 2).
- Produces: R-entries in the raw format of the format table, written by the seats themselves.

- [ ] **Step 1: Dispatch the six seats in one message, in parallel**

Use six `general-purpose` agents with the default model, each given the frame below with its key, inputs and angle filled in.

The five thesis seats get only the PDF. The `audience` seat gets the PDF and the talk outline. The token cost is roughly one full read of a 69-page PDF per seat.

The frame:

```
You are a Technion professor on an MSc thesis committee. Your expertise is: {ANGLE}.
The candidate's thesis is a 2D aberration-correction method using a Fourier
light-field microscope. Read ONLY these files, in full, appendices included
(read the PDF with the Read tool in page ranges of at most 20): {INPUTS}.
Do not open any other file in this repository.

{AUDIENCE_ONLY: The candidate will present the talk outlined in the outline
file to the committee, and you will interrupt during it. Return the
interruptions you would make, slide by slide; give the slide number in each
Trigger. The talk was written for non-optics listeners; press on its
simplifications.}

Return 15 to 25 questions you would ask to find where the work is weakest,
vaguest or hardest to explain. At least 4 must be "explain this at the board"
questions that test understanding of a concept, even where the thesis is right.
Do not answer them.

Write them to {OUTPUT_PATH} in exactly this format, numbered from 01:

# Panel seat: {SEAT_KEY}

> **Status:** reference (raw panel output, unedited)
>
> **Reviewed:** {DATE}

### R-{SEAT_KEY}-01: <short title>
- **Question:** <as you would say it at the defense>
- **Trigger:** <chapter/section/equation/figure, or slide N> — "<short quote>"
- **Kind:** <one of: weakness, claim, concept, prior-art, scope>
- **Severity:** <one of: high, medium, low>
- **Follow-up:** <the question you would ask after a typical answer>

Then reply with one line: the number of questions written.
```

The `{ANGLE}` values, extending the spec table:

- `optics`: "imaging optics: Fourier optics, aberration theory, wavefront sensing (Shack–Hartmann, pupil segmentation), and whether approximations hold (paraxial relations at NA 0.75, square-pupil resolution criteria, the tilt-only model of an aberration within each pupil segment)"
- `microscopy`: "fluorescence microscopy and optical system design: instrument choices, relays and sampling, samples and their preparation, acquisition, light budget and SNR, the comparison against the conventional camera, and biological relevance"
- `vision`: "computer vision and image registration: global and local alignment, correlation scores and their normalization, per-pixel winner-take-all without a smoothness term, interpolation and warping, parameter choices and sensitivity, failure modes"
- `evaluation`: "experimental methodology and evaluation: ground truth, scene selection, per-scene parameter tuning, baselines, visual versus quantitative judgment, and whether the title, abstract and conclusions claim more than the results show"
- `prior-art`: "the literature on aberration correction and light fields: whether the gap claimed in Chapter 2 holds against light-field aberration correction, extended-scene wavefront sensing, digital adaptive optics, and shift-and-add imaging"
- `audience`: "imaging optics and microscopy, sitting in the candidate's talk"

- [ ] **Step 2: Check the six files**

Run: `python scripts/defense-prep/check_dossier.py supporting-material/defense --allow-unmerged`
Expected: `OK: … 90 to 150 raw …`, exit 0.

If a seat's file fails the format, re-dispatch that seat once with the checker's messages appended. Do not hand-edit raw output.

---

### Task 4: Merge, verify and rank

**Files:**
- Create: `supporting-material/defense/panel/seed.md`
- Modify: `panel/merge-record.md`, `questions.md`, `errors-found.md`

**Interfaces:**
- Consumes: the R-entries (Task 3).
- Produces: Q-entries with Tier, Kind, Seats, Question, Variants and Trigger filled, and every answer field set to `pending`; E-entries.

- [ ] **Step 1: Write `panel/seed.md`**

This file holds Claude's pre-panel list, in the raw format, seat key `seed`. It is written only after the panel has run.

| ID | Kind, severity | Question (trigger) |
| --- | --- | --- |
| R-seed-01 | weakness, high | Results are judged by eye, on four scenes chosen by the author, with per-scene parameters and no ground truth. Are the three spots in the orange inset of `fig:trio-eyedrop-dense6` real beads or made by the warp? (Ch. 5 eyedrop section; Appendix A: "it can change the local shape and spacing of features"; each view is part of $G$, its own reference.) |
| R-seed-02 | claim, high | The title says "High-Speed High-Fidelity", but no runtime and no fidelity measure is reported. (Title page.) |
| R-seed-03 | weakness, high | A microscope stopped down to $NA_{view}\approx0.1$, which is the central view alone, has the same resolution and little aberration blur. Is the gain over it only the $N^2$ light? (Ch. 5 setup: "We compare each reconstruction with this conventional image".) |
| R-seed-04 | prior-art, high | Extended-scene (correlating) Shack–Hartmann sensors in solar AO correlate sub-aperture images of the scene itself, and Ng and Hanrahan corrected lens aberrations digitally in light-field photography. What is new? (Ch. 2 opening gap sentence; Ch. 6 §6.2 "fills the gap".) |
| R-seed-05 | weakness, medium | Each view resolves 2.58 µm against 2 µm beads, $N$ times coarser than the objective. Why accept that? (Ch. 3 §3.6.) |
| R-seed-06 | concept, medium | Explain why a tilt over one pupil segment shifts the whole view. (Ch. 4 §4.1.) |
| R-seed-07 | concept, medium | Explain how an array at the pupil still sees aberration that varies across the field. (Ch. 4 §4.1, last paragraph.) |
| R-seed-08 | concept, medium | Explain why the axial range grows by $N^2$ while resolution worsens only by $N$. (Ch. 3 §3.3.) |

Write a Follow-up for each, of your own choosing.

- [ ] **Step 2: Group the raw questions**

Group duplicates and overlaps across all seven files. Each group becomes one Q-entry, numbered from `Q-001` in any order. The numbers never change and are never reused. Each entry takes the sharpest wording as its Question, puts the other wordings under Variants, and lists every raising seat under Seats.

- [ ] **Step 3: Verify every group against the thesis**

Find the trigger in `overleaf/main/*.tex`, or on the PDF page for a figure, and quote it in Trigger. Give each group a verdict:
- **kept**: a real weakness or a fair concept check;
- **misreading**: kept, with a sentence in Text note on what in the text invites it;
- **wrong**: dropped;
- **error**: the thesis itself is wrong. Create an E-entry with the location, the evidence (source path and page) and the suggested correction, and Reported set to the date.

Write one merge-record row per raw ID.

- [ ] **Step 4: Rank by likelihood times damage**

Spec §2:
- **Tier A**: likely, and costly if answered badly.
- **Tier B**: plausible, or likely but easy.
- **Tier C**: unlikely, or a knowledge test.

Order `questions.md` as `## Tier A`, `## Tier B`, `## Tier C`, and set Readiness to `not yet`.

- [ ] **Step 5: Run the checker**

Run: `python scripts/defense-prep/check_dossier.py supporting-material/defense`
Expected: `OK: …`, exit 0, with nothing left unmerged. Pending fields are reported for all three tiers.

- [ ] **Step 6: Report errors and the tier-A list to the author**

If `errors-found.md` has any E-entries, report each now: ID, location and suggested correction. The thesis can still be fixed, and the dossier work edits nothing.

Show the author the tier-A questions in one list and wait for their go-ahead, or their re-ranking, before Task 6.

---

### Task 5: Hard concepts

**Files:**
- Modify: `supporting-material/defense/concepts.md`, and `questions.md` (Concepts fields)

**Interfaces:**
- Consumes: Q-entries of kind `concept` (Task 4).
- Produces: C-entries that Tasks 6 and 7 reference.

- [ ] **Step 1: Write one C-entry per concept**

The concepts are the union of the spec §4 seed list and the panel's concept questions.

Every field ties to the thesis numbering: equation labels, section and figure names. The fields are:
- **Whiteboard**: what to draw first, then the order of the rest.
- **Derivation**: the equations, with their thesis labels.
- **Check yourself**: two or three questions.

Questions lists the Q-entries that rely on the concept. In each of those Q-entries, set Concepts to the C-IDs; this is the only answer field filled in this task.

- [ ] **Step 2: Check every derivation against its source**

Check each against the thesis equations and against `literature/notes/goodman-2017-introduction-to-fourier-optics.md` and `guo-2019-fourier-light-field-microscopy.md`, where the thesis cites them.

Run: `python scripts/defense-prep/check_dossier.py supporting-material/defense`
Expected: `OK: …`, exit 0.

---

### Task 6: Tier-A answers

**Files:**
- Modify: `supporting-material/defense/questions.md` (tier A), `author-tasks.md`, and `errors-found.md` if a new error turns up

**Interfaces:**
- Consumes: Q-, C- and E-entries (Tasks 4 and 5).
- Produces: tier-A entries with no `pending` field, and T-entries.

- [ ] **Step 1: Draft each tier-A answer**

Fill every pending field from the evidence. Start from the thesis, `planning/claim-tracker.md`, `planning/open-questions.md` and `research-context/` (method notes, provenance YAMLs, `physical-system-composition.md`, experiment summaries). Use `literature/notes/` and the local PDFs for prior art.

Where the answer needs evidence that does not exist, create a T-entry with Decision `open` and set Status to `needs-author-evidence`. The spec §5 examples are:
- runtime;
- the central view and the unaligned sum next to $G$ and $I_{\mathrm{rect}}$;
- parameter sensitivity of one scene;
- a failure case;
- reading a prior-art paper that is not local.

- [ ] **Step 2: Check the facts**

For each answer, open every path in Evidence and confirm that each number and claim in the answer appears there. Remove or mark as unverified anything that does not appear.

- [ ] **Step 3: Run the checker**

Run: `python scripts/defense-prep/check_dossier.py supporting-material/defense`
Expected: `OK: …; pending fields: A 0, …`, exit 0.

---

### Task 7: Tier-B and tier-C answers

**Files:**
- Modify: `supporting-material/defense/questions.md` (tiers B and C), `author-tasks.md`

**Interfaces:**
- Consumes: the same inputs as Task 6.
- Produces: a dossier with no `pending` field.

- [ ] **Step 1: Draft and fact-check each answer**

Follow Task 6 Steps 1 and 2. Tier-C answers may be short, but no field is left `pending`.

- [ ] **Step 2: Run the strict check**

Run: `python scripts/defense-prep/check_dossier.py supporting-material/defense --no-pending`
Expected: `OK: …; pending fields: A 0, B 0, C 0`, exit 0.

---

### Task 8: Talk notes, wrap-up and hand-off

**Files:**
- Modify: `supporting-material/defense/talk-notes.md`, `README.md`, `planning/writing-log.md`

- [ ] **Step 1: Fill `talk-notes.md`**

- **First table**: every Q-entry raised by the `audience` seat whose trigger names a slide simplification. Record the slide and the simplification.
- **Second table**: the tier-A and tier-B questions that a backup slide could answer, and what that slide would show. Use only thesis figures or their derivatives, as the talk design requires.

- [ ] **Step 2: Add the counts to the README**

Write the final counts (questions by tier, concepts, tasks, errors) under the panel input record.

- [ ] **Step 3: Log the work**

Add a row to `planning/writing-log.md`. Its next step reads: "Author: read tier A, rewrite the short answers, decide the open author tasks; first mock round."

- [ ] **Step 4: Run the final verification**

Run: `python -m unittest discover -s scripts/defense-prep/tests` and `python scripts/defense-prep/check_dossier.py supporting-material/defense --no-pending`
Expected: all tests pass, and `OK: …` with zero pending fields, exit 0.

- [ ] **Step 5: Hand off to the author**

Report:
- the counts;
- the E-entries, if any;
- the open author tasks, with their effort;
- how to start the first mock round (spec §6).

Do not commit.
