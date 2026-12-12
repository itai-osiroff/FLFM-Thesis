# Chapter 2 writing plan: Literature Review

> **Status:** draft — section plan updated, awaiting author and supervisor review
>
> **Reviewed:** 2026-12-12 (SLIM sentence and review fixes, author-approved departure: 2.2 cap 294 to 299, 2.3 429 to 447; chapter about 2.67 pages); 2026-12-10 (paragraph openers, author-approved departure: opening cap 193 to 206, 2.2 284 to 294, 2.3 425 to 429; chapter about 2.62 pages); 2026-12-10 (2.3 cap 398 to 425 words, chapter about 2.56 pages, author-approved departure; bridge sentence now points to Chapter 1 for why ray directions carry the aberration); 2026-12-10 (2.3 cut from 496 to 420 words against the 398 cap: shorter bridge, merged mechanism and FLFM-fix sentences, Shack--Hartmann sentence dropped as a repeat of Chapter 1, Ng and Hanrahan dropped, Wu condensed; Chung kept; Gao not yet placed); 2026-12-07 (2.3 paragraphs 1-2 rewritten after author notes: bridge from 2.1-2.2 restored, the two placements described visually (views interleaved vs side by side), the light-field PSF separated from the correction PSF of 2.1 as a volume-reconstruction tool, the FLFM single-PSF argument explained; then reordered: one-sentence contrast with 2.1-2.2, how the array forms views, the two placements; paragraph 2 opens on why FLFM was introduced before the PSF; Shack-Hartmann ending made explicit (an FLFM capture samples the aberration as the sensor does, with images instead of spots); later mechanism sentences added and repetitions cut; paragraph 2 reopened on volume reconstruction as where the placements differ, FLFM framed as the architectural fix; section 496 words, 98 over the 398 cap, pending an author decision); 2026-12-06 (2.3 paragraphs 1-2 reframed after the 2026-12-06 meeting: two placements of the microlens array, rendering is pixel sorting, the placement matters for deconvolution, Guo's sampling claim attributed; 398 words, at cap); 2026-12-03 (caps moved within the chapter: opening 193, 2.1 286, 2.2 284, 2.4 398, the last word from the slack; sections retitled in sentence case, Adaptive optics and Light-field microscopy); 2026-12-02 (2.4 Light-Field Microscopy cap 390 words; spatial-resolution cost added, ending reordered); 2026-12-02 (gap moved from the closing to the opening, opening cap 200, closing removed; comparison table dropped; Decisions 3 and 11); 2026-12-02 (sections retitled Deconvolution, Adaptive Optics, Light-Field Microscopy; Decision 10); 2026-12-02 (2.1 cap 290 words from the slack for the ill-posed sentence, chapter about 2.47 pages); 2026-12-01 (Decision 7 settled; light-field section rewritten as two paragraphs, compiled as 2.3); 2026-12-01 (2.2 drafted; cap 280 words from the slack, chapter about 2.43 pages); 2026-11-29 (2.3 removed after the supervisor meeting; its 100 words split between 2.2 and 2.4); 2026-11-29 (2.3 settled: it stays); 2026-11-26 (opening rewritten; Ng and Hanrahan venue marked resolved; section plan and status table added for the 2026-11-29 meeting; chapter numbers current); 2026-11-12
>
> **Target:** [02_literature_review.tex](../overleaf/main/02_literature_review.tex)
>
> **Budget:** about 2.3 pages of prose and equations ([authoritative structure](revised-thesis-structure.md); 2 pages until the 2026-11-26 departure).
>
> **Numbering:** Sections 1–7 below were written on 2026-11-12 for the seven-chapter structure. Their "Chapter 5" is now Chapter 4 (reconstruction), and their "Chapter 3 owns the principle" still holds. The section plan directly below is current.

## Section plan (2026-11-26)

Yardstick: about 450 words a page, so the 2-page budget is about 900 words.

| Section | Content | Cap (words) | State |
| --- | --- | --- | --- |
| Opening | The chapter question; the five requirement axes (known or estimated PSF, added hardware, added captures, coherent light, one correction per field); the order of the sections; since 2026-11-26 also the problem itself (sample-induced aberrations that vary across the field; Ji 2017, Kam 2001); since 2026-12-02 also the gap and the pointers to Chapters 3 and 4, moved from the closing (Decision 11) | 200 (raised from 75 to 110, author, 2026-11-26; to 200 with the closing's 90, author, 2026-12-02; to 193, its 7 spare words to 2.4, author, 2026-12-03; 206 for the chapter overview sentence, author, 2026-12-10) | Drafted; about 193 words with the gap (2026-12-02) |
| 2.1 Deconvolution (titled "PSF-based computational correction" until 2026-12-02) | Deconvolution needs a PSF; the routes (model, measurement, blind) and their limits; artifacts from a wrong PSF; noise and computation; a spatially varying aberration needs a PSF per region (Kam) | 290 (raised from 135 to 250, author, 2026-11-26; to 270, author, 2026-11-27; to 290 from the slack, author, 2026-12-02; to 286, its 4 spare words to 2.2, author, 2026-12-03) | Rewritten 2026-11-27 as two connected paragraphs (the PSF and how to obtain it, then noise; spatial variation and Kam), 270 words; the depth-dependent spherical aberration example (Preza) dropped as a 3D point |
| 2.2 Adaptive Optics (titled "Adaptive Optics (AO)" until 2026-12-02) | P1 sensing (direct with a guide star, or indirect from trial images) and a corrector; P2 one correction holds over an isoplanatic patch, so a large field needs tiled corrections (Furieri) | 284 (180 + 40 from 2.3, 2026-11-29; + 60 from the slack, 2026-12-01; + 4 from 2.1 for the guide-star definition, 2026-12-03; 294 for the AO overview opener, author, 2026-12-10; 299 for the corrector term and the named Débarre citation, author, 2026-12-12) | Drafted 2026-12-01 (about 277 words) |
| ~~2.3 Methods that add acquisitions~~ | Removed 2026-11-29 (supervisor: ptychography serves super-resolution, not aberration correction; author removed the section). Heading and opening clause deleted from the .tex. | 0 (was 100) | Removed |
| 2.4 Light-Field Microscopy (titled "Light-field imaging and aberrations" until 2026-12-02) | P1 what LFM/FLFM reconstruction assumes (calibrated, aberration-free PSF; Lu, Broxton, Guo); P2 correction from angular data: digital AO in scanning LFM (Wu 2021, 3D, iterative; read it and brief the supervisor first), Ng and Hanrahan, pupil segmentation (Ji 2010), zonal sensorless AO from image shifts (Hampson), and the limit of a pure shift (Chung 2019). Pupil segmentation and zonal sensorless AO are not light-field methods: see Decision 7. Candidates are kept only after reading (supervisor, 2026-11-29) | 398 (315 + 60 from 2.3, 2026-11-29; + 15 from the slack, 2026-12-02; + 7 from the opening and + 1 from the slack for the Wu et al. rewrite, 2026-12-03; 425, + 27 from the slack, author, 2026-12-10; 429 for the paragraph-3 link, author, 2026-12-10; 447 for the SLIM speed-and-gap sentence after two trims, author, 2026-12-12) | Rewritten 2026-12-01 as two paragraphs (P1 the PSF assumption, P2 correction from angular data); Ji 2010 and Scrimgeour 2012 kept here for the shift principle, Hampson's zonal AO dropped (Decision 7). Compiles as section 2.3 since 2.3 was removed; plan labels kept as 2.4 |
| ~~Closing~~ | Removed 2026-12-02 (Decision 11): the gap and the chapter pointers moved to the end of the opening; the "each family pays" sentence was dropped as a repeat of the opening's axes. The chapter ends on the FLFM sentence of 2.3. | 0 (was 90; moved to the opening) | Removed |
| **Total** | | **about 1,065** | 556 drafted; about 509 still to write |

**Budget (2026-11-26).** With 2.1 at 250 and 2.3 kept, the section caps
total about 1,045 words. The author approved Chapter 2 at about 2.3 pages,
taken from the slack ([departure table](revised-thesis-structure.md), 2026-11-26).

**Budget (2026-11-29).** 2.3 is removed and its 100 words stay in the chapter
(author: "they might need it"): 40 to 2.2, 60 to 2.4, the two sections still to
write. The split may move between 2.2 and 2.4 while drafting; the chapter total
stays about 1,065 words (about 2.3 pages).

### Decisions

1. **2.1 overrun.** Resolved 2026-11-26 (author): 2.1 cap raised to 250 words
   and the section trimmed to that; 2.3 is not dropped (settled by the author on 2026-11-29: it stays). The chapter is about 2.3 pages (departure approved the same day).
2. **Overlap with Chapter 1.** Resolved 2026-11-26 (author): keep it. Chapter 1,
   paragraph 3, is a very brief reference; 2.1–2.2 are the detailed version.
   Chapter 1 is not reduced to a pointer (Section 6, item 5, closed).
3. **Comparison table.** Dropped 2026-12-02 (author: "it's clutter"; the
   opening alone gives the whole picture). Earlier wording, kept for the
   record: adopted for now (author, 2026-11-26): one table,
   method family against the five requirements, outside the prose count, so
   2.1–2.4 can drop repeated "requires…" sentences. It stays part of this plan;
   the supervisor may decide otherwise later, but it is not raised as a
   question for her.
4. **Ng and Hanrahan venue** (Section 1): resolved, 2006 SPIE (Proc. SPIE 6342,
   63421E); 2.4 cites `ngHanrahan2006digitalCorrection` as the bibliography
   entry has it (author, 2026-11-26: the local PDF's file name has no bearing).
5. Settled by the draft: the fluorescence-modality survey is gone, and the
   chapter uses numbered section headings.
6. **Opening budget.** Resolved 2026-11-26 (author: extend the opening at the
   expense of other parts of Chapter 2, allocation left to the assistant).
   Opening 75 → 110 words, 2.3 135 → 100. 2.3 was chosen because the comparison
   table removes its "requires…" sentences and its place is already contingent
   on the supervisor; 2.4 carries the gap and 2.2 is already tight. Chapter total
   unchanged (about 1,045 words, about 2.3 pages). If 2.3 is dropped, its 100
   words leave the chapter and the opening loses its "(2.3)" clause.
7. **2.4 scope.** Settled 2026-12-01 (author approved the assistant's
   proposal): pupil segmentation (Ji 2010) and segmented-pupil interferometry
   (Scrimgeour 2012) stay in 2.4, because they matter here for the shift
   principle, not for their hardware; 2.2 keeps sensing and the isoplanatic
   patch. Hampson's zonal sensorless AO is dropped (same idea, no new point).
   The section was titled "Light-field imaging and aberrations" (retitled
   "Light-Field Microscopy" on 2026-12-02, Decision 10); the opening's
   "light-field methods exploit angular information" still fits. Earlier
   wording, kept for the record: **2.4 scope (open; settle before writing 2.4).** The 2.4 row includes
   pupil segmentation (Ji 2010) and zonal sensorless AO from image shifts
   (Hampson), which use angular information but are not light-field methods.
   Before 2.4 is written, record whether they stay in 2.4 (and retitle it, e.g.
   around angular information), move to 2.2, or are dropped. The opening
   currently says "light-field methods exploit angular information (2.4)"; adjust
   it to match the decision (author, 2026-11-26).
8. **How the opening's comparison axes are answered.** Settled 2026-11-27
   (assistant proposal after the author asked whether the opening's questions
   are answered). [2026-11-29: with 2.3 removed, no section dwells on extra
   captures or coherent light; the axes stay for the comparison table and
   Chapter 6, but check whether the opening still needs both.] The opening no longer asks the five questions of every
   family; it names them as the comparison and says each section dwells on the
   requirements that limit its family. The sections answer the binding axes in
   prose (2.1: the PSF, per region; it states it needs no added hardware), and
   the comparison table (Decision 3) answers all five for every family. When the
   table exists, the opening should point to it. [2026-12-02: the table is
   dropped (Decision 3), so nothing answers the extra-captures and
   coherent-light axes for every family. Later on 2026-12-02 the author had
   the ptychography remnant dropped: the opening no longer lists coherent
   light. Extra captures stays, since sensorless AO (2.2) and pupil
   segmentation and scanning LFM (2.3) need them.]
9. **2.3 removed** (supervisor meeting and author, 2026-11-29). Fourier
   ptychography is a super-resolution method, not aberration correction, so the
   multi-acquisition section goes. Its 100 words go to 2.2 (+40) and 2.4 (+60);
   chapter total unchanged. The heading and the opening's "(2.3)" clause are
   deleted. Supersedes the "2.3 stays" settlement in Decisions 1 and 6. Sections
   3 and 4 below still describe 2.3 as historical planning.
10. **Section titles** (author, 2026-12-02). Short titles in title case that
    name the three method families, as the opening does: 2.1 "Deconvolution",
    2.2 "Adaptive Optics" (the acronym is defined in the text), 2.3 (plan 2.4)
    "Light-Field Microscopy". Section labels unchanged. Sections 1–7 below keep
    the old titles as historical planning.
11. **Gap moved to the opening** (author, 2026-12-02). Under the last section
    heading the closing paragraph read as part of the light-field section, and
    a heading of its own was too much for one paragraph. Its gap statement
    ("As these sections show, none of the methods…"), the thesis sentence and
    the pointers to Chapters 3 and 4 now end the opening; its first sentence
    ("Each family pays…") is dropped. The closing's 90 words go to the opening
    (110 → 200); chapter total unchanged. Sections 3, 4, 6 and 7 below still
    describe a closing paragraph and a table as historical planning.

## 1. Why a rebuild

The current chapter (two sections, about 0.6 rendered pages) is an early,
partly migrated draft. It surveys fluorescence modalities and restates
LFM-versus-FLFM principles that Chapters 1 and 3 already cover. It does not
compare aberration-correction approaches, so it does not establish the gap. It
cites 7 of the 71 entries in `thesis.bib`. Treat it as source material only.

Specific problems to fix during the rebuild:

- **Overlap with Chapter 3.** The LFM/FLFM sampling and PSF paragraph duplicates
  the second and third paragraphs of Chapter 3. Chapter 3 owns the principle;
  Chapter 2 mentions LFM only for what its reconstruction assumes about
  aberrations and for how light-field data have been used to correct them.
- **Overlap with Chapter 1.** Chapter 1 paragraph 4 already sketches software and
  hardware aberration correction, with wording the gap audit flags (G25–G27:
  "expensive" deformable mirrors, "usually only spatially invariant"). Chapter 2
  should own that comparison; Chapter 1 should shrink to one or two sentences
  that point here (Chapter 1 pass 2).
- **Possible citation misuse.** Swoger 2007 and Preibisch 2010 are cited for the
  claim that light-sheet geometry needs side access or rotation. Their notes
  support multiview registration and fusion, not that statement. Recheck or drop.
- **FLFM origin.** Cong 2017 placed lenslets in a pupil-conjugate plane before
  Guo 2019. Cite Guo for FLFM, but do not write that the idea originated there.
- **Ng and Hanrahan venue.** Resolved (checked 2026-11-10, recorded in the
  reading note): the paper is International Optical Design Conference 2006, Proc.
  SPIE 6342, 63421E, DOI `10.1117/12.692290`. The "2007" is only the local
  filename (`ng2007.pdf`). `thesis.bib` already has this entry; the Optica `WB2`
  record is a separate conference item and is not used.

## 2. The question the chapter answers

**Which approaches already recover a sharp fluorescence image through optical
aberrations, what does each one require (a known or estimated PSF, extra
hardware, extra captures, coherent illumination, one correction per field), and
where does single-shot digital correction from FLFM views fit?**

The chapter ends on the gap in the thesis's own terms: no inspected source
corrects spatially varying aberrations of a 2D fluorescent scene from a single
FLFM capture by registering the views, without a wavefront sensor, a corrector,
scanning or deconvolution. Keep the word "first" out unless the author decides
otherwise; the claim is a positioning, not a priority claim.

**Framing rules.**

- **Requirements, not failures.** The other families solve a wider problem (3D,
  deep tissue, high resolution). Write "requires X, which our setting avoids",
  never "falls short". Our method is 2D, first-order shift, and does not handle
  scattering; the review should be fair to that difference.
- **Progression, not chronology.** The order follows where the correction
  happens: after capture with a PSF, at the optics, with extra captures, from the
  light-field views. Dates interleave (Ng and Hanrahan 2006 is the same year as
  Levoy 2006; Cong 2017 precedes Guo 2019), so do not promise chronological order
  in the text.
- **Establish the gap; do not pre-argue the solution.** Chapters 3 and 5 deliver
  the answer.
- **The shift premise** (aberrations appear, to first order, as view shifts) is
  the thesis's own modelling assumption (author decision, 2026-11-10). Sources
  that use the same principle in hardware are cited as support for plausibility,
  never as its origin.

## 3. Organization and space

| Part | Content | Prose (pages) |
| --- | --- | --- |
| Opening | Chapter question; the requirement axes used throughout | 0.1 |
| 2.1 PSF-based computational correction | Deconvolution with a measured, modelled or blind PSF | 0.3 |
| 2.2 Hardware adaptive optics | Direct and indirect sensing, correctors, isoplanatic patch | 0.6 (0.4 until 2026-12-01) |
| 2.3 Methods that add acquisitions | Fourier ptychography, structured illumination | 0.3 |
| 2.4 Light-field imaging and aberrations | Paragraph 1: what LFM/FLFM reconstruction assumes. Paragraph 2: digital correction from angular data and the shift principle | 0.84 (0.7 until 2026-12-02; 390 words) |
| Closing | The gap, and what Chapters 3–5 take from here | 0.2 |
| **Total** | | **about 2.0** |

The split is a drafting guide, not a set of quotas. If space gets tight, cut 2.3
first, then compress 2.1.

**Comparison table (adopted for now, author, 2026-11-26).** One table, method family ×
{extra hardware, captures per correction, PSF required, coherent light,
spatially varying correction}. Tables sit outside the prose count, and this one
would let 2.1–2.3 drop repeated "requires…" sentences. It is a new visual, so it
needs the author's agreement before drafting.

## 4. Section plans with references

Keys are `thesis.bib` keys. Each list is in descending order of importance for
that part. **Core** items should be cited; **optional** items only if space
allows. Wording limits come from the [gap audit](bibliography-gap-audit.md) and
the reading notes; follow them exactly.

### Opening (0.1 p)

One paragraph: state the chapter question and name the requirement axes. No
citations needed. Drop the current fluorescence-modality survey; Chapter 1
covers the motivation. If one sentence is kept, `helmchen2005deepTissueTwoPhoton`
supports the two-photon part only.

### 2.1 PSF-based computational correction (0.3 p, 2 paragraphs since 2026-11-27)

Point: deconvolution needs a PSF. A wrong PSF produces artifacts, direct
inversion amplifies noise, and iterative or blind methods are computationally
heavy. Most methods assume a shift-invariant PSF.

Core, in order: `sibarita2005deconvolutionMicroscopy`,
`mcnally1999deconvolutionMicroscopy3d`, `sarder2006deconvolutionMethods`,
`kam2001computationalAdaptiveOptics`, `hanser2004phaseRetrievedPupil`,
`preza2004depthVariantRestoration`, `kenig2010blindDeconvolutionLearning`,
`dey2006richardsonLucyTv`. Optional: `wallace2001deconvolutionGuide`,
`agard1984opticalSectioning`, `gibson1991aberrationModel` (only if Chapter 3
does not use it).

Required wording (G25): name the class ("estimate or assume a PSF and
deconvolve"). "Slow" applies only to iterative and blind methods; "costly" means
computation, not money. Maximum-likelihood methods are described as noise-robust,
so do not claim all software methods amplify noise. Kam 2001 is computational AO
but predicts the aberration from a refractive-index map, is "intractable" in full
3D, and was shown on beads only.

### 2.2 Hardware adaptive optics (0.6 p, 284 words since 2026-12-03, 2 paragraphs)

Point: AO corrects physically and very well, but needs a sensor or many trial
images plus a corrector, and one correction holds only inside an isoplanatic
patch.

- P1, sensing and correction. Direct versus indirect sensing; indirect dominates
  microscopy (Booth 2007, pp. 2834–2835); guide star needed for direct sensing in
  tissue.
- P2, spatial variation. Isoplanatic patch from hundreds to a few micrometres;
  tiled corrections; 3.7 and 8.6 percent of a widefield field well corrected
  after one correction (Furieri).

Core, in order: `hampson2021adaptiveOpticsPrimer`, `booth2007adaptiveOpticsMicroscopy`,
`wang2015directWavefrontSensing`, `debarre2009imageBasedAdaptiveOptics`,
`liu2018nativeStateAdaptiveOptics`, `furieri2022aberrationLargeField`,
`kner2010wideFieldAdaptiveOptics`, `platt2001shackHartmannHistory`. Optional:
`azucena2010microsphereReferenceBeacons`, `booth2014adaptiveOpticalMicroscopy`,
`ji2017adaptiveOpticalFluorescence`, `zhang2023adaptiveOpticsMicroscopy` (the
three reviews' locators were not re-checked, G24).

Required wording: sensing is direct *or* indirect (G26). No "expensive"; write
"adds cost and complexity" for multiconjugate AO only (Hampson). Never "usually
spatially invariant" as a universal (G27).

### 2.3 Methods that add acquisitions (0.3 p, 1 paragraph)

Point: these recover the pupil or extend resolution, but need many captures,
coherent light, or a pattern that aberrations themselves distort.

Core, in order: `zheng2013fourierPtychographicMicroscopy` (FP),
`ou2014embeddedPupilRecovery` (FP), `chung2016fpmFluorescenceDeconvolution` (FP),
`debarre2008adaptiveOpticsSim` (SIM), `gustafsson2000lateralSim` (SIM),
`chung2019cacaoFb` (FP, incoherent), `zheng2021fourierPtychographyReview` (FP),
`neil1997structuredLightSectioning` (SIM), `thomas2015simAdaptiveOpticsThickTissue`
(SIM). Optional: `konda2020fourierPtychographyReview`, `dong2014patternIlluminatedFluorescence`,
`maiden2009extendedPie`, `wuShroff2018simPerspective`, `gustafsson2008threeDimSim`,
`kaoVerkman1994astigmaticTracking` (sparse emitters only; one clause).

Required wording (G28, G29): the original FP method does not apply to incoherent
emission and variants add acquisitions; do not write "cannot be used for
fluorescence" or "hundreds of images" (range 4–137). SIM needs several patterned
exposures, and aberrations in the pattern or PSF degrade it.

### 2.4 Light-field imaging and aberrations (0.84 p, 398 words since 2026-12-03, 3 paragraphs; 0.7 p until 2026-12-02)

Point: LFM reconstruction assumes a calibrated, aberration-free PSF; the few
works that correct aberration from light-field data are camera-scale, scanning and
3D, or hardware. None is single-shot digital correction of a 2D scene from FLFM
views.

**Paragraph 1, what reconstruction assumes** (keep to the aberration-relevant
point; Chapter 3 owns the principle). Core, in order: `lu2019phaseSpaceDeconvolution`
(p. 18131: models not robust to aberrations and background), `guo2019fourierLightField`,
`broxton2013waveOpticsLfm` (no-scattering assumption), `levoy2009recordingControlling4d`,
`stefanoiu2019artifactFreeDeconvolution`, `cong2017xlfmZebrafish` (do not call it
FLFM), `levoy2006lightFieldMicroscopy`, `hua2021highResolutionFourierLightField`,
`prevedel2014wholeAnimalLfm`. One clause each: `zhang2021computationalOpticalSectioning`
(scattering-aware), `wang2021vcdLfm` (learned). Optional: `wagner2019isoLfm`.

**Paragraph 2, correction from angular data and the shift principle.** Core, in
order: `wu2021digitalAdaptiveOpticsDaoslimit` (nearest neighbour; scanning, 3D,
iterative, tiled; never "2D" or "single-shot"), `ngHanrahan2006digitalCorrection`,
`ji2010adaptiveOpticsPupilSegmentation`, `scrimgeour2012segmentedPupilInterferometry`
(widefield, system aberration, one static correction), `levoy2009recordingControlling4d`
(limited correction), `chung2019cacaoFb` (p. 657: severe aberration changes PSF
shape, not only shift; state the approximation). `hampson2021adaptiveOpticsPrimer`
(zonal sensorless AO from image shifts) dropped from 2.4 (Decision 7, 2026-12-01).
Ji and Scrimgeour state the principle only; the argument for the thesis is
Chapter 4's ("Aberrations as shifts"). Optional, one clause:
`swoger2007multiviewFusion`, `preibisch2010beadRegistration`,
`preibisch2014bayesianMultiview` (multiview registration analogy);
`tao2013defocusCorrespondence`, `jeon2015lensletDepthEstimation` (light-field
vision analogue; default home is Chapter 5).

### Closing (0.2 p)

State the gap (Section 2) against the requirement axes, then say what each later
chapter takes up: Chapter 3, why views shift under aberration; Chapter 5, how
they are registered. Back-references only: `wu2021digitalAdaptiveOpticsDaoslimit`,
`lu2019phaseSpaceDeconvolution`, `guo2019fourierLightField`.

## 5. Bibliography entries that belong elsewhere

| Keys | Home |
| --- | --- |
| `goodman2015statisticalOptics`, `jacques2013opticalPropertiesTissues`, `galdon2022fourierLightfieldDesignGuide`, `yun2023flfmSetupGuide` | Chapter 3 (and 4 for the design guides) |
| `levoyHanrahan1996lightFieldRendering`, `zitova2003imageRegistrationSurvey`, `bergen1992hierarchicalMotionEstimation`, `horn1981determiningOpticalFlow`, `guizarsicairos2008efficientSubpixelRegistration`, `scharstein2002denseStereoTaxonomy`, `szeliski2022computerVision`, `shum1998construction` | Chapter 5 and Appendix A (registration) |
| `jeon2015lensletDepthEstimation`, `tao2013defocusCorrespondence` | Chapter 5 by default; optional clause in 2.4 |
| `helmchen2005deepTissueTwoPhoton` | Optional (see Opening) |

`shum1998construction` has no reading note yet; write one before it is cited.

## 6. Author decisions needed before drafting

Settled (2026-11-12): section order is deconvolution, AO, added acquisitions,
then light field; LFM background merges into the final section.

Open:

1. Drop the fluorescence-modality survey (recommended) or keep one sentence.
2. Use subsection headings 2.1–2.4 (recommended for a review) or plain
   paragraphs, as decided for Chapter 3.
3. Add the comparison table (outside the prose count) or not.
4. Check Booth 2014, Ji 2017 and Zhang 2023 locators, or cite only Booth 2007
   and Hampson 2021 for the AO overview.
5. Move the aberration-correction detail from Chapter 1 paragraph 4 into
   Chapter 2 and reduce Chapter 1 to a pointer.

## 7. Drafting order and checks

1. Write the closing gap paragraph first, so each section is selected to lead to it.
2. Draft 2.4 and 2.2 (closest and strongest comparisons), then 2.1 and 2.3.
3. Write the opening last.
4. Before citing each claim, open the reading note and use its locator and
   "Safe wording". The gap audit G24–G30 rows give the required wording.
5. Apply the [prose and figure standard](prose-and-figure-standard.md) and the
   [writing standard](writing-standard.md) (open with the question, close with
   what is established).
6. Build with `latexmk thesis` and assess rendered prose pages. Record the
   estimate in the writing log; flag any overrun instead of trimming
   qualifications.
7. Update the [claim tracker](claim-tracker.md) rows for Chapter 2 once the
   claims are in the text.
