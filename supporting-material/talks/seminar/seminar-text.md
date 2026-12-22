# Seminar deck: text copy

Generated from `seminar.pptx` by `export-text.py`. Do not edit by hand:
the deck is the master, and this file only makes its changes visible in Git diffs.

## Section: 1. The problem

### Slide 1 · id 1 · Light Field Microscopy for High-Speed High-Fidelity Recovery of Aberrated Fluorescent Scenes

- Layout: TITLE

**Text 0**

> Itai Osiroff  ·  M.Sc. seminar
> Supervisor: Prof. Anat Levin  ·  Faculty of Electrical and Computer Engineering, Technion
> [date]

**Speaker notes** (16 / 40 words)

> [DRAFT: the slide message from the design; write the notes here.]
> Title slide. Who I am, who supervised the work, and the one-line question of the talk.

### Slide 2 · id 2 · The sample blurs the beads, and differently in each place

- Layout: CONTENT
- Footer: 2 · The problem

**2-image-1**

> IMAGE
> Conventional camera, through the gel: conventional panel of fig:trio-eyedrop-dense6 (arcs near the top, short streaks near the bottom)
> Animation: Zoom to the top arcs, then to the bottom streaks, in both panels at once

**2-image-2**

> IMAGE
> Validation camera, from below, without the gel: same field, candidate-outputs/figures-source/validation_17_6_dense6_eyedrop/selected/assets/
> Animation: Zooms in step with the left panel

**Speaker notes** (67 / 140 words)

> [DRAFT: the slide message from the design; write the notes here.]
> These are 2 µm beads, seen through a drop of gel. On the left, a normal camera looking through the gel: near the top they are wide arcs, near the bottom short streaks, so the blur changes across the image. On the right, the same beads seen from below, without the gel in the way: compact spots. The difference is what the sample does to the light.

### Slide 3 · id 3 · Imaging a 3D sample plane by plane is slow

- Layout: CONTENT
- Footer: 3 · The problem

**3-text-1**

> TEXT
> Two short lines: fluorescence (excite at one color, image the glow at another); biology is 3D, and plane-by-plane imaging is slow and exposes the sample to more light

**3-drawing-2**

> DRAWING  (native shapes)
> A simple stack of planes, native shapes
> Animation: Planes build one at a time (fade), to show the scanning

**Speaker notes** (32 / 100 words)

> [DRAFT: the slide message from the design; write the notes here.]
> Fluorescence lights up tagged structures: excite at one color, image the glow at another. Biology is 3D, and imaging it plane by plane is slow and exposes the sample to more light.

### Slide 4 · id 4 · The sample dents the wave, differently in each place

- Layout: CONTENT
- Footer: 4 · The problem

**4-drawing-1**

> DRAWING  (native shapes)
> fig:aberration-segments without lenslets or fit, redrawn (overleaf/figures/ch04/aberration-segments.tex)
> Animation: Morph: the wavefront grows from the emitter and dents as it crosses the sample. Build 2: a second emitter with its own dents (animation priority 3)

**Speaker notes** (42 / 140 words)

> [DRAFT: the slide message from the design; write the notes here.]
> The sample bends the light, and differently in each place. Light leaves an emitter as a smooth spherical wave; inside the sample the wave gets dented. A second emitter, elsewhere, gets different dents, which is why the blur on slide 2 changes.

## Section: 2. How it is corrected today

### Slide 5 · id 5 · Deconvolution needs a PSF for every region

- Layout: CONTENT
- Footer: 5 · How it is corrected today

**5-drawing-1**

> DRAWING  (native shapes)
> A sharp spot blurring into the point spread function (PSF), using the beads of slide 2
> Animation: Fade: point, then blur

**5-drawing-2**

> DRAWING  (native shapes)
> The image cut into a grid of regions, a "?" over each
> Animation: Fade builds, region by region

**Speaker notes** (45 / 130 words)

> [DRAFT: the slide message from the design; write the notes here.]
> Deconvolution: the image of a single point, its point spread function (PSF), describes the blur; if you know the PSF exactly, software can undo the blur. But you must know it, and when it changes across the image you need a PSF for every region.

### Slide 6 · id 6 · Adaptive optics: extra hardware, one region at a time

- Layout: CONTENT
- Footer: 6 · How it is corrected today

**6-drawing-1**

