# Park 2017 - Large-Field-of-View Imaging By Multi-Pupil Adaptive Optics

> **Status:** reference
>
> **Reviewed:** 2026-12-13

## Citation

Jung-Hoon Park, Lingjie Kong, Yifeng Zhou, and Meng Cui, "Large-field-of-view
imaging by multi-pupil adaptive optics," *Nature Methods* 14, 581–583 (2017).
DOI `10.1038/nmeth.4290`. Received 4 December 2016, accepted 5 April 2017,
published online 8 May 2017 (all from p. 581). Brief Communication.

Listed as `Park2017` in `planning/bibliography-triage-anat-proposal.md`, which
calls it "close to the per-view idea of FLFM". It is closer to the inverse (see
Relation to the thesis). Not in `thesis.bib`.

## What was read

Local PDF `literature/park 2017 multi-pupil adaptive optics.pdf` (git-ignored),
read as page images on 2026-12-13. It has 5 PDF pages: the article (journal pp.
581–583, with Figs. 1–3 and refs. 1–17), followed by two pages of Online
Methods (no journal page numbers) with refs. 18–21. **Not read:** the
Supplementary Information (Supplementary Figs. 1–14, Notes 1–4, Table 1,
Videos 1–7 and Supplementary Software). It is not in the PDF; it holds the
choice of prism-segment size, the comparison with conventional AO and the
per-experiment imaging parameters. Locators are journal page numbers, or the
Online Methods subsection name.

## Why This Matters

The 2026-11-11 triage flagged it as an AO method with field-varying correction.
It was read to test the closing claim of the Chapter 2 opening: that no method
corrects a spatially varying aberration from a single exposure without a PSF, a
corrector or scanning. It does not challenge that claim (see the check below).

## What the paper says

- **Problem (p. 581).** Earlier AO either had a limited field of view or lost
  speed over larger regions, because the aberration varies across the field. A
  correction that works in one location may fail, or even degrade the image,
  in another. Switching corrections tile by tile is too slow for fast dynamics
  (Supplementary Note 1, not read).
- **Principle: the field is split, not the pupil (p. 581; Fig. 1a–c; Online
  Methods, System design).** A multi-facet prism array sits at a plane
  conjugate to the sample: the common focal plane of a 4f relay that images
  the galvo mirror onto the SLM. Each facet applies an angular tilt to the beam
  from one region of the field. A tilt at that plane translates the pupil
  image, so the SLM receives a 3 × 3 array of pupil images, one per field
  region. Each is a full pupil copy, 3.67 mm across (183 SLM pixels). The
  Online Methods say the array "did not split the pupil into nine images": any
  point on the sample has one pupil image on the SLM. A second prism array with
  complementary tilts recombines the nine copies into one pupil (16.7 mm),
  which a second relay images onto the back focal plane of the objective
  (Nikon 25×, 1.1 NA).
- **Field and regions (p. 581).** Each prism segment covers 150 × 150 µm² of
  the sample, and the 3 × 3 array covers 450 × 450 µm², nine times the area of
  one correction. The segment size was chosen experimentally as a compromise
  between field of view and correction quality (Supplementary Fig. 3 and
  Note 2, not read). The prisms are fused silica in an index-matching liquid,
  so the tilt can be tuned by changing the liquid (Online Methods, Prism
  design).
- **Microscope (Online Methods, System design).** Two-photon microscope with
  resonant galvo scanning; femtosecond laser at 935 nm; Hamamatsu X10468-07
  liquid-crystal SLM. The prisms and the SLM are in the excitation path.
- **Wavefront measurement (p. 581; Online Methods, Sensorless wavefront
  measurement).** Sensorless, by Zernike modes. For each mode, the
  coefficient is set to typically seven to nine values; a Gaussian fit to
  image intensity against coefficient gives the optimum. Up to 60 Zernike
  modes are measured. The wavefronts of all nine regions are measured
  simultaneously. Guide signals: GFP in microglia (p. 581), SR101-stained
  astrocytes for calcium imaging (p. 583), YFP neurons for the vasculature
  experiment (p. 583). The paper gives no total number of frames and no
  measurement time.
- **System and tissue correction (Online Methods).** The objective's
  correction collar removes the coverglass aberration, and a separate
  measurement removes the remaining system aberration. "Full correction" adds
  the tissue-induced aberration. For 3D imaging, the wavefronts are measured
  again at depth steps of 50 µm (Supplementary Fig. 14, not read).
