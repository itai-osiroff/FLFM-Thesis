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

**Speaker notes** (40 / 40 words)

> [DRAFT notes, for the author to rewrite.]
> Hello, I'm Itai, and this is my work with Professor Anat Levin. When we look into a sample with a microscope, the sample itself often spoils the image. Today: how one snapshot can also tell us how to repair it.

### Slide 2 · id 2 · The sample blurs the beads, and differently in each place

- Layout: CONTENT
- Footer: 2 · The problem

**2-label-conventional**

> Normal camera, through the gel

**2-caption-arcs**

> wide arcs

**2-caption-streaks**

> short streaks

**2-label-validation**

> Same beads, from the other side, no gel in the way

**Speaker notes** (134 / 140 words)

> [DRAFT notes, for the author to rewrite.]
>
> These are fluorescent beads under a drop of clear gel: lit in one color, they glow in another. Each is practically a point, two microns across, so in a good image it should be a small dot. This is what a normal camera sees through the gel.
>
> [Click 1: arcs.]
>
> Look closely here: every bead is smeared into a wide arc.
>
> [Click 2: streaks.]
>
> Further down, in the same image, the beads are short streaks instead. So the blur is not one blur. It changes from place to place.
>
> [Click 3: validation camera. Pause, let them compare.]
>
> And here are the same beads from the other side, with no gel in the way. Compact dots. Match them one by one: this arc is this bead. So the beads are fine. The difference is what the gel did to the light. Undoing that is the subject of this talk.
>
> [The second camera is the validation camera, introduced on slide 18. The two images have separate display windows, so compare shapes, not brightness. The zooms are brightened equally.]

### Slide 3 · id 4a · Light leaves an emitter as a smooth, round wave

- Layout: CONTENT
- Footer: 4a · The problem

**4-label-sample**

> sample

**4-caption**

> One emitter:
> a smooth, round wave

**Speaker notes** (38 words, part of 4)

> [DRAFT notes, for the author to rewrite.]
> So what does a sample do to light? Take one emitter, one glowing point, like one of our beads. Its light leaves as a wave, smooth and round, like the rings around a stone dropped in a pond.

### Slide 4 · id 4b · The sample dents the wave: an aberration

- Layout: CONTENT
- Footer: 4b · The problem

**4-label-sample**

> sample

**4-caption**

> Emitter 1:
> some parts fall behind,
> others get ahead: dents

**4-label-ideal**

> Dashed: the wave without the sample

**Speaker notes** (54 words, part of 4)

> But this pond has rocks in it. In some places light travels a bit slower, in others a bit faster. So parts of the wave fall behind, others get ahead, and it comes out dented. The dashed line shows it without the sample. The dents are called an aberration, and they blur the image.

### Slide 5 · id 4c · The sample dents the wave, differently in each place

- Layout: CONTENT
- Footer: 4c · The problem

**4-label-sample**

> sample

**4-caption**

> Emitter 2:
> another path,
> different dents

**4-caption-1**

> Emitter 1:
> its own dents

**4-label-ideal**

> Dashed: the wave without the sample

**Speaker notes** (49 words, part of 4)

> Now a second emitter, elsewhere in the same sample. Its light takes another path, so it gets other dents. That is why the blur changed from place to place: arcs near the top, streaks near the bottom. So no single correction can be exactly right for the whole image.

## Section: 2. How it is corrected today

### Slide 6 · id 5a · The image of one point: the point spread function (PSF)

- Layout: CONTENT
- Footer: 5a · How it is corrected today

**5-t-point**

> one point

**5-t-psf**

> its image: the PSF

**5-t-go**

> microscope and sample

**5-t-back**

> software

**5-t-known**

> Deconvolution: if the PSF is known, software can undo the blur

**Speaker notes** (62 words, part of 5)

> [DRAFT notes, for the author to rewrite.]
> [Clock: about 3 min here at a calm pace, 3.5 if speaking slowly.]
> How is this corrected today? One way is to fix the image, in software. Take one point. The microscope and the sample together turn it into a blur. The image of a single point has a name: the point spread function, or PSF.
> [Click: the way back.]
> If we know the PSF, software can work backwards and undo much of the blur. This is called deconvolution.

### Slide 7 · id 5b · Deconvolution needs a PSF for every region

- Layout: CONTENT
- Footer: 5b · How it is corrected today

**5-label**

> Normal camera, through the gel

**5-t-arcs**

> an arc here

**5-t-streaks**

> a streak there

**5-q-00**

> ?

**5-q-01**

> ?

**5-q-02**

> ?

**5-q-03**

> ?

**5-q-10**

> ?

**5-q-11**

> ?

**5-q-12**

> ?

**5-q-13**

> ?

**5-q-20**

> ?

**5-q-21**

> ?

**5-q-22**

> ?

**5-q-23**

> ?

**5-q-30**

> ?

**5-q-31**

> ?

**5-q-32**

> ?

**5-q-33**

> ?

**5-q-40**

> ?

**5-q-41**

> ?

**5-q-42**

> ?

**5-q-43**

> ?

**5-q-50**

> ?

**5-q-51**

> ?

**5-q-52**

> ?

**5-q-53**

> ?

**5-q-60**

> ?

**5-q-61**

> ?

**5-q-62**

> ?

**5-q-63**

> ?

**5-t-every**

> A PSF for
> every region,
> and none is known
> in advance

**Speaker notes** (58 words, part of 5)

> But we must know it. Here is our gel image again.
> [Click: two regions.]
> Here a bead becomes an arc, and there a streak. Two different PSFs, in one image.
> [Click: the grid.]
> So we need a PSF for every region, and every question mark here must be modeled, measured or estimated. Any error in it shows up in the image as an artifact.
> [The grid is only a drawing: we do not know the true size of a region. The zooms are brightened, as on slide 2.]
> [If asked who did it region by region: Kam et al. 2001, on beads (Chapter 2); defense Q-038.]

### Slide 8 · id 6a · Adaptive optics (AO): first, measure the dented wave

- Layout: CONTENT
- Footer: 6a · How it is corrected today

**label-1**

> sample

**label-objective**

> objective

**label-wave**

> wave

**label-mirror**

> mirror, flat

**label-sensor**

> wavefront sensor
> measures the wave

**image-label-1**

> Emitter 1
> blurred

**Speaker notes** (49 words, part of 6)

