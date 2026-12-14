# Panel seat: microscopy

> **Status:** reference (raw panel output, unedited)
>
> **Reviewed:** 2026-12-13

### R-microscopy-01: Fair baseline at the same resolution
- **Question:** Your conventional image is taken at NA 0.75 and then downsampled to 2 µm pixels, while your reconstruction has the resolution of an NA 0.1 view. A microscopist would want the comparison at matched resolution: the central view alone, the plain average of the unaligned views, or a conventional image with an iris closed to NA 0.1 in the pupil. Why does none of these appear in the Chapter 5 trios, and what would they look like?
- **Trigger:** Figure 5.1 caption — "the conventional image, downsampled and registered to the reconstruction"
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** If the central view alone already shows compact spots, then the reconstruction mainly adds signal-to-noise; can you quantify that gain on your own data?

### R-microscopy-02: Ground truth from the validation camera
- **Question:** You built a second objective below the slide that images the beads without the light crossing the gel or the chicken, which is a ground-truth channel, and then you write that its images are not used. Why not, and without it, how do you know your reconstruction puts the beads where they really are?
- **Trigger:** Appendix C.1, Validation camera — "Its images are not used in this thesis."
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** Without that channel, how do you show that the three spots in the orange inset of Figure 5.1 are three beads and not a product of the local warp?

### R-microscopy-03: Reference bias in the local stage
- **Question:** The local stage warps every view toward G, which contains that same view, after thresholds that discard dim pixels and, in Figure 5.4, with an exponent of 2 that favors bright structure; your appendix says the warp can change the shape and spacing of features. With 49 noisy views pulled toward one template, how do you rule out that the compact spots are partly made by the template rather than recovered from the sample?
- **Trigger:** Appendix A.2, after Eq. (A.6) — "it can change the local shape and spacing of features"
- **Kind:** claim
- **Severity:** high
- **Follow-up:** What does the local stage produce on views that contain only noise, or when you deliberately give it a wrong reference?

### R-microscopy-04: Focus and timing of the conventional image
- **Question:** The conventional image goes through a different achromat to a different camera, at a different moment from the light-field capture, with a depth of field of about half a micrometer against more than twenty micrometers per view. How did you make the two paths parfocal, how did you choose the focus of the conventional image, and how sure are you that part of the coma-like blur is not plain defocus or sample drift between the two captures?
- **Trigger:** Appendix C.1, Conventional-image path — "taken one after the other, not at the same time"
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** Did you record a through-focus series of conventional images, and does the best-focus plane of each region already look like G?

### R-microscopy-05: Control without an aberrating sample
- **Question:** Before attributing the arcs under the gel to the drop, I want to see the instrument on its own: your shared Fourier lens and filters run beyond their clear aperture, which vignettes the pupil off axis, and a slightly defocused PSF through a vignetted pupil is itself lopsided. Did you image the same bead slide without the gel through both paths, and what did the conventional image and the local displacement fields look like?
- **Trigger:** Section 5.2 — "most beads appear as coma-like structures rather than spots"
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** If the local stage returns nonzero, field-varying displacements on such a control, how much of what it does on your samples is correcting the instrument rather than the sample?

### R-microscopy-06: Board: why a tilt over a segment is a shift
- **Question:** Please go to the board and derive, from the Fourier optics of one lenslet, why a linear phase over one pupil segment shifts that view, and write the object-space shift in terms of the wavefront slope, the objective focal length and the wavelength. Then tell me when this first-order picture breaks down.
- **Trigger:** Section 4.1 — "we approximate the phase by a linear ramp of the same mean slope"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** For a given RMS of defocus, coma or spherical aberration over the full pupil, how does the residual RMS inside one segment scale with N, and at what amplitude does a 0.1-NA view stop being diffraction-limited?

### R-microscopy-07: Board: the OTF of the average versus the full aperture
- **Question:** At the board, draw the OTF of the conventional image as the autocorrelation of the full pupil, and the OTF of your averaged views as the sum of the segment autocorrelations. Show me which part of the frequency plane the views never record, and explain why the conventional image at NA 0.75 holds information that no alignment of the views can recover.
- **Trigger:** Section 6.2 — "averaging recovers no lost spatial frequencies"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Given that, is your reconstruction anything more than a conventional microscope stopped down to NA 0.1 but with about 49 times the light, and why is that worth an FLFM rather than an iris?

### R-microscopy-08: Light budget and view weighting
- **Question:** Walk me through the photon budget of one capture: what fraction of the emission reaches the light-field sensor, how it splits among the 49 views, and what happens to shot noise and read noise when you average them with equal weight, including the dark corner views and the vignetted edge views of Figure 3.4.
- **Trigger:** Appendix A.1, after Eq. (A.2) — "Both stage averages weight every view equally"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Would weighting each view by its signal, or a maximum-likelihood combination, change the noise in I_rect noticeably, and did you try it?

