# Seminar Talk Design

> **Status:** active — approved by the author 2026-12-06; the revision of 2026-12-17 awaits the author's review
>
> **Reviewed:** 2026-12-28 (speech pass over the notes of the whole talk at the author's request, for time, balance, transitions and tone; slides unchanged; see Timing); 2026-12-28 (author: slide 14g moved to backup B12; new display range of the raw frame); 2026-12-28 (author: the "No PSF" column of 7 and 27c now asks where the aberration is found); 2026-12-28 (author: slide 15, defocus, moved to backup B11); 2026-12-28 (author: slide 13 reordered: the wave travels, the lenses cut it into tilts, then the zoom); 2026-12-27 (author: slide 8 redrawn as a normal camera turning into a light field, the factor 1/N on 9a, the price on 7, emitters and sample on 13 and 16; the supervisor has not seen the 1/N yet); 2026-12-27 (decision 3: the wavefront sensor of slide 6 as a closed box); 2026-12-27 (slide 3 moved into slide 29, which is now 29a to 29c; budgets and timing); 2026-12-27 (slides 3, 5, 7, 27 and 29 built and installed as planned with the author; "no active hardware"; 5 more seconds of animation on slide 5); 2026-12-23 (slides 20 and 21 built and installed; author: no formulas on them, "highest cross-correlation" in words, and the results named global average and local average); 2026-12-22 (slide 18 shows the dented wave and the shifted views, and round waves on the validation side; approved by the author); 2026-12-22 (light-path slides 6, 8, 9a and 18 built and installed with the author's edits; 14e split in two, so the real-data slide is now 14g; the view resolution left out of the talk); 2026-12-22 (flow revision, approved by the author: slide 3 after 4, slide 18 after 21, 13c and 26b dropped, slides 20 and 21 split by stage, linking lines, colors; installed in `seminar.pptx`); 2026-12-22 (slides 4, 13, 15 and 16 built; author: depth stays on slide 15, with no slide of its own, which closes TODO 6.4; slide 16 leaves out emitter 2's common offset and stops at "different shifts"); 2026-12-22 (author: views cropped where vignetting shows; 14f and the field of 25a to 25c cropped in PowerPoint, the same at every view or stage); 2026-12-22 (author: slide 9b shows the raw frame of the first gel scene, where the vignetting is less visible; slide 20 will use it too, slide 14f keeps the tissue views); 2026-12-22 (the raw frame of slide 9 built as 9b; author: no "sharpen" in the slide wording, "clear" instead); 2026-12-22 (slides 25 and 26 built, and the line-profile display of 23e redrawn at the author's request); 2026-12-22 (slides 2 and 23 built with their real data; two changes approved by the author the same day: the results slides use a two-part layout in place of the sliding trio, and slides 23 and 25 end on the validation inset); 2026-12-22 (synced with the thesis through `36c225c`: the validation images are thesis figures in Appendix D and the instrument schematic is Figure C.1, so slide 2, B7 and B10 no longer wait on an approval; slide 14 built as a pilot, reviewed by the author the same day and cut to six states, 14a–14f; "shift" replaces "slide" in the wording); 2026-12-17 (deck build: the scaffold was generated in `supporting-material/talks/seminar/`, and `seminar.pptx` became the master the same day; the generator is frozen in `archive/`, the speaker notes live only in the deck, and `export-text.py` writes a text copy for diffs; "Deck format and build" updated); 2026-12-17 (revision for the supervisor's outline feedback at the 2026-12-16 meeting: about 30 minutes live, chosen by the author; a problem statement with real conventional and validation-camera images; a shorter light-field segment on the idealized system with no relays and no resolution ratios; the algorithm in 2–3 slides with animations optional; one results slide per sample, with its line profile where the thesis has one; one "Discussion" slide that does not repeat the talk; one "what's next" slide; parallax still open, TODO 6.4); 2026-12-15 (author edits: abbreviations once defined, formulas that carry the main points, PowerPoint 2019 or newer confirmed); 2026-12-15 (revision for a colleague's four notes: speaker notes read straight through, a simpler pitch for listeners with no background, animations with their time counted, and a PowerPoint deck the supervisor can edit; build approach "generate with animations" chosen by the author; synced with the thesis through `5ecffbe`); 2026-12-15 (parallax folded into slides 11 and 15, no slide of its own; author approved); 2026-12-09 (synced with the thesis commits after `5ed682e`, through `0fa3197`); 2026-12-06

## Intent

A seminar talk that presents the whole thesis: where the problem comes from, how
it is handled today, the microscope we designed, the reconstruction, the
results, and what follows from them.

The audience is ECE graduate students and faculty with almost no background in
microscopy or optics (colleague's note, 2026-12-15). They should leave
understanding two things: why sample-induced aberrations are a hard problem
that existing methods solve only at a cost, and how the FLFM and its two-stage
reconstruction get around that cost. Once these two land, the results need
little explanation. One "Discussion" slide and one "what's next" slide close
the talk (supervisor, 2026-12-16).

The supervisor will view and edit the deck in PowerPoint, and she likes
PowerPoint-style animations: moving images and drawings, and concepts that
change over time or space. She also called a fully animated algorithm
"ambitious" (2026-12-16), so the deck must work without its animations (see
"Deck format and build").

## Goals, non-goals, anti-goals

Goals:

- The problem and "aberrations as shifts" get most of the time; the light-field
  background gets only what that idea needs; the results confirm it.
- One idea the whole room keeps: in an FLFM, an aberration shifts each view, so
  aligning the views and averaging them corrects it.
- Each concept that changes over time or space is shown moving where the build
  allows, and as click builds otherwise.
- Every claim matches the thesis text (Chapters 1–6). The thesis is the
  authority, not the older cheat sheets (see Constraints).

Non-goals:

- Teaching optics beyond what the argument needs (supervisor, 2026-12-16: the
  light field "much shorter than in the thesis"). The relays, the resolution and
  axial-range ratios, the sampling chain, the design table, the derivations and
  the exact local score go to backup slides.
- Showing both gel fields. The gel sample gets one slide with its first field;
  the second field is backup.
- Building the deck. This file is the design; the deck itself is
  `supporting-material/talks/seminar/seminar.pptx` (see "Deck format and
  build").

Anti-goals (a failure even if the slides look good):

- The audience loses the thread in the optics section and never reaches the
  idea of aberrations as shifts.
- The talk overstates: results are "demonstrated" on bead scenes, not "proved";
  no metrics beyond the two line profiles; implications are framed as outlook.
  A simplification may drop detail, but never turns into a false statement.
- Animations for their own sake: an animation that shows no change in the
  physics or the processing is cut.
- The talk reads as a chapter-by-chapter summary of the thesis, or the closing
  slides repeat it (supervisor, 2026-12-16).

## Constraints

- **Length: about 30 minutes live** (supervisor, 2026-12-16; chosen by the
  author, 2026-12-17), in a one-hour slot. Questions come at the end, outside
  that time (author, 2026-12-06). Live time is the speaker notes at an assumed
  calm 140 words per minute, plus the animation and build time, plus about
  5 seconds per slide for changes and pointing. The notes come to about
  2,900 words (about 21 minutes read straight through); see Timing. The author
  calibrates the pace by reading one segment aloud once, and the budgets scale
  with it. This replaces the colleague's 20-minute measure of 2026-12-15.
- **PowerPoint** (colleague's note, 2026-12-15): the deck is a `.pptx` file the
  supervisor can view and edit in PowerPoint. Drawings are native PowerPoint
  shapes where she may want to change them; nothing depends on LaTeX to edit.
- Visuals: only thesis figures or derivatives of them (split into builds,
  redrawn as native shapes, simplified, relabeled, enlarged, animated, or reused
  twice). No new imagery: no shift maps. (One exception, approved by the author
  on 2026-12-27: the schematic stripes of slide 29c.) Text, simple tables and native charts of
  the thesis's own data (the line profiles) are allowed.
- The validation-camera image of the first gel field, on slide 2 at the
  supervisor's request (2026-12-16), is a thesis figure since 2026-12-17:
  `fig:validation-eyedrop-dense6` in Appendix D, from
  `candidate-outputs/figures-source/validation_17_6_dense6_eyedrop/selected/`.
  Appendix D shows the validation image of all four scenes. Say what it says:
  the camera sees the beads from the other side, through the slide but not
  through the gel or tissue, so its image shows the bead layout with little
  aberration; it is a reference, registered to the reconstruction, and the
  method does not use it. Slide 18 introduces the camera.
- The raw frame of the talk is that of the first *gel* scene, the scene of the
  hook and of slide 23 (author, 2026-12-22): the background is dark, so the
  vignetting of the views is hard to notice. It appears on slide 9b and on slide
  20 (the frame cut into $7\times7$ views). It is not a thesis figure: the thesis
  raw frame (`fig:raw-capture`) shows the first tissue scene. Backup B12 (14g until 2026-12-28) keeps
  that tissue capture (panels b and c: the same window in the center view and the
  top view, where the bead clusters appear higher; say only what the caption
  says, not why), because its few clusters can be followed between the views.
  Since 2026-12-28 the raw frame is shown from 200 to 10,000 counts with gamma 0.6
  and no filtering (`tools/raw_frame.py`), so the beads do not clip and the noise
  stays dark. The capture itself is not saturated.
- The thesis is still changing. Slides follow the thesis text as it stands when
  they are built, and every slide is checked against the thesis once more before
  the talk; refer to equations and figures by name or label, since their numbers
  shift.
- Terminology: "axial range" (glossed once as "how deep the focus reaches"), not
  "depth of field", and only in backup and in answers; $N$ is the number of
  views across the pupil ($N=7$).
- Evidence: numbers and claims come from the current thesis text. The two
  speaker cheat sheets in `supporting-material/talks/` predate the current
  notation and numbers; check anything taken from them against the thesis.
- History: only sources already in `overleaf/back/thesis.bib`.
- Results prose rules (memory, `05-results-plan.md`): describe what changes from
  image to image, as a progression; no "what we don't do" statements; no
  acquisition dates; no failure cases.
- Vocabulary: the "global-stage average" ($G$, on slides "after global
  alignment") and the "final locally rectified image" ($I_{\mathrm{rect}}$, on
  slides "final"). The method is not deconvolution or learned reconstruction.
- Say "shift", not "slide", for a view or an image that moves (author,
  2026-12-22): "slide" is confusing in a slide deck. Rows below that still say
  "slide" follow this when they are built.
- Title: the thesis title without "2D" (`c316b3f`): the method is not presented
  as inherently 2D (supervisor, 2026-12-16). The scenes shown are flat, and the
  talk says so as the scope of the demonstration.
- "High-speed" in the thesis title refers to the single capture: no scanning,
  no trial images, no per-region measurements. Since 2026-12-12 Chapter 2 also
  says the single exposure makes an FLFM fast (Wang et al. 2025 recorded 1,000
  volumes per second, with measured PSFs and aberrations listed among their
  limitations); slide 8 may use this. The talk makes no claim about the
  processing time of our method, for which the thesis has no evidence.
- Novelty: slide 27 follows the Chapter 2 gap sentence as it stands when the
  slides are built. Item 6 of `planning/reference-reading-plan.md` cleared
  Kang et al. and Park et al. on 2026-12-13; Lu et al. 2023 and Zhao et al. 2023
  are still open and may add a qualifier. Until then, no slide says "new" or
  "first".
- The defense dossier (`supporting-material/defense/talk-notes.md`) lists the
  talk's simplifications by slide number and the question each may draw.
  Slide numbers in this design stay stable for that reason; merged, moved or
  repurposed slides are listed under "Slide numbering" below, and the dossier
  is synced with this revision separately (TODO 7).

## Approaches

### Order of the talk

- **A. Thesis order** (Chapters 1 → 6). The literature review comes before the
  audience knows what a light field is.
- **B. Problem, today's fixes and their cost, our system, results, what next.**
  Chosen by the author (2026-12-06); the supervisor approved this outline
  (2026-12-16).
- **C. System first, comparisons last.** "Why not adaptive optics?" arises with
  no answer yet.

### How the deck is built (2026-12-15, ordered 2026-12-17)

- **A. Generate the deck with its animations.** Chosen by the author
  (2026-12-15). A script builds the slides, the drawings as native shapes, the
  data images, the line-profile charts and the speaker notes; a second step adds
  the Morph transitions and the click builds. Since the supervisor called full
  animation ambitious, the build is static first: a complete deck whose every
  animated slide also works as a short run of click builds, then the Morph runs
  in the priority order of "Deck format and build".
- **B. Generate a static deck; the author adds the animations by hand.** Simpler
  to build, but the animations take hours of the author's time and are lost at
  every rebuild.
- **C. Assemble by hand in PowerPoint** from a written script and exported
  assets. The most control, the most author time, no rebuild.
- Beamer (the 2026-12-06 decision) is ruled out: the supervisor must edit the
  deck in PowerPoint.

### Flow: each segment answers the question before it (2026-12-22)

Approved by the author. The slide order is that of "The talk"; the slide ids
keep their old numbers, so they no longer always ascend. Installed in
`seminar.pptx` the same day. The supervisor has not yet seen the moves of slides
3 and 18. On 2026-12-27 the author moved slide 3 (scanning is slow) again, into
slide 29: after slide 4 it interrupted the question of how the dents are
corrected, and neither deconvolution nor adaptive optics answers it. The wish
for few captures now comes in on slides 6 and 7.

| Slides | Question | Line that leads on |
|---|---|---|
| 2, 4 | What is wrong, and why? | No single correction fits the whole image. |
| 5, 6, 7 | What do today's methods cost? | Can we get all of this from one capture? |
| 8, 9 | What does a light field record? | What does the dented wave do to these small images? |
| 13 | What does each lens get? | Nearly one tilt. What does a tilt do to its image? |
| 14 | What does a tilt do to a view? | It shifts it, and shifts can be undone, once we know them. |
| 16 | Is one measurement enough for the whole image? | No, the correction must change across the image. |
| 20, 21 | How do we measure the shifts? | First one shift per view, then one per pixel. |
| 18 | What did we build to test it? | Three cameras see the same beads. |
| 23, 25, 26 | Does it work? | The two stages divide the work, and the balance depends on the sample. |

Each idea is explained once: slide 8 shows only where the light goes, and slide
14 shows the blur and the dot; the local stage belongs to slide 21 alone. In the
wave drawings orange means emitter 2, so the normal camera of 14d to 14f is
light gray, like "Conventional" in the results, and the frames of B12 are
neutral. The early slides say "normal camera"; slide 18 introduces the
"conventional camera", the label of the results (author, 2026-12-22).

## Design decisions (assistant's calls, for the author to check)

1. **Plain-language bridges, then the formula.** Two ideas carry the optics,
   each shown moving first: the pupil sorts light by direction (each part of
   the pupil sees the scene from its own angle), and tilting a wave slides the
   image it forms. Where a formula states the point more sharply, it follows
   the motion as its summary (see "Formulas" below); the second idea is the
   Fourier shift theorem, which the ECE room knows. The third bridge of
   2026-12-15, a smaller aperture giving a blurrier image with a deeper focus,
   goes to backup B1 (supervisor, 2026-12-16: no resolution ratios).
2. **Hook image: the problem in real data** (supervisor, 2026-12-16). Slide 2
   shows the conventional panel of `fig:trio-eyedrop-dense6`, where the 2 µm
   beads appear as arcs near the top and short streaks near the bottom, beside
   the validation-camera image of the same field, where the same beads are
   compact. The validation camera looks at the beads from below, without the
   gel in its path (Appendix C), so the pair shows what the sample does to the
   image. Our corrected images are held back until Results, where the
   conventional image returns and fades into them.
3. **The wavefront sensor is a closed box** (author, 2026-12-27; replaces "One
   drawing, two roles"). The adaptive-optics slides show the sensor as a box
   whose screen shows the measured wave, without its small lenses and spots.
   Those showed shifts before "Aberrations as shifts" explains them, and
   raised a question the talk could not yet answer. The small lenses first
   appear on 8c, where they replace the large lens of the normal camera. The
   Shack–Hartmann link stays in an "if asked" note on 6a. The mechanism is
   explained by the piecewise-linear fit of Chapter 4. Every light-path
   drawing on the main slides is the idealized system, with no relays
   (supervisor, 2026-12-16).
4. **A requirements table as the spine.** Built from the Chapter 2 opening (its
   three requirements), shown at the end of the "today's fixes" segment with an
   empty "what we want" row, and filled in for "this work" on the Discussion
   slide, as Section 6.2 does ("Measured by the three requirements of
   Chapter 2"). Filling it in judges the method; it does not retell the talk.
5. **One slide per sample** (supervisor, 2026-12-16). Three samples: the gel
   drop (its first field, `fig:trio-eyedrop-dense6`, with its line profile),
   the first tissue slice (`fig:trio-chicken-sparse`, with its line profile),
   and the second tissue slice (`fig:trio-chicken-dense`, no profile: the
   thesis has none). The second gel field (`fig:trio-eyedrop-dense7`) is
   backup B5. Each results
   slide has two parts (author, 2026-12-22). Part A: the whole field on the
   left and its insets, enlarged, on the right; the stages (conventional,
   after global alignment, final) replace each other in place, one fade per
   click. Part B: the key inset at every stage side by side, with the line
   profile where there is one. Slides 23 and 25 end on the validation-camera
   inset, which shows the same beads (Appendix D). Slide 26 has none: its cyan
   inset holds two beads that the final image merges (Figure D.4, defense
   Q-063). The full trios go to backup.
6. **Section markers, and an optional agenda slide.** Each segment is a
   PowerPoint section, and a small segment name sits in the slide footer. An
   agenda slide (7a) lists the segments still to come; it is built but hidden
   (2026-12-22), since it separates the question of slide 7 from its answer, and the author decides at rehearsal whether to keep it.
7. **PowerPoint, generated, static first** (supersedes Beamer). See "Deck
   format and build" below.
8. **Simplifications are recorded.** Each simplification on a slide keeps its
   precise version in the speaker notes' margin note, a backup slide, or the
   defense dossier, so a question can be answered without contradicting the
   slide.
9. **No summary at the end** (supervisor, 2026-12-16). The talk ends on "what's
   next" and a closing slide with the title and "Questions", not on a take-home
   list.

## Deck format and build

The deck is `supporting-material/talks/seminar/seminar.pptx`. A generator
built its scaffold on 2026-12-17, and from then on the `.pptx` is the master
(see "Handoff rule"). These are the design choices every edit must keep; the
folder's `README.md` gives the editing and round-trip workflow.

- **Format**: a `.pptx` file, 16:9, built as a structured deck: one theme, a
  few named layouts (title, section, content, full-bleed image), one PowerPoint
  section per segment, speaker notes on every slide. Fonts from the safe list
  (for example Cambria headings, Calibri body), so text fits the same on the
  supervisor's machine.
- **Scaffold and text copy**: a pptxgenjs script built the scaffold (every
  slide of this design, with placeholder boxes and draft notes) on 2026-12-17;
  it is frozen in `supporting-material/talks/seminar/archive/` and must not be
  rerun. The speaker notes live only in the deck. `export-text.py` writes
  `seminar-text.md`, a text copy of every slide's title, text, tables and
  notes, so Git diffs show wording and notes changes, and it prints each
  slide's notes word count against the budgets of this design (kept in the
  script).
- **Static first.** The first complete deck has no Morph: every animated slide
  is a short run of click builds (appear, fade) over the same drawings, and the
  speaker notes are written to work with it. The talk can be given from this
  deck, at about the same live time.
- **Animations**, added to the static deck in this order, each kept only once
  it plays correctly:
  1. Slide 14, the core: copies of a bead shift and sum into a streak, then shift
     back and stack into a dot (built 2026-12-22).
  2. Slide 20: two views lift off the frame and shift into register (built
     2026-12-23).
  3. Slide 4: the wavefront dents as it crosses the sample.
  4. The rest, as time allows.

  Two kinds:
  - *Morph*: a concept that changes shape or place (a wavefront bending, views
    sliding into register) is built as a short run of state slides whose
    matching shapes share a name; PowerPoint moves and reshapes them between
    states. A run of state slides counts as one slide of this design (14a, 14b,
    ... are one slide).
  - *Click builds*: appear, fade, wipe, and an occasional motion path, added to
    the slide's animation timeline in PowerPoint.
  Keep the vocabulary small and consistent: Morph for change, fade for
  revealing, wipe for drawing a curve or a profile. No spinning, bouncing or
  flying-in text.
- **Drawings**: the schematics (light paths, wavefronts, lenslets, views) are
  redrawn as native PowerPoint shapes from the thesis TikZ figures, so they
  animate and the supervisor can edit them.
- **Data**: images from the selected generation of each thesis figure (the
  trio panels and insets in `candidate-outputs/figures-source/*/generations/*/assets/`,
  the raw frame, the alignment-evolution panels) and the validation-camera
  panel of slide 2 (`validation_17_6_dense6_eyedrop/selected/assets/`), each
  recorded with its source path and hash in a manifest beside the deck.
  The line profiles become native PowerPoint line charts from the CSVs in
  `overleaf/figures/ch05/`.
- **Equations**: the few formulas of "Formulas" below, written as native
  PowerPoint equations so the supervisor can edit them; a term may be
  highlighted in a build as the speaker points to it. Derivations go to backup.
- **Morph needs PowerPoint 2019 or Microsoft 365**; the supervisor's PowerPoint
  is 2019 or newer (author, 2026-12-15).
- **Handoff rule** (in force from 2026-12-17): the `.pptx` became the master
  as soon as the scaffold was built, before the deck went to the supervisor,
  so that her edits and the author's are never overwritten. The generator is
  frozen in `archive/`. All later changes are made in the deck, in PowerPoint
  or by editing its XML in place; one person edits at a time, and two diverged
  copies are never merged.
- **Checks**: open and render every slide in PowerPoint (installed on the
  author's machine) to confirm that it opens without a repair prompt and that
  the Morph runs and builds play in order; count the notes against the budgets
  with `export-text.py`; time one rehearsal.

## Depth rules

- Pitch for no background: every new term gets a plain sentence and, where
  possible, a picture the first time it appears (fluorescence, aperture,
  pupil, wavefront, aberration, view, $N$).
- **Abbreviations once defined** (author, 2026-12-15): a term is spelled out
  and shown the first time, and from then on the talk uses its abbreviation.
  Each must be defined before its first use:

  | Term | Defined on | How it is shown |
  |---|---|---|
  | point spread function (PSF) | 2, named on 5 | The beads of slide 2 are points; their blurred image is the PSF, drawn as a sharp point turning into a blur on slide 5 |
  | adaptive optics (AO) | 6 | The deformable mirror flattening the wave |
  | light-field microscope (LFM) | 8 | Many small lenses in place of one large lens |
  | Fourier light-field microscope (FLFM) | 9 | The lens array in the aperture, one view per lens |

  "Numerical aperture" is not needed on the main slides; backup B1 defines it.
  "Isoplanatic patch" stays off the slides; say "the region over which one
  correction holds" (slide 6).
- Numbers: on the main slides only $N=7$, the 2 µm beads, about 550 µm of
  field, and the two profile dips. The view resolution is left out (author,
  2026-12-22: 2.58 µm is the optical limit, while the pixels sample at about
  4 µm; if asked, defense Q-025). One ratio: each view has $1/N$ of the
  resolution (9a; author, 2026-12-27, which departs from the supervisor's "no
  resolution ratios" of 2026-12-16 and needs her agreement). The $N^2$-fold axial
  range stays in backup B1. Everything else goes to backup.

### Formulas

Formulas appear where they state one of the main points more sharply than
words (author, 2026-12-15); the supervisor makes the final call on each. Each
follows the animation it summarizes, one formula per slide, in the thesis's
notation, and none needs a derivation on the slide.

| Slide | Formula | The point it carries | Source |
|---|---|---|---|
| 14 | $f(x-a)\ \longleftrightarrow\ e^{-i2\pi ua}\,F(u)$ | A tilt (linear phase) in the pupil is a shift of the image: the core of "aberrations as shifts" | Fourier shift theorem; Section 4.1 in words |
| B11 (backup) | phase $\propto r^2\ \Rightarrow$ slope $\propto r$ | Defocus shifts each view in proportion to its position, so one number (the depth) sets all the shifts | Section 4.1 in words |

Not on the main slides: the cross-correlation and the final average of slides 20
and 21 (author, 2026-12-23: they add little and raise questions about symbols;
the slides say "highest cross-correlation" and "only shifts and averages"
instead), the resolution and axial-range formulas of
`eq:conventional` and `eq:factors-of-n` (backup B1, moved from slide 10 on
2026-12-17), the local score (backup B4) and the axial resolution (backup B1).
A formula for the conventional image as a sum of shifted copies is left out:
the thesis states that point only in words (Section 4.1).

- Each segment ends on one sentence that the next segment picks up.

## The talk

Columns: the slide's message and what the speaker says (the notes are written
from it), the visual with its animation, the notes budget in words, and the
animation or build time in seconds (the time the room watches motion or a
build). Live time per slide is about the words at 140 per minute plus the
animation time plus 5 seconds.

### 1. The problem (320 words)

| # | Slide message | Visual and animation | Words | Anim (s) |
|---|---|---|---|---|
| 1 | Title. | Title layout | 40 | 0 |
| 2 | These are 2 µm beads, seen through a drop of gel. On the left, a normal camera looking through the gel: near the top they are wide arcs, near the bottom short streaks, so the blur changes across the image. On the right, the same beads seen from below, without the gel in the way: compact spots. The difference is what the sample does to the light. | **Built 2026-12-22.** Conventional panel of `fig:trio-eyedrop-dense6` and the validation panel of `fig:validation-eyedrop-dense6`, each with two zooms (decision 2). Click 1: the arcs; click 2: the streaks; click 3: the validation camera, with the same two zooms. The arcs are taken just above the middle, since those at the very top are too faint; all four zooms are brightened equally (gamma 0.6). | 140 | 15 |
| 4 | The sample bends the light, and differently in each place. Light leaves an emitter as a smooth spherical wave; inside the sample the wave gets dented. A second emitter, elsewhere, gets different dents, which is why the blur on slide 2 changes. | **Built 2026-12-22** as a run, 4a to 4c, from `fig:aberration-segments` without lenslets or fit. 4a: one emitter, smooth round rings. 4b (Morph; its title names the aberration): the wave travels out through the sample and leaves it dented, beside the dashed wave without the sample. 4c: a second emitter with its own dents, the first one dimmed. The dents are those of slides 13, 14 and 16. | 140 | 20 |

### 2. How it is corrected today (380 words, plus 30 for the optional agenda)

| # | Slide message | Visual and animation | Words | Anim (s) |
|---|---|---|---|---|
| 5 | Deconvolution: the image of a single point, its point spread function (PSF), describes the blur; if you know the PSF exactly, software can undo the blur. But you must know it, and when it changes across the image you need a PSF for every region. | **Built 2026-12-27**, two states. 5a: a point, its image (since 2026-12-27 a computed blur, the shape of emitter 1 on slide 8), named the PSF; click: the arrow back, software undoes the blur if the PSF is known. 5b: the conventional gel image of slide 2; click: an arc here, a streak there; click: a grid with a "?" in every region. The grid is schematic, since the true size of a region is not known. | 130 | 15 |
| 6 | Adaptive optics (AO) measures the dented wave and flattens it with a mirror that changes shape. It works well, but it needs extra hardware, and one correction holds only in one region, so a large field needs many. | **Built 2026-12-22** as a run. 6a: emitter 1's dented wave reflects off a flat mirror into the wavefront sensor (since 2026-12-27 a closed box that shows the measured wave, decision 3), and its image is blurred. 6b (Morph): the mirror takes the shape of the wave, the wave leaves flat, the image is clear. 6c: emitter 2's wave on the same mirror stays dented and its image blurred, which replaces the planned map with one region lit. The images are drawings; the blurs on 6a and 6c are computed from the waves (`tools/blur.py`, 2026-12-27), so the blur of 6a fades into the clear dot of 6b while the mirror bends. The beam splitter to the imaging camera and emitter 2's common tilt are left out; the notes say so. | 150 | 25 |
| 7 | What we want: one capture, the aberration found from that capture itself, no active hardware, and a correction that changes across the image. Ends on: can one capture give us that? | **Built 2026-12-27.** Requirements table, one row per click: deconvolution, adaptive optics, then "What we want" with four empty circles (decision 4). "No active hardware" replaces "no extra hardware", since the FLFM has a lens array of its own. The last column says in words why the other two fall short ("needs a PSF per region", "one region at a time"), because both can be repeated region by region. Since 2026-12-27 (author) a last click adds a line under the table, "The price, with a light field: coarser resolution", in the words of 27c. Since 2026-12-28 (author, after the supervisor objected that adaptive optics does measure the PSF) the column "No PSF" is "Aberration found from the capture itself", with "needs a known PSF" and "measured separately" in place of the marks: a measured wave gives the PSF, so the old column was wrong about adaptive optics, and it could be turned on our own shifts too (defense Q-042). It follows the opening of Chapter 2, where the methods "differ in where they learn the aberration". Blind deconvolution, which estimates the PSF from the image, is in an "if asked" note. | 100 | 10 |
| 7a | Optional agenda: the segments still to come (decision 6). | Text | 30 | 0 |

### 3. Light fields (315 words)

The idealized system only: no relays (supervisor, 2026-12-16). Her "no
resolution ratios" of the same day is relaxed for one factor, $1/N$ on 9a
(author, 2026-12-27).

| # | Slide message | Visual and animation | Words | Anim (s) |
|---|---|---|---|---|
| 8 | From a normal camera to a light field. A normal camera on the microscope: one large lens, one image, and every emitter arrives with its own dents and gets its own blur. Replace the large lens by many small ones, and each forms its own image of the whole scene, in one exposure: a light-field microscope (LFM). We use the Fourier light-field microscope (FLFM, next slide), which is simpler to build. | **Redrawn 2026-12-27** as a run (author: the divided aperture and the landing pieces of 2026-12-22 did not help the audience; the drawing of 9a does, with several emitters, since the effect varies across the field). 8a: sample, objective, large lens; emitter 1 and its blurred image. 8b (Morph): three emitters, three waves, three blurs in one image. 8c (Morph): the large lens is gone and the image moves aside; click: the small lenses drop in; click: the views, one by one. In each view the emitters are shifted by the slopes of their own waves; the notes point at this, and slides 13 to 16 explain it. The blurs are computed (`tools/blur.py`). | 145 | 15 |
| 9 | The FLFM: $N$ small lenses across the aperture, one view per lens. Each view is the whole scene from its own angle, like two eyes, at $1/N$ of the resolution, since its lens gets $1/N$ of the aperture; that is the price. Then the real raw frame of our microscope. | `fig:flfm-path`, redrawn. **9a redrawn 2026-12-27**, continuing 8c by Morph: the sample clears, the waves flatten and the views agree, so that this slide shows the resolution only and the dents return on 13 (author, 2026-12-27). Click: the lenses are counted, 1 to 7, $N=7$; click: one view enlarged; click: the same clear scene in a normal camera, at the same size, its points seven times narrower. **9b built 2026-12-22**: the raw frame of the first gel scene (`fig:trio-eyedrop-dense6`), exported from the capture; click: the 7 × 7 grid; click: the center view, enlarged. | 170 | 25 |

### 4. Aberrations as shifts (450 words)

| # | Slide message | Visual and animation | Words | Anim (s) |
|---|---|---|---|---|
| 13 | Follow one emitter's dented wave to the lenses. They cut it into pieces, and each piece is close to a straight tilt. Then zoom in on one lens. | **Reordered 2026-12-28 (author)** as a run of three states, with the sample, its emitter and the objective on the left (since 2026-12-27). 13a: the wave has left the objective. 13b (Morph): it has reached the seven lenses, cut into seven pieces; click: seven straight tilts, one per lens, in a column of their own between the wave and the lenses (author: on the wave they could not be told from it); click: a frame around lens 7. 13c (Morph): the frame grows until that lens and its piece have the size and place they have on 14a, and the slide asks what a tilt does to the image. 14a follows by Morph (it was a fade): the piece turns flat, 14b tilts it again, and 14c goes back to all seven lenses. The wave is now that of slide 14 at the same depth (before: 1.6 times deeper), so that both show one wave. Lens 7 is enlarged because its piece is clearly curved and clearly tilted (author: that of lens 5 was too straight to show the approximation); on 13c the straight tilt stands beside the piece, and a dashed copy lies over it. 14a and 14b were redrawn for lens 7, so the bead of 14b now shifts up, as in the last view of 14c. This replaces the version of 2026-12-22, which enlarged one piece before showing the seven tilts. | 130 | 10 |
| 14 | Tilting a wave shifts the image it forms, so each view shifts by its own amount. A normal camera adds these shifted copies, and they blur into a streak, like those near the bottom of slide 2; the light field keeps them apart, so we shift them back and average them into a dot. The proof on real data waits for 20b. | The core animation, built 2026-12-22 as a run of seven states, six since 2026-12-28 (the author kept the streak and the theorem's place, and asked for a shorter run). 14a: one lens, a flat piece of the wave, the bead centered. 14b: the piece tilts and the bead shifts by $a$; one click brings in the shift theorem (Formulas) and its two captions. 14c: seven lenses, seven tilts, seven shifts; the wave travels in from the left (blue), and its local tilts stand apart from it, in front of the lenses (green, against a dashed flat-wave line), so that the fit never covers the wave. 14d: the copies fly out and sum into a streak (normal camera). 14e: each view shifts back digitally (the word is in the title since 2026-12-28). 14f: the aligned copies fly out and stack into a dot (light field), beside the streak (split from 14e on 2026-12-22, since both at once were hard to follow). The former 14g (two real views under tissue) is now backup B12. The drawing is one column of the $7\times7$ views, so its shifts are vertical and the sum is a streak; an arc would need the full grid. Each shift equals the mean slope of the drawn wave over its lens. | 230 | 50 |
| 16 | Different emitters, different shifts: the correction must change across the image. | **Built 2026-12-22**, since 2026-12-27 with the sample, both emitters and the objective beside each wave, one slide. The column of 14c for emitter 1; click: the same column for emitter 2, in orange, with its own wave, tilts and bead positions. Three choices: emitter 2 is off the axis, which adds one common shift to all its views, and this is left out of the drawing and said in the notes (author); no shift arrows, since the arrows of 14e mean "shift back"; and emitter 2 has a wave of its own, since that of `fig:aberration-segments` (b) gives nearly the shifts of defocus. The slide stops at "different shifts" (author): slide 21 says why one shift per view is not enough. | 90 | 5 |

### 5. Reconstruction (330 words)

| # | Slide message | Visual and animation | Words | Anim (s) |
|---|---|---|---|---|
| 20 | First, one shift per view. We measure the shifts from the views themselves, in two steps. Shift each view as a whole to match the center view, by the highest cross-correlation, and average them: the global average. Each shift is measured, whatever its cause. | **Built 2026-12-23**, four states, first gel scene (dense6). 20a: the raw frame of 9b; click: the center view (blue) and an edge view, column 1, row 6 (orange), light up. 20b (Morph): the two grow and overlap. 20c (Morph): the edge view shifts as a whole and matching beads turn white; click: "Best shift: highest cross-correlation". 20d: the average of the 49 views without aligning; click: it gathers into the global average in four steps (a quarter, half, three quarters and all of each shift). No formula and no method diagram here (the diagram is 21c). | 150 | 30 |
| 21 | One shift per view is not enough: within one view, two regions need opposite corrections. So every pixel of every view gets its own shift, by the highest cross-correlation with the global average in a small window, and we average again: the local average, our final image. | **Built 2026-12-23**, three states, the same edge view. 21a: the view after its global shift over the global average, with two regions enlarged; click: arrows, right in one and left in the other. 21b: every pixel moves along its own saved shift, in 14 quick steps, and ends on the locally rectified view (no single shift per region lands on it). 21c: the whole method, one shift per view and one per pixel, each followed by an average; last line "Only shifts and averages: no deconvolution, nothing to invert" (until 2026-12-28 "no PSF", changed with the column of 7 and 27c). The final image itself waits for slide 23. | 180 | 45 |

### 6. Our instrument (140 words)

| # | Slide message | Visual and animation | Words | Anim (s) |
|---|---|---|---|---|
| 18 | That is the method; to test it, we built this microscope: $7\times7$ views over about 550 µm of the sample. Seven views balance a finer reading of the dents against blurrier views. Two more cameras see the same beads: a flip mirror sends the light to a conventional camera, and a camera on the other side of the sample, the validation camera of slide 2, sees them without the sample in the way. | **Built 2026-12-22** as a run: `fig:flfm-full-path`, simplified to the idealized path with no relays. 18a: the path, with the light of one bead only (author: the subject here is the architecture, not the image); clicks: the two numbers. The wave is dented after the sample and the bead shifts from view to view, as on 14c, without the local tilts (added the same day, since centered beads contradicted slide 14). 18b (Morph): the flip mirror turns and the dented wave goes to the conventional camera, where it lands as a smear. 18c: the validation camera, left of the sample as in Figure C.1, with round waves and a sharp point. The flip mirror is drawn between the objective and the small lenses; in the instrument it sits after the Fourier lens (notes). | 140 | 15 |

### 7. Results: one slide per sample (460 words)

| # | Slide message | Visual and animation | Words | Anim (s) |
|---|---|---|---|---|
| 23 | Gel drop: global alignment does most of the work. The drop covers the beads, so the dents change gradually across the image. The image of slide 2 returns, and the arcs collapse into spots; in the orange inset one long patch becomes three spots. Along the line through two beads, local refinement deepens the gap: the dip falls from about 0.72 to 0.60 and 0.45. | **Built 2026-12-22** as a run, 23a to 23e. 23a to 23c: the whole field with its orange and cyan insets, conventional, after global alignment, final, fading in place. 23d: the orange inset at the three stages, then (click) the validation camera. 23e: the cyan inset with the profile segment; click: the native chart from `profile-eyedrop-dense6.csv` wipes in, a dot on each curve at its dip, then the three dip values fade in above the chart in the colors of the curves (no legend); click: the validation camera (absorbs slide 24). The orange insets are brightened, global and final by the same factor. | 190 | 35 |
| 25 | First tissue slice: local refinement matters more. A slice of chicken breast on its own bead slide; the tissue is uneven throughout, so the dents change from bead to bead. The notes of 25a say that the tissue spreads each bead into a wide, grainy patch, which can hide more than one bead. This is the capture of the two views on backup B12. Global alignment gives most beads a compact core inside a faint halo; local refinement splits an elongated patch into two cores: one broad hump becomes two peaks, and the dip deepens from about 0.74 to 0.58. | **Built 2026-12-22** as a run, 25a to 25d. 25a to 25c: the field, cropped to its lower part (rows 62 to 216 of 217, the top is nearly empty), with the cyan inset first and then the orange, at the three stages. 25d: the cyan inset with the profile segment, the native chart from `profile-chicken-sparse.csv` in the display of 23e ("one hump" in place of a value for the conventional image), then (click) the validation camera. | 170 | 35 |
| 26 | Second tissue slice: the two stages divide the work differently. Global alignment already clears up a bright cluster, but leaves the isolated beads above it diffuse; local refinement gives them clear, compact centers. | **Built 2026-12-22** as a run, 26a, 26c and 26d (26b, the global stage, dropped on 2026-12-22: 26d shows it). 26a and 26c: the whole field with the bright cluster (a new crop, white frame) and the orange inset, conventional and final. 26d: both crops at the three stages, one row each, so the cluster changes at the global stage and the single bead at the local one. No profile and no validation image (decision 5). | 100 | 15 |

### 8. Discussion and what's next (430 words)

| # | Slide message | Visual and animation | Words | Anim (s) |
|---|---|---|---|---|
| 27 | **Discussion.** How much of the dent the field shares sets the balance between the stages: light from two nearby emitters crosses nearly the same part of a distant layer but different parts of a near one. The gel dents mostly at its smooth surface, far above the beads; the tissue lies right on them. Against the requirements: one capture, the aberration found from that capture itself, no active hardware, a correction that changes across the image. The price is resolution, since each view is blurrier than the full image; and the method corrects shifts, on scenes that were flat here. The notes give the gel and tissue explanation as an expectation, as Section 6.1 does, and rest it on smooth against uneven rather than on distance alone (defense Q-010). | **Built 2026-12-27**, three states. 27a, the gel: light from two nearby emitters crosses nearly the same part of one smooth surface, and the two waves are nearly alike. 27b, the tissue (Morph): the two bars that mark the crossed parts move close to the emitters and separate, and the waves differ. 27c: the table of slide 7 returns, "What we want" becomes "This work", and the circles turn into checks from left to right; click: the price and the limits. Absorbs slide 28. | 210 | 25 |
| 29 | What's next. First 3D: today a normal microscope scans a sample plane by plane, which is slow and exposes it to more light; one light-field capture covers a range of depths, first as an all-in-focus image, then as a true 3D reconstruction from a corrected focal stack. Then structured illumination, to cut thin sections and to make realistic samples easier to align, at about nine captures instead of one. | **Built 2026-12-27**, three states; it absorbs slide 3. 29a: a sample with seven planes across its depth; one click scans it, and each plane adds an image and one unit of light on the sample. 29b: the same sample in the same place, one capture; clicks: all planes light up with one unit of light, the all-in-focus image, every plane in 3D. 29c: stripes cut a dense shape into separate pieces; click: the price. The number seven is only an example. The stripes are a new drawing, approved by the author; `fig:axial-parallax` is not used here. | 200 | 25 |
| 31 | Closing: the title and "Questions". No summary (decision 9). | Title layout | 20 | 0 |

### Slide numbering

Numbers stay as in the 2026-12-06 design, so the defense dossier's references
hold. Changes:

- Slide 10 removed (2026-12-17, supervisor's "no resolution ratios"); its
  parallax sentence moved to slide 9, its formula and the cone Morph to backup
  B1. (Slide 11 was merged into it on 2026-12-15.)
- Slide 12 removed (2026-12-15, author); its parallax figure is in backup B1.
- Slide 17 (earlier work on splitting the pupil) moved to backup B8 (2026-12-15).
- Slide 19 (the comparison camera) merged into slide 18 (2026-12-15); slide 18
  now also shows the validation camera (2026-12-17).
- Slides 21–22 are one slide, 21 (2026-12-15).
- Slide 24 (the gel line profile) merged into slide 23 (2026-12-17).
- Slide 26 repurposed (2026-12-17): it was the four-scene summary, it is now
  the second tissue slice.
- Slide 28 (back to the table) merged into slide 27, now titled "Discussion"
  (2026-12-17).
- Slide 29 is now core, no longer flexible (2026-12-17).
- Slide 30 (where this could lead) moved to backup B9 (2026-12-17).
- Slide 31 repurposed (2026-12-17): it was the take-home summary, it is now the
  closing slide with no summary.
- Slide 15 (defocus) moved to backup B11 (author, 2026-12-28, for brevity): the method measures every shift, whatever its cause, so the talk does not need the one case that can be calculated. Slide 16 now says that the shifts must be measured, 20d no longer compares with refocusing, and 29b says in one sentence why depth shifts the views.
- Slide 14g (two real views under tissue) moved to backup B12 (author, 2026-12-28): so far the audience has seen only drawings and sharp gel beads, and may not recognize the wide patches as beads; one patch is two beads, which is the result of 25c; and 20b shows the same shift with gel beads. The notes of 20b now say that this is the shift of the drawings, in real data.
- Slide 7a is optional, and hidden in the deck (2026-12-22).
- Slide 3 is now part of slide 29 (author, 2026-12-27); its number stays unused.
- The order no longer follows the numbers (2026-12-22): slide 18 comes after 21. State 26b is dropped; 13c was dropped too, and since 2026-12-28 the name stands for the zoom on one lens.

### Backup slides

- B1. Splitting the aperture and depth from parallax: the numerical aperture as
  the cone of angles the objective accepts; each view gets $1/N$ of it, so it is
  $N$ times blurrier and its focus reaches $N^2$ times deeper ($\Delta
  x=\lambda/2NA$, $\mathrm{Range}_z=\lambda/2NA^2$, `eq:factors-of-n`), with the
  cone Morph of the former slide 10; `fig:axial-parallax`, the axial resolution
  ($N$ times coarser), and the ideal $7\times7$ numbers (axial range about
  22.4 µm, planes about 3.2 µm apart, about $N$ depth planes per capture).
- B11 (after B1 in the deck). Defocus, the former slide 15, two states, B11a and B11b, for questions on defocus or depth. **Built 2026-12-22** as a run, now B11a and B11b, in the column of 14c with the emitter, its focal plane and the objective on the left. B11a: in focus, a flat wave, all beads centered. B11b (Morph): the emitter moves away from the objective, the wave bows, the center bead stays and the others shift toward the middle row, in proportion to the distance of their lens from the center (the direction agrees with `fig:axial-parallax`, with each view inverted as on slide 14); click: phase $\propto r^2 \Rightarrow$ slope $\propto r$ (Formulas). Depth has no slide of its own (author, 2026-12-22; closes TODO 6.4).
- B12 (after B11 in the deck). The shifts in tissue, the former slide 14g: `fig:raw-capture` (b, c) side by side, then flickering in place against a fixed crosshair.
- B2. Field of view and sampling: $\alpha$, and the pixel count alone bounds the field (`eq:fov-pixels`), with the idealized-path limits that the relays remove.
- B3. Design table (Appendix C), including the as-built axial numbers.
- B4. The global cross-correlation, the local score and the settings (Chapter 4, Appendix A).
- B5. `fig:trio-eyedrop-dense7`, the second gel field, full size.
- B6. Assumptions of the method: corresponding structure visible in enough views, shifts within the search bounds, a suitable central reference.
- B7. The full optical path with the relays and all three cameras, the validation camera included (`fig:app-system`, Figure C.1).
- B8. Earlier work on splitting the pupil (Ji et al. 2010; Scrimgeour and Curtis 2012) and digital correction in a scanning light-field microscope (Wu et al. 2021), against the single exposure of the FLFM.
- B9. Where this could lead (author, 2026-12-06), as vision, not result: recovering neuronal activity in vivo and in real time, building on fast single-exposure light fields; more ambitiously, non-invasive high-resolution imaging. Structured illumination gives up the single exposure, which pulls against "real time"; the speaker says so first.
- B10. The validation-camera image of the first tissue slice (`fig:validation-chicken-sparse`, Appendix D), for the question "how do you know the beads are real?": where the final image shows the two cores of the line profile, the validation image shows two beads.
- Further backup slides for the defense questions, as listed in `supporting-material/defense/talk-notes.md`.

## Timing

| Segment | Notes (words) | Notes (min) | Animation (min) | Slide changes (min) | Live (min) |
|---|---|---|---|---|---|
| 1. The problem | 320 | 2.3 | 0.6 | 0.25 | 3.1 |
| 2. How it is corrected today | 380 | 2.7 | 0.8 | 0.25 | 3.8 |
| 3. Light fields | 315 | 2.25 | 0.7 | 0.15 | 3.1 |
| 4. Aberrations as shifts | 450 | 3.2 | 1.1 | 0.25 | 4.5 |
| 5. Reconstruction | 330 | 2.4 | 1.25 | 0.15 | 3.8 |
| 6. Our instrument | 140 | 1.0 | 0.25 | 0.1 | 1.3 |
| 7. Results | 460 | 3.3 | 1.4 | 0.25 | 5.0 |
| 8. Discussion and what's next | 430 | 3.1 | 0.8 | 0.25 | 4.2 |
| **Core** | **2,825** | **20.2** | **7.0** | **1.7** | **about 28.9** |
| Optional agenda (7a) | 30 | 0.2 | 0 | 0.1 | 0.3 |
| **All** | **2,855** | **20.4** | **7.0** | **1.8** | **about 29.2** |

The notes as of the speech pass of 2026-12-28 hold about 2,740 words: about 28 minutes live at 140 words per minute and about 31.5 at 120. Slide 20 is 26 words over its row and slide 21 is 32 under, so the segment holds. The first slide of each segment carries a "[Clock: ...]" line with the time to expect there, and 25d and 29a carry the cuts for a late talk.

The talk runs about 29 minutes live, the supervisor's target, with the
remainder of the one-hour slot for questions. The animation column includes
about 10 seconds for each formula build. In the static-first deck the same
time goes to click builds and pointing, so the total holds within a minute or
so. Compared with the 2026-12-15 design, the light-field segment is about
1.3 minutes shorter, and the time went to the problem, aberrations as shifts,
reconstruction and a third results slide. To shorten: drop slide 7a, cut
the scan (29a) to one sentence on 29b, and drop the profile build of slide 25.
To lengthen, if the rehearsal runs short: bring backup B1's depth-from-parallax
part forward, or B11 (defocus) back between 14 and 16 (about 1.2 minutes).

## Left to the builder

- Palette, motif and the exact look of the layouts (no accent bars under titles
  or along edges).
- Exact slide titles (each states its message; slide 27 is titled
  "Discussion") and the full speaker notes, within the word budgets above.
- The geometry of each redrawn figure and how each Morph run is split into
  states, within the derivatives listed above.
- Citations on slides: short form (author, year) in a footer line.
