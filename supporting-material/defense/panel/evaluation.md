# Panel seat: evaluation

> **Status:** reference (raw panel output, unedited)
>
> **Reviewed:** 2026-12-13

### R-evaluation-01: Unused validation camera as ground truth
- **Question:** Appendix C describes a validation camera below the slide that images the same beads without their light crossing the tissue, yet its images are not used. Why not, when it is the one ground truth your setup offers for the tissue scenes, and what would it show for Figures 5.3 and 5.4?
- **Trigger:** Appendix C.1, Validation camera — "Its images are not used in this thesis."
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** If it could not be used (registration, magnification, signal), why did you not image the bare bead slide at the same field before adding the gel or the tissue, so that every bead position and the bead count are known?

### R-evaluation-02: Two blurs become three spots
- **Question:** In the orange inset of Figure 5.1 the conventional image shows two overlapping blurs, G one elongated patch, and I_rect three distinct spots. How many beads are really there, and what evidence rules out that the third spot was made by the per-pixel warp?
- **Trigger:** Section 5.2 — "the same patch appears in the final rectified image I_rect (right) as three distinct spots"
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** Appendix A.2 says the warp "can change the local shape and spacing of features"; what test separates recovered structure from structure the warp created, and did you run it?

### R-evaluation-03: Board: alignment to a self-built reference
- **Question:** At the board, explain the "Einstein from noise" effect: why aligning many noisy images to a reference built from those same images tends to reproduce the reference. Then argue whether your local stage, an independent argmax over 289 candidate shifts per pixel against G with no smoothness constraint, is exposed to it.
- **Trigger:** Section 4.2, Eq. (4.2) — "the maximum is taken independently at each pixel"
- **Kind:** concept
- **Severity:** high
- **Follow-up:** What does I_rect look like if you feed the local stage pure-noise views, or views of a different field with the same G, and have you tried it?

### R-evaluation-04: No per-bead metric despite point sources
- **Question:** Your beads are 2 µm, smaller than the 2.58 µm resolution of a view, so each is close to a point source with a known expected width. Why does Chapter 5 report no per-bead width or peak-to-background statistic over all beads in each field, for the conventional image, G and I_rect?
- **Trigger:** Abstract — "the reconstruction turned the field-varying blur of the conventional image into compact spots"
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** Appendix B.1 says undersampling at α ≈ 1.29 limits a view to about 2p ≈ 4 µm; what FWHM do you expect for a bead in I_rect, and how close do the measured spots come?

### R-evaluation-05: Correction or just a smaller aperture?
- **Question:** The conventional image has NA 0.75 and an axial range of about 0.46 µm; each view has NA 0.1 and about 22 µm. How much of the improvement from the conventional image to G comes from the small aperture alone (deeper focus, less aberration per segment) rather than from alignment, and why is there no comparison with the central view alone, the unaligned average of the views, or a conventional image through an iris closed to NA 0.1?
- **Trigger:** Section 3.3 — "it grows from about 0.46 µm in the conventional microscope to about 22.4 µm in each view"
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** Show the central view of Figure 5.2 next to G: if its beads are already compact, what does alignment add beyond averaging 49 views for signal-to-noise?

### R-evaluation-06: Parameters tuned per scene
- **Question:** Each scene has its own thresholds, Gaussian width, search bound and exponent, for example β = 2, σℓ = 20 and a global threshold of 0.10 only for Figure 5.4. How were these values chosen, and if it was by looking at the reconstructions you then show, how do you guard against tuning the result toward what you expected to see?
- **Trigger:** Chapter 5 opening and Table A.1 — "For each scene we set the reconstruction parameters individually."
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** Reconstruct Figure 5.4 with the Figure 5.1 settings: does "most of the gain comes from local refinement" still hold, and what rule would a user apply to a new sample that has no ground truth?

### R-evaluation-07: Attributing the stage balance to the sample
- **Question:** The abstract attributes the different roles of the two stages to how the aberration varies in gel and in tissue. With two fields per sample type, and different parameters, exposures, dilutions and dates per scene, how do you separate the sample effect from these confounders?
- **Trigger:** Abstract — "local refinement produced the clearest changes"
- **Kind:** claim
- **Severity:** high
- **Follow-up:** You have the displacement fields d^ℓ_ij of every view; why not report their magnitude and spatial variability per scene, which would measure directly how much of the aberration each field shares?

