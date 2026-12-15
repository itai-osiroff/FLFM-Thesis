# Seminar Talk Design

> **Status:** active — approved by the author 2026-12-06; the revision of 2026-12-15 awaits the author's review
>
> **Reviewed:** 2026-12-15 (author edits: abbreviations once defined, formulas that carry the main points, PowerPoint 2019 or newer confirmed); 2026-12-15 (revision for a colleague's four notes: about 20 minutes of speaker notes read straight through, a simpler pitch for listeners with no background, animations with their time counted, and a PowerPoint deck the supervisor can edit; build approach "generate with animations" chosen by the author; synced with the thesis through `5ecffbe`); 2026-12-15 (parallax folded into slides 11 and 15, no slide of its own; author approved); 2026-12-09 (synced with the thesis commits after `5ed682e`, through `0fa3197`); 2026-12-06

## Intent

A seminar talk that presents the whole thesis: where the problem comes from, how
it is handled today, the microscope we designed, the reconstruction, the
results, and what follows from them.

The audience is ECE graduate students and faculty with almost no background in
microscopy or optics (colleague's note, 2026-12-15). They should leave
understanding two things: why sample-induced aberrations are a hard problem
that existing methods solve only at a cost, and how the FLFM and its two-stage
reconstruction get around that cost. Once these two land, the results need
little explanation. Implications and future work close the talk if time allows.

The supervisor will view and edit the deck in PowerPoint, and she likes
PowerPoint-style animations: moving images and drawings, and concepts that
change over time or space.

## Goals, non-goals, anti-goals

Goals:

- The motivation and the system get most of the time; the results confirm them.
- One idea the whole room keeps: in an FLFM, an aberration shifts each view, so
  aligning the views and averaging them corrects it.
- Each concept that changes over time or space is shown moving, not described.
- Every claim matches the thesis text (Chapters 1–6). The thesis is the
  authority, not the older cheat sheets (see Constraints).

Non-goals:

- Teaching optics beyond what the argument needs. Equations, derivations, the
  sampling chain, the design table and the exact local score go to backup slides.
- Showing all four scenes at full size. Two get full treatment; two are a
  summary or backup.
- Building the deck. This file is the design; the build comes later, from a
  separate plan.

Anti-goals (a failure even if the slides look good):

- The audience loses the thread in the optics section and never reaches the
  idea of aberrations as shifts.
- The talk overstates: results are "demonstrated" on bead scenes, not "proved";
  no metrics beyond the two line profiles; implications are framed as outlook.
  A simplification may drop detail, but never turns into a false statement.
- Animations for their own sake: an animation that shows no change in the
  physics or the processing is cut.
- The talk reads as a chapter-by-chapter summary of the thesis.

## Constraints

- **Length, measured by the speaker notes** (colleague's note, 2026-12-15): the
  notes, read straight through without stopping, take about 20 minutes. At an
  assumed calm reading pace of 140 words per minute that is about 2,800 words in
  all, of which about 2,500 are the core and about 200 the flexible slides. The
  author calibrates the pace by reading one segment aloud once, and the budgets
  scale with it.
- **Live time** is the notes plus overhead: the animations (about 7 minutes in
  all, see Timing) and slide changes and pointing (about 5 seconds per slide).
  The core then runs about 27 minutes live, inside the 30–40 minute slot,
  with the flexible slides and mid-talk questions taking the rest. Questions come
  at the end, outside that time (author, 2026-12-06).
- **PowerPoint** (colleague's note, 2026-12-15): the deck is a `.pptx` file the
  supervisor can view and edit in PowerPoint. Drawings are native PowerPoint
  shapes where she may want to change them; nothing depends on LaTeX to edit.
- Visuals: only thesis figures or derivatives of them (split into builds,
  redrawn as native shapes, simplified, relabeled, enlarged, animated, or reused
  twice). No new imagery: no shift maps. Text, simple tables and native charts of
  the thesis's own data (the line profiles) are allowed.
- The raw frame (`fig:raw-capture`, at the end of Section 3.6) shows the capture
  of the first *tissue* scene (`fig:trio-chicken-sparse`), not the gel scene of
  the hook. It appears on slide 9 (the real views after the schematic), on slide
  14 (panels b and c: the same window in the center view and the top view, where
  the bead clusters appear higher; say only what the caption says, not why), and
  on slide 20 (the frame cut into $7\times7$ views). Slide 25 points back to it.
- The thesis is still changing. Slides follow the thesis text as it stands when
  they are built, and every slide is checked against the thesis once more before
  the talk; refer to equations and figures by name or label, since their numbers
  shift.
- Terminology: "axial range" (glossed once as "how deep the focus reaches"), not
  "depth of field"; $N$ is the number of views across the pupil ($N=7$; Chapter
  4 no longer uses $K$, 2026-12-10).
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
- "High-speed" in the thesis title refers to the single capture: no scanning,
  no trial images, no per-region measurements. Since 2026-12-12 Chapter 2 also
  says the single exposure makes an FLFM fast (Wang et al. 2025 recorded 1,000
  volumes per second, with measured PSFs and aberrations listed among their
  limitations); slides 8 and 30 may use this. The talk makes no claim about the
  processing time of our method, for which the thesis has no evidence.
- Novelty: slides 28 and 31 follow the Chapter 2 gap sentence as it stands when
  the slides are built. Item 6 of `planning/reference-reading-plan.md` cleared
  Kang et al. and Park et al. on 2026-12-13; Lu et al. 2023 and Zhao et al. 2023
  are still open and may add a qualifier. Until then, no slide says "new" or
  "first".
- The defense dossier (`supporting-material/defense/talk-notes.md`) lists the
  talk's simplifications by slide number and the question each may draw.
  Slide numbers in this design stay stable for that reason; merged or moved
  slides are listed under "Slide numbering" below.

## Approaches

### Order of the talk

- **A. Thesis order** (Chapters 1 → 6). The literature review comes before the
  audience knows what a light field is.
- **B. Problem, today's fixes and their cost, our system, results, what next.**
  Chosen by the author (2026-12-06).
- **C. System first, comparisons last.** "Why not adaptive optics?" arises with
  no answer yet.

### How the deck is built (2026-12-15)

- **A. Generate the deck with its animations.** Chosen by the author
  (2026-12-15). A script builds the slides, the drawings as native shapes, the
  data images, the line-profile charts and the speaker notes; a second step adds
  the Morph transitions and the click builds.
- **B. Generate a static deck; the author adds the animations by hand.** Simpler
  to build, but the animations take hours of the author's time and are lost at
  every rebuild.
- **C. Assemble by hand in PowerPoint** from a written script and exported
  assets. The most control, the most author time, no rebuild.
- Beamer (the 2026-12-06 decision) is ruled out: the supervisor must edit the
  deck in PowerPoint.

## Design decisions (assistant's calls, for the author to check)

1. **Plain-language bridges, then the formula.** Three ideas carry the optics,
   each shown moving first: the pupil sorts light by direction (each part of the
   pupil sees the scene from its own angle); a smaller aperture gives a blurrier
   image whose focus reaches deeper; and tilting a wave slides the image it
   forms. Where a formula states the point more sharply, it follows the motion
   as its summary (see "Formulas" below); the last idea is the Fourier shift
   theorem, which the ECE room knows.
2. **Hook image.** The talk opens on the conventional panel of
   `fig:trio-eyedrop-dense6` alone: 2 µm beads that appear as arcs near the top
   and short streaks near the bottom. The corrected images are held back until
   Results, where the same image returns and fades into the corrected ones.
3. **One drawing, two roles.** The idealized light path (`fig:flfm-path`)
   first appears relabeled as a Shack–Hartmann wavefront sensor in the
   adaptive-optics slide, then returns as the FLFM: the same geometry, but each
   lenslet forms a view of the whole scene rather than a spot (Section 2.3 and
   Section 6.2 make this link). The mechanism is explained by the
   piecewise-linear fit of Chapter 4, not by the Shack–Hartmann analogy; the
   drawing is used for the geometry only.
4. **A requirements table as the spine.** Built from the Chapter 2 opening (its
   three requirements), shown at the end of the "today's fixes" segment with an
   empty "what we want" row, and filled in for "this work" in the conclusions,
   as Section 6.2 does ("Measured by the three requirements of Chapter 2").
5. **Two scenes in full.** The two scenes with line profiles
   (`fig:trio-eyedrop-dense6`, `fig:trio-chicken-sparse`) get full treatment;
   `fig:trio-eyedrop-dense7` and `fig:trio-chicken-dense` appear as thumbnails on
   the summary slide and full size in backup. The two gel scenes are two fields
   of one sample; the two tissue scenes come from two separate tissue samples.
6. **Section markers, and an optional agenda slide.** Each segment is a
   PowerPoint section, and a small segment name sits in the slide footer. An
   agenda slide (7a) lists the segments still to come; it is built but marked
   optional, and the author decides at rehearsal whether to keep it.
7. **PowerPoint, generated with animations** (supersedes Beamer). See "Deck
   format and build" below.
8. **Simplifications are recorded.** Each simplification on a slide keeps its
   precise version in the speaker notes' margin note, a backup slide, or the
   defense dossier, so a question can be answered without contradicting the
   slide.

## Deck format and build

The build itself is a later task with its own plan; these are the design
choices it must keep.

- **Format**: a `.pptx` file, 16:9, built as a structured deck: one theme, a
  few named layouts (title, section, content, full-bleed image), one PowerPoint
  section per segment, speaker notes on every slide. Fonts from the safe list
  (for example Cambria headings, Calibri body), so text fits the same on the
  supervisor's machine.
- **Generator**: a script (pptxgenjs, or python-pptx) in its own folder outside
  `overleaf/`, for example `supporting-material/talks/seminar/`, with the
  speaker notes kept as text the script reads, so their word count can be checked
  against the budgets of this design.
- **Animations**, in two kinds:
  - *Morph*: a concept that changes shape or place (a wavefront bending, the
    aperture shrinking, views sliding into register) is built as a short run of
    state slides whose matching shapes share a name; PowerPoint moves and
    reshapes them between states. A run of state slides counts as one slide of
    this design (14a, 14b, ... are one slide).
  - *Click builds*: appear, fade, wipe, and an occasional motion path, added to
    the slide's animation timeline after generation.
  Keep the vocabulary small and consistent: Morph for change, fade for
  revealing, wipe for drawing a curve or a profile. No spinning, bouncing or
  flying-in text.
- **Drawings**: the schematics (light paths, wavefronts, lenslets, views) are
  redrawn as native PowerPoint shapes from the thesis TikZ figures, so they
  animate and the supervisor can edit them.
- **Data**: images from the selected generation of each thesis figure (the
  trio panels and insets in `candidate-outputs/figures-source/*/generations/*/assets/`,
  the raw frame, the alignment-evolution panels), each recorded with its source
  path and hash in a manifest beside the generator. The line profiles become
  native PowerPoint line charts from the CSVs in `overleaf/figures/ch05/`.
- **Equations**: the few formulas of "Formulas" below, written as native
  PowerPoint equations so the supervisor can edit them; a term may be
  highlighted in a build as the speaker points to it. Derivations go to backup.
- **Morph needs PowerPoint 2019 or Microsoft 365**; the supervisor's PowerPoint
  is 2019 or newer (author, 2026-12-15), so Morph is used freely.
- **Handoff rule**: the generator is the source until the deck goes to the
  supervisor. From then on the `.pptx` is the master and the generator is
  frozen; later changes are made in PowerPoint.
- **Checks**: open and render every slide in PowerPoint (installed on the
  author's machine) to confirm that it opens without a repair prompt and that
  the Morph runs and builds play in order; count the notes against the budgets;
  time one rehearsal.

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
  | numerical aperture (NA) | 10 | The cone of angles the objective accepts, shrinking in the Morph |
  | light-field microscope (LFM) | 8 | The aperture parts landing apart |
  | Fourier light-field microscope (FLFM) | 9 | The lens array in the aperture, one view per lens |

  "Isoplanatic patch" stays off the slides; say "the region over which one
  correction holds" (slide 6).
- Numbers: on the main slides only $N=7$, the factors $N$ and $N^2$, the 2 µm
  beads, the view resolution of 2.58 µm, about 550 µm of field, and the two
  profile dips. Everything else goes to backup.

### Formulas

Formulas appear where they state one of the main points more sharply than
words (author, 2026-12-15); the supervisor makes the final call on each. Each
follows the animation it summarizes, one formula per slide, in the thesis's
notation, and none needs a derivation on the slide.

| Slide | Formula | The point it carries | Source |
|---|---|---|---|
| 10 | $\Delta x=\dfrac{\lambda}{2NA},\ \mathrm{Range}_z=\dfrac{\lambda}{2NA^2}$, then with $NA_{view}=NA/N$: $\Delta x_{LF}=N\,\Delta x_o,\ \mathrm{Range}_{z,LF}=N^2\,\mathrm{Range}_{z,o}$ | Splitting the aperture costs resolution $N$-fold but deepens the focus $N^2$-fold | `eq:conventional`, `eq:factors-of-n` |
| 14 | $f(x-a)\ \longleftrightarrow\ e^{-i2\pi ua}\,F(u)$ | A tilt (linear phase) in the pupil is a shift of the image: the core of "aberrations as shifts" | Fourier shift theorem; Section 4.1 in words |
| 15 | phase $\propto r^2\ \Rightarrow$ slope $\propto r$ | Defocus slides each view in proportion to its position, so one number (the depth) sets all the shifts | Section 4.1 in words |
| 20 | $d^g_{ij}=\arg\max_s\sum V_{cc}(y,x)\,V_{ij}(y-s_y,x-s_x)$, and $I_{\mathrm{rect}}=\dfrac{1}{N^2}\sum_{i,j}V^\ell_{ij}$ | The global stage is a cross-correlation, and the result is a plain average of aligned views: no PSF, no inversion | Chapter 4, Section 4.2 |

Not on the main slides: the local score (backup B4) and the axial resolution
(backup B1). A formula for the conventional image as a sum of shifted copies is
left out: the thesis states that point only in words (Section 4.1).
- Each segment ends on one sentence that the next segment picks up.

## The talk

Columns: the slide's message and what the speaker says (the notes are written
from it), the visual with its animation, the notes budget in words, and the
animation time in seconds (the time the room watches motion or a build). Live
time per slide is about the words at 140 per minute plus the animation time plus
5 seconds.

### 1. The problem (340 words)

| # | Slide message | Visual and animation | Words | Anim (s) |
|---|---|---|---|---|
| 1 | Title. | Title layout | 40 | 0 |
| 2 | These 2 µm beads should look like dots. Near the top they are wide arcs, near the bottom short streaks: the blur changes across the image. | Conventional panel of `fig:trio-eyedrop-dense6`, full slide. Morph zoom to the top arcs, then to the bottom streaks. | 80 | 10 |
| 3 | Fluorescence lights up tagged structures: excite at one color, image the glow at another. Biology is 3D, and imaging it plane by plane is slow and exposes the sample to more light. | Text with a simple stack of planes. Planes build one at a time (fade), to show the scanning. | 100 | 15 |
| 4 | The sample bends the light, and differently in each place. Light leaves an emitter as a smooth spherical wave; inside the sample the wave gets dented. A second emitter, elsewhere, gets different dents, which is why the blur on slide 2 changes. | `fig:aberration-segments` without lenslets or fit, redrawn. Morph: the wavefront grows from the emitter and dents as it crosses the sample; build 2 adds the second emitter and its own dents. | 120 | 20 |

### 2. How it is corrected today (320 words, plus 30 for the optional agenda)

| # | Slide message | Visual and animation | Words | Anim (s) |
|---|---|---|---|---|
| 5 | Deconvolution: the image of a single point, its point spread function (PSF), describes the blur; if you know the PSF exactly, software can undo the blur. But you must know it, and when it changes across the image you need a PSF for every region. | A sharp spot blurring into the PSF (the beads of slide 2), then a "?" over each region of a grid (fade builds). | 110 | 10 |
| 6 | Adaptive optics (AO) measures the dented wave and flattens it with a mirror that changes shape. It works well, but it needs extra hardware, and one correction holds only in one region, so a large field needs many. | `fig:flfm-path` relabeled as a Shack–Hartmann sensor (decision 3). Morph: a dented wave hits a deformable mirror, the mirror bends, the wave leaves flat; build 2: the corrected region lights up, the rest of the field stays dim. | 130 | 25 |
| 7 | What we want: one capture, no PSF, no extra hardware, and a correction that changes across the image, for flat (2D) scenes. | Requirements table, built row by row; the "what we want" row stays empty (decision 4). | 80 | 10 |
| 7a | Optional agenda: the segments still to come (decision 6). | Text | 30 | 0 |

### 3. Light fields (360 words)

| # | Slide message | Visual and animation | Words | Anim (s) |
|---|---|---|---|---|
| 8 | A normal camera adds up the light from the whole aperture, so the dents of all its parts mix into one blur. A light-field microscope (LFM) keeps the parts apart. We use the Fourier light-field microscope (FLFM, next slide), which is simpler to build; the single exposure also makes it fast. | Pupil drawn in colored parts. Morph: in the camera the colors merge into one blur; in the light field they land apart. | 100 | 10 |
| 9 | The FLFM: one view per piece of the aperture. Small lenses split the aperture, and each sees the whole scene from its own angle. Reveal that this is the sensor drawing of slide 6, then the real raw frame of our microscope. | `fig:flfm-path`, redrawn. Morph: the lens array slides into the aperture, the rays split, the views appear one by one; then a fade to `fig:raw-capture` (a). | 120 | 20 |
| 10 | Each view is blurrier, but its focus reaches deeper. The numerical aperture (NA) is the cone of angles the objective accepts; each view gets $1/N$ of it, so it is $N$ times blurrier and its focus reaches $N^2$ times deeper. The views also look from slightly different angles, like two eyes, so a point out of focus sits at a different place in each view. | Morph: the NA cone shrinks while the blurred spot grows and the in-focus range stretches; then the formula of slide 10 (Formulas), with $N$ and $N^2$ highlighted. Build 2: two views of an out-of-focus point blink in turn. | 140 | 30 |

### 4. Aberrations as shifts (450 words)

| # | Slide message | Visual and animation | Words | Anim (s) |
|---|---|---|---|---|
| 13 | Follow one emitter's dented wave to the lenses. Over each small lens, the dent is close to a straight tilt. | `fig:aberration-segments` (a), redrawn. Wipe: the straight green fit is drawn lens by lens over the dented wave. | 110 | 10 |
| 14 | Tilting a wave slides the image it forms, so each view slides by its own amount. A normal camera adds these slid copies, and they blur into the arc of slide 2; the light field keeps them apart, so we slide them back and average them into a dot. Then on real data: the same window in the center and top views, where the bead clusters appear higher. | The core animation. Morph 1: a tilted segment slides its view. Morph 2: seven copies of a bead slide together and sum into an arc. Morph 3: the same copies, kept apart, slide back and stack into a dot. Build 4: the shift theorem (Formulas), the phase term highlighted. Build 5: `fig:raw-capture` (b, c) flicker in place against a fixed crosshair. | 180 | 50 |
| 15 | Defocus is the simplest dent: its tilt grows steadily from the center of the aperture, so each view slides in proportion to its position. This is the out-of-focus shift of slide 10, and one number, the depth, sets all of it, so refocusing undoes it. A general dent slides each view by its own amount, which must be measured. | Morph: a bowl-shaped wave, its tilts growing outward, and the views sliding in proportion; then phase $\propto r^2 \Rightarrow$ slope $\propto r$ (Formulas). | 90 | 20 |
| 16 | Different emitters, different slides: the correction must change across the image. | `fig:aberration-segments` (b). Build: the second emitter appears with its own fit and arrows. | 70 | 5 |

### 5. Our instrument (130 words)

| # | Slide message | Visual and animation | Words | Anim (s) |
|---|---|---|---|---|
| 18 | Our microscope: $7\times7$ views, each resolving 2.58 µm, about the size of our 2 µm beads, over about 550 µm of the sample. Seven views balance a finer reading of the dents against blurrier views. A flip mirror sends the same light to a normal camera for comparison. | `fig:flfm-full-path`, simplified and redrawn. Build: the path draws left to right; Morph: the flip mirror turns and the light goes to the second camera. | 130 | 15 |

### 6. Reconstruction (270 words)

| # | Slide message | Visual and animation | Words | Anim (s) |
|---|---|---|---|---|
| 20 | Global, then local. Cut the frame into its 49 views; slide each view as a whole to match the center view and average them (after global alignment); then let every pixel of every view slide on its own to match that average, and average again (final). Global alignment generalizes refocusing. | `fig:raw-capture` (a). Morph: the grid lifts the views off the frame into a stack; the views slide into register; their average fades in; small per-pixel arrows appear for the local stage. The cross-correlation and the average (Formulas) appear with their stages. Simplified `fig:reconstruction-sequence` as the last build. | 150 | 50 |
| 21 | One slide per view is not enough: within one view, two regions need opposite corrections. | `fig:single-view-alignment` panels, redrawn as a sequence. Motion: global alignment moves both regions by the same amount; build: what is left points in opposite directions; Morph: the local stage brings each region into place. | 120 | 25 |

### 7. Results (370 words)

| # | Slide message | Visual and animation | Words | Anim (s) |
|---|---|---|---|---|
| 23 | Under gel, global alignment does most of the work. A dome-shaped drop of eyedrop gel covers the beads, so the dents change gradually across the image. The image of slide 2 returns, and the arcs collapse into spots; in the orange inset one long patch becomes three spots. | `fig:trio-eyedrop-dense6` panels. Fade in place: conventional, then after global alignment, then final; then the three panels slide apart into the trio, and the orange inset zooms. | 130 | 25 |
| 24 | Local refinement deepens the gap between two beads: the dip between them falls from about 0.72 to 0.60 and 0.45. | Native line chart from `profile-eyedrop-dense6.csv`, with the inset cuts. Wipe: the three curves draw one at a time. | 60 | 10 |
| 25 | In tissue, local refinement matters more. Two slices of chicken breast on bead slides; the tissue is uneven throughout, so the dents change from bead to bead. This is the capture of the raw frame. One broad hump becomes two peaks, and the dip deepens from about 0.74 to 0.58. | `fig:trio-chicken-sparse` panels and native line chart. The same fade sequence as slide 23, then the wipe of the profile. | 130 | 25 |
| 26 | Four scenes, one pattern: under gel global alignment did most of the work; in tissue local refinement brought the clearest changes. | Thumbnails of the four trios, fading in. | 50 | 5 |

### 8. What it means (260 words core, 200 flexible)

| # | Slide message | Visual and animation | Words | Anim (s) |
|---|---|---|---|---|
| 27 | How much of the dent the field shares sets the balance. Light from two nearby emitters crosses nearly the same part of a distant layer but different parts of a near one. The gel dents mostly at its smooth surface, far above the beads; the tissue lies right on them. Global alignment is the single correction, local refinement the per-region ones. | Morph: two light cones widen from two emitters; with the layer far away their footprints overlap, with it close they separate. | 110 | 15 |
| 28 | Back to the table: one capture, no PSF, no extra hardware, a correction that changes across the image. The price is resolution: each view is $N$ times blurrier. Limits: shifts only, and flat scenes only, since depth also slides the views. | Requirements table; the "this work" row fills in, check by check. | 100 | 10 |
| 29 | Flexible. Next: 3D scenes, first an all-in-focus image, then a true 3D reconstruction from a corrected focal stack; structured illumination, to cut thin sections and to make dense samples easier to align, at about nine captures instead of one. | Text, with `fig:axial-parallax` small; fade builds. | 120 | 5 |
| 30 | Flexible. Where this could lead (author, 2026-12-06), as vision, not result: recovering neuronal activity in vivo and in real time, building on fast single-exposure light fields; more ambitiously, non-invasive high-resolution imaging. Structured illumination gives up the single exposure, which pulls against "real time"; the speaker says so first. | Text | 80 | 0 |
| 31 | Take-home: an FLFM records the dents as slides between views; aligning globally, then locally, and averaging corrects them; demonstrated on beads under gel and in tissue from a single capture. Wording follows the English abstract. | Text | 50 | 0 |

### Slide numbering

Numbers stay as in the 2026-12-06 design, so the defense dossier's references
hold. Changes:

- Slide 11 merged into slide 10 (2026-12-15).
- Slide 12 removed (2026-12-15, author); its parallax figure is in backup B1.
- Slide 17 (earlier work on splitting the pupil) moved to backup B8 (2026-12-15).
- Slide 19 (the comparison camera) merged into slide 18 (2026-12-15).
- Slides 21–22 are one slide, 21 (2026-12-15).
- Slide 7a is optional.

### Backup slides

- B1. Depth from parallax and the three factors: `fig:axial-parallax`, the axial resolution ($N$ times coarser), the ideal $7\times7$ numbers (axial range about 22.4 µm, planes about 3.2 µm apart, about $N$ depth planes per capture), and the formulas $\Delta x=\lambda/2NA$ and $\lambda/2NA^2$.
- B2. Field of view and sampling: $\alpha$, and the pixel count alone bounds the field (`eq:fov-pixels`), with the idealized-path limits that the relays remove.
- B3. Design table (Appendix C), including the as-built axial numbers.
- B4. The global cross-correlation, the local score and the settings (Chapter 4, Appendix A).
- B5. `fig:trio-eyedrop-dense7` and `fig:trio-chicken-dense`, full size.
- B6. Assumptions of the method: corresponding structure visible in enough views, shifts within the search bounds, a suitable central reference.
- B7. The full optical path with both cameras (Appendix C).
- B8. Earlier work on splitting the pupil (Ji et al. 2010; Scrimgeour and Curtis 2012) and digital correction in a scanning light-field microscope (Wu et al. 2021), against the single exposure of the FLFM.
- Further backup slides for the defense questions, as listed in `supporting-material/defense/talk-notes.md`.

## Timing

| Segment | Notes (words) | Notes (min) | Animation (min) | Slide changes (min) | Live (min) |
|---|---|---|---|---|---|
| 1. The problem | 340 | 2.4 | 0.75 | 0.3 | 3.5 |
| 2. How it is corrected today | 320 | 2.3 | 0.75 | 0.25 | 3.3 |
| 3. Light fields | 360 | 2.6 | 1.0 | 0.25 | 3.8 |
| 4. Aberrations as shifts | 450 | 3.2 | 1.4 | 0.3 | 5.0 |
| 5. Our instrument | 130 | 0.9 | 0.25 | 0.1 | 1.3 |
| 6. Reconstruction | 270 | 1.9 | 1.25 | 0.2 | 3.4 |
| 7. Results | 370 | 2.6 | 1.1 | 0.3 | 4.0 |
| 8. What it means (core) | 260 | 1.9 | 0.4 | 0.25 | 2.5 |
| **Core** | **2,500** | **17.9** | **6.9** | **2.0** | **about 27** |
| Flexible (29, 30) | 200 | 1.4 | 0.1 | 0.2 | 1.7 |
| Optional agenda (7a) | 30 | 0.2 | 0 | 0.1 | 0.3 |
| **All** | **2,730** | **19.5** | **7.0** | **2.3** | **about 29** |

The notes come to about 19.5 minutes read straight through, the colleague's
20-minute measure. The animation column includes about 10 seconds for each
formula build. Live, the talk runs about 27 minutes core and about 29 with
everything, leaving room in the 30–40 minute slot for the occasional question
mid-talk and for a slower live pace. To shorten: drop slides 29 and 30 to one
line on slide 31, merge slide 24 into slide 23, and cut slide 26.

## Left to the builder

- Palette, motif and the exact look of the layouts (no accent bars under titles
  or along edges).
- Exact slide titles (each states its message) and the full speaker notes,
  within the word budgets above.
- The geometry of each redrawn figure and how each Morph run is split into
  states, within the derivatives listed above.
- Citations on slides: short form (author, year) in a footer line.
