# Seminar Talk Design

> **Status:** active — approved by the author 2026-12-06
>
> **Reviewed:** 2026-12-09 (synced with the thesis commits after `5ed682e`, through `0fa3197`, and the uncommitted Chapter 6 edits of 2026-12-09; author approved applying all suggestions); 2026-12-06

## Intent

A 30–40 minute seminar talk that presents the whole thesis: where the problem
comes from, how it is handled today, the microscope we designed, the
reconstruction, the results, and what follows from them.

The audience is ECE graduate students and faculty, not optics experts. They
should leave understanding two things: why sample-induced aberrations are a hard
problem that existing methods solve only at a cost, and how the FLFM and its
two-stage reconstruction get around that cost. The author's view is that once
these two land, the results need little explanation. Implications and future
work close the talk if time allows.

## Goals, non-goals, anti-goals

Goals:

- The motivation and the system get most of the time; the results confirm them.
- One idea the whole room keeps: in an FLFM, an aberration shifts each view, so
  aligning the views and averaging them corrects it.
- Every claim matches the thesis text (Chapters 1–6). The thesis is the
  authority, not the older cheat sheets (see Constraints).

Non-goals:

- Teaching optics beyond what the argument needs. Derivations, the sampling
  chain (A4), the design table and the exact local score go to backup slides.
- Showing all four scenes at full size. Two get full treatment; two are a
  summary or backup.

Anti-goals (a failure even if the slides look good):

- The audience loses the thread in the optics section and never reaches the
  idea of aberrations as shifts.
- The talk overstates: results are "demonstrated" on bead scenes, not "proved";
  no metrics beyond the two line profiles; implications are framed as outlook.
- The talk reads as a chapter-by-chapter summary of the thesis.

## Constraints

- Length: 30–40 minutes of speaking time; questions come at the end, outside
  that time (author, 2026-12-06), with an occasional question mid-talk. The core
  runs about 32 minutes; about 2.5 minutes of flexible material follows, which
  also absorbs mid-talk questions (see Timing).
- Visuals: only thesis figures or derivatives of them (split into builds,
  simplified, relabeled, enlarged, or reused twice). No new imagery: no shift
  maps. Text, equations and simple tables are allowed where the thesis has no
  figure.
- The raw frame is in the thesis since 2026-12-09 (`fig:raw-capture`, Fig. 3.4,
  at the end of Section 3.6, after supervisor approval). It shows the capture of
  the first *tissue* scene (`fig:trio-chicken-sparse`), not the gel scene of the
  hook. It appears on slide 9 (the real views after the schematic), on slide 14
  (panels b and c: the same window in the center view and the top view, where
  the bead clusters appear higher; say only what the caption says, not why), and
  on slide 20 (the frame cut into $7\times7$ views). Slide 25 points back to it.
- The thesis is still changing: Chapters 1–6 were revised between 2026-12-06 and
  2026-12-09 (Chapter 3 restructured, Chapter 5 cut to about 1.9 pages,
  Chapter 6 rewritten), and Chapter 6 edits were uncommitted at the 2026-12-09
  sync. Slides follow the thesis text as it stands when they are built, and every
  slide is checked against the thesis once more before the talk; refer to
  equations and figures by name or label, since their numbers have shifted.
- Terminology: Chapter 3 now says "axial range" ($\mathrm{Range}_z$) where it
  said "depth of field" (2026-12-09). The slides use "axial range" too, glossed
  once as "how deep the focus reaches".
- Reuse the thesis material carefully, adapted to slides: one idea per slide,
  large insets, few labels.
- Evidence: numbers and claims come from the current thesis text. The two
  speaker cheat sheets in `supporting-material/talks/` predate the current
  notation and numbers (for example $R_{xy}=2.65$ µm and $S_r$ there, against
  $\Delta x_{LF}=2.58$ µm and $\alpha$ in the thesis; the Shack–Hartmann analogy
  they use for the mechanism was retired in Chapter 4). Check anything taken from
  them against the thesis.
