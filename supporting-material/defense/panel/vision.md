# Panel seat: vision

> **Status:** reference (raw panel output, unedited)
>
> **Reviewed:** 2026-12-13

### R-vision-01: Raw cross-correlation in the global stage
- **Question:** Equation (A.1) picks each view's translation by maximizing the raw, unnormalized cross-correlation of thresholded copies, with zero outside the view. Raw correlation favors shifts that keep the brightest beads inside the overlap and is dominated by whichever bead carries the most energy. Why not normalized cross-correlation or phase correlation, and how do you know the peak you take is the true shift?
- **Trigger:** Appendix A.1, Eq. (A.1) — "maximizes the raw cross-correlation over a bounded range of integer shifts"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** For the nearly dark corner views of Figure 3.4, what is the ratio of the highest to the second-highest correlation peak, and what shift does the global stage return for a view that holds only noise?

### R-vision-02: Registration to one reference versus joint alignment
- **Question:** You cite Shum and Szeliski for global-then-local alignment, but their global stage adjusted a parametric motion jointly over all images, whereas you register each of the 49 views independently to the central view by a pure translation. Why one reference and only translation, when the outer views share the least signal with the center and a magnification or rotation difference between views would look like a displacement that grows across the field?
- **Trigger:** Section 4.2 — "one translation for each entire view, with the central view V_cc as the reference"
- **Kind:** prior-art
- **Severity:** low
- **Follow-up:** If you fit an affine model to each view's final displacement field, how much of the field does the affine part explain, and what is left for the per-pixel stage?

### R-vision-03: What the global shift actually measures
- **Question:** From your design values, the lenslet pitch on the sensor is 3 mm × 0.375 / 2.74 µm, about 411 pixels, yet the views are cut on a 400-pixel grid. A pitch error in the extraction grid, a small defocus and a field-independent aberration all produce shifts that grow with the view's distance from the center. How much of a global shift such as (16, 32) pixels for view (2,2) is aberration, and how much is grid or focus?
- **Trigger:** Appendix C.5 — "7 × 7 views spaced 400 pixels apart"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Regress the 49 global shifts on view position: what fraction is the linear term, and does the residual, the part you would call aberration, exceed the integer-pixel quantization of the search?

### R-vision-04: Thresholding at a fraction of each image's maximum
- **Question:** Both stages match copies in which pixels below a fraction of the image's own maximum are zeroed. In a field with one very bright bead, as in Figure 5.3, the dim beads fall below the threshold and drop out of the matching. How are their displacements decided, and how sensitive is the result to a single saturated or hot pixel setting the maximum?
- **Trigger:** Appendix A.1 — "pixels below a set fraction of the image's own maximum intensity are set to zero"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Where a window holds only zeros the pixel keeps zero displacement, and where scores tie it takes the first candidate in search order; which candidate is first, and is it a corner of the search square such as (−m, −m)?

### R-vision-05: The local score at the board
- **Question:** Write the local score of Eq. (4.2) and Eqs. (A.3)–(A.5) at the board. The denominator uses G[R̃], not G[R̃²], and nothing is mean-subtracted: what are its units, is it bounded by one through Cauchy–Schwarz, and does the reference term affect the argmax over s at a fixed pixel at all?
- **Trigger:** Appendix A.2, Eqs. (A.3)–(A.5) — "the Gaussian-smoothed product of the reference and the shifted copy, divided by an intensity normalization"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Since the reference factor is constant over s at a pixel, it acts only through the floor 0.1 M_ij; how was 0.1 chosen, and how do the selected shifts in dim regions change if it is 0.01 or 1?

### R-vision-06: Winner-take-all without a smoothness term
- **Question:** At the board, write the local stage as an energy with a data term and a smoothness term on the displacement field, and show that your estimator is the case with zero smoothness weight. Which failure modes does that invite, and why is the Gaussian window a sufficient substitute for a regularizer?
- **Trigger:** Appendix A.2 — "the maximum is taken independently at each position"
- **Kind:** concept
- **Severity:** high
- **Follow-up:** Show me the full displacement field of one view over the 400 × 400 grid, not arrows on two regions: where does it jump between neighboring pixels, and what does the warped view look like at those jumps?

