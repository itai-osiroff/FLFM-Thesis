# Defense Preparation Dossier Design

> **Status:** active (approved by the author 2026-12-13, with the interactive-platform addition)
>
> **Reviewed:** 2026-12-13

## Intent

The author will defend the MSc thesis before a committee of Technion professors
with strong backgrounds in imaging optics, microscopy (fluorescence and other),
system design, and the software and algorithms of these fields, computer vision
included (author, 2026-12-13). They will look for the places where the thesis is
weakest, vaguest or hardest to explain, and start there. The members are not
known yet; the defense is one to three months away and held in English
(author, 2026-12-13).

The committee reads the thesis PDF before the defense. At the defense the author
presents the seminar talk (`docs/superpowers/specs/2026-12-06-seminar-talk-design.md`)
and expects to be questioned during it, so the talk will not run as planned
(author, 2026-12-13). That talk was designed for ECE listeners who are not optics
experts, so its simplifications are themselves likely targets.

In the end the author wants to prepare interactively, not from a static
document. An interactive platform will be built around the dossier later; this
design covers the first step, the dossier itself, which is the basis that
platform will run on (author, 2026-12-13).

The dossier gathers those places in one ranked document, with prepared,
evidence-backed answers and a practice routine. It covers two kinds of
material: points that are actually weak (evidence, baselines, claims, prior
art) and concepts that are hard to explain on the spot, even when the thesis has
them right. The aim is that no question at the defense comes as a surprise, and
that every answer is short, honest and grounded.

## Goals, non-goals, anti-goals

Goals:

- Cover the questions this committee is likely to ask, ranked by how likely they
  are and how much a bad answer would cost.
- For each question, give a prepared answer that the evidence in this repository
  supports, and say plainly where the evidence ends.
- Explain every hard concept on three levels, from a one-line version to a full
  derivation, so the author can teach it at a whiteboard.
- Give the author a practice loop (mock rounds) with a clear finish line.

Non-goals:

- Editing the thesis. The dossier is independent of the thesis edits (author,
  2026-12-13); it neither waits for nor drives them. Where a question reveals a
  passage that could be clearer, the entry notes it for information only.
- Building or changing the talk or its slides (the seminar talk has its own
  design). The dossier lists the talk's simplifications that may draw fire and
  the questions that a backup slide could answer; whether to change the talk is
  the author's decision in that design.
- Building the interactive platform. It comes after the dossier and gets its
  own design then; this step only keeps the dossier in a form it can read
  (section 9).
- Running new experiments or reconstructions. Where an answer would need new
  evidence, the dossier writes it up as an optional task for the author.

Anti-goals (a failure even if the document looks complete):

- Answers that claim more than the evidence supports, or that invent numbers
  (runtime, metrics, comparisons) that were never measured.
- Spin. Where the thesis has a real limitation, the prepared answer concedes it
  in one sentence and then says what is true, not how to talk around it.
- A long unranked list that the author never gets through.
- A question list anchored on one reader's blind spots (the reason for the
  panel).
- Answers polished for memorizing word for word; they are scaffolding the author
  rewrites in their own words.

## Constraints

- Evidence rules of `CLAUDE.md` and `AGENTS.md` apply to every answer:
  statements come from the thesis, inspected primary sources, repository notes
  (`literature/notes/`, `research-context/`), or provenance records, with the
  location named. `literature/writing-guidance/deep-research-report-original.md`
  is not a source.
- The `algo` and `algo_sims` repositories are read-only for Claude: nothing is
  run there. Evidence that needs a reconstruction run (runtime, new
  comparisons) can come only from the author.
- A paper's content enters an answer only if it was read in the paper or in a
  repository note on it. A prior-art claim raised by the panel about a paper
  that is not available locally is marked unverified, with a reading task for
  the author.
- The thesis is unpublished. The panel runs as local subagents in this session;
  no thesis text goes to external services. Web searches, if used to locate
  prior art, carry only paper titles or topic words.
- Repository conventions: every Markdown file carries `Status` and `Reviewed`
  headers; substantive work gets a row in `planning/writing-log.md`.
- Language: English, the language of the defense (author, 2026-12-13).

## Approaches

Three were considered (2026-12-13):

1. **Single-pass dossier.** Claude reads the thesis once and writes the ranked
   dossier. Cheap and quick, but the questions lean toward what one reader
   thinks of.
2. **Panel-seeded dossier (chosen by the author).** Independent reviewers, each
   taking one examiner's angle, read the thesis first; their questions are
   merged, verified and ranked before any answer is drafted. Wider coverage,
   less anchored; costs more tokens, and reviewers can be confidently wrong, so
   every question is checked against the text.
3. **Interactive drill tool.** HTML flashcards with self-rating. Good for recall,
   but it is an app on top of the content and goes stale as the thesis changes;
   better as a later derivative of a dossier.

Until the interactive platform exists, practice happens in live mock-defense
sessions with Claude. Approach 3 is not dropped: the interactive platform that
follows the dossier takes its place, built on the dossier rather than instead
of it (author, 2026-12-13).