- History: only sources already in `overleaf/back/thesis.bib`. Earlier history
  (Lippmann's integral photography, the plenoptic function) is not in the
  bibliography and stays out unless the author reads a source for it.
- Results prose rules (memory, `05-results-plan.md`): describe what changes from
  image to image, as a progression; no "what we don't do" statements; no
  acquisition dates; no failure cases.
- Vocabulary: "global-stage average" ($G$, on slides "after global alignment")
  and "final rectified image" ($I_{\mathrm{rect}}$, "final"). The method is not
  deconvolution or learned reconstruction.
- "High-speed" in the thesis title refers to the single capture: no scanning,
  no trial images, no per-region measurements. The talk says so (slides 3 and
  31) and makes no claim about processing time, for which the thesis has no
  evidence.
- Novelty: slides 17, 28 and 31 follow the Chapter 2 gap sentence as it stands
  when the slides are built. Item 6 of `planning/reference-reading-plan.md`
  (three unread papers) may add a qualifier to that sentence; the talk follows
  it. Until then, no slide says "new" or "first".

## Approaches

Three orders were considered:

- **A. Thesis order** (Chapters 1 → 6). Easiest to prepare. But the literature
  review comes before the audience knows what a light field is, and the Chapter 3
  design math comes before the central idea.
- **B. Problem, today's fixes and their cost, our system, results, what next.**
  Chosen by the author (2026-12-06). The literature review becomes part of the
  motivation, and the requirements it sets up (a PSF, added hardware or
  captures, one correction per region) are paid off in the conclusions.
- **C. System first, comparisons last.** Fastest to the interesting part, but
  "why not adaptive optics?" arises in the first ten minutes with no answer yet.

## Design decisions (assistant's calls, for the author to check)

1. **Bridges for an ECE audience.** Three translations carry the optics:
   the pupil is a Fourier plane (position in the pupil = direction of the light);
   NA works like a bandwidth (resolution $\lambda/2NA$); and a linear phase in the
   pupil is a shift in the image (the Fourier shift theorem). The last one is
   the core of "aberrations as shifts" and is exact, not an analogy.
2. **Hook image.** The talk opens on the conventional panel of
   `fig:trio-eyedrop-dense6` alone: 2 µm beads that appear as arcs near the top
   and short streaks near the bottom. It shows both the blur and its change
   across the field. The corrected images are held back until Results.
3. **One drawing, two roles.** The idealized light path (Fig. 3.1) first appears
   relabeled as a Shack–Hartmann wavefront sensor in the adaptive-optics slide
   (guide star, spots), then returns as the FLFM: the same geometry, but each
   lenslet forms a view of the whole scene rather than a spot. Chapter 2 now
   states this link directly: an FLFM capture samples the aberration as that
   sensor does, "with an image of the sample in place of each spot" (Section
   2.3), and Section 6.2 repeats it. The mechanism is
   still explained by the piecewise-linear fit of Chapter 4, not by the
   Shack–Hartmann analogy: the supervisor did not follow the "local wavefront
   slope" explanation (meeting of 2026-11-23), and the drawing is used for the
   geometry only.
4. **A requirements table as the spine.** Built from the Chapter 2 opening (its
   three requirements), shown at the end of the "today's fixes" segment with an
   empty "what we want" row, and filled in for "this work" in the conclusions.
   The author dropped a comparison table from Chapter 2 on 2026-12-02, since the
   chapter opening already gives the whole picture; a talk has no such opening
   to lean on, but three bullets per family would serve if the table is unwanted.
   Since 2026-12-09, Section 6.2 opens "Measured by the three requirements of
   Chapter 2", so the table's payoff mirrors the thesis.
5. **Two scenes in full.** The two scenes with line profiles
   (`fig:trio-eyedrop-dense6`, `fig:trio-chicken-sparse`) get full treatment;
   `fig:trio-eyedrop-dense7` and `fig:trio-chicken-dense` appear as thumbnails on
   the summary slide and full size in backup. The two gel scenes are two fields
   of one sample; the two tissue scenes come from two separate tissue samples
   (Chapter 5, 2026-12-09).
6. **Section markers, and an optional agenda slide.** A thin progress strip
   shows the segment names throughout. An agenda slide (slide 7a, between
   slides 7 and 8, about 0.5 min) lists the six segments still to come, from
   light fields to what it means. It is built but marked optional: the author
   decides at rehearsal whether to keep it (2026-12-06). It falls after the
   motivation, so the hook and the problem come first.
7. **Slide tool: Beamer**, in its own folder outside `overleaf/` (for example
   `supporting-material/talks/seminar/`). The schematics are TikZ, so they can be
   split into builds with overlays without redrawing, and the notation and fonts
   stay identical to the thesis.

## Depth rules

- About four displayed equations in the main talk: the conventional resolution
  and axial range (`eq:conventional`), the three factors (`eq:factors-of-n`, now
  ordered lateral resolution, axial range, axial resolution), the Fourier shift
  theorem, and the global cross-correlation. Everything else in words.
- Define on first use: fluorescence, PSF ("the image of a point"), NA ("the cone
  of angles the objective accepts"), pupil, wavefront and phase, aberration,
  view, $N$. Say "the region over which one correction holds" before (or
  instead of) "isoplanatic patch".
- Numbers: the concept slides use the factors $N$, $N^2$, $N$ and the ideal
  $7\times7$ numbers of Section 3.3 (axial range about 22.4 µm, planes about
  3.2 µm apart); the instrument slide uses only the numbers in the body of
  Section 3.6. The as-built axial numbers (25.8 µm, 3.4 µm, 56 times) left the
  body for the appendices on 2026-12-09 and stay off the main slides.
- Each segment ends on one sentence that the next segment picks up.

## The talk

Times in minutes. "Build" means the figure is revealed in steps.

### 1. The problem (4 min)

| # | Slide message | Visual | Min |
|---|---|---|---|
| 1 | Title | none | 0.5 |
| 2 | These 2 µm beads should look like dots. | Conventional panel of `fig:trio-eyedrop-dense6`, full slide | 1 |
| 3 | Fluorescence shows tagged structures, and biology is 3D. Excite at one wavelength, image the emission; emitters add in intensity. 3D by scanning plane by plane is slow and adds light dose. | Text | 1 |
| 4 | The sample bends the light, and differently in each place. Build 1: one emitter, its wavefront distorted by the sample. Build 2: a second emitter meets a different distortion (link back to slide 2's changing blur). | Fig. 4.1 (a) and (b) without lenslet segments or fit | 1.5 |

### 2. How it is corrected today (4 min)

| # | Slide message | Visual | Min |
|---|---|---|---|
| 5 | Deconvolution inverts the blur, if you know it. Needs the PSF (models miss the real system, measurements hold only where taken, blind estimation is slow: about 2 h for a $128^3$ volume); the inversion loses frequencies and amplifies noise; a varying aberration needs a PSF per region. | Text | 1.5 |
| 6 | Adaptive optics measures the wavefront and cancels it in hardware. Guide star and Shack–Hartmann sensor (each spot shifts with the local slope), or trial images (23 for 11 modes); a deformable mirror corrects. Re-measure when the sample moves; one correction per region (hundreds of µm in mouse brain, a few µm in zebrafish larvae). | Fig. 3.1 relabeled as a Shack–Hartmann sensor (decision 3) | 1.5 |
| 7 | What we want: a correction that varies across the field, from one exposure, with no PSF and no corrector, for 2D scenes. | Requirements table, "what we want" row empty (decision 4) | 1 |
| 7a | Optional agenda: light fields, aberrations as shifts, our instrument, reconstruction, results, what it means (decision 6). | Text | 0.5 |

### 3. Light fields (6 min)

| # | Slide message | Visual | Min |
|---|---|---|---|
| 8 | A light-field microscope records where light lands and from which direction, so one exposure already carries the aberration: a conventional image sums all parts of the pupil and mixes their aberrations into one blur, while LFM keeps them apart. Two placements of the microlens array (Section 2.3): in LFM (Levoy et al. 2006) it sits at the image plane and the views are interleaved under the microlenses; in FLFM (Guo et al. 2019) it sits at a plane conjugate to the pupil and the views lie side by side. Light fields are mainly used for volumes from one exposure (whole-animal neural activity, Prevedel et al. 2014). We chose the FLFM because it is simpler to build (Chapter 1). The ~100× speedup Chapter 2 reports concerns volume reconstruction, which our method does not use, so it stays off the slide. | Text, short timeline | 1.25 |
| 9 | One view per piece of the pupil. The pupil is a Fourier plane, so each lenslet sees the scene from one direction. Reveal: the Shack–Hartmann drawing of slide 6, but each lenslet images the whole scene. Then the real thing: a raw frame of our microscope, the views side by side. | Fig. 3.1 with inset; then `fig:raw-capture` (a) | 1.75 |
| 10 | A narrower aperture: coarser, but deeper focus. $\Delta x_o=\lambda/2NA$, axial range $\lambda/2NA^2$; halving NA doubles one and quadruples the other, yet one image cannot tell depths apart. | `eq:conventional` | 1 |
| 11 | Each view is a small microscope: $N$ times coarser laterally, $N^2$ times the axial range, and (from parallax, next slide) $N$ times coarser in depth. | `eq:factors-of-n` | 1 |
| 12 | Depth from parallax: an emitter off focus shifts between views in proportion to the view's position. The axial range and the axial resolution separate: for $7\times7$ views, an axial range of about 22.4 µm holds planes about 3.2 µm apart, so one capture separates about $N$ depth planes. This is the first thing that shifts the views. | `fig:axial-parallax` | 1 |

### 4. Aberrations as shifts (5.5 min)

| # | Slide message | Visual | Min |
|---|---|---|---|
| 13 | Follow one emitter to the lenslets: within each segment, replace the distorted wavefront by its mean slope. | `fig:aberration-segments` (a), full | 1.25 |
| 14 | A tilt is a shift (Fourier shift theorem), so each view moves by its segment's mean slope. A conventional microscope adds the segments, and the shifted copies blur together (slide 2); the FLFM keeps them apart, so we shift back and average. Real data: the same window in the center and top views, where the bead clusters appear higher. | Shift theorem; derivative of `fig:aberration-segments` (a); `fig:raw-capture` (b, c) | 1.75 |
| 15 | Defocus is the special case already seen: a quadratic phase gives shifts proportional to the view's position, the parallax of slide 12, set by one number, so refocusing undoes it. A general aberration shifts each view by its own amount, which must be measured. Price: each view is $N$ times coarser, and more segments make it coarser still. | Text | 1 |
| 16 | Different emitters, different shifts: the correction must vary across the field. | Fig. 4.1 (b) | 0.75 |
| 17 | The idea is known; what the single exposure adds. Pupil segmentation (Ji et al. 2010; Scrimgeour and Curtis 2012) images one segment at a time and corrects in hardware; Wu et al. 2021 correct digitally in a scanning LFM, inside a PSF-based reconstruction. The FLFM records all segments at once. | Text | 0.75 |

### 5. Our instrument (2 min)

| # | Slide message | Visual | Min |
|---|---|---|---|
| 18 | Our microscope: $7\times7$ views. NA 0.75 objective; two relays bring the pupil out of the objective and fit the views to the sensor (Section 3.5). Seven views balance finer sampling of the wavefront against coarser views, so $NA_{view}\approx0.1$. Stock lenslets (3 mm pitch, 55 mm focal length) give each view about 550 µm of field, sampled at $\alpha\approx1.3$, and a lateral resolution of 2.58 µm, comparable to the 2 µm beads. | `fig:flfm-full-path`, simplified | 1.25 |
| 19 | A conventional camera on the same path for comparison: a flip mirror sends the light to the light-field camera or to a regular camera. 488 nm excitation, 2 µm fluorescent beads under gel or tissue. | Text | 0.75 |

### 6. Reconstruction (4 min)

| # | Slide message | Visual | Min |
|---|---|---|---|
| 20 | Global, then local. Cut the frame into $7\times7$ views; cross-correlate each with the central view, one shift per view, and average ($G$); then shift every pixel of each view against $G$ and average again (final image). Global alignment generalizes refocusing. | `fig:raw-capture` (a) with its grid as the first build; then `fig:reconstruction-sequence` (Appendix A), simplified; global cross-correlation | 1.5 |
| 21–22 | One shift per view is not enough. Builds of Fig. 4.2: two regions of one view against the reference; global alignment moves both by the same shift; the residuals point in opposite directions; local refinement registers both. | Fig. 4.2 split into 3–4 builds | 2.5 |

### 7. Results (4 min)

| # | Slide message | Visual | Min |
|---|---|---|---|
| 23 | Under gel, global alignment does most of the work. The drop is dome-shaped, so the aberration changes gradually. Built column by column (back to slide 2): the arcs collapse into spots in $G$; in the orange inset one elongated patch becomes three spots. | `fig:trio-eyedrop-dense6` | 1.5 |
| 24 | Local refinement deepens the gap between two beads: the dip falls from about 0.72 (conventional) to 0.60 ($G$) and 0.45 (final). | Its line profile and inset cuts | 0.5 |
| 25 | In tissue, local refinement matters more. Two samples, each a chicken-breast slice of 100–200 µm on its own bead slide; the tissue is heterogeneous throughout, so the aberration changes from bead to bead. First sample (the capture of the raw frame on slides 9, 14 and 20): global alignment restores a core in most beads, local refinement resolves what $G$ leaves; one broad hump becomes two peaks in $G$ (dip about 0.74), deepened to about 0.58. | `fig:trio-chicken-sparse` with profile | 1.5 |
| 26 | Four scenes, one pattern: under gel the global stage did most of the work; in tissue the local stage brought the clearest changes. In the second tissue sample the stages split the work: global alignment separates a bright cluster, while the isolated beads gain most from local refinement. | Thumbnails of all four trios | 0.5 |

### 8. What it means (2.5 min core + 2.5 flexible)

| # | Slide message | Visual | Min |
|---|---|---|---|
| 27 | How much of the aberration the field shares sets the balance. It depends on the aberrating structure: how finely its refractive index varies and how far it lies from the emitters. Nearby emitters cross largely the same part of a distant structure, so their views shift alike. The gel aberrates mainly through its smooth surface above the beads; the tissue is heterogeneous and lies directly on them. Global is the single corrector, local the per-region corrections: the global stage removes the shared part and must come first, since the local search is bounded; the local stage follows what changes, here pixel by pixel, all from the same capture. | `fig:aberration-segments` (a, b) small; text | 1 |
| 28 | Back to the table: the "this work" row filled in (Section 6.2, by the three requirements). Price: $N$ times coarser resolution. Limits: shifts only (severe aberration changes the shape of each view's image, not only its position); flat scenes only, since parallax also shifts the views. That same parallax is what lets a light field form a focal stack, and it shifts each point by its own amount, as the local stage already does; this opens the future work. | Requirements table, completed | 1 |
| 29 | Flexible. Next, two directions. 3D scenes: first an all-in-focus image (the local stage could absorb depth-dependent shifts together with the aberration's), then a true 3D reconstruction from a corrected focal stack, using the about $N$ depth planes per capture. Structured illumination: optical sectioning, keeping each plane of a focal stack free of other depths, without point scanning; and a stripe pattern that breaks dense biological samples into sparse features that are easier to align. Its price: about nine captures instead of one, and the pattern must stay sharp through the aberrating layer. | Text; `fig:axial-parallax` small | 1.5 |
| 30 | Flexible. Where this could lead (author, 2026-12-06), framed as vision, not result: recovering neuronal activity in vivo and in real time, building on light fields' single-exposure volumes (whole-animal neural activity, Prevedel et al. 2014); more ambitiously, non-invasive high-resolution imaging. The path runs through slide 29: all-in-focus, then 3D, then realistic samples. Say plainly that structured illumination gives up the single exposure, which pulls against "real time", so the speaker raises the tension before the audience does. No claims about moving specimens or reprocessing, which the author removed from Chapter 6. | Text | 1 |
| 31 | Take-home: an FLFM records the aberration as shifts between views; aligning globally, then locally, and averaging corrects it; demonstrated on beads under gel and in tissue from a single exposure. Wording follows the English abstract (`overleaf/front/abstract.tex`, first draft 2026-12-08), which tells the story in the talk's order. | Text | 0.5 |

### Backup slides

- B1. Derivations of the three factors (Chapter 3, Appendix B).
- B2. Field of view and sampling: $\alpha$, and the pixel count alone bounds the field (`eq:fov-pixels`, Section 3.4), with the idealized-path limits that the relays remove (Section 3.5).
- B3. Design table (Appendix C), including the as-built axial numbers (axial range 25.8 µm, axial resolution 3.4 µm).
- B4. The local score and settings (Appendix A).
- B5. `fig:trio-eyedrop-dense7` and `fig:trio-chicken-dense`, full size.
- B6. Assumptions of the method: corresponding structure visible in enough views, shifts within the search bounds, a suitable central reference.
- B7. The full optical path with both cameras (Appendix C).

## Timing

| Segment | Core (min) | Flexible (min) |
|---|---|---|
| 1. The problem | 4 | |
| 2. How it is corrected today | 4 | |
| 3. Light fields | 6 | |
| 4. Aberrations as shifts | 5.5 | |
| 5. Our instrument | 2 | |
| 6. Reconstruction | 4 | |
| 7. Results | 4 | |
| 8. What it means | 2.5 | 2.5 |
| Total | 32 | 34.5 with flexible slides (35 with the optional agenda) |

To reach about 28 minutes: merge slides 18 and 19; fold slide 24 into slide 23;
merge slides 10 and 11; drop slides 29 and 30 to one line on slide 31.

## Left to the builder

- Slide template, colors, fonts, and the progress strip.
- Exact slide titles (each states its message as a sentence) and speaker notes.
- How each figure is split into builds, within the derivatives listed above.
- Citations on slides: short form (author, year) in a footer line.
