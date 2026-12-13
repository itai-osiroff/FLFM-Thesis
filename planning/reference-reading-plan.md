# Reference Reading Plan

> **Status:** active
>
> **Reviewed:** 2026-12-13 (item 6: Kang and Park cleared, Zhao 2023 added); 2026-12-06

An order for the author to read the thesis references personally, ranked by
what the thesis rests on each one for. It covers the 40 entries the thesis
cites. Only these print: `thesis.bib` holds 77, and the other 37 are never
cited. A few sources outside the bibliography are added where a pending decision
or a possible challenge to the gap claim needs one read.

## How the order was set

1. **Claim load.** How often the source is cited, and whether a number or a
   "they found" sentence is attributed to it. Those are the sentences that
   cause trouble if the source says something else.
2. **Role in the gap argument.** This covers the closing claim of the Chapter 2
   opening ("none of the methods corrects a spatially varying aberration from a
   single exposure without a PSF, a corrector or scanning"), Section 6.2
   (advantages) and the limitation paragraph of Section 6.1.
3. **How deep the existing note goes.** Most notes in `literature/notes/` were
   written from pdftotext extractions or by a delegated reader. Figures were
   usually read only through their captions, and supplements and online methods
   were often not read. Four cited sources have no note at all: Levoy 2006,
   Levoy and Hanrahan 1996, Ji 2017 and Shum and Szeliski 1998.
4. **Defense exposure.** Subjects the committee is likely to ask about.

Reading modes:

- **Own:** read in full, figures and supplement included, so you can explain it
  without notes.
- **Verify:** find each passage the thesis cites and check that it says what our
  sentence says.
- **Spot-check:** one number or phrase, 10–20 minutes.
- **Survey:** selected sections, read for fluency in the subject.

Citation counts below are cite-key occurrences per file (2026-12-06).

## Tier 1: the thesis stands on these (about 12 h)

- [ ] **1. Guo et al. 2019, FLFM** (`guo2019fourierLightField`). 17 citations:
  Ch1 3, Ch2 3, Ch3 6, Ch4 2, App B 3. **Own**, about 3 h.
  Every design relation in Chapter 3 and Appendix B traces to it: $NA_{view}$,
  $\Delta x_{LF}$, axial resolution, the depth-of-field limits (App. E), $\alpha$
  and Nyquist (p. 25582), the field-fits-pitch bound (p. 25588) and the projected
  pupil (p. 25592). Chapter 2 also rests on it for the "about a hundredfold"
  speed-up and for sampling that is uniform across depth. Know where we depart
  from Guo: we take the outermost angle at the pupil edge (supervisor, 2026-11-23)
  where Guo takes the centre of the outermost lenslet, and Guo's depth limit is
  twice the axial FWHM. *Note covers pp. 25573–25576. Apps. B, C, E and H were
  read for the claim tracker on 2026-11-12.*
- [ ] **2. Goodman 2017, pp. 217–218 and 231–233** (`goodman2017fourierOptics`).
  Ch1, Ch3. **Own**, about 1 h, plus the incoherent-imaging chapter if rusty.
  Chapter 3 takes its resolution and depth-of-field conventions from here: a
  square pupil, and Rayleigh with 1.22 replaced by 1. Be able to derive the
  conventional-microscope equations at the board. *Note covers only these
  passages.*
- [ ] **3. Ji, Milkie and Betzig 2010, pupil segmentation**
  (`ji2010adaptiveOpticsPupilSegmentation`). Ch2, Ch4 §4.1, Ch6 twice. **Own**,
  about 1.5 h. The physics behind "aberrations as shifts": a wavefront tilt over a
  pupil segment shifts the image formed through it. Read the figures and their
  stated limits (segment count, field dependence, the reference-free variant).
  *Online Methods and supplement not read.*
- [ ] **4. Wu et al. 2021, DAOSLIMIT** (`wu2021digitalAdaptiveOpticsDaoslimit`).
  Last paragraph of Ch2, Ch6 twice. **Own**, about 3 h. This is the closest prior
  work, and the gap claim is drawn against it. Confirm the three differences the
  thesis states: (a) it scans, with several exposures per volume; (b) it corrects
  inside an iterative, tiled 3D reconstruction that relies on a PSF model; (c) its
  residual wavefront error is similar to that of hardware pupil segmentation.
  Prepare an answer to "how is this different from DAOSLIMIT?". *STAR Methods,
  where the shift model and the tiling are described, are online only and not
  read. Get them.*
- [ ] **5. Chung et al. 2019, CACAO-FB** (`chung2019cacaoFb`). Ch2, Ch6 twice:
  the method's main limitation and one future-work direction. **Own**, about
  1.5 h. Sec. 3.B (p. 657) and Fig. 15 (p. 658): under severe aberration the
  sub-aperture kernels change shape, not only position. Understand the per-region
  kernel model well enough to defend the limitation paragraph. *Supplement 1 and
  the figure images not read.*
- [ ] **6. Gap-claim challenge check** (not in `thesis.bib`). **Verify**, abstract
  and method overview, about 30 min each. These were flagged on 2026-11-11 and
  never opened:
  - [x] Kang et al. 2023, *Coordinate-based neural representations for
    computational adaptive optics in widefield microscopy* (triage: "nearest to
    our software-only correction"). **Cleared 2026-12-13.** Read in full; see the
    [note](../literature/notes/kang-2024-cocoa-computational-ao-widefield.md).
    Published as Kang et al. 2024, *Nat. Mach. Intell.* 6, 714–725. It fails
    three of the four tests: z-stack input, an explicit PSF model, and one
    aberration for the whole field. It uses no training data; it is closest to
    blind deconvolution with a neural prior.
  - [x] Park et al. 2017, *Large-field-of-view imaging by multi-pupil adaptive
    optics* (field-varying correction). **Cleared 2026-12-13.** Read in full
    (supplement not available); see the
    [note](../literature/notes/park-2017-multi-pupil-adaptive-optics.md).
    *Nat. Methods* 14, 581–583. It fails two of the four tests: it uses an SLM
    with two prism arrays, and it is a point-scanned two-photon microscope
    whose sensorless search takes many frames. It corrects nine fixed regions
    at once. The prism array splits the field, not the pupil, giving each
    region a full pupil copy: the inverse of the FLFM.
  - [ ] Lu et al. 2023, *Virtual-scanning light-field microscopy for robust
    snapshot high-resolution volumetric imaging* (from the DAOSLIMIT group;
    snapshot).
  - [ ] Zhao et al. 2023, *Two-photon synthetic aperture microscopy for minimally
    invasive fast 3D imaging of native subcellular behaviors in deep tissue*,
    *Cell* 186, 2475 (added 2026-12-13). Kang's Discussion (p. 722) lists it
    next to Wu 2021 as digital AO from multi-view measurements. It is
    two-photon and scanned, so it probably fails the single-exposure test;
    check the abstract.

  For each, check four things. Does it use one exposure? Does it need a PSF? Does
  it need a corrector? Does it correct a spatially varying aberration? If one
  passes all four, the Chapter 2 gap sentence needs a qualifier before
  submission.

## Tier 2: comparison anchors, verify the attributed sentences (about 11 h)

- [ ] **7. Hampson et al. 2021, AO primer** (`hampson2021adaptiveOpticsPrimer`).
  9 citations (Ch1 3, Ch2 6). **Verify**, about 2 h. Check the isoplanatic-patch
  range ("hundreds of micrometers in mouse brain to a few micrometers in
  zebrafish larvae"), that most microscope AO is sensorless, the cost of
  multiconjugate AO, and that Shack–Hartmann lenslets sit in a pupil-conjugate
  plane. Read the microscopy sections, aberration characteristics and
  limitations, and skip astronomy and vision.
- [ ] **8. Liu et al. 2018, lattice light sheet with AO**
  (`liu2018nativeStateAdaptiveOptics`). 8 citations (Ch1 1, Ch2 5, Ch6 2).
  **Verify**, about 1.5 h. Check four claims: the aberration pushes the OTF below
  the noise floor, so deconvolution distorts; the correction must be measured
  again when the specimen moves; large fields need a correction per tile; a light
  sheet comes through a second objective. *Read twice already; check the tiling
  claim in the supplement.*
- [ ] **9. Kam et al. 2001** (`kam2001computationalAdaptiveOptics`). 4 citations
  (Ch2 3, Ch6 1). **Verify**, 6 pages, about 45 min. Check: ray tracing through
  a refractive-index map, deconvolution region by region, full space-variant
  deconvolution intractable in 3D, beads only. *Equations garbled in the
  extraction; figures not inspected.*
- [ ] **10. Levoy et al. 2009** (`levoy2009recordingControlling4d`). 5 citations
  (Ch2 3, Ch4 1, Ch6 1). **Verify**, about 1.5 h. Check the spatial–angular
  tradeoff, one volume per exposure, the correction of a mild refractive-index
  mismatch by resampling rays (which needed a model), and that refocusing undoes
  defocus shifts (Ch4).
- [ ] **11. Ng and Hanrahan 2006** (`ngHanrahan2006digitalCorrection`). Ch2.
  **Verify**, about 1 h. Check that digital correction of camera-lens
  aberrations needs a model of the lens.
- [ ] **12. Scrimgeour and Curtis 2012**
  (`scrimgeour2012segmentedPupilInterferometry`). Ch2, Ch6. **Verify**, 8 pages,
  about 45 min. Check: wide-field fluorescence, one segment imaged at a time,
  correction in hardware.
- [ ] **13. Mertz et al. 2015** (`mertz2015conjugateAoFieldOfView`). Ch6 §6.1.
  **Verify**, about 1 h. Section 6.1's central interpretive sentence rests on
  it: the extent of one correction scales with the lateral size of the
  refractive-index structure, and a laterally uniform mismatch is corrected
  across the whole field. *The note was read from the arXiv HTML through a
  subagent and asks for the quotes to be checked against the journal version.*
- [ ] **14. Shum and Szeliski 1998** (`shum1998construction`). Ch1. **Verify**,
  about 1 h. *No note.* This is the precedent the thesis gives for the
  global-then-local structure of the method. A reader from computer vision will
  ask where the two-stage design comes from.
- [ ] **15. Levoy and Hanrahan 1996** (`levoyHanrahan1996lightFieldRendering`).
  Ch4 opening. **Check the fit**, about 30 min. *No note.* Chapter 4 says "we
  align the views and average them, as in classical light-field rendering". This
  paper renders new views by interpolating rays. Shift-and-add refocusing with a
  finite aperture is in Levoy 2009 (the note on that paper cites its Fig. 3).
  Decide which source this sentence should cite.
- [ ] **16. Lu et al. 2019, phase-space deconvolution**
  (`lu2019phaseSpaceDeconvolution`). Ch2. **Verify**, about 45 min. Check: the
  standard wave-optics model is "not robust to aberrations and background
  fluorescence". *Delegated read.*

## Tier 3: spot-checks, one sentence each (about 4 h)

| Done | Source | Sentence to check | Thesis location |
| --- | --- | --- | --- |
| [ ] | Kenig 2010 | About two hours for a $128^3$ volume | Ch2 §2.1 |
| [ ] | Débarre 2009 | 23 images for 11 aberration modes | Ch2 §2.2 |
| [ ] | Tao 2011 | Tripled the peak brightness of a dendrite in a mouse brain slice | Ch2 §2.2 |
| [ ] | Dey 2006 | Richardson–Lucy needs early stopping or regularization | Ch2 §2.1 |
| [ ] | Hanser 2004 | A model PSF misses the microscope's irregularities; a measured one is noisy and condition-bound | Ch2 §2.1 |
| [ ] | Preza 2004 | PSF errors appear as artifacts | Ch2 §2.1 |
| [ ] | Azucena 2010; Wang 2015 | Bead and two-photon guide stars | Ch2 §2.2 |
| [ ] | Kner 2010 | AO in wide-field microscopes | Ch2 §2.2 |
| [ ] | Stefanoiu 2019 | Redundant sampling near the native image plane causes artifacts (*note is abstract-level*) | Ch1, Ch2 §2.3 |
| [ ] | Cong 2017, p. 14 | Parallax $\Delta z\tan\theta$ | Ch3 |
| [ ] | Sibarita 2005 | More planes, more exposure, phototoxicity (a deconvolution review cited for a phototoxicity point) | Ch1 |
| [ ] | Platt and Shack 2001; Furieri 2022; Booth 2007 | The Chapter 1 sentences they support | Ch1 |
| [ ] | Prevedel 2014 | Whole-animal neuronal activity from single exposures | Ch2 §2.3, Ch6 |
| [ ] | Wilson 2011 | No sectioning under uniform illumination; confocal needs point scanning | Ch6 §6.3 |
| [ ] | Neil 1997 | Three shifted-grid images give confocal-comparable sections | Ch6 §6.3 |
| [ ] | Débarre 2008 | Aberration degrades the projected grid | Ch6 §6.3 |

## Tier 4: subject coverage for the defense (about 9 h)

| Done | Subject | Read | Why |
| --- | --- | --- | --- |
| [ ] | LFM origins | Levoy et al. 2006, in full (short; *no note*) | The founding paper, cited twice in Ch1. |
| [ ] | LFM reconstruction | Broxton et al. 2013, §1–3 (*note is abstract-level*) | The wave-optics PSF model that Lu 2019 and Ch2 criticize. |
| [ ] | Deconvolution | Sarder and Nehorai 2006, in full (14-page tutorial); Sibarita and McNally only for the cited passages | One complete account of the family Ch2 compares against. |
| [ ] | AO in fluorescence | Ji 2017 review, introduction and the sections on sample-induced aberration (*no note*; opens Ch2); Booth 2007 skim | Vocabulary and scope for AO questions. |
| [ ] | Image alignment (thinnest subject) | Zitová and Flusser 2003, area-based methods; Bergen et al. 1992. Optional: Guizar-Sicairos 2008, Horn and Schunck 1981 | Appendix A cites nothing, and Ch4 cites only Shum 1998 and Levoy and Hanrahan 1996. These are already in `thesis.bib` and uncited. A reader from computer vision will place the local stage among block matching and optical flow. Whether Appendix A cites them is the author's decision. |
| [ ] | Optional | Galdon 2022 and Yun 2023 FLFM design guides; Zhang 2021 computational optical sectioning | Only if Ch3 design questions or "what about scattering?" (the chicken results) come up. All three are uncited. |

## Not on the list

- The other uncited `thesis.bib` entries (ptychography, SIM, multiview fusion,
  learned LFM, depth from defocus). They do not print, and nothing in the current
  text needs them.
- The C4a–C4e PDFs that are not in `thesis.bib`. They were read and noted for the
  2026-11 bibliography rounds and have no thesis role now.
- The Thermo Fisher FluoSpheres page, which the author already checked
  (2026-11-25).

## After reading

When a source is read, tick it here. If a thesis sentence needs changing, record
it as a new row in `writing-log.md` and do not edit the note silently. If the
gap check (item 6) or the fit check (item 15) changes a citation, update
`claim-tracker.md`.
