# Panel seat: prior-art

> **Status:** reference (raw panel output, unedited)
>
> **Reviewed:** 2026-12-13

### R-prior-art-01: Scene-based Shack–Hartmann sensing
- **Question:** Correlating, scene-based Shack–Hartmann sensors have measured wavefront slopes from extended scenes by cross-correlating subaperture images since solar adaptive optics in the 1990s, and Poyneer analysed them in 2003. Given that literature, what in your instrument is not simply a wide-field scene-based Shack–Hartmann sensor?
- **Trigger:** Chapter 1, p. 6 — "Unlike a Shack–Hartmann sensor, which images a point-like guide star, each FLFM lenslet forms a view of the extended scene"
- **Kind:** prior-art
- **Severity:** high
- **Follow-up:** If the instrument is such a sensor, is your contribution only that you average the subaperture images instead of sending the slopes to a corrector, and why is that enough to claim the gap of Chapter 2?

### R-prior-art-02: The abstract's "multiple exposures" sentence
- **Question:** The abstract states that every method that measures a field-varying aberration needs multiple exposures. Solar multi-conjugate AO reads field-dependent slopes from several subfields of one wide-field correlating Shack–Hartmann frame, deconvolution from wavefront sensing records the sensor and the image in the same instant, and single-image space-variant blind deconvolution exists. Is the sentence true as written?
- **Trigger:** Abstract — "Methods that measure an aberration that varies across the field, in hardware or computationally, do so from multiple exposures"
- **Kind:** claim
- **Severity:** high
- **Follow-up:** Which word would you change to make the sentence true, and does the gap you claim still stand after that change?

### R-prior-art-03: When is a segment "close to a tilt"?
- **Question:** You say that over one seventh of an NA 0.75 pupil the aberrated wavefront is close to a tilt. What is the criterion, segment width against which correlation length of the wavefront, and what do published measurements of specimen-induced aberrations, for example Schwertner, Booth and Wilson's interferometric measurements in tissue or Ji's measurements in brain slices, say about whether that holds for your samples?
- **Trigger:** Abstract — "over such a small segment the aberrated wavefront is close to a tilt"
- **Kind:** claim
- **Severity:** medium
- **Follow-up:** You never measured the aberration of your samples; how would you show they are in the tilt-dominated regime and not in the shape-changing regime that you attribute to Chung et al. [32]?

### R-prior-art-04: Deconvolution from wavefront sensing and the "no PSF" requirement
- **Question:** Deconvolution from wavefront sensing (Primot, Rousset and Fontanella, 1990) records a Shack–Hartmann frame together with the full-aperture image and corrects in software, with no corrector and no scanning, and Chung et al. [32], whom you cite only for a limitation, likewise estimate the pupil from sub-aperture images and then restore the full aperture. Your FLFM is a wavefront sensor and your bench already has a full-NA conventional camera behind the same objective. Why not estimate the field-dependent wavefront from the views and deconvolve the NA 0.75 image, instead of settling for the NA 0.1 resolution of one view?
- **Trigger:** Chapter 2, opening — "none of the methods corrects a spatially varying aberration from a single exposure without a PSF, a corrector or scanning"
- **Kind:** prior-art
- **Severity:** high
- **Follow-up:** Is "without a PSF" a requirement that a microscope user actually has, or a criterion that happens to put the closest competitors outside your gap?

### R-prior-art-05: Space-variant deconvolution after 2001
- **Question:** Section 2.1 rests the case against space-variant deconvolution on Kam et al. finding it intractable in 2001 and on a blind method that took two hours in 2010. Efficient space-variant blur models have existed for years, for example PSF interpolation by Nagy and O'Leary, anisoplanatic deconvolution of AO images by Flicker and Rigaut, and efficient filter flow by Hirsch and colleagues. Why does the review stop where it does?
- **Trigger:** Section 2.1 — "found full space-variant deconvolution intractable for 3D data and demonstrated the approach on beads only [16]"
- **Kind:** prior-art
- **Severity:** medium
- **Follow-up:** You fault Kam et al. for demonstrating on beads only, and your four scenes are beads only; how is that criticism consistent?

### R-prior-art-06: Digital adaptive optics in light-field microscopy
- **Question:** Wu et al. [33] already estimate the aberration from disparities between angular images and shift the images back, which is your core idea, and the same group's later meta-imaging sensor (Nature, 2022) corrects spatially non-uniform aberrations over large fields in the same way. If you strip their scanning and their deconvolution, what remains that is different from your method?
- **Trigger:** Section 2.3 — "the correction runs inside an iterative, tiled 3D reconstruction that relies on a PSF model [33]"
- **Kind:** prior-art
- **Severity:** high
- **Follow-up:** Did you search for an unscanned, snapshot variant of their DAO, and if the only remaining difference is that you do not deconvolve, what does the reader gain by dropping a step that recovers resolution you then lack?

