# Shum And Szeliski 1998 - Panoramic Mosaics With Global And Local Alignment

> **Status:** reference
>
> **Reviewed:** 2026-12-13

## Citation

Heung-Yeung Shum and Richard Szeliski, "Construction and refinement of panoramic
mosaics with global and local alignment," in *Sixth International Conference on
Computer Vision (ICCV)*, IEEE, 1998, pp. 953-958. Bib key `shum1998construction`
(the bib entry gives pages 953-956; the paper runs to p. 958).

## What was read

Local PDF `literature/Shum Szeliski Construction and refinement of panoramic
mosaics with global and local alignment 1998.pdf` (IEEE Xplore copy, 6 pages,
printed pp. 953-958), read in full directly on 2026-12-13. Locators are printed
page numbers.

## What the paper says

- **Pipeline (pp. 953-954).** A mosaic is first assembled sequentially, then a
  global alignment (block adjustment) adjusts every image's transformation to
  minimize the error over all overlapping pairs, and finally a local alignment
  (deghosting) reduces the remaining local misregistrations.
- **Motion framework (p. 954).** Built on the hierarchical motion estimation of
  Bergen et al. 1992: pyramid, motion estimation, warping, coarse-to-fine.
- **Global stage (pp. 955-956).** Feature-based: each image is divided into patches
  (for example 16 x 16 pixels), patch correspondences come from a local search,
  and a least-squares problem over each image's rotation and focal length is
  solved. Not a translation found by cross-correlation.
- **Why a local stage (p. 957).** After global alignment, localized
  misregistrations remain from deviations from the global model (camera
  translation, radial distortion, moving objects). The aim is to estimate the
  misregistration and locally warp each image so that the mosaic shows no
  ghosting.
- **Local stage (p. 957).** Block-based optical flow is computed between all pairs
  of overlapping images; the desired local motion of each patch is the average of
  the pairwise estimates, downweighted by n/(n+1) to prevent overshooting (each
  image would otherwise warp itself to match its neighbour). The sparse motion
  estimates are interpolated with a tent (bilinear) function, and each image is
  warped by inverse mapping. With few images, one could instead choose a base
  image and compute flow from it to all others.
- **Results (pp. 957-958).** Repeating the local stage with smaller patches (32,
  16, 8) removes ghosting from parallax and radial distortion (Figs. 3-4).

## Relevance to the thesis

- Supports the global-then-local structure cited in Chapter 1: a global model
  first, then local warps that remove the misregistration the global model leaves.
- Differences: mosaics of overlapping images, not views of one scene; global
  rotation and focal length by block adjustment rather than one translation by
  cross-correlation; local flow between pairs rather than against a common mean.
- Parallel worth knowing: the thesis matches each view against G, which contains
  that view; Shum and Szeliski meet the same self-reference and downweight it by
  n/(n+1). The thesis does not correct for it (Appendix A states the inclusion).

## Safe Wording

Global alignment followed by local alignment, in which each image is warped to
remove the misregistration that the global model leaves, was used to build
panoramic mosaics [Shum and Szeliski 1998]. Do not attribute translation-only
global alignment, per-pixel candidate search or averaging of views to the paper.
