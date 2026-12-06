# Raw-capture figure: caption draft

> **Status:** historical
>
> **Reviewed:** 2026-12-06

Superseded on 2026-12-06 by the tissue-scene candidate in `../raw_capture_chicken_sparse/` (author preferred a sparser scene). Was a candidate for the end of Chapter 3, Section "Designing our instrument". Not in `overleaf/`; no figure-count departure recorded yet.

Short caption (List of Figures): A raw frame from our FLFM.

Caption:

A raw frame from our FLFM, the capture of the gel scene in \cref{fig:trio-eyedrop-dense6}. (a) The sensor frame over the view grid, with one display window for all views. Each lenslet forms one view, and the reconstruction cuts the frame into the $7\times7$ cells outlined in gray (Appendix C). The pupil image is round and about 7.5 lenslets wide, so the corner views are dark, the views at the edge of the grid are dimmer and show a smaller field, and the lenslets just outside the grid catch part of the light. (b, c) The same window in the centre view and in the leftmost view of the middle row (boxes in a), on one display window, with the crosshair at the same position. In the edge view the bead pattern is shifted to the left and each bead is drawn out into a coma-like streak.

Sources for each statement:

- Grid and cutting: Appendix C (`d_system_details.tex`, view grid paragraph); `algo` `extract_views` at pinned commit 2d2ba07.
- 7.5 lenslets across the pupil image: Chapter 3, "Designing our instrument".
- Smaller field in the outer views: Appendix C, "Vignetting" paragraph.
- Leftward shift: normalized cross-correlation of the two crops, about 26 px left and 8 px down. It was used only to choose the window and is not shown in the figure.
- Display: frame window from the 1st to the 99.7th percentile, gamma 0.5. Crops share one window from the 1st to the 99.9th percentile, gamma 0.7. The frame is shown as recorded, without dark subtraction. Values are in the selected `manifest.json`.

Open:

- Why each view's field is a tall rectangle is not documented in the thesis, so the caption does not explain it. Decide whether it needs a sentence.
