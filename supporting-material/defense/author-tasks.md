# Author Tasks

> **Status:** active
>
> **Reviewed:** 2026-12-18 (T-003 done; T-005 serves Q-001; T-018 added); 2026-12-14

Optional evidence and reading tasks; the format is in `README.md`. Drafted with the tier-A answers (2026-12-13). Each task names the questions it serves; all are optional, and every answer it serves already concedes the missing evidence. Nothing here needs a change to the thesis text. Runs in `algo` are the author's to make; the dossier work ran nothing there.

### T-001: Baseline panels: the central view and the unaligned mean next to G and I_rect

- **Serves:** Q-003, Q-013, Q-015, Q-018, Q-037
- **Produce:** For the four scenes of Chapter 5, the central view $V_{cc}$ alone and the plain mean of the 49 unaligned views, on the same grid, display window and insets as $G$ and $I_{\mathrm{rect}}$. Take the views from each run's saved workspace if it holds them; otherwise cut the main capture on the recorded grid ($7\times7$, 400 px, centre (2723, 2346), Appendix C.5). One backup slide per sample type is enough. Optional (Q-037): a refocused mean, each view shifted by its position times the one depth, plus a common translation, that best fits its global shifts (T-013(a)), then averaged; it shows how much of $G$'s gain one refocusing parameter already gives.
- **Why it helps:** These are the baselines that share the camera, the exposure and the capture with $G$ and $I_{\mathrm{rect}}$. The central view answers "is it only a stopped-down microscope?" (same resolution, about 1/42 of the pupil area, derived in Q-003); the unaligned mean shows what alignment adds over plain averaging. Without them the only baseline is a separate capture from another camera.
- **Effort:** small
- **Answer stands without it:** yes
- **Decision:** open

### T-002: Runtime and frame rate

- **Serves:** Q-004, Q-039
- **Produce:** (a) The reconstruction time of one Chapter 5 scene, global and local stage separately, with the machine named: read it from the run's `metric_record.json` if the sweep recorded a runtime (the composite score has an optional runtime term, method note `end-to-end-pipeline-explanation.md` §10.3), otherwise time one rerun. (b) The light-field camera's frame rate at full frame and at the exposures used (680 µs, 24 ms), from the camera settings or data sheet.
- **Why it helps:** "High-speed" is in the title and the thesis gives no time at all. One measured number turns a likely follow-up into a fact, whatever its size.
- **Effort:** small
- **Answer stands without it:** yes
- **Decision:** open

### T-003: Validation-camera view of the inset beads

- **Serves:** Q-001, Q-002, Q-019, Q-024, Q-059
- **Produce:** For the orange inset of Figure 5.1 and the cyan inset of Figure 5.3 (and, if easy, all four figures), the validation-camera image of the same region next to the conventional image, $G$ and $I_{\mathrm{rect}}$, with a bead count per inset.

  Done 2026-12-17: Appendix D (`overleaf/main/e_validation_comparison.tex`) shows the validation image beside all four Chapter 5 figures, with the Chapter 5 insets; the captions give the count where it matters (Figure D.1 orange: three beads; D.1 cyan: four; D.3 cyan: two; D.4 orange: one, cyan: two close beads that $I_{\mathrm{rect}}$ merges). Figure folders `candidate-outputs/figures-source/validation_*`; provenance `research-context/result-provenance/fig_validation_*.yaml`. The 2026-12-18 dossier update measured the D.3 and D.4 cyan spacings (Q-001, Q-063). A count for every inset in a table was not made; the captions cover the insets the questions name.
- **Why it helps:** It is the only independent check of whether the three spots of Figure 5.1 and the two cores of Figure 5.3 are beads. If the counts agree, Q-001 turns from a concession into evidence; if not, better to know before the defense.
- **Effort:** medium
- **Answer stands without it:** yes
- **Decision:** done

### T-004: Reruns of one scene: parameter sensitivity and a null test

