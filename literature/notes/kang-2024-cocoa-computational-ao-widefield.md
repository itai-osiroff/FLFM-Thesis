# Kang 2024 - CoCoA, Computational Adaptive Optics In Widefield Microscopy

> **Status:** reference
>
> **Reviewed:** 2026-12-13

## Citation

Iksung Kang, Qinrong Zhang, Stella X. Yu, and Na Ji, "Coordinate-based neural
representations for computational adaptive optics in widefield microscopy,"
*Nature Machine Intelligence* 6, 714–725 (2024). DOI
`10.1038/s42256-024-00853-3`. Received 23 July 2023, published 24 June 2024;
preprint arXiv:2307.03812 (title and DOI matched on the arXiv page). An Author
Correction exists (DOI `10.1038/s42256-025-01022-w`, 2025), and the PDF reads
"corrected publication 2025". Code: `github.com/iksungk/CoCoA`.

Listed as "Kang et al. 2023" in `planning/bibliography-triage-anat-proposal.md`
(the arXiv year). Not in `thesis.bib`.

## What was read

Local PDF `literature/kang 2024 Coordinate-based neural representations for
computational adaptive optics in widefield microscopy.pdf` (git-ignored), read
as page images on 2026-12-13. It has 15 PDF pages: the article (journal pp.
714–725), including Figs. 1–5, Methods and the reference list, followed by a
three-page reporting summary. **Not read:** the Supplementary Information
(Supplementary Note, Supplementary Figs. 1–15, Supplementary Tables 1–2, which
hold the network details, hyperparameters and computation times). It is not in
the PDF. The Author Correction was not read either. Locators are journal page
numbers.

## Why This Matters

The 2026-11-11 triage flagged it as the nearest neighbour to a software-only
aberration correction. It was read to test the closing claim of the Chapter 2
opening: that no method corrects a spatially varying aberration from a single
exposure without a PSF, a corrector or scanning. It does not challenge that
claim (see the check below).

## What the paper says

- **Method (pp. 715–716; Fig. 1a).** The method is self-supervised and needs no
  external training dataset. A multilayer perceptron (nine linear layers with
  skip connections, radial Fourier feature mapping) represents the 3D structure
  as a function of coordinates. The PSF comes from the pupil function with
  Zernike coefficients (Eq. 1), using the back-pupil diameter, NA, voxel size
  and emission wavelength. The estimated stack is the structure convolved with
  that PSF (Eq. 2), and the network weights and Zernike coefficients are updated
  to minimize 1 − SSIM plus a regularizer (Eq. 3).
- **Aberration model (p. 716).** One vector of 17 Zernike coefficients, primary
  astigmatism to pentafoil, excluding defocus. There is one PSF for the whole
  stack.
- **Optimization (pp. 716–717).** Two stages. Stage 1 fits the network to the
  stack alone (Adam, 400 iterations). Stage 2 fine-tunes the structure and the
  Zernike coefficients together. It runs on an NVIDIA V100 GPU; the computation
  times are in Supplementary Table 2 (not read). A base model from Stage 1 can
  be reused for other samples (p. 717).
- **Input (abstract; Figs. 2, 5).** A single 3D image stack, for example
  80 × 80 × 20 µm³ (Fig. 2b), 34 × 34 × 18 µm³ (Fig. 2e), and in vivo stacks
  4 µm thick (Fig. 5d).
- **Validation (pp. 716–718, 722).** A wide-field microscope with an AO module
  (Shack–Hartmann sensor with a two-photon guide star, deformable mirror) gives
  the ground-truth wavefront; the objective is a Nikon 25×, 1.1 NA. CoCoA's
  estimate was also sent to the deformable mirror. After one round it was
  slightly worse than direct wavefront sensing, and comparable after three
  rounds (Fig. 2b–c). For structure it was better than blind Richardson–Lucy
  and similar to non-blind Richardson–Lucy run with the measured aberration
  (Fig. 2e, p. 718).
- **Limits (pp. 718–720; Figs. 3–4).** SNR cutoffs of 3.6 (0.15λ primary coma)
  and 4.5 (0.15λ primary astigmatism), which correspond to about 10–20 photons
  per pixel in the in-focus features. Aberration cutoffs of 0.19λ r.m.s.
  (low-order modes) and 0.16λ (higher-order modes), and an SBR cutoff of about
  1.10. The in vivo data had an SNR of 49.8 and an SBR of 1.13 (p. 722).
- **Relation to digital AO (Discussion, p. 722).** The authors set CoCoA apart
  from the digital AO of two-photon synthetic aperture microscopy (their ref.
  56, Zhao et al. 2023, *Cell* 186, 2475) and of scanning light-field microscopy
  (their ref. 57, Wu et al. 2021). Those methods estimate aberration from
  multi-view measurements, by ptychographic scanning or a lenslet array, while
  ordinary wide-field images are single-view and cannot be used by them.
- **Useful numbers on blind deconvolution (Methods, p. 723).** Non-blind
  Richardson–Lucy took 87 s for the brain slice (500 iterations) and 445 s in
  vivo (2,000 iterations). Blind Richardson–Lucy, which first estimates the PSF,
  took 1,228 s and 1.37 h.

## What the paper does not say

- Nothing about field-dependent or spatially varying aberration. There is no
  tiling, no patches and no per-region estimate in the main text or Methods.
  The fields are small, at most about 80 µm.
- No result from a single 2D image. Every input is a stack.
- No light-field or pupil-segment measurement of its own; light fields appear
  only in the Discussion, as the digital AO it differs from.

## Gap-claim check (reading plan, item 6)

| Test | Result | Locator |
| --- | --- | --- |
| One exposure | Fails: the input is a 3D z-stack. | Abstract; Figs. 2, 5 |
| No PSF | Fails: explicit pupil-based PSF and a convolution forward model. | Eqs. 1–2, p. 715 |
| No corrector | Passes for the structure output (Figs. 2e, 5e). Most experiments also apply the estimate with a deformable mirror. | pp. 716–718 |
| Spatially varying | Fails: one Zernike vector and one PSF per stack. | Eqs. 1–2; p. 716 |

**Verdict:** no qualifier is needed in the Chapter 2 gap sentence. Its being
"learned" is not the reason. There is no training data, and in the thesis's
terms it is closest to blind deconvolution with a neural prior (Chapter 2
§2.1): the scene and the PSF are estimated together, with regularization and
iterative optimization.

## Possible thesis use

- Not cited now. Chapter 2 is word-capped, and §2.1 already makes the
  blind-deconvolution point with Kenig 2010.
- Defense answer: "CoCoA needs a focal stack and an explicit PSF model, and fits
  one aberration to the whole field. We use one FLFM exposure, no PSF, and a
  correction that varies at every pixel."
- Its Discussion (p. 722) is an outside statement that a lenslet array provides
  the multi-view data that digital AO uses.

## Safe Wording

Kang et al. estimate a single pupil aberration and the 3D structure together
from one wide-field image stack. They use a self-supervised neural
representation of the sample and a PSF forward model, with no training data
[Kang 2024, pp. 715–716, Eqs. 1–3].