> DRAWING  (native shapes)
> fig:flfm-path relabeled as a Shack–Hartmann sensor (overleaf/figures/ch03/flfm-simple-path.tex), with a deformable mirror
> Animation: Morph: a dented wave hits the mirror, the mirror bends, the wave leaves flat. Build 2: the corrected region lights up, the rest of the field stays dim

**Speaker notes** (38 / 150 words)

> [DRAFT: the slide message from the design; write the notes here.]
> Adaptive optics (AO) measures the dented wave and flattens it with a mirror that changes shape. It works well, but it needs extra hardware, and one correction holds only in one region, so a large field needs many.

### Slide 7 · id 7 · What we want

- Layout: CONTENT
- Footer: 7 · How it is corrected today

**7-table-1**

> TABLE  (native)
> Requirements table (Chapter 2 opening), built row by row; the "What we want" row stays empty until slide 27
> Animation: Row-by-row fade

**7-table** (table)

|   | One capture | No PSF | No extra hardware | Correction varies across the image |
|---|---|---|---|---|
| Deconvolution |   |   |   |   |
| Adaptive optics |   |   |   |   |
| What we want |   |   |   |   |

**Speaker notes** (18 / 80 words)

> [DRAFT: the slide message from the design; write the notes here.]
> What we want: one capture, no PSF, no extra hardware, and a correction that changes across the image.

### Slide 8 · id 7a · Still to come

- Layout: CONTENT
- Footer: 7a · How it is corrected today · optional

**7a-text-1**

> TEXT
> Optional agenda (decide at rehearsal): Light fields · Aberrations as shifts · Our instrument · Reconstruction · Results · Discussion and what's next

**Speaker notes** (5 / 30 words)

> [DRAFT: optional agenda; decide at rehearsal whether to keep it.]
> The segments still to come.

## Section: 3. Light fields

### Slide 9 · id 8 · A light field keeps the parts of the aperture apart

- Layout: CONTENT
- Footer: 8 · Light fields

**8-drawing-1**

> DRAWING  (native shapes)
> Normal camera: the pupil in colored parts, all merging into one blur
> Animation: Morph: the colors merge

**8-drawing-2**

> DRAWING  (native shapes)
> Light-field microscope (LFM): the same colored parts land apart
> Animation: Morph: the colors land apart

**Speaker notes** (51 / 110 words)

> [DRAFT: the slide message from the design; write the notes here.]
> A normal camera adds up the light from the whole aperture, so the dents of all its parts mix into one blur. A light-field microscope (LFM) keeps the parts apart. We use the Fourier light-field microscope (FLFM, next slide), which is simpler to build; the single exposure also makes it fast.

### Slide 10 · id 9 · The FLFM: one view per piece of the aperture

- Layout: CONTENT
- Footer: 9 · Light fields

**9-drawing-1**

> DRAWING  (native shapes)
> fig:flfm-path, idealized, no relays, redrawn (overleaf/figures/ch03/flfm-simple-path.tex); reveal it is the sensor drawing of slide 6
> Animation: Morph: the lens array slides into the aperture, the rays split, the views appear one by one

**9-image-2**

> IMAGE
> fig:raw-capture (a): the raw frame of our microscope (overleaf/figures/ch03/raw-capture.pdf)
> Animation: Fade in after the drawing

**Speaker notes** (74 / 140 words)

> [DRAFT: the slide message from the design; write the notes here.]
> The FLFM: one view per piece of the aperture. Small lenses split the aperture, and each sees the whole scene from its own angle, like two eyes, so a point out of focus sits at a different place in each view. Each view is also a little blurrier than the full image; that is the price. Reveal that this is the sensor drawing of slide 6, then the real raw frame of our microscope.

## Section: 4. Aberrations as shifts

### Slide 11 · id 13 · Over one small lens, the dent is nearly a tilt

- Layout: CONTENT
- Footer: 13 · Aberrations as shifts

**13-drawing-1**

> DRAWING  (native shapes)
> fig:aberration-segments (a), redrawn (overleaf/figures/ch04/aberration-segments.tex)
> Animation: Wipe: the straight green fit is drawn lens by lens over the dented wave

**Speaker notes** (20 / 130 words)

> [DRAFT: the slide message from the design; write the notes here.]
> Follow one emitter's dented wave to the lenses. Over each small lens, the dent is close to a straight tilt.

### Slide 12 · id 14a · One small lens: a flat piece of the wave lands in the center