- **Serves:** Q-001, Q-005, Q-006, Q-026, Q-028, Q-030, Q-037
- **Produce:** On one tissue scene (Figure 5.3 or 5.4), three reruns: $\sigma_\ell$ at half and at double the Table A.1 value, and Figure 5.4 with the settings of Figure 5.1 (global threshold 0.15, $\sigma_\ell$ 11.5, $b$ 88, $\beta=1$). Plus one null test, to see whether the local stage produces compact spots where none exist: (a) views with no common structure, such as 49 views drawn one from each of different captures or fields, or pure-noise views with the mean, variance and background of the real ones; or (b) the true views of one field matched against a $G$ built from another field (a wrong reference). Shuffling the order of one scene's views is not a null test: the mean, and so $G$, does not depend on the order. Optional method variants on the same scene: $q=2$ (Q-026); a leave-one-out reference $G_{-ij}=(N^2G-V^g_{ij})/(N^2-1)$ and a second pass with $I_{\mathrm{rect}}$ as the reference (Q-030); a standard dense optical flow from each globally aligned view to $G$ in place of the local score, for example Farnebäck or TV-L1 as named by the panel (Q-037).
- **Why it helps:** Q-005 asks for sensitivity and Q-001 for a null test; both are runs on existing data with the existing code. One slide with the three settings side by side answers "which parameter matters".
- **Effort:** medium
- **Answer stands without it:** yes
- **Decision:** open

### T-005: Write down the acquisition and selection facts only the author knows

- **Serves:** Q-001, Q-002, Q-005, Q-015, Q-016, Q-019, Q-026, Q-028, Q-029, Q-030, Q-034, Q-035, Q-046, Q-052
- **Produce:** A short note (in `research-context/` or the provenance records) answering: (a) how the conventional image was focused relative to the light-field capture, and how much time passed between the two; (b) why the validation-camera images were left out of the evaluation, and whether any sweep used the validation-oracle path (method note §11.3); (c) how each of the four parameter sets of Table A.1 was chosen: by eye, from a sweep leaderboard ranked by the image-sharpness composite (method note §10.3), or both (the run folders are named `sigma_11d5_maxdisp_8`, `regular_sigma_15_best` and `power_compare/power_2`); (d) how many samples, fields and light-field captures were acquired and reconstructed, and how the four fields and their insets were chosen; (e) whether the conventional-camera rotation of −2° saved in all four trio recipes was set by hand or is the end of the automatic search range (−2° to 2°). (f) Why every run used $q=1$ and the $G$ reference in a single pass, and whether any sweep tried $q=2$, another local reference (`center_view`, `iterative_subtractive_max_rebuild`; method note §6) or field smoothing (Q-026, Q-029, Q-030). (g) Bench facts: how the 400 px extraction pitch was set, by hand or from the detected view circles of the interactive path (method note §3.2) (Q-034); how the lenslet array was placed at the pupil image and the camera focused on the lenslet focal plane, and whether any collimation or telecentricity check was made (Q-035); why a dry objective was used (Q-046).
- **Why it helps:** These answers are facts, not analysis, and the dossier cannot supply them. Without (b), (c) and (d), Q-002, Q-005 and Q-016 rest on "I chose", which invites a harder follow-up.
- **Effort:** small
- **Answer stands without it:** no
- **Decision:** open

### T-006: Per-bead statistics over one field per sample

- **Serves:** Q-011, Q-014, Q-016, Q-024, Q-025, Q-049
- **Produce:** For one gel field and one tissue field, find every bead (local maxima above a threshold in $I_{\mathrm{rect}}$, checked against $G$) and report, for the conventional image (downsampled), the central view, $G$ and $I_{\mathrm{rect}}$: FWHM along two axes, peak, and peak-to-halo ratio (core against an annulus). Tabulate how many beads became more compact, split, merged or vanished from $G$ to $I_{\mathrm{rect}}$. Optional: a synthetic test, rendered views with a known field-varying displacement, reporting the error of the recovered field.
- **Why it helps:** Per-bead statistics need no ground truth and replace "by eye" with numbers for every bead, not one chosen pair. The FWHM of isolated beads also measures the resolution actually reached (Q-025: expected, as a rough estimate, not below about 2 px, about 4 µm; $2p$ is a two-point resolution, not a spot FWHM), and the peak-to-halo ratio addresses the scattering question (Q-011).
- **Effort:** medium
- **Answer stands without it:** yes
- **Decision:** open