### R-prior-art-07: Extended-scene pupil segmentation in wide-field fluorescence
- **Question:** Scrimgeour and Curtis [31] worked in wide-field fluorescence, where there is no isolated guide star. What did they use as the reference for the segment shifts, and if it was the extended scene itself, is your contribution then only that the segments are recorded in parallel and that the shift is estimated per pixel? Which of those two does Chapter 5 actually show to matter?
- **Trigger:** Section 2.3 — "but both image one segment at a time and correct in hardware"
- **Kind:** prior-art
- **Severity:** medium
- **Follow-up:** Under the gel, where one shift per view did most of the work, a single full-pupil correction of the kind in [31] would have kept NA 0.75; where in your results is the single-capture advantage demonstrated rather than asserted?

### R-prior-art-08: Digital correction of aberrations in light-field photography
- **Question:** Ng and Hanrahan corrected lens aberrations digitally from a single plenoptic capture by re-sorting rays in 2006, and Levoy et al. [25] did the same for index mismatch in a microscope. You dismiss [25] because it needs a model of the aberration. If that model is replaced by shifts measured from the data, which a Shack–Hartmann correlation supplies directly, what part of your method is new?
- **Trigger:** Section 2.3 — "Levoy et al. corrected a mild refractive-index mismatch by resampling rays between microlenses, but needed a model of the aberration [25]"
- **Kind:** prior-art
- **Severity:** medium
- **Follow-up:** Does [25] itself discuss measuring the aberration from the light field, for example from a guide bead, and if so, why is that missing from your summary of it?

### R-prior-art-09: Plenoptic sensors for wavefront sensing and imaging through turbulence
- **Question:** Outside microscopy, plenoptic sensors have been studied as wavefront sensors, for example by Clare and Lane in 2005, including for extended objects, and used to image through strong turbulence by registering and combining sub-aperture images, for example by Wu, Ko and Davis around 2016. Why is none of this in Chapter 2, and how does your method differ from it?
- **Trigger:** Section 2.3 — "Beyond volume reconstruction, several works use the angular data of a light field to correct the aberration"
- **Kind:** prior-art
- **Severity:** medium
- **Follow-up:** If the only difference is the medium, tissue instead of air, what about tissue makes the problem harder or easier for a shift-only model?

### R-prior-art-10: Who introduced the Fourier light-field microscope
- **Question:** You credit the pupil-plane lenslet microscope to Guo et al. 2019 [13]. The Fourier integral microscope of Martínez-Corral's group (Llavador et al., 2016) and the XLFM of Cong et al. 2017, which you cite as [28] for another point, came earlier. Who introduced the design, and did any of that earlier work discuss its Shack–Hartmann geometry or aberrations?
- **Trigger:** Section 2.3 — "In Fourier LFM (FLFM), it sits at a pupil-conjugate plane and each microlens images the whole sample, so the views lie side by side [13]"
- **Kind:** prior-art
- **Severity:** low
- **Follow-up:** Does anything in Chapter 3 depend on Guo's particular formulation, or would the earlier designs give the same relations?

### R-prior-art-11: Shift-and-add and registration to the mean
- **Question:** Registering each frame to the average with a non-rigid deformation and then averaging is the standard pipeline for imaging through anisoplanatic atmospheric turbulence, for example in Zhu and Milanfar's work, and its rigid half is classical shift-and-add from speckle astronomy. You cite panoramic mosaicking [14] instead. With views in the pupil in place of frames in time, what does your method do that this literature does not?
- **Trigger:** Chapter 1, p. 6 — "estimates and undoes these shifts in one global-then-local sequence [14]"
- **Kind:** prior-art
- **Severity:** medium
- **Follow-up:** That literature regularizes the deformation field and iterates the reference to avoid bias toward the blurred mean; you take one unregularized per-pixel argmax against a reference that contains the view itself, so why is one pass without regularization enough?

### R-prior-art-12: At the board: from a view's shift to waves of tilt
- **Question:** At the board, relate the shift of a view in object space to the wavefront tilt across its pupil segment. Show that a shift of one view resolution element, Δx_LF, corresponds to about one wave of tilt across the segment, and then tell me what wavefront precision your integer-pixel shifts give at p ≈ 2 µm.
- **Trigger:** Section 4.1 — "This ramp tilts the segment's light and so shifts the whole view [26]"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Appendix B.1 says your views are undersampled (α ≈ 1.29), and multi-frame shift-and-add super-resolution, for example by Farsiu and colleagues, exploits exactly such sub-pixel offsets between frames; why round every shift to an integer (q = 1) and give that up?