> [DRAFT notes, for the author to rewrite.]
> The other way is to fix the light itself, before it becomes an image. This is adaptive optics, AO. The dented wave of one emitter reflects off a mirror and reaches a sensor, which measures its shape. For now the mirror is flat, so the image is still blurred.
> [If asked: a beam splitter sends part of the light to the imaging camera; it is left out. The dents, and the bends of the mirror, are drawn much larger than in reality.]
> [If asked how the sensor works: the common kind, Shack–Hartmann, is small lenses and a camera; the tilt of the wave over each lens shifts its spot. Slides 13 and 14 explain this.]
> [If asked: many microscopes leave out the sensor and try mirror shapes instead, judging by the image. That costs captures: 23 images to correct 11 modes in Débarre et al. (Chapter 2).]

### Slide 9 · id 6b · Then a mirror that changes shape flattens the wave

- Layout: CONTENT
- Footer: 6b · How it is corrected today

**label-1**

> sample

**label-objective**

> objective

**label-wave**

> wave

**label-mirror**

> mirror, bent

**label-sensor**

> wavefront sensor
> measures the wave

**6-loop-label**

> sets the mirror
> shape

**image-label-1**

> Emitter 1
> clear

**Speaker notes** (46 words, part of 6)

> Now the mirror bends to follow the dents. The parts that were ahead travel a longer way, so the wave leaves flat, and the image is clear. It is a bit like noise-cancelling headphones: measure the disturbance, then add its opposite. And it works very well.

### Slide 10 · id 6c · Adaptive optics: extra hardware, one region at a time

- Layout: CONTENT
- Footer: 6c · How it is corrected today

**label-1**

> sample

**label-objective**

> objective

**label-wave**

> wave

**label-mirror**

> mirror, bent
> for Emitter 1

**label-sensor**

> wavefront sensor
> measures the wave

**image-label-1**

> Emitter 1
> clear

**image-label-2**

> Emitter 2
> still blurred

**6-caption**

> Each region needs
> its own mirror shape

**Speaker notes** (60 words, part of 6)

> But it needs extra hardware, and every measurement costs time and light. And look at the second emitter. Its wave has other dents, so the same mirror does not flatten it. It is like one pair of glasses for a whole classroom. One mirror shape holds in one region only, so a large field needs many, one after the other.
> [Emitter 2 is off to the side, which also tilts its whole wave. That common tilt is left out, as on slide 16.]

### Slide 11 · id 7 · What we want: all four at once

- Layout: CONTENT
- Footer: 7 · How it is corrected today

**7-t-price**

> The price, with a light field: coarser resolution

**table-head** (table)

|   | One capture | Aberration found from the capture itself | No active hardware | Correction varies across the image |
|---|---|---|---|---|

**row-deconvolution** (table)

| Deconvolution | ✓ | needs a known PSF | ✓ | needs a PSF per region |
|---|---|---|---|---|

**row-ao** (table)

| Adaptive optics | ✗ | measured separately | ✗ | one region at a time |
|---|---|---|---|---|

**row-want** (table)

| What we want | ○ | ○ | ○ | ○ |
|---|---|---|---|---|

**Speaker notes** (96 / 100 words)

> [DRAFT notes, for the author to rewrite.]
> Let's keep score.
> [Click: deconvolution.]
> Deconvolution works on one capture, with no active hardware. But the PSF must be known, one for each region.
> [Click: adaptive optics.]
> Adaptive optics measures the aberration, but separately, with a sensor or many trial images. And it needs active hardware, one region at a time.
> [Click: what we want.]
> We would like all four. One capture, because living samples move, and light can harm them. And the aberration should come from that same capture. Can one capture really give us all that?
> [Click: the price.]
> With a light field it can, at a price: coarser resolution. Let's see where both come from.
> [Active hardware: a part that changes shape to correct the light, such as the mirror of slide 6. Our microscope has a fixed lens array of its own; if asked, defense Q-007.]
> [How much: slide 9a.]
> [If asked whether adaptive optics measures the PSF: in effect, yes. The measured wave gives the PSF of that region. The difference is that it is measured separately, not from the image capture itself.]
> [If asked about blind deconvolution: it does estimate the PSF from the image itself, but it needs added assumptions and long computation (Chapter 2).]

### Slide 12 · id 7a · Still to come

- Layout: CONTENT
- Footer: 7a · How it is corrected today · optional

**7a-text-1**

> TEXT
> Optional agenda (decide at rehearsal): Light fields · Aberrations as shifts · Our instrument · Reconstruction · Results · Discussion and what's next

**Speaker notes** (5 / 30 words)

> [DRAFT: optional agenda; decide at rehearsal whether to keep it.]
> The segments still to come.

## Section: 3. Light fields

### Slide 13 · id 8a · A normal camera: one large lens, one image

- Layout: CONTENT
- Footer: 8a · Light fields

**label-sample**

> sample

**label-objective**

> objective

**label-lens**

> one large lens

**8-label-image**

> one image

**8-caption**

> Emitter 1: blurred

**Speaker notes** (42 words, part of 8)

> [DRAFT notes, for the author to rewrite.]
> [Clock: about 7 min here at a calm pace, 7.5 if speaking slowly.]
> Start with what we know: a normal camera on a microscope. Take one emitter. Its wave leaves the sample dented, passes the objective, and one large lens brings all of it to one image. With the dents, that image is a blur.
> [The image is upside down, as a lens forms it. The other two emitters are dimmed. The shape of each blur is computed from a wave with these dents; it is an example, not a measurement.]

### Slide 14 · id 8b · Every emitter gets its own blur, all in one image

- Layout: CONTENT
- Footer: 8b · Light fields

**label-sample**

> sample

**label-objective**

> objective

**label-lens**

> one large lens

**8-label-image**

> one image

**8-caption**

> Different dents, different blurs

**Speaker notes** (36 words, part of 8)

> Now more emitters. Each one sends its light through another part of the sample, so each arrives with its own dents and gets its own blur. And all of it lands in one image, already mixed.
> [The three waves are drawn one behind the other only to tell them apart; they cross the same space. An emitter off to the side also tilts its whole wave; that common tilt is left out.]
> [How the dents become a blur comes on 14d.]

### Slide 15 · id 8c · A light-field camera: many small lenses, many images

- Layout: CONTENT
- Footer: 8c · Light fields

**label-sample**

> sample

**label-objective**

> objective

**8-label-camera**

> Normal camera: one image

**label-lenses**

> small lenses

**label-views**

> views

**8-label-lf**

> Light field: many images
> every small lens forms
> its own image
> of the whole scene

**Speaker notes** (68 words, part of 8)

> So let's change one thing: take out the large lens.
> [Click: the small lenses.]
> In its place, put an array of small ones.
> [Click: the images, one by one.]
> Each small lens forms its own image of the whole scene, all in one exposure. This is a light field. And look closely: the emitters are compact again, only not in quite the same places in every image. Remember these small differences. The whole method is built on them.
> [Drawn from the side: this is one column of seven lenses. The real array is seven by seven, slide 9b.]
> [If asked: we use the Fourier light-field microscope, the FLFM of the next slide, because it is simpler to build.]