### T-007: Displacement-field statistics, gel against tissue

- **Serves:** Q-006, Q-029, Q-047, Q-052
- **Produce:** (a) Tabulate the field-magnitude statistics each run already records in its `metric_record.json` (mean, standard deviation, 95th percentile, maximum, fraction above 2 px; method note §10.2) for the four Chapter 5 runs. (b) If (a) looks informative, recompute the local fields of all four scenes with one common $\sigma_\ell$ and $\beta$, and show one magnitude map per sample type. (c) For Q-029: the full local displacement field of view (2,2) of the Figure 4.2 run, over the whole $400\times400$ grid, with the warped view beside it, marking where the field jumps between neighbouring pixels.
- **Why it helps:** The abstract and Section 6.1 attribute the stages' balance to how the aberration varies under gel and in tissue; the fields themselves are the direct measure, and part (a) costs minutes. Part (b) removes the confound of different $\sigma_\ell$ and $\beta$ per scene.
- **Effort:** small
- **Answer stands without it:** yes
- **Decision:** open

### T-008: No-sample control and the view pitch

- **Serves:** Q-008, Q-012, Q-021, Q-034, Q-035, Q-045
- **Produce:** (a) Look in the data archive for a capture of dried beads with no gel or tissue; if there is none, capture the bead slide bare through both paths. Reconstruct it with the Figure 5.1 settings and report the 49 global shifts and the local displacement fields. (b) Measure the actual view pitch on the sensor from any capture (the cell centres of the 49 views) to settle the 400 px grid against the about 411 px the design predicts (`planning/open-questions.md`, the sampling row).
- **Why it helps:** The global shifts mix sample aberration, defocus, instrument aberration and any grid offset; a bare-slide run measures the instrument part, and the pitch measurement says how much of the (16, 32) px shift of Figure 4.2 is the grid.
- **Effort:** medium
- **Answer stands without it:** yes
- **Decision:** open

### T-009: Read the scene-based wavefront-sensing prior art

- **Serves:** Q-007, Q-013, Q-032
- **Produce:** Repository reading notes on: correlating (extended-scene) Shack–Hartmann sensing as used in solar AO, including Poyneer's 2003 analysis; plenoptic cameras as wavefront sensors (Clare and Lane, about 2005) and registration of plenoptic sub-aperture images to image through turbulence (Wu, Ko and Davis, about 2016), both as named by the panel; one paper on deconvolution from wavefront sensing; and one paper on single-image space-variant blind deconvolution (Q-032). For each, the four checks of `planning/reference-reading-plan.md` item 6 (one exposure, PSF, corrector, spatially varying). None of these is in `literature/notes/`, and the citations above come from the panel, not from a read source.
- **Why it helps:** Q-007 is likely from anyone with an astronomy or AO background, and the honest answer ("the sensing principle is not new; using the views as the image, per pixel, from one capture, without a PSF, is the claim") needs to be said by someone who has read the work it is measured against.
- **Effort:** medium
- **Answer stands without it:** no
- **Decision:** open

### T-010: Read the DAOSLIMIT STAR Methods

- **Serves:** Q-017, Q-040
- **Produce:** Read the online STAR Methods of Wu et al. 2021 ("Principle of digital adaptive optics", Fig. S1, Fig. S5H–I: how the disparities are measured and how the field is tiled) and add them to `literature/notes/wu-2021-digital-adaptive-optics-daoslimit.md`.
- **Why it helps:** Q-017 is answered from the Cell main text, the 2022 meta-imaging sensor paper and the 2023 VsLFM paper (all local PDFs), but the shift-estimation details of DAOSLIMIT itself are in the unread Methods.
- **Effort:** small
- **Answer stands without it:** yes
- **Decision:** open

### T-011: Read the memory-effect and tissue-scattering sources