- Layout: CONTENT
- Footer: 14a · Aberrations as shifts

**label-wave**

> piece of the wave

**label-lens**

> one small lens

**label-view**

> its view

**Speaker notes** (25 words, part of 14)

> [DRAFT notes, for the author to rewrite.]
> Take one small lens, and a flat piece of the wave. The lens focuses it to a point, right in the center of its view.

### Slide 13 · id 14b · Tilt the wave, and its image shifts

- Layout: CONTENT
- Footer: 14b · Aberrations as shifts

**!!shift-a-label**

> a

**label-wave**

> piece of the wave

**label-lens**

> one small lens

**label-view**

> its view

**14-equation-1**

> f(x−a)   ⟷   e^−i2πua F(u)

**14-eq-caption-1**

> the image, shifted

**14-eq-caption-2**

> the wave, tilted

**Speaker notes** (55 words, part of 14)

> Now tilt that piece. The point stays just as sharp, but it lands somewhere else: the image has shifted.
> This is the Fourier shift theorem: a shift by a is a linear phase in the Fourier plane. Our lenses sit in that plane, so the tilt of the wave sets the shift of the view.
> [Click: the theorem, then its captions. The tilt is the linear phase in u, its slope is a.]

### Slide 14 · id 14c · An aberration tilts each piece, so each view shifts by its own amount

- Layout: CONTENT
- Footer: 14c · Aberrations as shifts

**label-wave**

> wave

**label-lenses**

> lenses

**label-views**

> views

**14-caption**

> One bead, seven views,
> seven positions

**Speaker notes** (31 words, part of 14)

> Now the whole wave. The sample has dented it, and over each lens the dent is nearly a tilt. Each tilt is different, so each view shifts by its own amount.
> [Drawn as one column of the 7×7 views, so the shifts here are only up and down.]

### Slide 15 · id 14d · A normal camera adds the shifted copies into a blur

- Layout: CONTENT
- Footer: 14d · Aberrations as shifts

**label-wave**

> wave

**label-lenses**

> lenses

**label-views**

> views

**14-cam-label**

> Normal camera
> adds the shifted copies:
> a blur

**Speaker notes** (34 words, part of 14)

> A normal camera adds all the pieces in one image, so the shifted copies land next to each other and we get a streak. This is the blur from the start of the talk.

### Slide 16 · id 14e · Kept apart, the views can be shifted back and averaged: a dot

- Layout: CONTENT
- Footer: 14e · Aberrations as shifts

**label-wave**

> wave

**label-lenses**

> lenses

**label-views**

> views

**14-cam-label**

> Normal camera
> adds the shifted copies:
> a blur

**14-lf-label**

> Light field
> aligns the views,
> then averages: a dot

**Speaker notes** (52 words, part of 14)

> The light field recorded each view separately. So we can measure each shift, shift each view back until they agree, and average. The copies that made a streak now make a dot. This is the whole idea of the talk: the aberration is a set of shifts, and shifts we can undo.
> [If asked: the dot is as wide as the bead in one view, not as sharp as the full aperture could give. Alignment makes the views agree with the center view; we do not claim the true bead position.]

### Slide 17 · id 14f · In our microscope: the same beads, shifted between two views

- Layout: CONTENT
- Footer: 14f · Aberrations as shifts

**14-label-center**

> Center view

**14-label-top**

> Top view: the clusters sit higher

**14-scale-label**

> 100 µm

**Speaker notes** (35 words, part of 14)

> Here is the same thing in a real capture, through tissue. The same window, in the center view and in the top view. Watch the crosshair: in the top view the bead clusters sit higher.
> [Click: the left panel flickers between the two views, twice.]

### Slide 18 · id 15 · Defocus slides each view in proportion to its position

- Layout: CONTENT
- Footer: 15 · Aberrations as shifts

**15-drawing-1**

> DRAWING  (native shapes)
> A bowl-shaped wave, its tilts growing outward, and the views sliding in proportion
> Animation: Morph: the views slide in proportion to their position. Depth slide of its own still open (TODO 6.4)

**15-equation-2**

> EQUATION  (native)
> phase ∝ r²   ⇒   slope ∝ r   (native PowerPoint equation)
> Animation: Fade in after the Morph

**Speaker notes** (59 / 110 words)