### R-microscopy-09: Comparability of the displayed images
- **Question:** The conventional and light-field images come from different cameras, with different exposures (680 µs against 0.8 ms in Figure 5.1, 24 ms against 120 ms in Figure 5.3), different display windows, and line profiles each normalized to its own maximum. Which of the visual differences in Chapter 5 survive once both images are put in photoelectrons on one scale?
- **Trigger:** Figure 5.1 caption and Table C.2 — "each profile normalized to its own maximum"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Can you show one profile in photoelectrons with shot-noise error bars, so that a dip going from 0.60 to 0.45 can be judged against the noise?

### R-microscopy-10: Undersampling and integer shifts
- **Question:** You quote 2.58 µm as the resolution of a view, but with alpha about 1.29 your own appendix says the pixel limits it to about 4 µm, twice the bead diameter. Why did you choose to undersample, and what is the measured resolution of I_rect, for example as the FWHM of isolated beads across the field?
- **Trigger:** Appendix B.1, Undersampling — "the pixel, not the optics, limits the lateral resolution"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Your shifts are whole pixels of about 2 µm in object space; what blur does that quantization add after averaging 49 views, and why was subpixel matching (q greater than 1) never used?

### R-microscopy-11: Board: the design chain
- **Question:** At the board, starting only from NA 0.75, a 5 mm objective focal length, a 250 mm tube lens, a 750 mm Fourier lens, a 3 mm pitch and 55 mm focal-length lenslet array, a 0.375 camera relay and 2.74 µm pixels, derive the pupil image diameter, the number of views, NA_view, the largest field per view, the object-space pixel and alpha.
- **Trigger:** Section 3.6 and Table C.1 — "A 250 mm tube lens (M = 50) and a 750 mm Fourier lens"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** If I replaced the array with a 2 mm pitch and kept everything else, what would change, and what else would you have to change to keep a 550 µm field?

### R-microscopy-12: Is the array really in a pupil-conjugate plane
- **Question:** The whole FLFM model assumes the lenslets sit in a plane conjugate to the back pupil, yet that pupil is inside the objective, the tube lens is not the 200 mm the objective was designed for, and the lens spacings were never recorded. How did you verify that the array is at the pupil image and that the system is telecentric, and what would a misplacement do to the views?
- **Trigger:** Appendix C.1 — "The lens spacings and camera positions are not recorded either"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Combined with any defocus or instrument aberration, a misplaced array makes each view sample a field-dependent part of the pupil, so its shift varies across the field even for a uniform aberration: would your local stage silently absorb that, and how would you tell it apart from the sample?

### R-microscopy-13: Board: which instrument aberrations the shift model covers
- **Question:** Your abstract says the aberrations come from the sample and from the microscope itself. At the board, follow the light through Figure 3.3 and tell me which instrument aberrations enter as a phase in the pupil, so that your shift model covers them, and which, such as those of the lenslets or the camera relay, act inside each view after the pupil and cannot be undone by shifting.
- **Trigger:** Abstract — "introduced by the sample and by the microscope itself"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Your Fourier lens works at a 50 mm footprint, beyond its specified clear aperture: would its own aberrations appear in your data as field-varying view shifts that you cannot distinguish from the sample's?

### R-microscopy-14: Board: excitation aberration in wide-field
- **Question:** You note that both the excitation and the fluorescence pass through the chicken slice. At the board, explain why in a wide-field fluorescence microscope an aberrated or scattered excitation does not change the detection PSF, and contrast that with a confocal or two-photon microscope.
- **Trigger:** Appendix C.4, Chicken breast — "both the excitation and the fluorescence that reaches both cameras pass through the slice"
- **Kind:** concept
- **Severity:** low
- **Follow-up:** What does a speckled, non-uniform laser excitation through the slice do instead to the bead brightness, to a threshold set relative to each view's maximum, and to a comparison with a conventional image taken at another moment?

### R-microscopy-15: Aberration or scattering in chicken breast
- **Question:** At 515 nm, 100 to 200 µm of muscle is likely on the order of one or more scattering mean free paths, so much of what reaches the objective is scattered rather than merely aberrated. What fraction of the bead signal do you think is ballistic, is the halo you describe scattering or uncorrected aberration, and is chicken breast really a test of aberration correction?
- **Trigger:** Section 5.3 — "still surrounded by a wide, faint halo"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** If the halo were scattering it should look much the same in every view; did you check that on your extracted views?

### R-microscopy-16: Unrecorded sample and acquisition parameters
- **Question:** The chicken thickness was judged by eye, the drop thickness, bead concentration, laser power and lens spacings were not recorded, and the tissue was frozen supermarket meat cut with a scalpel. If another student wanted to reproduce Figure 5.3 next month, what exactly could they reproduce?
- **Trigger:** Appendix C.4, Chicken breast — "the thickness was not measured"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Which of these unrecorded quantities could change your conclusion that global alignment dominates under the gel while local refinement dominates in tissue?