### Slide 16 · id 9a · The FLFM: N lenses across, each view at 1/N of the resolution

- Layout: CONTENT
- Footer: 9a · Light fields

**label-sample**

> clear sample

**label-objective**

> objective

**label-lenses**

> small lenses

**label-aperture**

> in the aperture

**label-views**

> views

**9-name**

> Fourier light-field
> microscope (FLFM)

**count-0**

> 1

**count-1**

> 2

**count-2**

> 3

**count-3**

> 4

**count-4**

> 5

**count-5**

> 6

**count-6**

> 7

**9-label-n**

> N = 7

**9-t-view**

> One view
> 1/N of the
> aperture

**9-t-normal**

> Normal
> camera
> the whole
> aperture

**9-t-price**

> 1/N of the resolution

**Speaker notes** (104 words, part of 9)

> [DRAFT notes, for the author to rewrite.]
> This is the kind we use, the Fourier light-field microscope, FLFM. For a moment, let's take the dents away: flat waves, and all the views agree. The small lenses sit in the aperture, the opening that all the light passes through.
> [Click: count the lenses.]
> We have seven lenses across. Call this number N.
> [Click: one view, enlarged.]
> Each lens gives one view: the whole scene, from its own angle, like two eyes. But it gets only one part in N of the aperture.
> [Click: the normal camera.]
> A normal camera uses the whole aperture. In the view, every point is N times wider. So this is the price: one part in N of the resolution.
> [Not to scale, except the points: those of the view are drawn seven times as wide. N counts lenses along one direction; the resolution drops by N in each direction.]
> [If asked why the views looked sharper than the normal camera on 8c: there the sample's dents blurred the normal image by more than this. A small lens sees each dent as nearly a tilt, which moves the spot and hardly blurs it (slides 13 and 14).]
> [If asked about the angle: emitters in focus sit at the same place in every view; the angle matters for depth, backup B11.]
> [If asked for numbers: the factor N is for an ideal fill, against the full aperture without a sample. In our microscope the pixels, not the lenses, set the limit: about 4 µm (defense Q-025).]

### Slide 17 · id 9b · Our raw frame: many small images of the same beads

- Layout: CONTENT
- Footer: 9b · Light fields

**9-label-frame**

> One exposure of our microscope

**9-caption-grid**

> 7 × 7 views,
> one per lens

**9-label-view**

> One of the views: the whole scene

**Speaker notes** (57 words, part of 9)

> And this is what our camera really records, in one exposure. It is the gel drop from the beginning of the talk.
> [Click: the grid.]
> Each square is one lens, so one view: seven by seven.
> [Click: the center view.]
> Look inside one of them. It is a complete image of the scene. So what does a dented wave do to these small images?
> [If asked: the corners are dark because the aperture is round and the grid is square, so the outermost views get less light. They are also slightly cut, because the Fourier lens and the filters on it are a little too small for the full field at the edge of the grid (Appendix C, Vignetting). It does not affect the method. This is the capture of the first gel field, slides 2 and 23.]

## Section: 4. Aberrations as shifts

### Slide 18 · id 13a · The dented wave travels toward the small lenses

- Layout: CONTENT
- Footer: 13a · Aberrations as shifts

**13-caption-1**

> One emitter,
> one dented wave

**!!13-label-emitter**

> emitter

**!!label-sample**

> sample

**!!label-objective**

> objective

**!!label-wave**

> wave

**!!label-lenses**

> lenses

**Speaker notes** (28 words, part of 13)

> [DRAFT notes, for the author to rewrite.]
> [Clock: about 10 min here at a calm pace, 11 if speaking slowly.]
> Let's put the dents back, and follow one emitter. Its wave starts out round, leaves the sample dented, passes the objective, and travels on toward the small lenses.

### Slide 19 · id 13b · Each small lens sees nearly a straight tilt

- Layout: CONTENT
- Footer: 13b · Aberrations as shifts

**13-caption-1**

> Each lens gets
> one piece of the wave

**13-caption-2**

> Each piece is nearly
> a straight tilt

**label-tilts**

> local tilts

**!!13-label-emitter**

> emitter

**!!label-sample**

> sample

**!!label-objective**

> objective

**!!label-wave**

> wave

**!!label-lenses**

> lenses

**Speaker notes** (54 words, part of 13)

> [The wave moves up to the lenses.]
> Here it arrives, and the lenses cut it into seven pieces, one for each lens.
> [Click: the straight lines, beside the wave.]
> Each piece is a little curved. But we are engineers: look at a small enough piece of a curve, and it is nearly a straight line. So the lenses see the wave as seven straight tilts, or very nearly.
> [Click: a frame around the last lens.]
> [The dents are drawn much larger than in reality.]

### Slide 20 · id 13c · Zoom in on one lens: what does its tilt do?

- Layout: CONTENT
- Footer: 13c · Aberrations as shifts

**13-label-piece**

> piece of
> the wave

**13-label-tilt**

> its straight
> tilt

**label-lens**

> one small lens

**13-question**

> What does a tilt
> do to the image?

**Speaker notes** (35 words, part of 13)

> Let's zoom in on the last one. In blue, its piece of the wave, a little curved. In green, the straight tilt that comes closest to it. What does this tilt do to the image?
> [The dashed line is the same tilt, laid over the piece.]

### Slide 21 · id 14a · One small lens: a flat piece of the wave lands in the center

- Layout: CONTENT
- Footer: 14a · Aberrations as shifts

**label-wave**

> piece of the wave

**label-lens**

> one small lens

**label-view**

> its view

**Speaker notes** (22 words, part of 14)

> [DRAFT notes, for the author to rewrite.]
> First, suppose this piece were flat, no dent. The lens focuses it to a point, right in the center of its view.

### Slide 22 · id 14b · Tilt the wave, and its image shifts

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

> 𝑓(𝑥−𝑎)   ⟷   𝑒^−𝑖2𝜋𝑢𝑎 𝐹(𝑢)

**14-eq-caption-1**

> the image, shifted

**14-eq-caption-2**

> the wave, tilted

**Speaker notes** (64 words, part of 14)

> Now bring the tilt back. The point stays just as sharp, but it lands somewhere else: the image has shifted.
> [Click: the theorem, then its captions. The tilt is the linear phase in u, its slope is a.]
> Many of you know this one from Signals and Systems: the Fourier shift theorem. A shift by a is a linear phase in the Fourier plane. Our lenses sit in that plane, so the tilt of the wave sets the shift of the view.

### Slide 23 · id 14c · An aberration tilts each piece, so each view shifts by its own amount

- Layout: CONTENT
- Footer: 14c · Aberrations as shifts

**label-wave**

> wave

**label-tilts**

> local tilts

**label-lenses**

> lenses

**label-views**

> views

**14-caption**

> One bead, seven views,
> seven positions

**Speaker notes** (35 words, part of 14)

> Back to the whole wave, with its seven tilts. Each tilt is different, so each view shifts by its own amount. These are the small differences we saw before: one bead, seven views, seven positions.
> [Drawn as one column of the 7×7 views, so the shifts here are only up and down.]
> [If asked: a piece can also be a bit ahead or behind as a whole, but that does not move its image.]

### Slide 24 · id 14d · A normal camera adds the shifted copies into a blur

- Layout: CONTENT
- Footer: 14d · Aberrations as shifts

**label-wave**

> wave

**label-tilts**

> local tilts

**label-lenses**

> lenses

**label-views**

> views

**14-cam-label**

> Normal camera
> adds the shifted copies:
> a blur

**Speaker notes** (41 words, part of 14)

> What does a normal camera do with these copies? It adds them all in one image. They land next to each other, and we get a streak. So this is where the blur from the start of the talk comes from.
> [If asked: the sum of copies is a simplified picture. In the normal camera the pieces of one emitter's wave also interfere, so the real blur has finer structure (defense C-002, Q-018).]

### Slide 25 · id 14e · Kept apart, each view can be shifted back digitally

- Layout: CONTENT
- Footer: 14e · Aberrations as shifts

**label-wave**

> wave

**label-tilts**

> local tilts

**label-lenses**

> lenses

**label-views**

> views

**14-cam-label**

> Normal camera
> adds the shifted copies:
> a blur

**Speaker notes** (23 words, part of 14)

> But the light field never mixed them. Each view was recorded separately, so we can shift each one back, digitally, until they agree.

### Slide 26 · id 14f · Averaging the aligned views gives a dot

- Layout: CONTENT
- Footer: 14f · Aberrations as shifts

**label-wave**

> wave

**label-tilts**

> local tilts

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

**Speaker notes** (46 words, part of 14)

> And now we average them. The copies that made a streak now make a dot.
> [Pause.]
> If you remember one thing from this talk, make it this: in a light field, an aberration becomes a set of shifts. And shifts we can undo, once we know them.
> [If asked: the dot is as wide as the bead in one view, not as sharp as the full aperture could give. Alignment makes the views agree with the center view; we do not claim the true bead position.]

### Slide 27 · id 16 · Different emitters, different shifts

- Layout: CONTENT
- Footer: 16 · Aberrations as shifts

**16-e1-label-sample**

> sample

**16-e1-label-objective**

> objective

**16-e1-label-wave**

> wave

**16-e1-label-tilts**

> local tilts

**16-e1-label-lenses**

> lenses

**16-e1-label-views**

> views

**16-label-1**

> Emitter 1

**16-e2-label-sample**

> sample

**16-e2-label-objective**

> objective

**16-e2-label-wave**

> wave

**16-e2-label-tilts**

> local tilts

**16-e2-label-lenses**

> lenses

**16-e2-label-views**

> views

**16-label-2**

> Emitter 2, elsewhere in the same sample

**Speaker notes** (81 / 90 words)

> [DRAFT notes, for the author to rewrite.]
> And that is the catch: nobody tells us the shifts. We have to measure them. But is one measurement enough for the whole image? On the left is the emitter we followed so far.
> [Click: emitter 2.]
> And this is the second emitter from the beginning. It has other dents, so other tilts. Compare the views row by row: in the same view, the two beads shift by different amounts, and sometimes in opposite directions. So no: the correction must change across the image.
> [If asked: the second emitter is off to the side, which also adds one common shift to all its views. It is left out here: the crosshair marks where each bead would land without the sample.]

## Section: 5. Reconstruction

### Slide 28 · id 20a · First, one shift per view

- Layout: CONTENT
- Footer: 20a · Reconstruction

**20-t-frame**

> 49 views of the same beads

**20-t-center**

> The center view
> our reference

**20-t-edge**

> One view near the edge
> to be matched to it

**Speaker notes** (45 words, part of 20)

> [DRAFT notes, for the author to rewrite.]
> [Clock: about 14 min here at a calm pace, 16 if speaking slowly.]
> So how do we measure the shifts? From the views themselves, in two steps. First, what the whole view shares: one shift per view. Here is our raw frame again.
> [Click: the two views.]
> The center view, in blue, is our reference. In orange, one view near the edge.
> [If asked: the four corner views are nearly dark, and their measured shifts are not reliable. They add almost nothing to the average (defense Q-022, Q-027).]

### Slide 29 · id 20b · The same beads sit in different places

- Layout: CONTENT
- Footer: 20b · Reconstruction

**!!t-center**

> Center view
> stays in place

**!!t-edge**

> Edge view
> same beads, other places

**Speaker notes** (27 words, part of 20)

> Put one on top of the other, and the same beads sit in different places. This is the shift from the drawings, now in our real data.
> [The real views, colored. Each is brightened on its own.]

### Slide 30 · id 20c · Shift the whole view until it matches

- Layout: CONTENT
- Footer: 20c · Reconstruction

**!!t-center**

> Center view
> stays in place

**!!t-edge**

> Edge view
> shifts as a whole

**20-t-white**

> White
> they match

**20-t-eq**

> Best shift
> highest cross-correlation

**Speaker notes** (60 words, part of 20)

> So we shift the orange view as a whole, until it matches the blue one. Where they match, the beads turn white. Not all of them do; we will come back to that.
> [Click: best shift.]
> How do we find the shift? We try many, and keep the one with the highest cross-correlation, much as a radar finds the delay of its echo.
> [This view moves 31 pixels up and 29 to the right.]
> [If asked: the cross-correlation is over a bounded range of whole-pixel shifts, and uses copies of the views in which the dim pixels are set to zero (Appendix A); the views that are averaged are the originals.]

### Slide 31 · id 20d · Align all the views, then average

- Layout: CONTENT
- Footer: 20d · Reconstruction

**20-t-49**

> All 49 views,
> each with its own shift

**20-t-raw**

> Average
> without aligning

**20-t-global**

> Global average
> after global alignment

**Speaker notes** (44 words, part of 20)

> We do this for all 49 views. Without aligning, their average is a haze.
> [Click: the views move into place.]
> With its own shift for each view, the beads appear. We call this the global average. Each shift is measured, whatever its cause: the sample, the lenses, or the focus.
> [The haze is not the blur of a normal camera: most of each shift follows a regular pattern over the grid, which depth and the spacing of the lenses also give. The steps in between apply a quarter, a half and three quarters of each shift, for display only.]

### Slide 32 · id 21a · One shift per view is not enough

- Layout: CONTENT
- Footer: 21a · Reconstruction

**!!box-n-1**

> 1

**!!zoom-t-1**

> Region 1

**21-t-arrow-1**

> must move right

**!!box-n-2**

> 2

**!!zoom-t-2**

> Region 2

**21-t-arrow-2**

> must move left

**!!21-legend**

> Global average
> The same edge view

**Speaker notes** (54 words, part of 21)

> Now, the beads that did not turn white. In blue is our new reference, the global average. In orange, the same edge view, already shifted as a whole. Look closely at two regions.
> [Click: the arrows.]
> In the first, the orange beads still have to move right. In the second, left. No single shift can do both.
> [If asked: the arrows are enlarged. What is left is about 6 pixels in region 1 and 4 in region 2.]

### Slide 33 · id 21b · So every pixel gets its own shift

- Layout: CONTENT
- Footer: 21b · Reconstruction

**!!box-n-1**

> 1

**!!zoom-t-1**

> Region 1

**21-t-white-1**

> White: they match

**!!box-n-2**

> 2

**!!zoom-t-2**

> Region 2

**21-t-white-2**

> White: they match

**!!21-legend**

> Global average
> The same edge view

**Speaker notes** (42 words, part of 21)

> So in the second step, every pixel of every view gets its own shift. We find it as before, by the highest cross-correlation, but only in a small window around the pixel. Each region moves its own way, and now both match.
> [The motion is real: each pixel moves along its own measured shift, and it ends on the real result.]
> [If asked: the local cross-correlation is weighted by a Gaussian window and normalized by intensity (Appendix A).]
> [If asked, can it invent beads: defense Q-001.]

### Slide 34 · id 21c · The whole method: shift and average, twice

- Layout: CONTENT
- Footer: 21c · Reconstruction

**21-step1-t**

> 1. One shift per view
> global alignment

**21-step1-avg**

> Average the views
> global average

**21-step2-t**

> 2. One shift per pixel
> local refinement

**21-step2-avg**

> Average the views
> local average: the final image

**21-t-only**

> Only shifts and averages: no deconvolution, nothing to invert

**Speaker notes** (52 words, part of 21)

> And that is the whole method. One shift per view, and average: the global average.
> [Click: the second step.]
> Then one shift per pixel, and average again: the local average. This is our final image.
> [Click: the last line.]
> Only shifts and averages: no deconvolution, and nothing to invert. It also sets the limit: shifts are all we can correct.
> [The small arrows are a drawing, not data.]

## Section: 6. Our instrument

### Slide 35 · id 18a · Our microscope: 7×7 views over about 550 µm

- Layout: CONTENT
- Footer: 18a · Our instrument

**label-mirror**

> flip mirror, out

**label-sample**

> sample

**label-objective**

> objective

**label-lenses**

> small lenses

**label-views**

> views

**18-number-0**

> 7 × 7 views
> in one capture

**18-number-1**

> ≈ 550 µm
> field of view

**Speaker notes** (53 words, part of 18)

> [DRAFT notes, for the author to rewrite.]
> [Clock: about 18 min here at a calm pace, 20 if speaking slowly.]
> To test it, we built this microscope. The sample dents the wave, so the bead shifts from view to view, as before.
> [Click: 7 × 7 views.]
> It records seven by seven views. Why seven? More views would read the dents more finely, but each view would be blurrier.
> [Click: 550 µm.]
> Each view covers about 550 microns of the sample.
> [If asked about the resolution: defense Q-025.]
> [The light is drawn for one bead only, to keep the path clear. The dents and shifts are those of 14c, drawn much larger than in reality.]
> [Simplified: the real path has relays, and the flip mirror sits after the Fourier lens (Figure C.1, backup B7).]

### Slide 36 · id 18b · A flip mirror sends the light to a conventional camera

- Layout: CONTENT
- Footer: 18b · Our instrument

**label-camera**

> conventional camera

**label-mirror**

> flip mirror

**label-sample**

> sample

**label-objective**

> objective

**label-lenses**

> small lenses

**label-views**

> views

**18-number-0**

> 7 × 7 views
> in one capture

**18-number-1**

> ≈ 550 µm
> field of view

**Speaker notes** (35 words, part of 18)

> We also need something to compare with. A flip mirror sends the same dented wave to a conventional camera, the normal camera we have talked about. It gives the images labeled "conventional" in the results.

### Slide 37 · id 18c · Three cameras see the same beads

- Layout: CONTENT
- Footer: 18c · Our instrument

**label-camera**

> conventional camera

**label-mirror**

> flip mirror

**label-sample**

> sample

**label-objective**

> objective

**label-lenses**

> small lenses

**label-views**

> views

**label-validation**

> validation camera:
> from the other side,
> nothing in the way

**18-number-0**

> 7 × 7 views
> in one capture

**18-number-1**

> ≈ 550 µm
> field of view

**Speaker notes** (52 words, part of 18)

> And a third camera, the validation camera, looks from the other side, where no gel or tissue is in the way and the wave stays round. It gave us the clean image at the beginning of the talk. Think of it as our answer sheet: it shows which beads are really there.
> [If asked: the two extra cameras are only for comparison. The method uses one capture of the light-field camera.]
> [The validation camera still looks through the glass slide (Appendix C).]

## Section: 7. Results

### Slide 38 · id 23a · Gel drop: back to the arcs and streaks

- Layout: CONTENT
- Footer: 23a · Results

**23-label-stage**

> Conventional

**23-caption-orange**

> Orange: two overlapping blurs

**23-caption-cyan**

> Cyan: smeared beads

**23-note-display**

> Orange insets brightened for display

**Speaker notes** (39 words, part of 23)

> [DRAFT notes, for the author to rewrite.]
> [Clock: about 19.5 min here at a calm pace, 21.5 if speaking slowly.]
> So, does it work? Here is the gel drop again. The drop is a dome, so light from different beads crosses different parts of it, and the blur changes gradually across the image. Keep your eye on the arcs.

### Slide 39 · id 23b · Gel drop: global alignment does most of the work

- Layout: CONTENT
- Footer: 23b · Results

**23-label-stage**

> After global alignment

**23-caption-orange**

> Orange: one long patch

**23-caption-cyan**

> Cyan: four spots

**23-note-display**

> Orange insets brightened for display

**Speaker notes** (49 words, part of 23)

> [Pause, let them look. Click back and forth with the previous slide once: the images are in the same place.]
> This is after global alignment. Most of the arcs and streaks collapse into spots, at the top and at the bottom alike. They looked so different, and still the same 49 shifts remove most of the blur in both. So under the gel, much of the aberration is shared.
> [If asked why one shift per view can fix such different blurs: the views see the aberration only at their own, coarser resolution, so the fine structure that makes the normal blurs differ can leave the shifts nearly alike. Not measured (defense Q-006).]

### Slide 40 · id 23c · Gel drop: local refinement clears up what is left

- Layout: CONTENT
- Footer: 23c · Results

**23-label-stage**

> Final

**23-caption-orange**

> Orange: three spots

**23-caption-cyan**

> Cyan: four spots, more compact

**23-note-display**

> Orange insets brightened for display

**Speaker notes** (25 words, part of 23)

> And this is the final image, where every pixel shifts on its own. At this scale little changes, so let's go into the orange box.

### Slide 41 · id 23d · One blurred patch becomes three beads

- Layout: CONTENT
- Footer: 23d · Results

**23-note-display**

> Orange insets brightened for display

**23-label-conventional**

> Conventional

**23-caption-conventional**

> two overlapping blurs

**23-label-global**

> After global alignment

**23-caption-global**

> one long patch

**23-label-final**

> Final

**23-caption-final**

> three spots

**23-label-validation**

> Validation camera, no gel

**23-caption-validation**

> three beads

**Speaker notes** (35 words, part of 23)

> The conventional camera shows two overlapping blurs. Global alignment turns them into one long patch, and local refinement resolves it into three spots. Are there really three beads there?
> [Click: validation camera.]
> We check the answer sheet: three.
> [The orange conventional inset is brightened, as in the thesis figure. The method does not use the validation image; it was registered to the reconstruction for this comparison.]

### Slide 42 · id 23e · Local refinement deepens the gap between two beads

- Layout: CONTENT
- Footer: 23e · Results

**23-label-conventional**

> Conventional

**23-label-global**

> After global alignment

**23-label-final**

> Final

**23-label-validation**

> Validation camera, no gel

**23-dip-heading**

> Brightness in the gap between the two beads (peak = 1)

**23-dip-conventional**

> 0.72

**23-dip-label-conventional**

> Conventional

**23-dip-global**

> 0.60

**23-dip-label-global**

> After global alignment

**23-dip-final**

> 0.45

**23-dip-label-final**

> Final

**Speaker notes** (53 words, part of 23)

> The cyan box holds two close neighbors. We draw a line through both and plot the brightness. The deeper the gap, the easier it is to tell them apart.
> [Click: the profile.]
> In the conventional image, the two beads form one wide hump, dipping only to 0.72. After global alignment, 0.60. In the final image, 0.45.
> [Click: validation camera, the same four beads.]

### Slide 43 · id 25a · First tissue slice: the blur changes from bead to bead

- Layout: CONTENT
- Footer: 25a · Results

**25-label-stage**

> Conventional

**25-caption-cyan**

> one blurred patch

**25-caption-orange**

> a diffuse bead

**25-note-display**

> Insets brightened for display

**Speaker notes** (58 words, part of 25)

> [DRAFT notes, for the author to rewrite.]
> Now a harder sample, and yes, it is chicken: a thin slice of chicken breast, lying right on the beads. The tissue is uneven throughout, so neighboring beads can be blurred in different ways. Each one spreads into a wide, grainy patch, and a patch can hide more than one bead. Keep your eye on the cyan box.

### Slide 44 · id 25b · First tissue slice: global alignment restores a core

- Layout: CONTENT
- Footer: 25b · Results

**25-label-stage**

> After global alignment

**25-caption-cyan**

> two faint cores

**25-caption-orange**

> still diffuse

**25-note-display**

> Insets brightened for display

**Speaker notes** (39 words, part of 25)

> Global alignment gives most beads a compact core again, inside a wide, faint halo. In the cyan box, two faint cores begin to show. But one shift per view is not enough here: the orange bead is still diffuse.

### Slide 45 · id 25c · First tissue slice: local refinement matters more

- Layout: CONTENT
- Footer: 25c · Results

**25-label-stage**

> Final

**25-caption-cyan**

> two separate cores

**25-caption-orange**

> a compact center, faint halo

**25-note-display**

> Insets brightened for display

**Speaker notes** (24 words, part of 25)

> Local refinement matters more in tissue. The orange bead gets a compact center, and the patch in the cyan box splits into two cores.

### Slide 46 · id 25d · One blurred patch becomes two beads

- Layout: CONTENT
- Footer: 25d · Results

**25-label-conventional**

> Conventional

**25-label-global**

> After global alignment

**25-label-final**

> Final

**25-label-validation**

> Validation camera

**25-dip-heading**

> Brightness in the gap between the two beads (peak = 1)

**25-dip-conventional**

> one hump

**25-dip-label-conventional**

> Conventional

**25-dip-global**

> 0.74

**25-dip-label-global**

> After global alignment

**25-dip-final**

> 0.58

**25-dip-label-final**

> Final

**25-note-display**

> Insets brightened for display

**Speaker notes** (44 words, part of 25)

> [Running late? Skip this slide and go on to 26a.]
> Again, a line through the two cores.
> [Click: the profile.]
> The conventional image shows one broad hump, with a shoulder. After global alignment there are two peaks, and the gap between them falls to 0.74. In the final image, 0.58.
> [Click: validation camera.]
> And the answer sheet shows two beads.
> [If asked: the gray curve does have a small second bump, the shoulder. The validation image is a reference only; the method does not use it.]

### Slide 47 · id 26a · Second tissue slice: single beads and a bright cluster

- Layout: CONTENT
- Footer: 26a · Results

**26-label-stage**

> Conventional

**26-caption-cluster**

> a blurred cluster

**26-caption-orange**

> a diffuse bead

**26-note-display**

> Orange insets brightened for display

**Speaker notes** (23 words, part of 26)

> [DRAFT notes, for the author to rewrite.]
> One more slice, from a separate sample. Two things to follow: the bright cluster at the bottom, and a single bead above it.

### Slide 48 · id 26c · Second tissue slice: clear beads in the final image

- Layout: CONTENT
- Footer: 26c · Results

**26-label-stage**

> Final

**26-caption-cluster**

> three clear beads

**26-caption-orange**

> a compact center

**26-note-display**

> Orange insets brightened for display

**Speaker notes** (26 words, part of 26)

> And this is the final image. In the cluster we can count three beads, and the single bead has a compact center. Which stage did what?

### Slide 49 · id 26d · The two stages divide the work

- Layout: CONTENT
- Footer: 26d · Results

**26-label-conventional**

> Conventional

**26-label-global**

> After global alignment

**26-label-final**

> Final

**26-row-cluster**

> The cluster:
> global alignment
> clears it up

**26-row-single**

> A single bead:
> local refinement gives
> it a clear center

**26-note-display**

> Orange insets brightened for display

**Speaker notes** (50 words, part of 26)

> Global alignment already clears up the cluster, but the single bead stays diffuse until the local stage. So the two stages divide the work. Global alignment removes what the whole field shares, and local refinement takes what changes from bead to bead. Which one matters more depends on the sample.
> [The white box is a new crop of the thesis figure. The figure's cyan inset is not enlarged here: the validation image shows two close beads there, which the final image merges into one (Figure D.4, defense Q-063).]

## Section: 8. Discussion and what's next

### Slide 50 · id 27a · Discussion: under the gel, nearby beads share their dents

- Layout: CONTENT
- Footer: 27a · Discussion and what's next

**27-label-sample**

> gel

**27-label-waves**

> the two waves

**27-caption**

> Gel drop
> one smooth surface,
> above the beads
>
> Nearly the same dents:
> global alignment
> does most of the work

**Speaker notes** (56 words, part of 27)

> [DRAFT notes, for the author to rewrite.]
> [Clock: about 24.5 min here at a calm pace, 27 if speaking slowly.]
> Why would the sample decide that? Under the gel, the light is bent mostly at one smooth surface, above the beads. Two nearby beads send their light through nearly the same part of it. So we expect nearly the same dents, and one shift per view removes most of the blur. That is what we saw.
> [The colored bars mark where each bead's light crosses the sample.]
> [Rest the argument on smooth against uneven, not on the distance: in a thin-layer model, distance alone does not make the dents more alike (defense Q-010).]

### Slide 51 · id 27b · Discussion: in tissue, each bead gets its own dents

- Layout: CONTENT
- Footer: 27b · Discussion and what's next

**27-label-sample**

> tissue

**27-label-waves**

> the two waves

**27-caption**

> Tissue
> uneven throughout,
> right on the beads
>
> Different dents:
> local refinement
> matters more

**Speaker notes** (38 words, part of 27)

> Tissue is uneven throughout, and it lies right on the beads. Each bead's light crosses its own patch, so we expect different dents, even for neighbors. One shift per view cannot fix both, and local refinement matters more.

### Slide 52 · id 27c · Discussion: all four, at a price

- Layout: CONTENT
- Footer: 27c · Discussion and what's next

**27-t-price**

> The price: coarser resolution, that of a single view

**27-t-limits**

> The limits: it corrects shifts only, and the scenes so far are flat

**table-head** (table)

|   | One capture | Aberration found from the capture itself | No active hardware | Correction varies across the image |
|---|---|---|---|---|

**row-deconvolution** (table)

| Deconvolution | ✓ | needs a known PSF | ✓ | needs a PSF per region |
|---|---|---|---|---|

**row-ao** (table)

| Adaptive optics | ✗ | measured separately | ✗ | one region at a time |
|---|---|---|---|---|

**row-want** (table)

| What we want | ○ | ○ | ○ | ○ |
|---|---|---|---|---|

**row-this-work** (table)

| This work | ✓ | ✓ | ✓ | ✓ |
|---|---|---|---|---|

**Speaker notes** (88 words, part of 27)

> So let's go back to our score.
> [Click: this work.]
> One capture, and the aberration found from that same capture. No active hardware. And a correction that changes across the image, down to every pixel.
> [Click: the price and the limits.]
> And the price we promised: the result is only as fine as a single view, coarser than the full microscope could give, and averaging does not bring that back. There are limits, too. A very strong aberration also changes the shape of each spot, and shifts cannot fix that. And the scenes so far were flat.
> [If asked for the factor: seven times coarser than the diffraction limit of the full objective; backup B1, defense Q-013.]
> [If asked whether the shifts are a PSF too: they are the local tilts of the same wave, so they describe a large part of it. But they come from the capture itself, and we never invert a PSF (defense Q-042).]

### Slide 53 · id 29a · What's next: 3D samples, scanned plane by plane today

- Layout: CONTENT
- Footer: 29a · Discussion and what's next

**29-label-depth**

> depth  →

**29-t-images**

> One image per plane: slow

**29-t-dose**

> Light on the sample:

**Speaker notes** (53 words, part of 29)

> [DRAFT notes, for the author to rewrite.]
> [Clock: about 26 min here at a calm pace, 29 if speaking slowly.]
> [Running late? Say only: "Today, 3D samples are scanned plane by plane, which is slow and adds light." Then go on to 29b.]
> That last limit is where we go next, because real samples have depth.
> [Click: the scan.]
> Today, a normal microscope focuses on one plane, takes an image, and moves to the next. Seven planes, seven images. That is slow, so fast events are missed. And every image lights the sample again, which can harm living cells.
> [The seven planes are only an example. The faint spots in each image are beads just out of focus.]

### Slide 54 · id 29b · What's next: 3D samples from one capture

- Layout: CONTENT
- Footer: 29b · Discussion and what's next

**29-label-depth**

> depth  →

**29-h-focus**

> First: all in focus

**29-h-3d**

> Then: every plane in 3D

**29-t-one**

> One light-field capture: all the planes at once

**29-t-dose**

> Light on the sample:

**Speaker notes** (66 words, part of 29)

> [Click: one capture.]
> A light field does not need the scan. A bead at another depth also shifts from view to view, since each lens looks from its own angle. So one capture already covers a range of depths, with the light of one image.
> [Click: all in focus.]
> The first step is one image with every bead in that range in focus.
> [Click: every plane.]
> After that, a full 3D reconstruction, corrected plane by plane.
> [If asked about depth against aberration, since both shift the views: backup B11, defense Q-020.]

### Slide 55 · id 29c · What's next: structured illumination

- Layout: CONTENT
- Footer: 29c · Discussion and what's next

**29-t-dense**

> a dense sample

**29-t-striped**

> lit by stripes

**29-t-gain**

> Separate pieces:
> easier to align
>
> One plane at a time:
> thin sections

**29-t-price**

> The price: about nine captures instead of one

**Speaker notes** (80 words, part of 29)

> The second direction is structured illumination, for samples that are not neat little beads.
> [Click: the stripes.]
> We light the sample with stripes. They break a dense sample, like labeled cells, into separate bright pieces, which are easier to align. They also let us keep the light of one plane only.
> [Click: the price.]
> The price is about nine captures instead of one, so we give back some of the speed. We have not done any of this yet. It is where this work can go.
> [If asked about the nine: defense Q-066.]

### Slide 56 · id 31 · Questions

- Layout: TITLE

**Text 0**

> Light Field Microscopy for High-Speed High-Fidelity Recovery of Aberrated Fluorescent Scenes
> Itai Osiroff  ·  Supervisor: Prof. Anat Levin

**Speaker notes** (10 / 20 words)

> [DRAFT notes, for the author to rewrite.]
> [Clock: about 28 min here at a calm pace, 31.5 if speaking slowly.]
> Thank you for listening. I'm happy to take your questions.

## Section: Backup

### Slide 57 · id B0 · Backup

- Layout: DIVIDER

**Speaker notes** (0 words)

> [Backup divider. Not presented.]

### Slide 58 · id B1 · Splitting the aperture, and depth from parallax

- Layout: BACKUP
- Footer: B1 · Backup

**B1-drawing-1**

> DRAWING  (native shapes)
> NA as the cone of angles; each view gets 1/N of it: N times blurrier, focus N² times deeper (Δx = λ/2NA, Range_z = λ/2NA², eq:factors-of-n); cone Morph of the former slide 10; fig:axial-parallax; axial resolution N times coarser; ideal 7×7 numbers (axial range about 22.4 µm, planes about 3.2 µm apart, about N depth planes per capture)

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 59 · id B11a · In focus: a flat wave, and every view agrees

- Layout: BACKUP
- Footer: B11a · Backup

**label-wave**

> wave

**label-tilts**

> local tilts

**label-lenses**

> lenses

**label-views**

> views

**15-label-focal**

> focal plane

**label-objective**

> objective

**!!label-emitter**

> emitter

**Speaker notes** (24 words)

> [Backup: answer from here if asked about defocus or depth. Not timed.]
> Defocus is the one case where we could calculate the shifts. Here the emitter is in focus. The wave is flat, and nothing shifts.

### Slide 60 · id B11b · Defocus shifts each view in proportion to its position

- Layout: BACKUP
- Footer: B11b · Backup

**label-wave**

> wave

**label-tilts**

> local tilts

**label-lenses**

> lenses

**label-views**

> views

**15-label-focal**

> focal plane

**label-objective**

> objective

**!!label-emitter**

> emitter

**15-depth-label**

> depth

**15-equation-1**

> phase ∝ 𝑟^2

**15-equation-2**

> ⇒ slope ∝ 𝑟

**15-eq-caption**

> One number, the depth,
> sets every shift
>  
> r: distance from the center

**Speaker notes** (76 words)

> Now move it out of focus, away from the objective. The wave bows like a bowl: flat in the center, more and more tilted toward the edge. So the center view stays, and the others shift, in proportion to their position.
> [Click: the formula.]
> The phase grows with the square of the distance, so its slope grows linearly. One number, the depth, sets all the shifts. The sample's dents follow no such rule, so we must measure their shifts.
> [If asked: this is why refocusing undoes defocus. It is also why a point out of focus sits at a different place in each view.]

### Slide 61 · id B12 · In our microscope: the same beads, shifted between two views

- Layout: BACKUP
- Footer: B12 · Backup

**14-label-center**

> Center view

**14-label-top**

> Top view: the clusters sit higher

**14-scale-label**

> 100 µm

**14-label-sample**

> Another sample: beads under tissue

**Speaker notes** (0 words)

> [Backup: answer from here if asked to see the shifts in tissue. Not timed.] The shifts in a real capture, the first tissue slice of slide 25: the same window, in the center and top views. Watch the crosshair: in the top view the bead clusters sit higher.
> [Click: the left panel flickers between the two views, twice.]

### Slide 62 · id B2 · Field of view and sampling

- Layout: BACKUP
- Footer: B2 · Backup

**B2-drawing-1**

> DRAWING  (native shapes)
> α, and the pixel count alone bounds the field (eq:fov-pixels), with the idealized-path limits that the relays remove

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 63 · id B3 · Design table

- Layout: BACKUP
- Footer: B3 · Backup

**B3-table-1**

> TABLE  (native)
> Design table from Appendix C, including the as-built axial numbers

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 64 · id B4 · Global cross-correlation, local score, settings

- Layout: BACKUP
- Footer: B4 · Backup

**B4-equation-1**

> EQUATION  (native)
> Chapter 4 and Appendix A: global cross-correlation, local score, settings

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 65 · id B5 · The second gel field

- Layout: BACKUP
- Footer: B5 · Backup

**B5-image-1**

> IMAGE
> fig:trio-eyedrop-dense7, full size (overleaf/figures/ch05/trio-eyedrop-dense7.pdf)

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 66 · id B6 · Assumptions of the method

- Layout: BACKUP
- Footer: B6 · Backup

**B6-text-1**

> TEXT
> Corresponding structure visible in enough views; shifts within the search bounds; a suitable central reference

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 67 · id B7 · The full optical path

- Layout: BACKUP
- Footer: B7 · Backup

**B7-drawing-1**

> DRAWING  (native shapes)
> Full path with both cameras and the relays (Appendix C; overleaf/figures/ch03/flfm-full-path.tex)

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 68 · id B8 · Earlier work on splitting the pupil

- Layout: BACKUP
- Footer: B8 · Backup

**B8-text-1**

> TEXT
> Ji et al. 2010; Scrimgeour and Curtis 2012; digital correction in a scanning light-field microscope (Wu et al. 2021), against the single exposure of the FLFM

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 69 · id B9 · Where this could lead

- Layout: BACKUP
- Footer: B9 · Backup

**B9-text-1**

> TEXT
> Vision, not result: neuronal activity in vivo and in real time from fast single-exposure light fields; more ambitiously, non-invasive high-resolution imaging. Say first that structured illumination gives up the single exposure

**Speaker notes** (0 words)

> [Backup: answer from here if asked. Not timed.]

### Slide 70 · id B10 · Validation camera, first tissue slice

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
    1  1        40 / 40          0
    2  2       134 / 140        15
    3  4       141 / 140        20
    6  5       120 / 130        15
    8  6       155 / 150        25
   11  7        96 / 100        10
   12  7a        5 / 30          0   (optional)
   13  8       146 / 145        15
   16  9       161 / 170        25
   18  13      117 / 130        10
   21  14      231 / 230        50
   27  16       81 / 90          5
   28  20      176 / 150        30
   32  21      148 / 180        45
   35  18      140 / 140        15
   38  23      201 / 190        35
   43  25      165 / 170        35
   47  26       99 / 100        15
   50  27      182 / 210        25
   53  29      199 / 200        25
   56  31       10 / 20          0
core          2742 / 2825    live about 28.2 min at 140 wpm, plus animations and 5 s per slide
```