- **Serves:** Q-011
- **Produce:** Reading notes on the shift-shift memory effect (Judkewitz et al. 2015, as named by the panel) and on one source giving a scattering coefficient and anisotropy of skeletal muscle (ideally chicken breast) near 500 nm, so that "how many mean free paths is a 100–200 µm slice" can be answered with a cited number.
- **Why it helps:** Q-011's prior-art variant asks how "aberrations as shifts" relates to the memory effect; the repository has no note on it and no measured scattering coefficient for the tissue (the Jacques 2013 note gives only definitions).
- **Effort:** small
- **Answer stands without it:** yes
- **Decision:** open

### T-012: Backup slide of a capture where the local stage did not help

- **Serves:** Q-016, Q-047
- **Produce:** One slide with the conventional image, $G$ and $I_{\mathrm{rect}}$ of `12_7_26\ppt\beads_2um_sparse1_chicken_47kus`, which the chicken curation note marks as a limitation case: local not visibly better than global, rough edge sharpness about −3.4% against global (`research-context/experiment-summaries/chicken-result-aggregation.md`). If that run cannot be reproduced, use `15_7_26\ppt\beads_2um_dense3_chicken_24kus` (global and local nearly identical) or `15_7_26\ppt\beads_2um_dense2_chicken_38kus` (sharpness about −1.6%). Record the run folder and settings.
- **Why it helps:** The vision seat asks for a case where the local stage does not help; a prepared slide answers it with data the author already has, and makes the limit of the claim concrete.
- **Effort:** small
- **Answer stands without it:** yes
- **Decision:** open

### T-013: Mode fit of the global-shift map, and a curl check of the shifts

- **Serves:** Q-021, Q-022, Q-023, Q-027, Q-034, Q-037, Q-048, Q-052, Q-058
- **Produce:** For the five runs of Table A.1 (Figure 4.2 and the four Chapter 5 scenes), export the 49 global shifts $d^g_{ij}$ from each saved workspace (the similarity matrix, `global_maps`) and flag any view whose shift lies on the search bound $\pm b$. (a) Fit them by least squares, per axis, with the shift maps of C-008 sampled at the segment centres: a common translation and defocus (the refocusing model), then adding astigmatism and coma. Weight views by their summed intensity or leave out the four corner views. Report the share of the variance each model explains and the residual RMS, against about 0.29 px RMS expected from integer rounding alone (derived, uniform rounding). (b) At a few pixels of one gel and one tissue scene, add the local displacement to the global one and compute the discrete curl around each loop of four neighbouring views, against about 0.6 px RMS expected from rounding alone (derived). (c) State with the result that the radial term also holds the extraction-grid offset (400 px against about 411 px, `planning/open-questions.md`), which only the pitch measurement of T-008(b) separates from defocus.
- **Why it helps:** Q-021 asks how much of the global stage is refocusing, Q-022 whether the shifts form one wavefront, Q-023 what the map of a low-order aberration looks like in the data, and Q-027 what the dark views returned. All four are answered from numbers already saved in the workspaces; none of them is computed anywhere in the repository.
- **Effort:** small
- **Answer stands without it:** yes
- **Decision:** open

### T-014: Read the registration-to-the-mean and particle-image-velocimetry prior art

- **Serves:** Q-029, Q-030, Q-031
- **Produce:** Reading notes on: one paper on imaging through anisoplanatic turbulence by non-rigid registration to an average (for example Zhu and Milanfar, as named by the panel); classical shift-and-add from speckle astronomy; and one review of particle image velocimetry or digital image correlation covering sub-pixel peak fitting, window deformation and outlier validation (the panel names Scarano, and Westerweel and Scarano). For each, note how the reference is formed, whether it is iterated, and how the displacement field is regularized or validated. None of these is in `literature/notes/`; the names come from the panel, not from a read source.
- **Why it helps:** Q-031 asks what the method adds to this literature, and Q-029 and Q-030 ask why its lessons (regularization, outlier validation, an iterated or leave-one-out reference) were not adopted. The honest answer needs the author to have read what it is compared with.
- **Effort:** medium
- **Answer stands without it:** no
- **Decision:** open

