# Seminar speaker notes

> **Status:** draft
>
> **Reviewed:** 2026-12-17

One block per slide, headed `## <slide id>` with the slide numbers of
`docs/superpowers/specs/2026-12-06-seminar-talk-design.md`. `build.js` reads
this file, puts each block into its slide's speaker notes, and prints the word
count against the slide's budget. Lines starting with `[` are working notes:
they go into the deck but are not counted.

Every block below is still the slide message from the design, not the notes
themselves. Replace it slide by slide.

## 1

[DRAFT: the slide message from the design; write the notes here.]
Title slide. Who I am, who supervised the work, and the one-line question of the talk.

## 2

[DRAFT: the slide message from the design; write the notes here.]
These are 2 µm beads, seen through a drop of gel. On the left, a normal camera looking through the gel: near the top they are wide arcs, near the bottom short streaks, so the blur changes across the image. On the right, the same beads seen from below, without the gel in the way: compact spots. The difference is what the sample does to the light.

## 3

[DRAFT: the slide message from the design; write the notes here.]
Fluorescence lights up tagged structures: excite at one color, image the glow at another. Biology is 3D, and imaging it plane by plane is slow and exposes the sample to more light.

## 4

[DRAFT: the slide message from the design; write the notes here.]
The sample bends the light, and differently in each place. Light leaves an emitter as a smooth spherical wave; inside the sample the wave gets dented. A second emitter, elsewhere, gets different dents, which is why the blur on slide 2 changes.

## 5

[DRAFT: the slide message from the design; write the notes here.]
Deconvolution: the image of a single point, its point spread function (PSF), describes the blur; if you know the PSF exactly, software can undo the blur. But you must know it, and when it changes across the image you need a PSF for every region.

## 6

[DRAFT: the slide message from the design; write the notes here.]
Adaptive optics (AO) measures the dented wave and flattens it with a mirror that changes shape. It works well, but it needs extra hardware, and one correction holds only in one region, so a large field needs many.

## 7

[DRAFT: the slide message from the design; write the notes here.]
What we want: one capture, no PSF, no extra hardware, and a correction that changes across the image.

## 7a

[DRAFT: optional agenda; decide at rehearsal whether to keep it.]
The segments still to come.

## 8

[DRAFT: the slide message from the design; write the notes here.]
A normal camera adds up the light from the whole aperture, so the dents of all its parts mix into one blur. A light-field microscope (LFM) keeps the parts apart. We use the Fourier light-field microscope (FLFM, next slide), which is simpler to build; the single exposure also makes it fast.

## 9

[DRAFT: the slide message from the design; write the notes here.]
The FLFM: one view per piece of the aperture. Small lenses split the aperture, and each sees the whole scene from its own angle, like two eyes, so a point out of focus sits at a different place in each view. Each view is also a little blurrier than the full image; that is the price. Reveal that this is the sensor drawing of slide 6, then the real raw frame of our microscope.

## 13

[DRAFT: the slide message from the design; write the notes here.]
Follow one emitter's dented wave to the lenses. Over each small lens, the dent is close to a straight tilt.

## 14

[DRAFT: the slide message from the design; write the notes here.]
Tilting a wave slides the image it forms, so each view slides by its own amount. A normal camera adds these slid copies, and they blur into the arc of slide 2; the light field keeps them apart, so we slide them back and average them into a dot. Then on real data: the same window in the center and top views, where the bead clusters appear higher.

## 15

[DRAFT: the slide message from the design; write the notes here.]
Defocus is the simplest dent: its tilt grows steadily from the center of the aperture, so each view slides in proportion to its position. This is the out-of-focus shift of slide 9, and one number, the depth, sets all of it, so refocusing undoes it. A general dent slides each view by its own amount, which must be measured.

## 16

[DRAFT: the slide message from the design; write the notes here.]
Different emitters, different slides: the correction must change across the image.

## 18

[DRAFT: the slide message from the design; write the notes here.]
Our microscope: 7×7 views, each resolving 2.58 µm, about the size of our 2 µm beads, over about 550 µm of the sample. Seven views balance a finer reading of the dents against blurrier views. Two more cameras see the same beads: a flip mirror sends the light to a normal camera, and a camera below the slide, the validation camera of slide 2, sees them without the sample in the way.

## 20

[DRAFT: the slide message from the design; write the notes here.]
Global, then local. Cut the frame into its 49 views; slide each view as a whole to match the center view and average them (after global alignment); then let every pixel of every view slide on its own to match that average, and average again (final). Global alignment generalizes refocusing.

## 21

[DRAFT: the slide message from the design; write the notes here.]
One slide per view is not enough: within one view, two regions need opposite corrections.

## 23

[DRAFT: the slide message from the design; write the notes here.]
Gel drop: global alignment does most of the work. The drop covers the beads, so the dents change gradually across the image. The image of slide 2 returns, and the arcs collapse into spots; in the orange inset one long patch becomes three spots. Along the line through two beads, local refinement deepens the gap: the dip falls from about 0.72 to 0.60 and 0.45.

## 25

[DRAFT: the slide message from the design; write the notes here.]
First tissue slice: local refinement matters more. A slice of chicken breast on its own bead slide; the tissue is uneven throughout, so the dents change from bead to bead. This is the capture of the raw frame. Global alignment gives most beads a compact core inside a faint halo; local refinement splits an elongated patch into two cores: one broad hump becomes two peaks, and the dip deepens from about 0.74 to 0.58.

## 26

[DRAFT: the slide message from the design; write the notes here.]
Second tissue slice: the two stages divide the work differently. Global alignment already separates a bright cluster into beads, but leaves the isolated beads above it diffuse; local refinement gives them compact centers.

## 27

[DRAFT: the slide message from the design; write the notes here.]
Discussion. How much of the dent the field shares sets the balance between the stages: light from two nearby emitters crosses nearly the same part of a distant layer but different parts of a near one. The gel dents mostly at its smooth surface, far above the beads; the tissue lies right on them. Against the requirements: one capture, no PSF, no extra hardware, a correction that changes across the image. The price is resolution, since each view is blurrier than the full image; and the method corrects shifts, on scenes that were flat here.

## 29

[DRAFT: the slide message from the design; write the notes here.]
What's next: 3D scenes, first an all-in-focus image, then a true 3D reconstruction from a corrected focal stack; and structured illumination, to cut thin sections and to make realistic samples easier to align, at about nine captures instead of one.

## 31

[DRAFT: closing slide, no summary.]
Thank you. Questions.

## B0

[Backup divider. Not presented.]

## B1

[Backup: answer from here if asked. Not timed.]

## B2

[Backup: answer from here if asked. Not timed.]

## B3

[Backup: answer from here if asked. Not timed.]

## B4

[Backup: answer from here if asked. Not timed.]

## B5

[Backup: answer from here if asked. Not timed.]

## B6

[Backup: answer from here if asked. Not timed.]

## B7

[Backup: answer from here if asked. Not timed.]

## B8

[Backup: answer from here if asked. Not timed.]

## B9

[Backup: answer from here if asked. Not timed.]

## B10

[Backup: answer from here if asked. Not timed.]
