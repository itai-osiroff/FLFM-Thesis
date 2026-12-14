# Panel seat: optics

> **Status:** reference (raw panel output, unedited)
>
> **Reviewed:** 2026-12-13

### R-optics-01: Is the tilt-only model valid in the outermost views?
- **Question:** At the board: take primary spherical aberration W040·ρ⁴ of a few waves, the order that a few hundred micrometres of mismatched cover layer gives at NA 0.75. Remove piston and tilt over the outermost segment of your 7×7 split and estimate the residual RMS. At what W040 does the outermost view stop being diffraction-limited by the Maréchal criterion?
- **Trigger:** Abstract — "over such a small segment the aberrated wavefront is close to a tilt"
- **Kind:** concept
- **Severity:** high
- **Follow-up:** How many waves of aberration did your samples actually carry, and did you ever check that a bead in a single view is as small as the 2.58 µm that view should resolve?

### R-optics-02: From view shift to wavefront slope
- **Question:** At the board: starting from the Fourier-transform relation between the object plane and the back focal plane, derive the object-space shift of a view produced by a wavefront tilt over its segment. How many waves of tilt across one segment move a view by one Δx_LF? Then convert the (16, 32) px global shift of view (2,2) in Figure 4.2 into waves of tilt.
- **Trigger:** Section 4.1 — "we approximate the phase by a linear ramp of the same mean slope"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Is a tilt of that size plausible for a drop of eyedrop gel, or is something other than the sample (defocus, the extraction grid, the relay) contributing to it?

### R-optics-03: Which tilt does cross-correlation measure?
- **Question:** A sub-aperture image centroid follows the mean wavefront gradient over the segment (G-tilt), but a correlation peak follows the peak of the sub-aperture PSF, closer to the best-fit plane (Z-tilt), and the two differ when the segment's PSF is asymmetric, for instance with residual coma inside the segment. Which one does your estimator measure, and does the difference matter once the views are averaged?
- **Trigger:** Figure 4.1 caption — "a tilted plane with the segment's mean slope, which shifts that view"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** You zero every pixel below 15% of the maximum before correlating; which part of an asymmetric sub-aperture PSF then drives the estimated shift?

### R-optics-04: The OTF of a segmented pupil
- **Question:** At the board: draw the incoherent OTF of the full pupil, of one segment, and of the average of all perfectly aligned segment images. Where do the spatial frequencies between 2NA_view/λ and 2NA/λ go, and what quantity would you need in order to recover them?
- **Trigger:** Section 6.2 — "averaging recovers no lost spatial frequencies"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Can the relative piston between segments ever be measured from intensity-only view shifts? If not, is N-fold coarser resolution a fundamental limit of pupil segmentation or only of averaging?

### R-optics-05: Square-pupil criteria for a round objective
- **Question:** Derive the two-point resolution λ/(2NA) for a square pupil and compare it with 0.61λ/NA for the circular pupil your objective actually has. With a round objective pupil, square lenslets and edge views clipped by the round pupil image, does Δx_LF = NΔx_o still hold, and what does the PSF of a clipped corner view look like?
- **Trigger:** Section 3.1 — "for a square pupil, to match the square lenslets"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** A clipped view also has its aperture centroid displaced from the lenslet center; how does that change its parallax and its share of the aberration tilt compared with the values you assume?

### R-optics-06: Defocus is not quadratic at NA 0.75
- **Question:** At the board: at NA 0.75 the defocus wavefront is Δz(1 − cos θ), not a paraxial quadratic in the pupil coordinate. Show what this does to (a) your statement that defocus shifts each view in proportion to its pupil position, and (b) the depth of field of the outermost view relative to the central one, given that the curvature of cos θ with respect to sin θ grows as 1/cos³θ.
- **Trigger:** Section 3.3 — "in proportion to it in the paraxial approximation tan θ ≈ sin θ"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** For the refocusing in your future work, which shifts each view in proportion to its position, how large is the error at the outermost view for a 20 µm refocus, in units of Δx_LF?

### R-optics-07: Sine condition versus axial magnification M²
- **Question:** Your objective obeys the Abbe sine condition, which is why D_pupil = 2NA f_obj. Explain why an aplanatic objective cannot also satisfy the Herschel condition, and why this makes the axial magnification M² you use in Eqs. (B.6) and (B.8) valid only for paraxial rays.
- **Trigger:** Appendix B.3 — "project the allowed range back to object space with the axial magnification M²"
- **Kind:** concept
- **Severity:** low
- **Follow-up:** Which of your axial numbers (Δz_LF, Range_z,LF, the cross-talk limit) change materially at NA 0.75 once this is accounted for, and in which direction?

### R-optics-08: Instrument and cover-layer aberration versus sample aberration
- **Question:** Is the N40X-PF corrected for a 0.17 mm cover glass? If so, imaging with no coverslip, through a gel or tissue layer of unrecorded thickness, adds spherical aberration that comes from the setup rather than the sample. Where is the control experiment, the same beads dry or under a proper coverslip with no gel or tissue, that separates the instrument's own field-dependent aberration from the sample's?
- **Trigger:** Appendix C.1 — "No coverslip is used."
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** If that control showed the same coma-like arcs toward the edge of the field, what would remain of the claim that you corrected aberrations introduced by the sample?

