# Panel seat: audience

> **Status:** reference (raw panel output, unedited)
>
> **Reviewed:** 2026-12-13

### R-audience-01: The title promises speed and fidelity
- **Question:** Your title says "high-speed, high-fidelity", but I find no reconstruction runtime, no frame rate, no moving sample, and no fidelity measure against any ground truth in the thesis. Which experiment supports each of those two words?
- **Trigger:** Slide 1, thesis title — "High-Speed High-Fidelity Recovery"
- **Kind:** claim
- **Severity:** high
- **Follow-up:** How long does one reconstruction take, a global search plus a 17 by 17 local search over 49 views, and is that compatible with the "real time" you promise on slide 30?

### R-audience-02: What should the beads look like?
- **Question:** You open with "these 2 µm beads should look like dots". At NA 0.75 and 515 nm the conventional microscope resolves about 0.34 µm, so an unaberrated 2 µm bead is a disc several resolution elements wide, not a dot; it looks like a dot in your result because each view resolves only 2.6 µm. So what is the right baseline, and can you show me the central view alone, with no alignment at all, next to I_rect?
- **Trigger:** Slide 2 — "These 2 µm beads should look like dots."
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** The conventional image was "downsampled and registered to the reconstruction": to what pixel size, with what anti-aliasing, and with what registration transform, and could that registration have hidden a field-dependent distortion between the two images?

### R-audience-03: The isoplanatic patch, at the board
- **Question:** Please go to the board. Figure 4.1 says that past the sample the distortion reaches the pupil unchanged. Draw an aberrating layer at height h above two emitters a distance Δx apart, draw on that layer the footprint of the light that reaches one lenslet, and derive how the patch over which the two emitters share a view's shift scales with h, NA, N and the size of the index fluctuations.
- **Trigger:** Slide 4; Fig. 4.1 caption — "past the sample, the distortion is carried unchanged"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** For chicken tissue lying directly on the beads, h goes to zero for the lowest layer; what does your result then predict for the patch, and is it larger or smaller than one 2 µm pixel?

### R-audience-04: Are 49 shifts per pixel not a PSF?
- **Question:** You claim "no PSF". But your local stage returns 49 displacement vectors at every pixel, and the incoherent sum of 49 shifted view PSFs is a space-variant PSF model. In what precise sense have you not estimated a PSF; is the real difference only that you never invert it?
- **Trigger:** Slide 7 — "from one exposure, with no PSF and no corrector"
- **Kind:** claim
- **Severity:** medium
- **Follow-up:** Then why not deconvolve the full-NA conventional image with that estimate, and is the sum of the 49 view PSFs actually the PSF of the full pupil?

### R-audience-05: FLFM or LFM: simpler, or necessary?
- **Question:** At the board: you say you chose the FLFM because it is simpler to build. Draw the views that a conventional LFM and an FLFM form of the same emitter, and tell me whether your global-then-local alignment would work at all on LFM views, and what in their sampling would break it.
- **Trigger:** Slide 8; Chapter 1 — "We chose the FLFM because it is simpler to build."
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** If the method in fact requires the FLFM, why does the thesis give convenience as the only reason?

### R-audience-06: The OTF of a view against the full pupil
- **Question:** At the board, please: draw the incoherent OTF of the full square pupil and of one of your 49 segments on the same frequency axis, and explain why averaging 49 perfectly aligned views can never reach the full-pupil cutoff. Which contributions to the full-pupil OTF does the FLFM never record?
- **Trigger:** Slide 11 — "Each view is a small microscope: N times coarser laterally"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Then what does I_rect gain over a conventional microscope whose aperture is simply closed to NA 0.1 and exposed 49 times longer?

### R-audience-07: Mean slope or correlation peak?
- **Question:** Your model replaces each segment's wavefront by its mean slope, but your estimator is the peak of a cross-correlation, which follows the brightest part of the view's PSF rather than its centroid, and with coma inside a segment these two tilts differ. Explain at the board which tilt the cross-correlation measures and which one your reconstruction actually removes.
- **Trigger:** Slide 13 — "within each segment, replace the distorted wavefront by its mean slope"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Does thresholding the matching copies at 10 to 15 percent of their maximum (Appendix A.1) push the estimate toward one tilt or the other?

### R-audience-08: From waves to pixels
- **Question:** At the board: make the shift theorem quantitative. How many waves of tilt across one segment move a view by one resolution element Δx_LF, and how many waves across the full pupil move the conventional image by the same distance?
- **Trigger:** Slide 14 — "A tilt is a shift (Fourier shift theorem)"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Now convert the global shift of view (2,2) in Fig. 4.2, (16, 32) px, into waves: is it aberration, defocus, or the extraction grid, which spaces views 400 px apart while 3 mm × 0.375 / 2.74 µm is about 411 px?