- **One correction for the whole field does not work (pp. 581–582).**
  "Full single" applied one segment's wavefront to all nine regions and
  improved the image only within a limited field. "Full average" optimized one
  wavefront on the whole-field image; it was smoother than the nine MPAO
  wavefronts (Fig. 1f) and gave only minor improvement (Supplementary Fig. 4,
  Video 1, Note 3).
- **Results (pp. 581–583).** Microglia processes: FWHM 0.54 ± 0.20 µm with
  system correction and 0.36 ± 0.02 µm with full correction (n = 40), against a
  theoretical limit of 0.34 µm (p. 581). Dendritic spines resolved at 623 µm
  and 653 µm depth (p. 582). Calcium imaging at 450 µm depth at 15 Hz (Fig. 2,
  p. 583).
- **Nonplanar imaging (p. 583; Fig. 3; Online Methods).** A different defocus
  added to each pupil copy brings a different depth into focus in each region
  of one image plane; with correction, the vasculature was imaged at 7.65 Hz.
- **Cost after measurement (p. 583).** Once the correction wavefront is
  applied, imaging is the same as in a conventional system, with all regions
  corrected at once.

## What the paper does not say

- No correction finer than the fixed 3 × 3 grid. The aberration inside each
  150 µm region is treated as one wavefront.
- No total measurement time or frame count for the sensorless search.
- No wide-field or camera-based detection, and no correction in software
  after capture.

## Gap-claim check (reading plan, item 6)

| Test | Result | Locator |
| --- | --- | --- |
| One exposure | Fails: point-scanned two-photon imaging, and the sensorless search takes seven to nine frames per Zernike mode for up to 60 modes. | Online Methods (System design; Sensorless wavefront measurement) |
| No PSF | Passes: it optimizes image intensity, with no PSF model or measured PSF. | Online Methods (Sensorless wavefront measurement) |
| No corrector | Fails: an SLM and two multi-facet prism arrays. | p. 581; Fig. 1c; Online Methods |
| Spatially varying | Passes, in steps: nine independent wavefronts on a fixed 3 × 3 grid of 150 × 150 µm² regions. | p. 581; Fig. 1c, f |

**Verdict:** no qualifier is needed in the Chapter 2 gap sentence. It fails
the single-exposure and corrector tests. By my arithmetic, one correction
takes several hundred frames (seven to nine per mode, up to 60 modes); the
paper does not state the total.

## Relation to the thesis

- **Inverse of the FLFM.** In the FLFM each lenslet takes one pupil segment
  and sees the whole field. In MPAO each field region gets the whole pupil.
  Correcting the pupil segment by segment is the pupil-segmentation method of
  Ji et al. 2010 (Park's ref. 9; see
  [the Ji 2010 note](ji-2010-adaptive-optics-pupil-segmentation.md)), not
  MPAO.
- **Chapter 2, §2.2 (Adaptive optics).** The paragraph says larger fields
  need a separate correction per tile or several correctors in multiconjugate
  AO. MPAO is a third route: all tiles at once with one SLM. The paragraph's
  closing sentence (one measurement and one correction per isoplanatic patch)
  still holds, since MPAO measures and applies nine wavefronts. Park's ref. 16
  is Mertz et al. 2015 (see
  [the Mertz 2015 note](mertz-2015-conjugate-ao-field-of-view.md)), the
  conjugate-AO alternative.
- **Chapter 6, §6.2 (Advantages over existing methods).** The paragraph on
  the third requirement says other methods build a per-region correction
  "piece by piece" and names Kam et al. and hardware pupil segmentation. MPAO
  measures its nine regions at once, so an examiner could raise it. The
  sentence names examples and is not false; the answer is in the defense line
  below.

## Possible thesis use

- Not cited now. Chapter 2 is word-capped, and Hampson 2021 and Liu 2018
  already carry the AO tiling point.
- If a primary source is ever wanted for "one correction does not serve a
  large field", the full-single and full-average comparison (pp. 581–582) is
  one.
- Defense answer: "MPAO corrects nine regions at once, but with an SLM and
  prism arrays, in a point-scanned two-photon microscope, after a sensorless
  search over many frames, and on a fixed 3 × 3 grid. We use one FLFM
  exposure, no corrector, and a correction that varies at every pixel."

## Safe Wording

Park et al. correct nine regions of a 450 × 450 µm² field at once in a
two-photon microscope. A prism array gives each region its own copy of the
pupil on one SLM, and each region's wavefront is found by sensorless
optimization [Park 2017, p. 581; Online Methods].