> [DRAFT: the slide message from the design; write the notes here.]
> Defocus is the simplest dent: its tilt grows steadily from the center of the aperture, so each view slides in proportion to its position. This is the out-of-focus shift of slide 9, and one number, the depth, sets all of it, so refocusing undoes it. A general dent slides each view by its own amount, which must be measured.

### Slide 19 · id 16 · Different emitters, different shifts

- Layout: CONTENT
- Footer: 16 · Aberrations as shifts

**16-drawing-1**

> DRAWING  (native shapes)
> fig:aberration-segments (b), redrawn
> Animation: Build: the second emitter appears with its own fit and arrows

**Speaker notes** (11 / 90 words)

> [DRAFT: the slide message from the design; write the notes here.]
> Different emitters, different slides: the correction must change across the image.

## Section: 5. Our instrument

### Slide 20 · id 18 · Our microscope: 7×7 views over about 550 µm

- Layout: CONTENT
- Footer: 18 · Our instrument

**18-drawing-1**

> DRAWING  (native shapes)
> fig:flfm-full-path simplified to the idealized path with no relays, redrawn (overleaf/figures/ch03/flfm-full-path.tex); numbers: N = 7, 2.58 µm per view, about 550 µm of field
> Animation: Build: the path draws left to right. Morph: the flip mirror turns, light goes to the normal camera. Build: the validation camera appears below the slide

**Speaker notes** (72 / 140 words)

> [DRAFT: the slide message from the design; write the notes here.]
> Our microscope: 7×7 views, each resolving 2.58 µm, about the size of our 2 µm beads, over about 550 µm of the sample. Seven views balance a finer reading of the dents against blurrier views. Two more cameras see the same beads: a flip mirror sends the light to a normal camera, and a camera below the slide, the validation camera of slide 2, sees them without the sample in the way.

## Section: 6. Reconstruction

### Slide 21 · id 20 · Global, then local

- Layout: CONTENT
- Footer: 20 · Reconstruction

**20-drawing-1**

> DRAWING  (native shapes)
> fig:raw-capture (a) cut into its 49 views (animation priority 2)
> Animation: Morph: the grid lifts the views off the frame into a stack; the views slide into register; their average fades in; small per-pixel arrows appear for the local stage

**20-drawing-2**

> DRAWING  (native shapes)
> Simplified fig:reconstruction-sequence (overleaf/figures/ch04/reconstruction-sequence.tex)
> Animation: Last build

**20-equation-3**

> EQUATION  (native)
> d^g_ij = argmax_s Σ V_cc(y,x) V_ij(y − s_y, x − s_x)        I_rect = (1/N²) Σ_ij V^ℓ_ij   (native PowerPoint equations)
> Animation: Each appears with its stage

**Speaker notes** (50 / 190 words)

> [DRAFT: the slide message from the design; write the notes here.]
> Global, then local. Cut the frame into its 49 views; slide each view as a whole to match the center view and average them (after global alignment); then let every pixel of every view slide on its own to match that average, and average again (final). Global alignment generalizes refocusing.

### Slide 22 · id 21 · One shift per view is not enough

- Layout: CONTENT
- Footer: 21 · Reconstruction

**21-drawing-1**

> DRAWING  (native shapes)
> fig:single-view-alignment panels, redrawn as a sequence (overleaf/figures/ch04/single-view-alignment.pdf)
> Animation: Motion: global alignment moves both regions by the same amount. Build: what is left points in opposite directions. Morph: the local stage brings each region into place

**Speaker notes** (15 / 140 words)

> [DRAFT: the slide message from the design; write the notes here.]
> One slide per view is not enough: within one view, two regions need opposite corrections.

## Section: 7. Results

### Slide 23 · id 23 · Gel drop: global alignment does most of the work

- Layout: CONTENT
- Footer: 23 · Results

**23-image-1**

> IMAGE
> Conventional (fig:trio-eyedrop-dense6)
> Animation: Fade in place: conventional, then after global alignment, then final; then the panels slide apart into the trio

**23-image-2**

> IMAGE
> After global alignment (G)

**23-image-3**

> IMAGE
> Final (I_rect); orange inset zooms

**23-chart-4**

> CHART  (native)
> Native line chart from overleaf/figures/ch05/profile-eyedrop-dense6.csv (dip about 0.72 → 0.60 → 0.45)
> Animation: Wipe: the three curves one at a time

**Speaker notes** (65 / 190 words)

