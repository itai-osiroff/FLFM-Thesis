# Seminar Talk Design

> **Status:** active — approved by the author 2026-12-06
>
> **Reviewed:** 2026-12-06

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
  maps, and no raw sensor frame unless it enters the thesis. Text, equations and
  simple tables are allowed where the thesis has no figure.
- The raw-frame figure (`candidate-outputs/figures-source/raw_capture_dense6/`)
  is a thesis candidate for the end of Section 3.4, to be shown to the
  supervisor on 2026-12-08. If it enters the thesis, it becomes a thesis visual:
  slide 9 shows the real views after the schematic, and slide 20 shows the frame
  being cut into views. It is the same capture as the hook image. If it does not
  enter the thesis, it stays out of the talk.
- The thesis is still changing: Chapter 1 was reworked after the 2026-12-06
  meeting, and the supervisor's comments on the full draft are arriving. Slides
  follow the thesis text as it stands when they are built, and every slide is
  checked against the thesis once more before the talk.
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
   lenslet forms a view of the whole scene rather than a spot. The mechanism is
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
5. **Two scenes in full.** The two scenes with line profiles
   (`fig:trio-eyedrop-dense6`, `fig:trio-chicken-sparse`) get full treatment;
   `fig:trio-eyedrop-dense7` and `fig:trio-chicken-dense` appear as thumbnails on
   the summary slide and full size in backup.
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
  and depth of field (Eq. 3.1), the three factors (Eq. 3.2), the Fourier shift
  theorem, and the global cross-correlation. Everything else in words.