### R-evaluation-08: How the fields and insets were chosen
- **Question:** How many samples, fields and captures did you acquire in total, how did you choose the four fields and the inset regions shown, and were there captures in which the reconstruction did not help or made the image worse?
- **Trigger:** Section 5.3 — "We show one field from each sample."
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** In the fields shown, what fraction of the beads became more compact from G to I_rect, and what fraction got worse, split or vanished?

### R-evaluation-09: Title promises speed and fidelity
- **Question:** The title promises high-speed, high-fidelity recovery, but the thesis reports no frame rate, no reconstruction time, no time series and no fidelity measure against a known scene, and the method gives up a factor N = 7 in resolution. Which result supports "high-speed", and which supports "high-fidelity"?
- **Trigger:** Title page — "High-Speed High-Fidelity Recovery of Aberrated 2D Fluorescent Scenes"
- **Kind:** claim
- **Severity:** high
- **Follow-up:** If the final image is produced by a warp that "can change the local shape and spacing of features", in what sense is it high-fidelity?

### R-evaluation-10: Board: from a phase ramp to a view shift
- **Question:** At the board, derive the lateral shift in object space produced by a linear phase ramp across one pupil segment, in terms of the phase slope, λ and the focal lengths, and state how steep a ramp moves a view by one ΔxLF.
- **Trigger:** Section 4.1 — "This ramp tilts the segment's light and so shifts the whole view"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Figure 4.2 reports a global shift of (16, 32) px for view (2, 2), about 70 µm in object space; what wavefront slope is that, and how much of it is sample aberration rather than defocus or an offset of the extraction grid?

### R-evaluation-11: Refocusing as the baseline for the global stage
- **Question:** You say global alignment generalizes refocusing, and shift-and-add refocusing with one depth parameter is the standard light-field baseline. How much of the measured 7×7 map of global shifts is explained by one defocus term plus a common tilt, and how much is left for a general aberration?
- **Trigger:** Section 6.1 — "so global alignment generalizes refocusing"
- **Kind:** prior-art
- **Severity:** medium
- **Follow-up:** If defocus explains most of it under the gel, is the gel result mainly a refocusing result, already available from Levoy et al. [25]?

### R-evaluation-12: Board: the shift map as a wavefront sensor
- **Question:** At the board, sketch the expected global shifts d^g_ij over the 7×7 grid for pure tilt, defocus, astigmatism and coma, and explain how this map, like a Shack–Hartmann measurement, samples the wavefront gradient at the segment centres.
- **Trigger:** Chapter 1 — "The pupil-plane placement of the FLFM is also the geometry of the Shack–Hartmann sensor used in AO"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Did you reconstruct the wavefront or fit low-order modes to your measured d^g, and would such a fit not be a quantitative check that the shifts are physical rather than alignment artifacts?

### R-evaluation-13: Board: when does the shift model break?
- **Question:** At the board, show how the phase left within one segment after removing its tilt scales with N for a smooth aberration such as defocus or spherical aberration, and give a criterion, for example a Maréchal-type RMS bound per segment, beyond which a view changes shape and not only position.
- **Trigger:** Abstract — "over such a small segment the aberrated wavefront is close to a tilt"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Where do your gel and tissue samples sit relative to that bound, and how would crossing it appear in Figures 5.1 to 5.4?

### R-evaluation-14: One hand-placed line profile per figure
- **Question:** The only numbers in Chapter 5 are dip ratios along one hand-placed segment per figure, each profile normalized to its own maximum. Why is that a fair measure, and how much do the ratios change if the segment moves by one pixel or the conventional image is registered one pixel differently?
- **Trigger:** Figure 5.1 caption — "each profile normalized to its own maximum"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** In Figure 5.3 the conventional profile peaks between the two peaks of G and I_rect; how do you know the reconstruction did not move the two beads apart?

### R-evaluation-15: Is the conventional image a fair comparison?
- **Question:** The conventional image comes from a different camera, at a different exposure (120 ms against 24 ms in Figure 5.3), taken before or after the light-field capture, then downsampled, registered and shown on its own display window. Was it focused independently for the sharpest image, and how exactly was it registered?
- **Trigger:** Appendix C.1 — "taken one after the other, not at the same time"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Under a curved gel drop the best focus moves across the field; is the conventional image you show the best one can take of that field, or simply the one at the light-field focus?

### R-evaluation-16: Integer shifts only
- **Question:** Every run uses q = 1 and the global stage uses integer shifts, so each view keeps up to half a pixel, about 1 µm, of misalignment. How much blur does that add to I_rect compared with ΔxLF, and why did you not use the sub-pixel option you implemented?
- **Trigger:** Appendix A.2 — "every run has q = 1 and stride one"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Did you try q = 2 on any scene, and did the spots in the insets change?