> [DRAFT: the slide message from the design; write the notes here.]
> Gel drop: global alignment does most of the work. The drop covers the beads, so the dents change gradually across the image. The image of slide 2 returns, and the arcs collapse into spots; in the orange inset one long patch becomes three spots. Along the line through two beads, local refinement deepens the gap: the dip falls from about 0.72 to 0.60 and 0.45.

### Slide 24 · id 25 · First tissue slice: local refinement matters more

- Layout: CONTENT
- Footer: 25 · Results

**25-image-1**

> IMAGE
> Conventional (fig:trio-chicken-sparse)
> Animation: Same fade sequence as slide 23

**25-image-2**

> IMAGE
> After global alignment (G)

**25-image-3**

> IMAGE
> Final (I_rect)

**25-chart-4**

> CHART  (native)
> Native line chart from overleaf/figures/ch05/profile-chicken-sparse.csv (one hump → two peaks; dip about 0.74 → 0.58)
> Animation: Wipe, one curve at a time

**Speaker notes** (74 / 170 words)

> [DRAFT: the slide message from the design; write the notes here.]
> First tissue slice: local refinement matters more. A slice of chicken breast on its own bead slide; the tissue is uneven throughout, so the dents change from bead to bead. This is the capture of the raw frame. Global alignment gives most beads a compact core inside a faint halo; local refinement splits an elongated patch into two cores: one broad hump becomes two peaks, and the dip deepens from about 0.74 to 0.58.

### Slide 25 · id 26 · Second tissue slice: a different division of labor

- Layout: CONTENT
- Footer: 26 · Results

**26-image-1**

> IMAGE
> Conventional (fig:trio-chicken-dense)
> Animation: Same fade sequence as slide 23; no profile

**26-image-2**

> IMAGE
> After global alignment (G)

**26-image-3**

> IMAGE
> Final (I_rect)

**Speaker notes** (33 / 100 words)

> [DRAFT: the slide message from the design; write the notes here.]
> Second tissue slice: the two stages divide the work differently. Global alignment already separates a bright cluster into beads, but leaves the isolated beads above it diffuse; local refinement gives them compact centers.

## Section: 8. Discussion and what's next

### Slide 26 · id 27 · Discussion

- Layout: CONTENT
- Footer: 27 · Discussion and what's next

**27-drawing-1**

> DRAWING  (native shapes)
> Two light cones widening from two emitters toward a dented layer
> Animation: Morph: with the layer far away the footprints overlap; with it close they separate

**27-table-1**

> TABLE  (native)
> The requirements table of slide 7 returns; the "This work" row fills in
> Animation: Build 2: check by check

**27-table** (table)

|   | One capture | No PSF | No extra hardware | Correction varies across the image |
|---|---|---|---|---|
| Deconvolution |   |   |   |   |
| Adaptive optics |   |   |   |   |
| This work |   |   |   |   |

**Speaker notes** (95 / 210 words)

> [DRAFT: the slide message from the design; write the notes here.]
> Discussion. How much of the dent the field shares sets the balance between the stages: light from two nearby emitters crosses nearly the same part of a distant layer but different parts of a near one. The gel dents mostly at its smooth surface, far above the beads; the tissue lies right on them. Against the requirements: one capture, no PSF, no extra hardware, a correction that changes across the image. The price is resolution, since each view is blurrier than the full image; and the method corrects shifts, on scenes that were flat here.

### Slide 27 · id 29 · What's next

- Layout: CONTENT
- Footer: 29 · Discussion and what's next

**29-text-1**

> TEXT
> Two directions: 3D scenes (an all-in-focus image, then a true 3D reconstruction from a corrected focal stack); structured illumination (thin sections, easier alignment of realistic samples, about nine captures instead of one)
> Animation: Fade builds, one per direction

**29-image-2**

> IMAGE
> fig:axial-parallax, small (overleaf/figures/ch03/axial-parallax.tex)

**Speaker notes** (40 / 140 words)

> [DRAFT: the slide message from the design; write the notes here.]
> What's next: 3D scenes, first an all-in-focus image, then a true 3D reconstruction from a corrected focal stack; and structured illumination, to cut thin sections and to make realistic samples easier to align, at about nine captures instead of one.

### Slide 28 · id 31 · Questions

- Layout: TITLE

**Text 0**

> Light Field Microscopy for High-Speed High-Fidelity Recovery of Aberrated Fluorescent Scenes
> Itai Osiroff  ·  Supervisor: Prof. Anat Levin