### R-audience-09: Which bead positions are true?
- **Question:** Your abstract says aberrations also displace features. You align every view to the central view and then to G; does I_rect put each bead at its true position, or only make the views agree with one another? Can any method that uses the scene as its own guide star recover the tilt that all segments share?
- **Trigger:** Slide 14; Abstract — "blur fluorescence images and displace their features"
- **Kind:** concept
- **Severity:** low
- **Follow-up:** In a tissue scene where that shared tilt changes from bead to bead, can I trust a distance measured between two beads in I_rect?

### R-audience-10: When is a segment only a tilt?
- **Question:** At the board: write the defocus phase over the pupil, take one segment, split its phase into the mean tilt and the remainder inside the segment, and give the condition under which that remainder can be ignored. That condition is the real validity range of "aberrations as shifts"; where does the thesis state or test it?
- **Trigger:** Slide 15 — "a quadratic phase gives shifts proportional to the view's position"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Apply the same condition to spherical aberration, whose slope grows as the cube of the pupil radius, at your outermost segment: does the tilt approximation still hold there for your samples?

### R-audience-11: Extended-scene Shack-Hartmann is old
- **Question:** Solar adaptive optics has used correlating Shack-Hartmann sensors for decades: each subaperture images an extended scene, its shift is found by cross-correlating against a reference subimage, and field dependence is measured by correlating sub-fields; plenoptic cameras have also corrected aberrations by resampling rays. Your global stage is that correlation, your local stage is its sub-field version, followed by shift-and-add. What exactly is new?
- **Trigger:** Slide 17 — "The idea is known; what the single exposure adds."
- **Kind:** prior-art
- **Severity:** high
- **Follow-up:** Which would you defend as the contribution in front of a reviewer from solar AO: the instrument, the algorithm, or the demonstration in tissue?

### R-audience-12: Is the resolution 2.58 or 4 µm?
- **Question:** On this slide you quote a lateral resolution of 2.58 µm, but your own Appendix B.1 says that at α of about 1.3 the pixel, not the optics, sets the limit at about 2p, roughly 4 µm. Which number do the reconstructions actually achieve, and did you measure it on any bead?
- **Trigger:** Slide 18 — "a lateral resolution of 2.58 µm, comparable to the 2 µm beads"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Your views are therefore aliased, yet every run uses integer shifts only (q = 1); why not use the sub-pixel shifts between the 49 views for shift-and-add super-resolution up to the optical cutoff?

### R-audience-13: Self-inflicted spherical aberration
- **Question:** Appendix C says no coverslip is used, and a dry 0.75 NA objective of this class is normally corrected for a 0.17 mm coverslip. Estimate at the board how many waves of spherical aberration the missing coverslip introduces at NA 0.75, and then what the gel layer adds. How much of the "sample aberration" you correct comes from your own setup?
- **Trigger:** Slide 19; Appendix C.1 — "No coverslip is used"
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** The drop thickness is not recorded and the working distance is 0.66 mm; is that why both gel fields lie near the edge of the drop, and was the objective touching the gel?

### R-audience-14: The ground truth you did not use
- **Question:** You built a validation camera, with a second objective below the slide that sees the beads without crossing the gel or the tissue, and then write that its images are not used. That is your ground truth. Why is it not in Chapter 5?
- **Trigger:** Slide 19; Appendix C.1 — "Its images are not used in this thesis."
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** Without it, what independent evidence shows that the three spots in the orange inset of Fig. 5.1 are three beads?

### R-audience-15: Do the global shifts form one wavefront?
- **Question:** The 49 global shifts sample the gradient of one wavefront over the pupil, so they must form a curl-free field. Did you check this, and fit them to Zernike modes to separate defocus from the rest? It is a free test of your physical model, and it would tell us what the aberration actually is.
- **Trigger:** Slide 20 — "Global alignment generalizes refocusing."
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** The local stage gives the same data at every field point; why does the thesis never show a single measured wavefront or aberration map?

### R-audience-16: Dark views averaged at full weight
- **Question:** In Fig. 3.4 the corner views are dark and the edge views are cut by the round pupil and vignetted, yet both averages weight all 49 views equally, zero-valued borders included. What shift does cross-correlation return for a view with no signal, and what does that view add to I_rect besides noise?
- **Trigger:** Slide 20; Appendix A.1 — "Both stage averages weight every view equally"
- **Kind:** weakness
- **Severity:** low
- **Follow-up:** Did you try dropping or weighting the partial views, and did the result get better or worse?

### R-audience-17: Can the local warp invent structure?
- **Question:** The local stage picks, independently at each pixel and with no smoothness constraint, the best of 289 integer shifts to make each view agree with G, and G already contains that view. You write yourself that this warp can change the shape and spacing of features. How do you know it is not sharpening noise into the shape of G and producing spots that are not there?
- **Trigger:** Slides 21–22; Appendix A.2 — "it can change the local shape and spacing of features"
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** Have you run any null test or simulation with known ground truth, such as views containing only noise or a synthetic bead field with known shifts, and what does I_rect look like there?

