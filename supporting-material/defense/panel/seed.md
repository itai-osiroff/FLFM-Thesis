# Panel seat: seed

> **Status:** reference (Claude's pre-panel list, written after the panel ran)
>
> **Reviewed:** 2026-12-13

Claude's own questions, drafted before the six seats ran and written into this file, in the raw panel format, only after they had run, so that the list could not steer them. The Follow-ups are Claude's own choice.

### R-seed-01: Are the orange-inset spots real?
- **Question:** Results are judged by eye, on four scenes chosen by the author, with per-scene parameters and no ground truth. Are the three spots in the orange inset of fig:trio-eyedrop-dense6 real beads, or made by the warp?
- **Trigger:** Chapter 5, eyedrop section (05_results.tex): "the same patch appears in the final rectified image $I_{\mathrm{rect}}$ (right) as three distinct spots"; Appendix A.2: "it can change the local shape and spacing of features"; each view is part of $G$, its own reference (Appendix A.1).
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** If neither the validation camera nor a bare-slide capture of the same field can be produced now, what would you accept as evidence that the warp did not create the third spot?

### R-seed-02: Speed and fidelity in the title
- **Question:** The title says "High-Speed High-Fidelity", but no runtime and no fidelity measure is reported. Which result supports each word?
- **Trigger:** Title page (misc/thesis-fields.tex): "Light Field Microscopy for High-Speed High-Fidelity Recovery of Aberrated 2D Fluorescent Scenes".
- **Kind:** claim
- **Severity:** high
- **Follow-up:** If no run time was measured, would you retitle, or which of the two words would you defend, and with what?

### R-seed-03: Is the gain over a stopped-down microscope only the light?
- **Question:** A microscope stopped down to $NA_{view}\approx0.1$, which is the central view alone, has the same resolution and little aberration blur. Is the gain over it only the $N^2$ light?
- **Trigger:** Chapter 5, imaging setup (05_results.tex): "We compare each reconstruction with this conventional image, registered to it."
- **Kind:** weakness
- **Severity:** high
- **Follow-up:** The central view alone already has an axial range of about 22 µm and a tenth of the aperture; what does $G$ show that the central view, exposed 49 times longer, would not?

### R-seed-04: What is new against extended-scene sensing and digital correction?
- **Question:** Extended-scene (correlating) Shack–Hartmann sensors in solar adaptive optics correlate sub-aperture images of the scene itself, and Ng and Hanrahan corrected lens aberrations digitally in light-field photography. What is new?
- **Trigger:** Chapter 2 opening gap sentence (02_literature_review.tex): "none of the methods corrects a spatially varying aberration from a single exposure without a PSF, a corrector or scanning"; Section 6.2: "this fills the gap".
- **Kind:** prior-art
- **Severity:** high
- **Follow-up:** Name the one observation in Chapter 5 that a correlating Shack–Hartmann sensor followed by shift-and-add of its sub-images could not have produced.

### R-seed-05: Why accept a view's resolution?
- **Question:** Each view resolves 2.58 µm against 2 µm beads, $N$ times coarser than the objective. Why accept that?
- **Trigger:** Section 3.6 (03_light_field_microscope.tex): "so each view resolves 2.58~$\mu$m laterally".
- **Kind:** weakness
- **Severity:** medium
- **Follow-up:** At $\alpha\approx1.29$, is the effective resolution 2.58 µm or about 4 µm, and does either separate two touching 2 µm beads?

### R-seed-06: Why does a segment tilt shift the whole view?
- **Question:** Explain why a tilt over one pupil segment shifts the whole view.
- **Trigger:** Section 4.1 (04_image_reconstruction.tex): "This ramp tilts the segment's light and so shifts the whole view".
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** What does the residual phase within the segment do to the view, and why is that not a shift?

### R-seed-07: How does a pupil-plane array see field-varying aberration?
- **Question:** Explain how an array at the pupil still sees aberration that varies across the field.
- **Trigger:** Section 4.1, last paragraph (04_image_reconstruction.tex): "an emitter elsewhere follows a different path and meets a different aberration".
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Under the gel, which part of the drop does one segment's light cross for an emitter at the top of the field, and which for one at the bottom?

### R-seed-08: Why N squared for range but N for resolution?
- **Question:** Explain why the axial range grows by $N^2$ while the resolution worsens only by $N$.
- **Trigger:** Section 3.3 (03_light_field_microscope.tex): "The more views divide the pupil, the coarser each view is, but the deeper its focus."
- **Kind:** concept
- **Severity:** medium
- **Follow-up:** Why then does one capture separate only about $N$ depth planes, not $N^2$?