### R-evaluation-17: Board: what averaging can and cannot recover
- **Question:** At the board, write the optical transfer function of G and of the conventional image, explain why averaging aligned views cannot extend the support beyond 2 NA_view/λ, and say what averaging N² views does buy.
- **Trigger:** Section 6.2 — "averaging recovers no lost spatial frequencies"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** With α ≈ 1.29 the views are undersampled and sit at different sub-pixel offsets; could sub-pixel registration of 49 views recover the pixel-limited resolution, as in multi-frame super-resolution, and why is that not used?

### R-evaluation-18: Geometric fidelity and the central reference
- **Question:** All views are aligned to the central view, which is itself aberrated: the tilt over the central segment varies across the field, so its distortion is carried into G and I_rect. In what sense are the bead positions in I_rect correct, and how would you measure geometric fidelity?
- **Trigger:** Section 4.2 — "with the central view V_cc as the reference"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Would the mean position over all views be a better reference, and does the choice change any figure?

### R-evaluation-19: Scattering versus aberration in tissue
- **Question:** In a 100 to 200 µm slice of chicken breast much of the degradation is scattering rather than a smooth phase error, and your model corrects only shifts. How do you separate what the method corrects from the scattered halo it cannot, and how do you know the compact cores in I_rect are beads and not aligned speckle?
- **Trigger:** Section 5.3 — "still surrounded by a wide, faint halo"
- **Kind:** scope
- **Severity:** medium
- **Follow-up:** Did you measure the bead peak-to-halo ratio in G and in I_rect, and does the halo change at all?

### R-evaluation-20: Sparse beads only
- **Question:** All four scenes are sparse bright beads on a dark background, the easiest case for correlation-based alignment, while the title and abstract speak of 2D fluorescent scenes in general. What evidence do you have for extended or dense structure, and what failure do you expect there?
- **Trigger:** Section 6.3 — "Our bead scenes are sparse, with bright, point-like emitters on a dark background"
- **Kind:** scope
- **Severity:** medium
- **Follow-up:** Inside one Gaussian window of σℓ = 11.5 px, how much contrast does the score of Eq. (A.5) need to pick the right shift, and what does it pick in an empty or uniform region?

### R-evaluation-21: No controlled test of the assumptions
- **Question:** Section 4.2 lists the assumptions: structure visible in enough views, shifts inside the bounds, a suitable central reference, and a flat scene. Why is there no simulation of a known scene through known, field-varying aberrations that measures the error of the recovered shifts and image and maps where each assumption fails?
- **Trigger:** Section 4.2 — "both stages assume that corresponding structure is visible in enough views"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Without such a test, how would you tell a user in advance whether a new sample lies in the regime where the method helps?

### R-evaluation-22: Board: isoplanatism in a microscope and a telescope
- **Question:** At the board, use the footprint of one pupil segment to explain why two nearby emitters share more of the aberration the farther the aberrating structure lies from them. In astronomy the isoplanatic angle shrinks as the turbulent layer gets higher; reconcile the two.
- **Trigger:** Section 6.1 — "Two nearby emitters therefore cross largely the same part of the structure, the more so the farther it lies"
- **Kind:** concept
- **Severity:** low
- **Follow-up:** Does your Gaussian width σℓ of 11.5 to 20 px, about 23 to 40 µm, correspond to a physical isoplanatic patch in your samples, and how did you check?

### R-evaluation-23: What is new relative to known methods
- **Question:** Correlating sub-aperture images of an extended scene is the standard Shack–Hartmann approach for extended objects in solar adaptive optics, per-pixel block matching across views is standard light-field disparity estimation, and Wu et al. already shift angular images back. What exactly is new beyond applying these steps to one FLFM capture?
- **Trigger:** Section 6.2 — "For 2D scenes, this fills the gap identified in Chapter 2"
- **Kind:** prior-art
- **Severity:** medium
- **Follow-up:** Which result in Chapter 5 shows something that a scanning light-field method such as Wu et al. [33], applied to the same sample, could not deliver?

### R-evaluation-24: The 3D claim in the abstract
- **Question:** The abstract ends by saying the same alignment could extend the method to 3D scenes, but Section 6.2 says the alignment cannot tell parallax from aberration shifts. What in the thesis supports that sentence?
- **Trigger:** Abstract — "Since depth also shifts the views, the same alignment could extend the method to 3D scenes."
- **Kind:** claim
- **Severity:** low
- **Follow-up:** For two emitters at different depths inside one Gaussian window, which shift does the local stage choose, and what does the all-in-focus image show there?