### R-microscopy-17: No coverslip and a 0.66 mm working distance
- **Question:** As I understand it, the N40X-PF is corrected for a standard cover glass, yet you use no coverslip and image through a gel drop of unknown thickness with 0.66 mm of working distance. How much spherical aberration does the objective itself contribute under these conditions, how thick could the drop be where you imaged, and is that why both gel fields lie near its edge?
- **Trigger:** Appendix C.1 — "No coverslip is used"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Is the field-invariant part that the global stage removed under the gel mostly this cover-glass mismatch, and how would the conventional image have looked with a coverslip on the beads?

### R-microscopy-18: Board: footprint and isoplanatic patch
- **Question:** At the board, draw the cones of light from two neighboring emitters up to an aberrating layer at height h, mark the footprint of one pupil segment on that layer, and derive how far apart the emitters can be before their views shift differently. Then use it to justify your statement that the aberration varies slowly under the gel and quickly in tissue.
- **Trigger:** Section 6.1 — "crosses the structure over a patch that widens with distance"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** In the limit where the structure touches the bead, h near zero, what does the aberration look like across the pupil, and does your argument still predict a strong variation across the field there?

### R-microscopy-19: Biological relevance
- **Question:** Your introduction motivates subcellular processes, but the method resolves about 4 µm, was shown only on dried 2 µm beads lying under, not inside, the aberrating material, and you yourself write that labeled cells are dimmer, denser and extended. Which concrete biological measurement would this method enable today, at what labeling density, and what would you image first?
- **Trigger:** Chapter 1 — "such as subcellular processes"
- **Kind:** scope
- **Severity:** medium
- **Follow-up:** What happens to the global cross-correlation and to the per-pixel local search on a dense, low-contrast scene with tissue autofluorescence, where there is no isolated bright point?

### R-microscopy-20: Where is the high speed
- **Question:** The title promises high-speed recovery, yet the thesis shows single snapshots only, with 24 ms exposures in tissue and no time series. What frame rate does your light-field camera reach at full frame, how long does one reconstruction take, and in what sense is the method high-speed?
- **Trigger:** Title page — "High-Speed High-Fidelity Recovery"
- **Kind:** claim
- **Severity:** medium
- **Follow-up:** For a moving sample, would you re-estimate the displacement fields in every frame, and does one short exposure carry enough signal to do so?

### R-microscopy-21: Prior art from solar and astronomical imaging
- **Question:** Correlating the sub-aperture images of an extended scene in a Shack–Hartmann sensor, and shift-and-add of short exposures, are long established in solar adaptive optics and astronomical imaging, including versions that vary across the field. How does your global-then-local alignment differ from those, and why are they absent from your literature review?
- **Trigger:** Chapter 1 — "also the geometry of the Shack–Hartmann sensor used in AO"
- **Kind:** prior-art
- **Severity:** medium
- **Follow-up:** Apart from being done in a microscope, what in your method would someone from solar adaptive optics not already have done?

### R-microscopy-22: Board: what the view shifts can and cannot reveal
- **Question:** At the board, write the shift of view (i, j) as the gradient of the pupil phase over that segment, split it into a tilt common to all views, a defocus-like part linear in the segment position, and the rest, and tell me which of these your method measures, which it cannot see at all, and which is confounded with the depth of the emitter.
- **Trigger:** Section 6.2 — "the alignment cannot tell these shifts from those of the aberration"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Since a tilt common to all segments moves the whole image without changing any relative shift, how do you know the bead positions in I_rect are not displaced from the true ones?

### R-microscopy-23: Is the gel aberration an artifact of the dry objective
- **Question:** Under the gel, the aberration you correct comes mainly from the curved air-gel surface above the beads, an interface that a water-dipping objective would largely remove. Is this sample representative of the aberrations a biologist actually faces, and why did you choose a dry objective for this work?
- **Trigger:** Section 5.2 — "surfaces of different tilt and thickness"
- **Kind:** scope
- **Severity:** medium
- **Follow-up:** With a water-dipping objective of similar NA, how much of the gel scene would still need correction, and which of your four scenes would still show a clear improvement?

### R-microscopy-24: Illumination and the field of view
- **Question:** The excitation covers a disc of about 500 µm in the design, smaller than the 550 µm field, and nothing at the native image plane stops the field. What physically bounds the field of each view, how uniform is the illumination across it, and what does the fall-off at the edge do to a threshold set as a fraction of each view's maximum?
- **Trigger:** Appendix C.1, Illumination — "a disc about 500 µm across at the focal plane in the design"
- **Kind:** weakness
- **Severity:** low
- **Follow-up:** In tissue, scattered excitation and fluorescence spread beyond the nominal field: did you see light crossing into neighboring view cells, and how does it affect the global cross-correlation?