**Speaker notes** (3 / 20 words)

> [DRAFT: closing slide, no summary.]
> Thank you. Questions.

## Section: Backup

### Slide 29 · id B0 · Backup

- Layout: DIVIDER

**Speaker notes** (0 words)

> [Backup divider. Not presented.]

### Slide 30 · id B1 · Splitting the aperture, and depth from parallax

- Layout: BACKUP
- Footer: B1 · Backup

**B1-drawing-1**

> DRAWING  (native shapes)
> NA as the cone of angles; each view gets 1/N of it: N times blurrier, focus N² times deeper (Δx = λ/2NA, Range_z = λ/2NA², eq:factors-of-n); cone Morph of the former slide 10; fig:axial-parallax; axial resolution N times coarser; ideal 7×7 numbers (axial range about 22.4 µm, planes about 3.2 µm apart, about N depth planes per capture)

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 31 · id B2 · Field of view and sampling

- Layout: BACKUP
- Footer: B2 · Backup

**B2-drawing-1**

> DRAWING  (native shapes)
> α, and the pixel count alone bounds the field (eq:fov-pixels), with the idealized-path limits that the relays remove

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 32 · id B3 · Design table

- Layout: BACKUP
- Footer: B3 · Backup

**B3-table-1**

> TABLE  (native)
> Design table from Appendix C, including the as-built axial numbers

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 33 · id B4 · Global cross-correlation, local score, settings

- Layout: BACKUP
- Footer: B4 · Backup

**B4-equation-1**

> EQUATION  (native)
> Chapter 4 and Appendix A: global cross-correlation, local score, settings

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 34 · id B5 · The second gel field

- Layout: BACKUP
- Footer: B5 · Backup

**B5-image-1**

> IMAGE
> fig:trio-eyedrop-dense7, full size (overleaf/figures/ch05/trio-eyedrop-dense7.pdf)

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 35 · id B6 · Assumptions of the method

- Layout: BACKUP
- Footer: B6 · Backup

**B6-text-1**

> TEXT
> Corresponding structure visible in enough views; shifts within the search bounds; a suitable central reference

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 36 · id B7 · The full optical path

- Layout: BACKUP
- Footer: B7 · Backup

**B7-drawing-1**

> DRAWING  (native shapes)
> Full path with both cameras and the relays (Appendix C; overleaf/figures/ch03/flfm-full-path.tex)

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 37 · id B8 · Earlier work on splitting the pupil

- Layout: BACKUP
- Footer: B8 · Backup

**B8-text-1**

> TEXT
> Ji et al. 2010; Scrimgeour and Curtis 2012; digital correction in a scanning light-field microscope (Wu et al. 2021), against the single exposure of the FLFM

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 38 · id B9 · Where this could lead

- Layout: BACKUP
- Footer: B9 · Backup

**B9-text-1**

> TEXT
> Vision, not result: neuronal activity in vivo and in real time from fast single-exposure light fields; more ambitiously, non-invasive high-resolution imaging. Say first that structured illumination gives up the single exposure

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 39 · id B10 · Validation camera, first tissue slice

- Layout: BACKUP
- Footer: B10 · Backup

**B10-image-1**

> IMAGE
> validation_2_7_sparse_chicken (candidate-outputs/figures-source/), only if "how do you know the beads are real?" comes up and the supervisor approves showing it

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

## Notes against the design budgets

```text
slide  id    words / budget   anim(s)
    1  1        16 / 40          0
    2  2        67 / 140        15
    3  3        32 / 100        15
    4  4        42 / 140        20
    5  5        45 / 130        10
    6  6        38 / 150        25
    7  7        18 / 80         10
    8  7a        5 / 30          0   (optional)
    9  8        51 / 110        10
   10  9        74 / 140        25
   11  13       20 / 130        10
   12  14      232 / 230        50
   18  15       59 / 110        20
   19  16       11 / 90          5
   20  18       72 / 140        15
   21  20       50 / 190        50
   22  21       15 / 140        25
   23  23       65 / 190        35
   24  25       74 / 170        35
   25  26       33 / 100        15
   26  27       95 / 210        25
   27  29       40 / 140        10
   28  31        3 / 20          0
core          1152 / 2890    live about 17.1 min at 140 wpm, plus animations and 5 s per slide
```