## Design

### 1. The panel

Each seat is a fresh subagent that receives what the committee will see and
nothing else: no repository, no claim tracker, no notes, and not Claude's own
question list. The panel thus asks what an examiner would ask, and it also
catches passages that are unclear on the page. The PDF is built from a recorded
commit, and the dossier records that commit.

Five seats read the thesis PDF, appendices included (Claude's call):

| Seat | Angle |
| --- | --- |
| Imaging-optics theorist | Fourier optics, aberration theory, wavefront sensing, the approximations (paraxial relations at NA 0.75, square-pupil criteria, tilt-only model) |
| Fluorescence microscopist and system builder | The instrument and its design choices, samples, acquisition, light budget, the conventional-camera comparison, biological relevance |
| Computer-vision examiner | Registration: global then local alignment, the local score, per-pixel argmax without a smoothness term, interpolation, parameters, failure modes |
| Evaluation skeptic | Ground truth, scene selection, per-scene tuning, baselines, visual judgment, what the title and abstract claim against what the results show |
| Prior-art examiner | Whether the gap claimed in Chapter 2 holds: light-field aberration correction, extended-scene wavefront sensing, digital AO, shift-and-add imaging |

A sixth seat, the examiner in the audience, reads the thesis PDF and the talk,
and returns the interruptions an optics expert would make slide by slide,
especially where the talk simplifies for a non-optics audience. No slides exist
yet, so the talk is given to it as the slide outline in the "The talk" section
of the seminar design; once the slides are built, this seat reads them instead
and its pass is rerun (Claude's call).

The members are not known yet. If their names become known, an optional step
gives each seat the relevant papers of the examiner closest to its angle and has
the prior-art seat check the Chapter 2 gap sentence against them. Searching the
web by a member's name needs the author's approval; otherwise the author
supplies the paper list.

Each seat returns questions only, no answers, each with: the question as the
examiner would say it, the trigger (chapter, section, equation or figure, with a
short quote), the kind (weakness, vague or over-strong claim, concept check,
prior art, scope), the seat's severity estimate, and the follow-up it would ask
next. Every seat is asked for both attacks and "explain this at the board"
questions.

Claude's own pre-panel list (from the 2026-12-13 read: visual evaluation and
the three-spot inset, the title's speed and fidelity, the central-view baseline,
novelty against extended-scene wavefront sensing, the 2.58 µm resolution against
2 µm beads, and the hard concepts) joins the merge as a sixth input, after the
panel has run.

### 2. Merge and verification

1. Group duplicate and overlapping questions into one entry, keeping the
   sharpest wording and noting which seats raised it.
2. Check every trigger against the thesis text and quote it.
3. Sort each entry as a real weakness, a misreading (kept: it shows where the
   text invites the wrong reading), wrong (dropped, with the reason recorded),
   or an error in the thesis (a wrong number, a derivation slip, a citation
   that does not support its sentence). Errors go to `errors-found.md` and are
   reported to the author as soon as they are confirmed, since the thesis can
   still be fixed; the dossier work itself edits nothing (Claude's call).
4. Rank the kept entries into three tiers by likelihood times damage:
   - **Tier A:** likely to be asked, and costly if answered badly.
   - **Tier B:** plausible, or likely but easy to answer.
   - **Tier C:** unlikely, or mostly a test of knowledge.

The merge record keeps every raw question with its fate, so nothing is dropped
silently.

### 3. The question entries

Answers are drafted only after verification, from the repository's evidence.
Each entry carries:

- **ID and tier**, and the seats that raised it.
- **The question**, as an examiner would ask it, with common variants.
- **Trigger**: where in the thesis (or on which slide of the talk) it comes
  from, quoted.
- **Why it bites**: what makes it hard.
- **Short answer**: about 30 seconds spoken.
- **Full answer**: the reasoning, with numbers from the thesis where they help.
- **Evidence**: paths to thesis sections, notes, provenance records and papers.
- **Concede or defend**: what to admit plainly, and what can be stood on.
- **Traps**: what not to say (over-claims, numbers that do not exist, wording
  that invites a worse follow-up).
- **Likely follow-ups**: the next one or two questions, each answered briefly.
- **Status**: answerable now; needs evidence from the author (linked to a task);
  or, for information only, a passage that could be clearer.
- **Readiness**: filled in by the author during practice (not yet, shaky,
  solid).

### 4. Hard concepts

A separate section explains each concept the committee may ask the author to
explain at the board. Each concept gets: one sentence; a whiteboard sketch,
described in words with what to draw first; the derivation or equations, tied to
the thesis numbering; common misconceptions; and two or three questions to check
oneself.

Seed list (the panel adds to it): why a tilt over one pupil segment shifts the
whole view (Fourier shift theorem); a view as a small-aperture microscope; why
the axial range grows by $N^2$ while resolution worsens only by $N$; axial
resolution from parallax; incoherent summation of emitters; pupil and image
planes and their conjugates; how an array at the pupil still sees aberration that
varies across the field, and the isoplanatic patch; why averaging aligned views
is light-field refocusing generalized; the relation to the Shack–Hartmann sensor
(used in Chapter 1, retired as the mechanism in Chapter 4); sampling and
$\alpha$; the partial fill of 7.5 lenslets; the local score and its $0.1M$
floor; backward warping and interpolation; why the global stage must come first.

### 5. Tasks for the author

Some answers are stronger with evidence that only the author can produce, or
with a paper only the author can read. These go to a task list, each with: the
question it serves, what to produce, why it helps, rough effort, and whether the
answer stands without it. Examples: runtime of a reconstruction; the central
view alone and the unaligned sum next to $G$ and $I_{\mathrm{rect}}$; the
sensitivity of one scene to its parameters; a case where the method fails;
reading a prior-art paper that is not available locally. All are optional: the
author decides which are worth doing before the defense.

### 6. The preparation loop

1. Read tier A first, then B; skim C.
2. Rewrite every tier-A short answer in the author's own words.
3. Explain each hard concept at a whiteboard without notes.
4. Do the author tasks chosen as worth it.
5. Mock rounds with Claude playing the panel, in two forms:
   - **Questioning rounds**: questions drawn mostly from tier A, each pressed
     with one or two follow-ups.
   - **Interrupted talk**: the author walks through the talk slide by slide and
     Claude interrupts as the committee would, so the author practises
     answering mid-talk and getting back to the thread.

   After each round, Claude logs every question asked, how the answer went
   (solid, shaky, stalled) and what to fix, and the author updates the
   readiness marks.
6. Finish line: every tier-A question solid in two rounds in a row, one full
   interrupted talk that reaches the end, and every concept explained cleanly
   at the board. With the defense one to three months away, the full scope
   (tiers A to C, author tasks, several rounds of each kind) fits.

### 7. Files

All under `supporting-material/defense/` (Claude's call; next to the talk
material, outside `overleaf/`):

| File | Content |
| --- | --- |
| `README.md` | Purpose, how to use the dossier, the preparation loop, the thesis commit the panel read |
| `questions.md` | The ranked question entries, tier A first |
| `concepts.md` | The hard concepts |
| `author-tasks.md` | Evidence and reading tasks for the author |
| `prep-log.md` | One row per mock-round question: date, ID, outcome, note |
| `errors-found.md` | Confirmed errors in the thesis, each with location, evidence and the suggested correction, for the author to act on or not |
| `panel/<seat>.md` | Each seat's raw output, unedited |
| `panel/merge-record.md` | Every raw question and its fate: merged into which entry, kept as misreading, or dropped and why |

`supporting-material/README.md` gets a line for the new folder.

### 8. Upkeep

The thesis may still change before the defense. When it does, the triggers and
quotes of the affected entries are rechecked against the new text, and the
dossier's recorded commit is updated. Answers that depended on changed text are
redrafted. Where a chapter changes substantially (new paragraphs or claims, not
wording), the seats whose angle covers it reread that chapter, so that weak
points in the new text are examined too (Claude's call).

### 9. Ready for the interactive platform

The platform will read the dossier files directly, so the dossier keeps a form a
program can parse without reformatting it (Claude's call):

- Every question, concept and author task has a stable ID (for example `Q-007`,
  `C-005`, `T-003`; no tier in the ID) that never changes or gets reused, even
  when its tier changes or it is dropped.
- Every entry follows one fixed template: one heading per entry, and the same
  field labels in the same order (those of sections 3, 4 and 5). A field with
  nothing to say is written as "none", not left out.
- Fields with a fixed set of values use only those values: tier (A, B, C),
  kind, status, readiness (not yet, shaky, solid), round outcome (solid, shaky,
  stalled).
- Cross-references between files use the IDs: an entry names its author tasks
  and related concepts by ID, and `prep-log.md` is a table keyed by question
  ID.
- Seats are named by the same short keys everywhere (in `panel/` file names,
  the merge record and the entries).

The template itself is written into `README.md`, so the platform has one place
to read the format from. What the platform does and how it is built are decided
in its own design, after the dossier exists.

## Left to the builder

- The exact prompt for each seat, within the angles above.
- How to read the PDF (page chunks) and how to word the requested output format.
- The tie-break rules for tiers, and how many entries end up in each.
- Whether to split `questions.md` by theme if it grows long.
- Whether to use web searches to locate prior art the panel names (titles and
  topic words only).

## Calls Claude made (for the author to check)

- Five thesis seats with the angles above, plus the examiner in the audience
  for the talk.
- The thesis seats read the compiled PDF only, including the appendices; the
  talk seat reads the slide outline until the slides exist.
- Claude's own list joins after the panel, not before.
- Files under `supporting-material/defense/`.
- Mock rounds run live in chat, in two forms; no drill tool.
- Passages that could be clearer are noted for information only, since the
  dossier does not drive thesis edits; confirmed errors are reported at once in
  their own file.
- A chapter that changes substantially is reread by the seats that cover it.
- The dossier stays Markdown, with stable IDs, a fixed template and fixed value
  sets, so the later platform can parse it.