- Define on first use: fluorescence, PSF ("the image of a point"), NA ("the cone
  of angles the objective accepts"), pupil, wavefront and phase, aberration,
  view, $N$. Say "the region over which one correction holds" before (or
  instead of) "isoplanatic patch".
- Numbers: the concept slides use the factors $N$, $N$, $N^2$; the instrument
  slide uses the as-built numbers. Do not mix the ideal 7×7 numbers (22.4 µm,
  3.2 µm) with the as-built ones (25.8 µm, 3.4 µm) on one slide.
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
| 8 | A light-field microscope records where light lands and from which direction. LFM (Levoy et al. 2006): microlens array at the image plane, a volume from one exposure (whole-animal neural activity, Prevedel et al. 2014), at the cost of spatial resolution, since pixels are shared between position and angle. FLFM (Guo et al. 2019): array at a plane conjugate to the pupil, so each lenslet forms one view of the whole sample on the sensor. We chose the FLFM because it is simpler to build (Chapter 1, as reworked on 2026-12-06; the reconstruction-speed comparison was cut there and stays out of the talk). | Text, short timeline | 1.5 |
| 9 | One view per piece of the pupil. The pupil is a Fourier plane, so each lenslet sees the scene from one direction. Reveal: the Shack–Hartmann drawing of slide 6, but each lenslet images the whole scene. | Fig. 3.1 with inset | 1.5 |
| 10 | A narrower aperture: coarser, but deeper focus. $\Delta x_o=\lambda/2NA$, depth of field $\lambda/2NA^2$; halving NA doubles one and quadruples the other, yet one image cannot tell depths apart. | Eq. 3.1 | 1 |
| 11 | Each view is a small microscope: $N$ times coarser, $N$ times coarser in depth, $N^2$ times the depth of field. | Eq. 3.2 | 1 |
| 12 | Depth from parallax: an emitter off focus shifts between views in proportion to the view's position, so one capture separates about $N$ depth planes. This is the first thing that shifts the views. | Fig. 3.2 | 1 |

### 4. Aberrations as shifts (5.5 min)

| # | Slide message | Visual | Min |
|---|---|---|---|
| 13 | Follow one emitter to the lenslets: within each segment, replace the distorted wavefront by its mean slope. | Fig. 4.1 (a), full | 1.5 |
| 14 | A tilt is a shift (Fourier shift theorem), so each view moves by its segment's mean slope. A conventional microscope adds the segments, and the shifted copies blur together (slide 2); the FLFM keeps them apart, so we shift back and average. | Shift theorem; derivative of Fig. 4.1 (a) | 1.5 |
| 15 | Defocus is the special case already seen: a quadratic phase gives shifts proportional to the view's position, the parallax of slide 12, set by one number, so refocusing undoes it. A general aberration shifts each view by its own amount, which must be measured. Price: each view is $N$ times coarser, and more segments make it coarser still. | Text | 1 |
| 16 | Different emitters, different shifts: the correction must vary across the field. | Fig. 4.1 (b) | 0.75 |
| 17 | The idea is known; what the single exposure adds. Pupil segmentation (Ji et al. 2010; Scrimgeour and Curtis 2012) images one segment at a time and corrects in hardware; Wu et al. 2021 correct digitally in a scanning LFM, inside a PSF-based reconstruction. The FLFM records all segments at once. | Text | 0.75 |

### 5. Our instrument (2 min)

| # | Slide message | Visual | Min |
|---|---|---|---|
| 18 | Our microscope: $7\times7$ views. NA 0.75; seven views trade finer sampling of the wavefront against coarser views; stock 3 mm lenslets give $NA_{view}\approx0.1$, a view resolution of 2.58 µm (beads are 2 µm) and a depth of field of 25.8 µm, 56 times the objective's. | Fig. 3.3, simplified | 1.25 |
| 19 | A conventional camera on the same path for comparison: a flip mirror sends the light to the light-field camera or to a regular camera. 488 nm excitation, 2 µm fluorescent beads under gel or tissue. | Text | 0.75 |

### 6. Reconstruction (4 min)

| # | Slide message | Visual | Min |
|---|---|---|---|
| 20 | Global, then local. Cut the frame into $7\times7$ views; cross-correlate each with the central view, one shift per view, and average ($G$); then shift every pixel of each view against $G$ and average again (final image). Global alignment generalizes refocusing. | Fig. A.1 (`reconstruction-sequence`), simplified; global cross-correlation | 1.5 |
| 21–22 | One shift per view is not enough. Builds of Fig. 4.2: two regions of one view against the reference; global alignment moves both by the same shift; the residuals point in opposite directions; local refinement registers both. | Fig. 4.2 split into 3–4 builds | 2.5 |

### 7. Results (4 min)

| # | Slide message | Visual | Min |
|---|---|---|---|
| 23 | Under gel, global alignment does most of the work. The drop is dome-shaped, so the aberration changes gradually. Built column by column (back to slide 2): the arcs collapse into spots in $G$; in the orange inset one elongated patch becomes three spots. | `fig:trio-eyedrop-dense6` | 1.5 |
| 24 | Local refinement deepens the gap between two beads: the dip falls from about 0.72 (conventional) to 0.60 ($G$) and 0.45 (final). | Its line profile and inset cuts | 0.5 |
| 25 | In tissue, local refinement matters most. Chicken breast, 100–200 µm, heterogeneous, so the aberration changes from bead to bead. One broad hump becomes two peaks in $G$ (dip about 0.74), and local refinement deepens the dip to about 0.58. | `fig:trio-chicken-sparse` with profile | 1.5 |
| 26 | Four scenes, one pattern: under gel the global stage did most; in tissue the local stage brought the clearest changes. | Thumbnails of all four trios | 0.5 |

### 8. What it means (2.5 min core + 2.5 flexible)

| # | Slide message | Visual | Min |
|---|---|---|---|
| 27 | Global is the single corrector, local the per-region corrections. The global stage removes what the whole field shares and must come first, since the local search is bounded; the local stage follows what changes, here pixel by pixel. | Text | 1 |
| 28 | Back to the table: the "this work" row filled in. Price: $N$ times coarser resolution. Limits: shifts only (severe aberration changes the shape of each view's image, not only its position); flat scenes only (parallax looks like aberration). | Requirements table, completed | 1 |
| 29 | Flexible. Next: 3D scenes (separate parallax, proportional to view position, from aberration shifts, which follow no single parameter), optical sectioning with structured illumination, dimmer and extended biological samples, the $N$ trade-off in simulation. | Text; Fig. 3.2 small | 1.5 |
| 30 | Flexible. Where this could lead (author, 2026-12-06), framed as vision, not result: recovering neuronal activity in vivo and in real time, building on light fields' single-exposure volumes (whole-animal neural activity, Prevedel et al. 2014); more ambitiously, non-invasive high-resolution imaging. The path runs through the future work of slide 29 (3D scenes, biological samples). No claims about moving specimens or reprocessing, which the author removed from Chapter 6. | Text | 1 |
| 31 | Take-home: an FLFM records the aberration as shifts between views; aligning globally, then locally, and averaging corrects it; demonstrated on beads under gel and in tissue from a single exposure. | Text | 0.5 |

### Backup slides

- B1. Derivations of the three factors (Chapter 3, Appendix B).
- B2. Field of view and sampling: $\alpha$, and the pixel count alone bounds the field (Eq. 3.8).
- B3. Design table (Appendix C).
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