### R-vision-07: How "per-pixel" is the local field
- **Question:** You describe the local stage as refining the alignment pixel by pixel, but σ_ℓ is 11.5 to 20 pixels and the Gaussian is truncated at five σ, so each decision pools evidence from a window up to 200 pixels wide in a 400-pixel view. What is the effective spatial resolution of your displacement field, and how does it compare with the bead spacing in tissue, where you say the aberration changes from one bead to the next?
- **Trigger:** Abstract and Table A.1 — "a local stage refines the alignment pixel by pixel"
- **Kind:** claim
- **Severity:** high
- **Follow-up:** If two beads 10 pixels apart need opposite displacements in the same view, can your estimator give them different shifts, and what does it do to the pixels between them?

### R-vision-08: Integer displacements and sub-pixel accuracy
- **Question:** Every run uses q = 1 and stride one, so all global and local displacements are integers and the linear interpolation in Eq. (A.6) only ever samples at integer offsets. With α ≈ 1.3 pixels per resolution element, a half-pixel error is a large fraction of a spot. How much blur does this quantization add to I_rect, and why no sub-pixel estimate?
- **Trigger:** Appendix A.2 — "every run has q = 1 and stride one"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Explain one standard sub-pixel method, a parabolic fit to the score peak or upsampled-DFT registration, and its bias toward integer positions; would it be cheaper than the q > 1 upsampling you implemented?

### R-vision-09: Backward warping with a non-smooth field
- **Question:** At the board, explain backward warping by a displacement field, and what happens to the output where the field is discontinuous, converging or diverging: where are pixels duplicated, where do holes or folds appear, and is the total intensity of a view conserved?
- **Trigger:** Appendix A.2 — "it can change the local shape and spacing of features as well as align them across views"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Did you compare the total intensity of each view before and after the local warp, and if one bright bead pixel is copied into two output pixels, how would that appear in Figures 5.1–5.4?

### R-vision-10: The reference of the local stage
- **Question:** The local reference G is the mean of the globally aligned views, so it is blurred by exactly the residual misalignment you are trying to remove, and each view is part of its own reference. Why a single pass rather than iterating with I_rect as the new reference, and why not a leave-one-out reference?
- **Trigger:** Appendix A.1 — "each view also contributes to its own local reference"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** In groupwise registration an iterated mean template can drift or collapse onto itself; if you iterated, what would keep the views from converging to a sharp but wrong image?

### R-vision-11: What fixes the geometry of the output
- **Question:** At the board: you measure only relative shifts between views. Show that the component common to all views, the mean tilt of the wavefront over the pupil, is unobservable from them, and tell me what fixes the geometry of I_rect. Your abstract says aberrations displace features as well as blur them; does your method correct the displacement or only the blur?
- **Trigger:** Abstract — "blur fluorescence images and displace their features"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** The central view is aberrated too and has d^g_cc = (0, 0) by construction; whose distorted geometry is the final image in, and how would you measure that distortion?

### R-vision-12: The 49 shifts as a wavefront gradient
- **Question:** At one field point, the 49 local shifts sample the gradient of a single wavefront over the pupil. Explain at the board why that vector field must be curl-free over the pupil, and how a Shack–Hartmann reconstructor turns such shifts into a wavefront. Did you check that your estimated shifts satisfy this, or use it as a constraint?
- **Trigger:** Section 4.1 — "The lenslets therefore fit the wavefront piecewise linearly"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** A low-order fit across views, a few Zernike modes per field point, would reject outlier shifts from single noisy views; why estimate 49 independent displacement fields instead of one wavefront per field point?