### T-015: Read the space-variant deconvolution prior art and Levoy et al.'s aberration section

- **Serves:** Q-038, Q-040
- **Produce:** Reading notes on the efficient space-variant deconvolution methods named by the panel: PSF interpolation (Nagy and O'Leary), anisoplanatic deconvolution of AO images (Flicker and Rigaut) and efficient filter flow (Hirsch and colleagues). For each, note how the PSF of each region is obtained (modelled, measured, interpolated or estimated) and the cost reported. Also re-read the aberration-correction section of Levoy et al. 2009 (Fig. 17 and its text) and record whether it discusses measuring the aberration from the light field itself, for example from a guide bead; the current note does not say, and the paper is not among the local PDFs. None of the three methods is in `literature/notes/`; the names come from the panel, not from a read source.
- **Why it helps:** Q-038 asks why Section 2.1 stops at 2001 and 2010, and Q-040 whether Levoy et al. already considered measured shifts. Both answers concede the gap; the notes turn "as the panel describes them" into a cited statement.
- **Effort:** medium
- **Answer stands without it:** yes
- **Decision:** open

### T-016: Record how the 55 mm lenslet focal length was measured

- **Serves:** Q-057
- **Produce:** One or two sentences in `research-context/physical-system-composition.md`: how the 55 mm focal length of the APO-Q-P3000-R23.5 array was measured, from which surface or plane, so whether it is an effective or a back focal length, with what uncertainty, and when. If no record of the measurement survives, say so, and optionally remeasure one lenslet with a collimated beam, noting the reference surface. Also reconcile the file's two accounts: line 117 calls 55 mm "the script's `55 mm` focal length", confirmed as the working value, and line 238 says it "was measured in the lab".
- **Why it helps:** Appendix C.1 calls 55 mm measured and 51 mm the paraxial estimate but gives no method, and $M_T$, $p$, $\alpha$ and every micrometre derived from pixels rest on it. Only the author can say how it was measured.
- **Effort:** small
- **Answer stands without it:** no
- **Decision:** open

### T-017: Read the early Fourier integral microscopy papers

- **Serves:** Q-061
- **Produce:** Reading notes on A. Llavador et al., "Resolution improvements in integral microscopy with Fourier plane recording," Opt. Express 24(18), 20792–20798 (2016), and G. Scrofani et al., "FIMic: design for ultimate 3D-integral microscopy of in-vivo biological samples," Biomed. Opt. Express 9(1), 335–346 (2018). For each: where the lenslet array sits, whether the paper discusses the Shack–Hartmann geometry, and whether it treats aberrations. Neither paper is local or in `literature/notes/`; the citations come from the reference list of Guo et al. 2019 (refs. 14 and 15), not from a read source.
- **Why it helps:** Q-061 asks who introduced the pupil-plane design and whether earlier work discussed aberrations; the repository knows these two papers only through Guo's one-line description.
- **Effort:** small
- **Answer stands without it:** yes
- **Decision:** open

### T-018: Refit Figure D.1's validation scale against $G$

- **Serves:** Q-019, Q-064
- **Produce:** Repeat the grid search that set Figure D.1's validation refinement (scale 0.95 to 1.05 in steps of 0.005, shift in 0.5 px steps, whole common field), but maximizing the correlation with $G$, and if possible with the conventional image, instead of $I_{\mathrm{rect}}$. Record the best scale and shift next to the current 1.045 and $(-0.5,0)$ px in `candidate-outputs/figures-source/validation_17_6_dense6_eyedrop/validation-recipe.json` and its provenance record. If the scale comes out near 1.045, switch the recipe to the $G$ fit and say in Appendix D which image each registration step uses. This is item 1 of the 2026-12-18 suggestion list and may be under way elsewhere.
- **Why it helps:** Q-064's strongest objection is that D.1's scale was fitted to the image under test. A matching scale from $G$, together with the factor ratio $0.077/0.0734\approx1.049$, removes it, and it confirms that the four-pixel offsets Q-019 could read as distortion were a calibration error.
- **Effort:** small
- **Answer stands without it:** yes
- **Decision:** open