### R-prior-art-13: At the board: shift patterns of low-order aberrations
- **Question:** At the board, sketch the 7×7 map of view shifts that defocus, astigmatism and coma each produce, as a Shack–Hartmann slope map. Which of these does light-field refocusing remove, and which only your free per-view shifts?
- **Trigger:** Section 6.1 — "one shift per view removes whatever displaces a view as a whole, defocus included, so global alignment generalizes refocusing"
- **Kind:** concept
- **Severity:** low
- **Follow-up:** The global stage has 2(N²−1) free parameters, where a modal Shack–Hartmann reconstruction would fit a handful of Zernike slopes; on a sparse bead scene, what stops the free fit from following noise, and would a modal constraint be more robust?

### R-prior-art-14: At the board: the tilt your alignment cannot see
- **Question:** At the board, show that the part of the aberration that shifts every view by the same amount, the mean tilt over the pupil, is invisible to alignment against the central view or against G. Where does each bead then end up in I_rect relative to its true position?
- **Trigger:** Section 4.2 — "The global stage finds one translation for each entire view, with the central view Vcc as the reference"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Correlating Shack–Hartmann sensors share this blindness to global tip-tilt; since the title says high-fidelity, how large could this field-dependent distortion be in your scenes, and which of your cameras could have measured it?

### R-prior-art-15: No flat-wavefront reference
- **Question:** A Shack–Hartmann sensor measures slopes against a calibration taken with a flat wavefront. In Figure 4.2 the global shift of view (2,2) is (16, 32) pixels; convert that to waves of tilt across the segment, and tell me how much of it is sample aberration and how much is the extraction grid, lenslet placement and relay misalignment, given that your grid spaces views 400 pixels apart while 3 mm × 0.375 / 2.74 µm is about 411. Did you ever record a capture without the gel or tissue?
- **Trigger:** Figure 4.2 caption — "Global alignment applies the same shift, (16, 32) px (row, column), in both regions"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** If the global stage mostly absorbs system calibration, what remains of the statement that under the gel global alignment did most of the aberration correction?

### R-prior-art-16: The local stage as particle image velocimetry
- **Question:** The local stage cross-correlates Gaussian-windowed images of beads to obtain a displacement field, which is particle image velocimetry in all but name. That field settled sub-pixel peak fitting, peak locking, iterative window deformation (Scarano) and outlier validation (Westerweel and Scarano). Which of these did you adopt, and why integer displacements with no smoothing?
- **Trigger:** Appendix A.2 — "The implementation can also smooth the displacement fields afterwards, an option not used in this thesis"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** Without outlier validation, what prevents a wrong argmax in a dim pixel from moving light to a place where there is no bead?

### R-prior-art-17: "At every pixel"
- **Question:** You say the local stage corrects at every pixel, unlike the per-patch corrections of AO. With a Gaussian of σ = 11.5 to 20 pixels, about 23 to 40 µm in object space and truncated at five σ, what is the smallest isoplanatic patch your displacement field can actually resolve, and how does that compare with the AO tiling you criticize in Section 2.2?
- **Trigger:** Section 6.1 — "the local stage that of per-patch corrections, here at every pixel and from the same capture"
- **Kind:** claim
- **Severity:** medium
- **Follow-up:** In tissue you say the aberration changes from one bead to the next; when two beads fall inside one window, whose shift does the window choose?

### R-prior-art-18: The missing baselines
- **Question:** Your only baseline is the conventional image, downsampled to the reconstruction grid. For a single light-field capture the natural baselines are the plain average of unaligned views and light-field refocusing with one depth parameter. Why is neither shown, and why compare to a conventional image whose NA 0.75 detail you removed by downsampling?
- **Trigger:** Figure 5.1 caption — "the conventional image, downsampled and registered to the reconstruction"
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** If refocusing alone recovered most of G under the gel, what is left of the claim that a free shift per view is needed?

### R-prior-art-19: Where is the spatially varying aberration?
- **Question:** The gap is a spatially varying aberration. Under the gel, one shift per view removed most of the blur over the whole field, so for your purposes that aberration was close to isoplanatic and a single hardware correction would have handled it. The spatially varying part therefore rests on two tissue fields judged by eye. What quantitative evidence shows that the local stage corrects a field-varying aberration and not residual misregistration?
- **Trigger:** Section 6.1 — "Under the gel, this stage alone brought most of the improvement (Figures 5.1 and 5.2)"
- **Kind:** claim
- **Severity:** high
- **Follow-up:** If one shift per view collapses both the wide arcs at the top of Figure 5.1 and the short streaks at the bottom, why did the conventional blur differ so much across the field, given that the conventional image was taken separately through the flip mirror?

