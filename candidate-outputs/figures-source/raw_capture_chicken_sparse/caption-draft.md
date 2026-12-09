# Raw-capture figure (tissue scene): caption draft

> **Status:** reference
>
> **Reviewed:** 2026-12-09

In the thesis since 2026-12-09 as Fig. 3.4 (`fig:raw-capture`), after the third paragraph of Section 3.6, Designing our instrument; supervisor approval reported by the author. The caption below is the one in `overleaf/main/03_light_field_microscope.tex`. It replaced the gel-scene candidate in `../raw_capture_dense6/`: the author preferred a sparser scene (2026-12-06). Departure and provenance: `planning/revised-thesis-structure.md` (2026-12-09), `research-context/result-provenance/fig_raw_capture_chicken_sparse.yaml`.

Selected generation: `20261209T075821784Z-8c5dd5b5` ("Center view" label, 2026-12-09) (see `figure-index.json` and `selected/manifest.json`).

Short caption (List of Figures): A raw frame from our FLFM.

Caption:

A raw frame from our FLFM, the capture of the tissue scene in \cref{fig:trio-chicken-sparse}. (a) The sensor frame over the view grid, on one display window for all views. Each lenslet forms one view, and the reconstruction cuts the frame into the $7\times7$ cells outlined in gray; views are numbered (row, column) from the top left. The pupil image is round and about 7.5 lenslets wide, so the corner views are dark and the views at the edge of the grid are dimmer. (b, c) The same window in the center view and in the top view of the middle column (boxes in a), on one display window, with the crosshair at the same position. In the top view the bead clusters appear higher.

Sources for each statement:

- Capture: `main/beads_2um_sparse_chicken_24kus.tiff` under the 2026-07-02 output folder (`images_output/2_7_26`), the capture named in `research-context/result-provenance/fig_trio_chicken_sparse.yaml`; SHA-256 in the recipe and manifest.
- Grid and cutting: Appendix C (`d_system_details.tex`, view grid paragraph); `algo` `extract_views` at pinned commit 2d2ba07.
- 7.5 lenslets across the pupil image: Chapter 3, "Designing our instrument".
- Upward shift in the top view: normalized cross-correlation of the two crops, about 24 px up and 8 px left. It was used only to choose the view and is not shown in the figure.
- Scale bar: object-space pixel p = 1.99 µm (Appendix C design table; Appendix B).
- Display: frame window from the 1st to the 99.7th percentile, gamma 0.5. Crops share one window from the 1st to the 99.9th percentile, gamma 0.7. The frame is shown as recorded, without dark subtraction. Values are in the selected `manifest.json`.

Checked as rendered in the thesis (scratch build of `overleaf/` with the figure at the end of §3.5, 2026-12-06):

- Drawn at the 14.5 cm text width; the trimmed PDF is 12.9 cm wide, so at `\linewidth` it prints at ×1.13: titles about 10 pt, scale-bar label about 9 pt, against 11 pt body text.
- At 300 dpi: all 49 cells and their lines, the bead clusters in each view, the dark corners and the upward shift against the crosshair are visible. At 110 dpi (screen) the views and the shift still read.
- Cell lines are 0.6 pt; at 0.4 pt some vertical lines dropped out when rasterized.
- In the thesis build of 2026-12-09 it is Figure 3.4 on page 17, alone on a float page.

Open:

- Closed 2026-12-09: the supervisor approved the figure; it is in the thesis with a Chapter 3 figure-count departure.
- Whether the caption should say why the views at the left and right edges are cut into crescents (vignetting, Appendix C).