### R-vision-13: Shift from tilt, and correlation under asymmetric blur
- **Question:** At the board, derive from the Fourier shift theorem the lateral shift of a view produced by a wavefront tilt over its sub-aperture, and convert it to object-space pixels for your instrument. Then tell me what the shift model discards and how that shows up in the view.
- **Trigger:** Section 4.1 — "This ramp tilts the segment's light and so shifts the whole view"
- **Kind:** concept
- **Severity:** low
- **Follow-up:** If the residual curvature within a segment gives each view a different, asymmetric blur such as coma, does maximizing correlation with G recover the peak, the centroid or neither, and how biased can that shift be?

### R-vision-14: Wrong matches and the search bounds
- **Question:** With a local search of ±8 pixels and beads that in places lie closer than 8 pixels, a view can match the neighboring bead instead of its own. What prevents a wrong correspondence, how would you detect one in the output, and how were m = 8 and b = 88 or 54 chosen?
- **Trigger:** Section 4.2 — "that the shifts fall within the search bounds"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** In Figure 4.2 the mean local displacement in R1 is about (−4.6, −4.5) pixels against a bound of 8; what fraction of pixels select a shift on the boundary of the search square, and what does the estimator return when the true shift lies outside it?

### R-vision-15: Equal weights for dark, partial and corner views
- **Question:** The corner views in Figure 3.4 are nearly dark and the edge views are vignetted and partial, yet both averages weight all 49 views equally, zero borders included. Why not weight views by signal or by registration confidence, or drop those whose correlation peak is not significant?
- **Trigger:** Appendix A.1 — "Both stage averages weight every view equally"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Near the borders, after global shifts of tens of pixels, how many views actually contribute real data to each output pixel, and does that leave an intensity ramp in G and I_rect?

### R-vision-16: Instrument versus sample displacements
- **Question:** Part of what the local stage corrects may come from the instrument rather than the sample: off-axis lenslets, the Fourier lens and the vignetted outer views give field-dependent view displacements that are the same for every sample. Did you run the full pipeline on a bead slide with no gel or tissue to measure the displacement field of the system alone?
- **Trigger:** Appendix C.2 — "the outermost views lose part of the field edge"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** In Figure 4.2, under the gel whose aberration you call gradual, two regions of one view need residual shifts in opposite directions; is that the gel or the instrument, and would subtracting a fixed system field change your account in Section 6.1?

### R-vision-17: Can the local stage create compactness
- **Question:** The local warp maximizes agreement with G and, by your own account, can change the shape and spacing of features. How do you rule out that the three distinct spots in the orange inset of Figure 5.1, or the two cores in Figure 5.3, are produced by the warp rather than recovered? What null experiment shows the local stage does not sharpen a scene with no aberration, or pure noise?
- **Trigger:** Section 5.2 — "the same patch appears in the final rectified image I_rect (right) as three distinct spots"
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** You had a validation camera below the slide whose light does not cross the tissue; why are its images not used as ground truth for the number and positions of beads in these insets?

### R-vision-18: No quantitative evaluation of the registration
- **Question:** The evaluation is visual plus two line profiles, each normalized to its own maximum, on beads you chose. For a registration method, the standard test is synthetic: render views, apply a known displacement field, and report the endpoint error of the recovered field. Why is there no such test, and no statistic over all beads of a field, such as the distribution of bead widths or peak intensities?
- **Trigger:** Figure 5.1 caption — "each profile normalized to its own maximum"
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** Normalizing each profile to its own peak hides any change in peak intensity; what do the unnormalized profiles show, and does the dip value change if the segment is moved by one pixel?

### R-vision-19: Per-scene parameters and no sensitivity analysis
- **Question:** Table A.1 sets the parameters per scene: σ_ℓ from 11.5 to 20, global threshold 0.10 or 0.15, b of 88 or 54, and β = 2 only for Figure 5.4. On what criterion were they chosen, and was it the same visual impression you then report as the result? Show me Figure 5.4 reconstructed with the settings of Figure 5.1.
- **Trigger:** Chapter 5 opening — "For each scene we set the reconstruction parameters individually"
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** Section 6.1 contrasts gel and tissue, but the tissue scenes used a larger σ_ℓ and, in one case, β = 2; how do you separate the effect of the sample from the effect of the parameters?