### R-audience-18: Where is the control without gel?
- **Question:** The arcs in the conventional image change smoothly across the field and you attribute them to the drop. But your instrument has field-dependent aberrations of its own: an objective used with a 250 mm tube lens instead of its nominal 200 mm, and a 50 mm beam footprint at a Fourier lens and filters whose clear apertures are about 45 to 46 mm. Where is the capture of the same bead slide without the gel?
- **Trigger:** Slide 23 — "The drop is dome-shaped, so the aberration changes gradually."
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** If the dry slide also shows arcs toward one side of the field, how much of what the method corrects belongs to the instrument rather than the sample?

### R-audience-19: Parameters tuned per scene
- **Question:** You set the reconstruction parameters for each scene individually: different thresholds, σ_ℓ from 11.5 to 20 px, and β = 2 for one scene only. Without ground truth, how were they chosen, if not by looking at the output and keeping what looked best?
- **Trigger:** Slide 23; Chapter 5 opening — "For each scene we set the reconstruction parameters individually."
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Which parameter is the result most sensitive to, and what does Fig. 5.3 look like at half and at double that value?

### R-audience-20: One hand-picked profile
- **Question:** Figure 5.1 alone shows well over a hundred beads, yet the quantitative evidence is one line profile per figure, chosen by you and normalized to its own maximum. Why not a distribution over all beads, of FWHM, peak intensity or encircled energy, for the conventional image, G and I_rect?
- **Trigger:** Slide 24 — "the dip falls from about 0.72 (conventional) to 0.60"
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** With each curve normalized to its own peak, did the total intensity along the segment stay the same, or did the warp move light out of the gap?

### R-audience-21: Aberration or scattering?
- **Question:** A 100 to 200 µm slice of chicken breast is muscle, likely one or more scattering mean free paths at 515 nm, and after global alignment you still see a wide, faint halo around each bead. Is that halo scattered light, which no shift of any view can remove, and what fraction of each bead's light is in the core and what fraction in the halo, before and after?
- **Trigger:** Slide 25; Section 5.3 — "still surrounded by a wide, faint halo"
- **Kind:** scope
- **Severity:** medium
- **Follow-up:** If the method sharpens only the ballistic core, how would it behave at 300 or 500 µm of tissue, where that core is gone?

### R-audience-22: Two fields carry the field-varying claim
- **Question:** Under the gel one shift per view did most of the work, so that aberration was nearly field-invariant and a single AO correction would have done much the same. Your evidence for field-varying correction then rests on two tissue fields, one per slice. Can you show the local displacement fields themselves, their spread or correlation length in gel against tissue, instead of inferring the variation from how the images look?
- **Trigger:** Slide 26 — "Four scenes, one pattern"
- **Kind:** claim
- **Severity:** high
- **Follow-up:** With one drop and two slices, reconstructed with different σ_ℓ and β, how do you rule out that the gel-tissue difference comes from the settings rather than the samples?

### R-audience-23: Pixel by pixel?
- **Question:** You say the local stage corrects pixel by pixel, but its evidence comes from a Gaussian window with σ_ℓ of 11.5 to 20 px, about 23 to 40 µm, truncated at five σ. What is the actual spatial resolution of your displacement field, and how does it compare with the bead-to-bead variation you claim in tissue?
- **Trigger:** Slide 27 — "the local stage follows what changes, here pixel by pixel"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** In a dense scene, if two beads 10 µm apart need opposite shifts, can a window of that size give each of them its own?

### R-audience-24: The missing resolution row
- **Question:** Your requirements table compares methods by PSF, hardware and per-region correction, and you win every row. Add the row you left out, resolution: AO restores NA 0.75, deconvolution keeps the full-NA band wherever the OTF stays above noise, and you deliver NA 0.1 by construction. For what aberration strength does your method give a better image than those?
- **Trigger:** Slide 28 — "Price: N times coarser resolution."
- **Kind:** claim
- **Severity:** high
- **Follow-up:** Did you try even a simple blind deconvolution of your own conventional images as a baseline, and how did it compare with I_rect?

### R-audience-25: Real samples are not flat
- **Question:** The method assumes every emitter lies within Δz_LF, about 3.2 µm, of one plane, while a cell monolayer is 5 to 10 µm thick and a tissue section more. Since the local stage cannot tell parallax from aberration, what will it do to a 10 µm-thick sample: silently flatten it, or fail?
- **Trigger:** Slide 28 — "flat scenes only, since parallax also shifts the views"
- **Kind:** scope
- **Severity:** medium
- **Follow-up:** Is there anything in the displacement fields that would warn a user that the scene was not flat?