### R-prior-art-20: Fidelity of the warp
- **Question:** Appendix A.2 says the local warp can change the shape and spacing of features, and in Figure 5.3 an elongated patch splits into two cores. How do you know those are two beads and not an artifact of warping 49 views toward a blurred reference, when your bench has a validation camera below the slide that sees the same beads without crossing the tissue, and you did not use it?
- **Trigger:** Appendix A.2 — "it can change the local shape and spacing of features as well as align them across views"
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** AO and DAO papers usually validate against a reference such as a guide-star measurement, hardware correction or an unaberrated image; what is your equivalent, and why does the thesis report no bead width, bead count or position error against one?

### R-prior-art-21: Aberration, scattering and the memory effect
- **Question:** A chicken-breast slice 100 to 200 µm thick is one to several scattering lengths, and you report a faint halo around the corrected beads. How does your "aberrations as shifts" model relate to the optical memory effect, in particular the shift-shift memory effect of forward-scattering tissue described by Judkewitz et al. in 2015, and which part of the collected light does your method actually correct?
- **Trigger:** Section 5.3 — "Global alignment restores a compact core in most beads, still surrounded by a wide, faint halo"
- **Kind:** scope
- **Severity:** medium
- **Follow-up:** In astronomical shift-and-add, the halo left after per-frame tip-tilt registration is the uncorrected higher-order aberration; how would you tell how much of your halo is within-segment aberration and how much is scattered light?

### R-prior-art-22: At the board: the OTF of averaged views
- **Question:** At the board, draw the OTF of one view, of the average of N² perfectly aligned views, and of the aberration-free full pupil. Explain why incoherent averaging can never pass the cutoff of one view, and why the piston between segments, which a segmented or multi-aperture telescope must phase, does not matter to you at all.
- **Trigger:** Section 6.2 — "since averaging recovers no lost spatial frequencies"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** At what aberration strength does the aberrated full-NA conventional image stop beating your corrected NA 0.1 image, and where do your four scenes sit relative to that crossover?

### R-prior-art-23: At the board: does the isoplanatic patch grow with distance?
- **Question:** At the board, take one thin aberrating layer at height h above the emitters, with index structure of correlation length ℓ, and derive how one segment's tilt changes when the emitter moves sideways by Δx. Does the isoplanatic distance depend on h, as Section 6.1 says, or only on ℓ? Contrast this with the atmospheric isoplanatic angle, where the height of the layer does enter.
- **Trigger:** Section 6.1 — "the more so the farther it lies, and their views shift alike"
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Analyses of conjugate AO in microscopy, for example by Mertz, Paudel and Bifano, treat exactly this geometry; what do they predict for pupil-plane correction, and does that support your explanation of why gel and tissue split the work differently between the two stages?

### R-prior-art-24: Depth or aberration?
- **Question:** Section 6.2 says the alignment cannot tell depth parallax from aberration shifts, yet Section 6.3 says the method could correct the aberration in a focal stack from the views alone. The defocus term of an aberration produces exactly the parallax pattern of a depth change. How do you separate the two without a model, and how do depth-from-light-field methods and the DAO of [33] handle it?
- **Trigger:** Section 6.3 — "it could correct the aberration within such a stack from the views alone"
- **Kind:** scope
- **Severity:** medium
- **Follow-up:** If the local stage absorbs depth parallax together with the aberration, the all-in-focus image discards the depth information it was meant to use; in what sense is that a direct generalization of the method?

### R-prior-art-25: What is high-speed?
- **Question:** The title promises high-speed recovery, but the thesis reports no frame rate and no reconstruction time, your tissue exposures are 24 ms, and Section 2.3 cites a squeezed FLFM at 1,000 volumes per second [34]. What is high-speed here, the acquisition, the reconstruction or neither, and where is it measured?
- **Trigger:** Title — "High-Speed High-Fidelity Recovery of Aberrated 2D Fluorescent Scenes"
- **Kind:** claim
- **Severity:** medium
- **Follow-up:** The local stage scores 289 candidate shifts per pixel for each of 49 views with Gaussian filters up to σ = 20 pixels; how long does it run, and how does that compare with the two hours you hold against blind deconvolution in Section 2.1?