### R-vision-20: The conventional image as the baseline
- **Question:** The conventional image is taken at another time, through a flip mirror, on another camera with another exposure, and then downsampled and registered to the reconstruction. How was that registration done, and could its error or the downsampling kernel itself widen the conventional beads?
- **Trigger:** Figure 5.1 caption — "the conventional image, downsampled and registered to the reconstruction"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Without aberration, how wide should a 2 µm bead be in the downsampled conventional image and in one view, and how does I_rect compare with those numbers rather than with the aberrated image?

### R-vision-21: Missing algorithmic baselines
- **Question:** What did you compare your local stage against? Registering each view to G with a standard dense method, such as pyramidal Lucas–Kanade, Farnebäck or TV-L1 optical flow, or simply refocusing with a shift proportional to view position, would show whether your particular score and winner-take-all matter.
- **Trigger:** Section 4.2 — "selects a displacement at each pixel"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Section 6.1 says global alignment generalizes refocusing; how much of the gain of G over the conventional image would refocusing at the best single depth already give?

### R-vision-22: Prior art in turbulence mitigation and image correlation
- **Question:** Registering every frame non-rigidly to their average and then averaging is the standard pipeline for anisoplanatic atmospheric turbulence and lucky imaging, and Gaussian-windowed correlation per pixel is the core of digital image correlation and PIV. Chapter 2 cites none of this. What does your method add beyond applying that pipeline to pupil sub-aperture views instead of frames in time?
- **Trigger:** Section 6.2 — "For 2D scenes, this fills the gap identified in Chapter 2"
- **Kind:** prior-art
- **Severity:** high
- **Follow-up:** Those methods moved from per-pixel block matching to regularized flow or B-spline warps because of noise and a blurred reference; which of their lessons apply to your 49 views, and which do not because your views differ in blur, not only in position?

### R-vision-23: Beyond sparse beads
- **Question:** Your scenes are bright point emitters on a dark background, the easiest case for block matching. For a line-like or extended structure, local correlation suffers from the aperture problem, and in uniform regions it has no information. What would your local stage return along an edge or inside a uniform region, and why should I expect the method to work beyond beads?
- **Trigger:** Section 6.3 — "Our bead scenes are sparse, with bright, point-like emitters on a dark background"
- **Kind:** scope
- **Severity:** high
- **Follow-up:** Structured illumination makes the scene periodic, which gives the correlation a peak at every stripe period; how would you keep a ±m search from locking onto the wrong period?

### R-vision-24: Where it fails
- **Question:** You show four scenes and no failure. Show me a case where the local stage makes the image worse than G. What does failure look like in I_rect, and can the method detect it from the data alone, for example from a low score or from disagreement between views?
- **Trigger:** Section 6.1 — "Thus, both stages improved both sample types"
- **Kind:** claim
- **Severity:** medium
- **Follow-up:** Could you produce a per-pixel confidence map from the score J, and where would it be low in the scenes of Chapter 5?

### R-vision-25: Cost of the reconstruction
- **Question:** The title says high-speed. The capture is a single exposure, but the local stage searches (2m + 1)² = 289 candidates for each of 49 views, each with Gaussian filtering at σ up to 20 pixels. What is the reconstruction time per frame, and how does it scale with q > 1?
- **Trigger:** Title — "High-Speed High-Fidelity Recovery of Aberrated 2D Fluorescent Scenes"
- **Kind:** claim
- **Severity:** low
- **Follow-up:** What is the complexity in N, m, H, W and σ, and could a coarse-to-fine pyramid or the separability of the Gaussian replace the exhaustive search without losing the large-displacement cases?