### R-optics-09: Is the conventional baseline fair?
- **Question:** Your baseline is a single conventional frame, taken at a different time through the flip mirror. How was its focus chosen, and was it the best focus for every region of the field? Since you say global alignment generalizes refocusing, would a conventional focal stack, with the best plane chosen per region, have matched G under the gel?
- **Trigger:** Figure 5.1 caption — "the conventional image, downsampled and registered to the reconstruction"
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** After downsampling an NA 0.75 image to 2 µm pixels, what should a 2 µm bead look like in an ideal conventional image compared with an ideal I_rect, and which of the two should look more compact?

### R-optics-10: Why is the validation camera unused?
- **Question:** You built a second objective that images the beads from below without crossing the tissue, which is close to a ground truth. Why are its images not used to check bead positions, separations and counts in I_rect, especially since Appendix A states that the local warp can change the shape and spacing of features?
- **Trigger:** Appendix C.1 — "Its images are not used in this thesis."
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** Without that check, how do you rule out that the local stage pulls a diffuse blob toward the brightest pixel of G, sharpening by registration rather than by correcting an aberration?

### R-optics-11: Aberration modes your method cannot see
- **Question:** Relative shifts between views cannot measure the mean tilt over the whole pupil at a field point, just as a Shack–Hartmann sensor without a reference cannot. The central view's own field-varying displacement is therefore inherited by the final image. Which aberration modes are invisible to your method, and how large is the residual geometric distortion of I_rect?
- **Trigger:** Section 4.2 — "with the central view V_cc as the reference"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** The local stage aligns to G rather than to V_cc; does it move features away from their positions after the global stage, and why would the new position be the true one?

### R-optics-12: Are the local displacements a physical gradient field?
- **Question:** At each pixel, the 49 local displacement vectors should sample the gradient of one wavefront across the pupil, so around any loop of neighboring views their discrete curl should vanish. Did you check this, or fit low-order Zernike modes and look at the residual? Otherwise, what stops the local stage from fitting 98 free numbers per pixel to noise?
- **Trigger:** Section 4.2, Eq. (4.2) — "the maximum is taken independently at each pixel"
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** What fraction of the measured local displacement is explained by defocus, astigmatism and coma alone, and what does the unexplained remainder look like across the field?

### R-optics-13: How much of the gel correction is just refocusing?
- **Question:** A dome of gel over the beads is a weak plano-convex lens: it adds defocus, field curvature and off-axis coma, and its varying thickness also varies the cover-layer spherical aberration. If you split your measured shift fields into a component linear in view position (local defocus) and the remainder, how much of the gel correction is field-varying refocusing?
- **Trigger:** Section 5.2 — "The drop is dome-shaped"
- **Kind:** claim
- **Severity:** medium
- **Follow-up:** If defocus dominates, does the gel experiment support the abstract's claim of correcting general aberrations that vary across the field, or only field curvature?

### R-optics-14: The view grid pitch
- **Question:** With a 3 mm lenslet pitch and M_cam = 0.375, neighboring views should be 1.125 mm, about 411 pixels of 2.74 µm, apart on the sensor, yet the extraction grid uses 400. Which is right? A grid error of about 10 px per lenslet produces a shift linear in view index, exactly the signature of defocus, which the global stage absorbs. How much of the (16, 32) px shift of view (2,2) is that?
- **Trigger:** Appendix C.5 — "7 × 7 views spaced 400 pixels apart"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** At the corner views such an error accumulates to about 30 px; does that push part of a neighbor's field into the cell, and did you check the guard band there?

### R-optics-15: Was the pupil relay ever verified?
- **Question:** Since no spacings were recorded, how did you verify that the lenslet array sits in a plane conjugate to the back pupil, that the intermediate image sits at the front focal plane of the Fourier lens, and that the camera relay images the lenslets' focal plane? Each misplacement leaves a signature: a non-collimated beam at the array, pupil wander with field, or defocused views. Would your global and local stages silently absorb these as aberration?
- **Trigger:** Appendix C.1 — "The lens spacings and camera positions are not recorded either"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Is the back focal plane of the objective, which lies inside it, at the front focal plane of your 250 mm tube lens, so that the relay is telecentric at the array?

### R-optics-16: The 55 mm lenslet focal length
- **Question:** For a fused-silica plano-convex lenslet of 23.5 mm radius, R/(n − 1) at 515 nm gives about 51 mm, and the back focal distance through a 1 mm substrate is shorter still. How did you measure 55 mm, is it an effective or a back focal length, and how does the 8% difference propagate into M_T, p and α?
- **Trigger:** Appendix C.1 — "We measured its focal length as 55 mm"
- **Kind:** weakness
- **Severity:** low
- **Follow-up:** If the camera relay images a plane that is not the lenslets' true focal plane, every view is defocused by the same amount; how would you detect that in your data?

### R-optics-17: Undersampling, aliasing and integer shifts
- **Question:** At the board: explain aliasing for an incoherent image sampled at α ≈ 1.3. Your 49 views see the scene at different sub-pixel offsets, yet both stages use integer shifts only (q = 1). Could sub-pixel shift-and-add have recovered the optical Δx_LF = 2.58 µm instead of the pixel-limited ~4 µm, and what does integer-pixel registration cost the average?
- **Trigger:** Appendix B.1 — "If α < 2 the pixel, not the optics, limits the lateral resolution"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** So what is the actual lateral resolution of I_rect, 2.58 µm, 4 µm or something else, and where in the thesis is it measured?

### R-optics-18: What does resolved mean in your line profiles?
- **Question:** For two equal points at the Rayleigh separation the central dip is about 0.73 for a circular pupil and higher for a square one, so a dip to 0.72 already counts as resolved by that standard. The profiled pairs are also roughly 10 to 18 µm apart, several times Δx_LF. What criterion do you use for resolved, and what is the smallest bead separation you show resolved in I_rect?
- **Trigger:** Section 5.2 — "the intensity falls only to about 0.72 of the maximum"
- **Kind:** claim
- **Severity:** medium
- **Follow-up:** Why normalize each profile to its own maximum, rather than compare absolute peak values in G and I_rect, which share one display window?

### R-optics-19: Scattering, not aberration, in chicken breast?
- **Question:** Chicken breast 100 to 200 µm thick is of the order of a few scattering mean free paths at 515 nm, and the tissue views in Figure 3.4 look granular. How much of the blur and halo in Figures 5.3 and 5.4 is scattered light rather than aberration, and what does a per-pixel shift model do to scattered light: can it align random grains and manufacture compact cores?
- **Trigger:** Figure 3.4(b, c) and Section 5.3 — "the tissue is heterogeneous throughout its thickness"
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** Fluorescence is incoherent; would you expect speckle from a 2 µm bead with a broad emission band, and if not, is that texture shot noise at a 24 ms exposure, and how does the local stage treat it?

### R-optics-20: Footprint geometry and the isoplanatic patch
- **Question:** At the board: for an aberrating layer at height h above a bead, draw the footprint of one segment's light on that layer and that of the full cone. Derive the field separation over which two emitters see the same tilt in one view, and compare it with your local Gaussian (σ = 11.5 to 20 px, about 23 to 40 µm) and the ±8 px search bound. Is the local window matched to the physics of your samples?
- **Trigger:** Section 6.1 — "crosses the structure over a patch that widens with distance"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** For tissue lying directly on the beads, h runs from 0 to about 200 µm; which depth of that slab dominates the field variation you see, and why?

### R-optics-21: Choosing N as a wavefront sensor
- **Question:** Treat your FLFM as a 7×7 Shack–Hartmann sensor with clipped corners. Roughly how many Zernike modes can it sense, and what happens to higher-order aberration beyond that: does it alias into the measured tilts? How would you choose N from the expected aberration content, rather than from the stock lenslet pitch?
- **Trigger:** Section 3.6 — "more views sample the wavefront more finely but make each view coarser"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** What experiment or simulation would show the best N for chicken tissue, and would it be the same for the gel?

### R-optics-22: Equal weighting of dim and clipped views
- **Question:** The corner views are dark and clipped, and vignetting at the Fourier lens trims the field of the outer views. Why weight all 49 views equally? At equal exposure, what is the SNR of I_rect relative to the conventional image once read noise from 49 views is counted, and would weighting by aperture area or by inverse variance do better?
- **Trigger:** Appendix A.1 — "Both stage averages weight every view equally, including the zero-valued borders"
- **Kind:** weakness
- **Severity:** low
- **Follow-up:** With zeros at the borders entering the mean, does I_rect have a field-dependent intensity falloff, and could that be mistaken for a change in bead brightness?

### R-optics-23: Depth versus aberration
- **Question:** Which aberration mode is fundamentally indistinguishable from a change in emitter depth in a light field? What does that imply for your 3D extension: can the method ever separate a field-varying defocus caused by the sample from a genuinely curved or thick object?
- **Trigger:** Section 6.2 — "the alignment cannot tell these shifts from those of the aberration"
- **Kind:** scope
- **Severity:** medium
- **Follow-up:** Would a fiducial layer at known depth, a second emission wavelength, or a model of the sample break that ambiguity, and at what cost to the single-capture claim?

### R-optics-24: Extended-scene wavefront sensing as prior art
- **Question:** Correlation-based Shack–Hartmann sensing on extended scenes has long been used in solar adaptive optics, plenoptic wavefront sensors place a lenslet array at a pupil conjugate, astronomical shift-and-add aligns sub-images, and the digital adaptive optics work of Wu et al. estimates region-wise aberration from sub-aperture disparities. Which of these did you consider, and what is new in your method beyond applying them to an FLFM bead image?
- **Trigger:** Chapter 1 — "The pupil-plane placement of the FLFM is also the geometry of the Shack–Hartmann sensor"
- **Kind:** prior-art
- **Severity:** medium
- **Follow-up:** How does your local stage relate to tile-wise anisoplanatic tilt correction in astronomical imaging, and why estimate per pixel rather than per isoplanatic patch?
