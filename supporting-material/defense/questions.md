# Questions

> **Status:** active
>
> **Reviewed:** 2026-12-27 (Q-007: the talk's table now says "no active hardware"); 2026-12-22 (title without "2D"; Section 5.3 wording; talk references; Q-066 added); 2026-12-21 (Q-003: two baselines, two gains; in-band SNR; 3D follow-up, linked from Q-020); 2026-12-18 (Appendix D: Q-001, Q-002, Q-019, Q-024, Q-059 updated; Q-063 to Q-065 added); 2026-12-14

Ranked question entries; the format is in `README.md`. Merged from the 155 raw panel questions (`panel/`, fate of each in `panel/merge-record.md`) and verified against the thesis at commit `8959915`; entries touched by later thesis changes were rechecked at `a467753` (see the update record in `README.md`). Tiers rank likelihood times damage: A likely and costly if answered badly, B plausible or likely but easy, C unlikely or mostly a knowledge test. All answer fields are drafted; none is `pending`.

## Tier A

### Q-001: Can the local warp create the compact spots?

- **Tier:** A
- **Kind:** weakness
- **Seats:** microscopy, vision, evaluation, prior-art, audience, seed
- **Question:** The local stage warps each view, independently at each pixel and with no smoothness term, toward $G$, which contains that same view, and Appendix A says the warp can change the shape and spacing of features. How do you know that the three spots in the orange inset of Figure 5.1, or the two cores in Figure 5.3, are beads recovered from the sample and not structure made by the warp? What null test (views of pure noise, an unaberrated scene, a wrong reference) shows that the local stage does not sharpen what is not there?
- **Variants:**
  - microscopy (R-microscopy-03): With 49 noisy views pulled toward one template, after thresholds that drop dim pixels and, in Figure 5.4, an exponent of 2 that favors bright structure, how do you rule out that the spots are partly made by the template?
  - evaluation (R-evaluation-02): The conventional image shows two overlapping blurs, $G$ one patch and $I_{rect}$ three spots; how many beads are really there?
  - evaluation (R-evaluation-03): At the board, explain the "Einstein from noise" effect and argue whether an independent per-pixel argmax over 289 shifts against $G$ is exposed to it.
  - prior-art (R-prior-art-20): In Figure 5.3 an elongated patch splits into two cores; how do you know they are two beads, and why does the thesis report no bead width, count or position error against a reference?
  - audience (R-audience-17): How do you know the warp is not sharpening noise into the shape of $G$ and producing spots that are not there?
  - seed (R-seed-01): Results are judged by eye on four author-chosen scenes with per-scene parameters and no ground truth; are the three orange-inset spots real beads?
- **Trigger:** Section 5.2 (05_results.tex): "After local refinement, the same patch appears in the final rectified image $I_{\mathrm{rect}}$ (right) as three distinct spots."; Appendix A.2 (a_reconstruction_method.tex): "Because the local warp maximizes agreement with $G$, it can change the local shape and spacing of features as well as align them across views."; fig:trio-eyedrop-dense6 orange inset (PDF p. 32) and fig:trio-chicken-sparse cyan inset (PDF p. 34).
- **Why it bites:** It goes to whether the headline result is real. The local stage has every ingredient of template bias: a per-pixel argmax over 289 candidates, no smoothness term, a reference $G$ that contains the view itself, and an admitted ability to change shape and spacing (Appendix A.2). Appendix D now puts the validation camera beside each figure, which answers the bead count in the insets the question names, but there is still no null test of the mechanism itself.
- **Short answer:** For the two insets named, the validation camera answers it. In Figure D.1 it shows three beads in the orange inset, where $I_{\mathrm{rect}}$ shows three spots and $G$ one patch; in Figure D.3 it shows two beads where $I_{\mathrm{rect}}$ shows two cores, at the same spacing (Appendix D). It sees the beads from below the slide, without the gel or the tissue, and the reconstruction does not use it; its registration is one global scale, rotation and shift, which cannot add a bead to an inset. What I have not done is a null test, so I cannot show in general that the local stage never sharpens what is not there. The mechanism limits it too: at $q=1$ every output pixel is a copy of a pixel of the same view within $\pm8$ px, so no spot can appear where no view has bright pixels nearby.
- **Full answer:** What the warp can and cannot do. Every run used $q=1$ and $m=8$ (Table A.1), so each local displacement is a whole number of pixels within $\pm8$ px, about $\pm16~\mu$m (derived, $p\approx1.99~\mu$m). Each output pixel of a warped view takes the value of that view at $(y,x)-d^\ell_{ij}(y,x)$ (Eq. A.6), and at integer shifts this is a re-indexing without interpolation blur (C-014). The warp therefore creates no new values. It can, however, copy one bright pixel into several outputs and skip others, which adds or removes integrated intensity, so it can sharpen a feature and change its spacing, as Appendix A.2 says; nothing conserves the total intensity (method note §5.6). What it cannot do is put a bright spot where no view has bright pixels within $\pm8$ px.

  Why template bias is possible in principle. The displacement at each pixel is an independent argmax over $17^2=289$ candidates (Appendix A.2; C-013), against $G$, which contains each view with weight $1/49$ (Appendix A.1). Three things limit it but do not exclude it: matching uses copies thresholded at 5% of each image's own maximum, so dim pixels are zero before scoring; the Gaussian window ($\sigma_\ell$ 11.5 to 20 px, about 23 to 40 µm, derived) pools evidence over a region much larger than one bead; and the $0.1M$ floor makes dim regions score by raw correlation instead of dividing small numbers by small numbers (C-013).

  What argues for real beads in these insets (reasoning, not a test). Template bias reproduces the template. In the orange inset of Figure 5.1, $G$ shows one elongated patch and $I_{\mathrm{rect}}$ three spots: the output has structure the reference lacks, which suggests that the views agree with each other on it; each view is warped independently, so this is not shown. Figure 5.3 is defended the other way: along its profile $G$ already gives two peaks about 9 pixels apart (Section 5.3), and $G$ comes from one rigid shift per view, so the split was there before any per-pixel warp; the local stage deepened an existing split rather than creating one. The line profiles are consistent with real beads but are not a test, since a deeper dip after the local warp is also what template bias could produce. The gel profile runs through the cyan inset of Figure 5.1, where $G$ already shows four separate spots, so it says nothing about the orange inset; its dip deepens from about 0.60 in $G$ to 0.45 in $I_{\mathrm{rect}}$ (Section 5.2). The tissue profile runs through the two cores of Figure 5.3, where $G$ already gives two peaks with a dip to about 0.74, which $I_{\mathrm{rect}}$ deepens to about 0.58 (Section 5.3).

  What the validation camera shows (Appendix D). It images the beads from below the slide, so its light crosses neither the gel nor the tissue (Appendix C.4), and the reconstruction does not use it. Figure D.1, orange inset: three beads at the positions of the three spots of $I_{\mathrm{rect}}$, where $G$ shows one elongated patch and the conventional image "two overlapping blurs". Figure D.3, cyan inset: two beads where $I_{\mathrm{rect}}$ shows the two cores of the line profile. Their spacing is about 9.2 px of the reconstruction grid in the validation image, 9.1 px in $I_{\mathrm{rect}}$ and 8.8 px in $G$ (derived 2026-12-18 from the two brightest local maxima of the exported, 4x upsampled inset images; display-mapped 8-bit values, so about $\pm0.25$ px at best). That registration is the trio transform, fitted to $G$, not to $I_{\mathrm{rect}}$, so the reconstruction did not place the two cores apart.

  Why the registration does not make this circular (Q-064). Each figure has one global transform for the whole field: a scale, a rotation and a shift, plus for Figure D.1 a further 4.5% scale and half-pixel shift fitted to $I_{\mathrm{rect}}$. None of these can add a bead to an inset or rearrange the beads inside one. They can absorb a uniform scale, rotation or offset of $I_{\mathrm{rect}}$ (Q-019).

  What is still missing. No null test (views with no common structure, T-004): the validation camera confirms these insets, by eye, but does not show that the local stage never sharpens noise elsewhere. Figure D.4 shows the limit in the other direction, two close beads that $I_{\mathrm{rect}}$ does not separate (Q-063). Whether the validation images guided the choice of parameters or scenes is not recorded (T-005(b)); if they did, they are not independent evidence on those scenes.
- **Evidence:**
  - overleaf/main/a_reconstruction_method.tex: Appendix A.1 ("each view also contributes to its own local reference"), A.2 (Eqs. A.3–A.6; $q=1$, stride one; argmax "independently at each position"; "it can change the local shape and spacing of features"), Table A.1 ($m=8$, $q=1$, $\sigma_\ell$ 11.5–20, local threshold 0.05, $\beta$).
  - overleaf/main/05_results.tex: Section 5.2 (orange inset: one elongated patch in $G$, three spots in $I_{\mathrm{rect}}$, "two overlapping blurs"; cyan inset: $G$ "already shows four separate spots"; the profile is in the cyan inset, dips 0.72, 0.60, 0.45); Section 5.3 (two cores about 9 px apart; $G$ gives two peaks; dips 0.74, 0.58).
  - overleaf/main/d_system_details.tex: Appendix C.4 (validation objective below the slide; light does not cross the tissue).
  - overleaf/main/e_validation_comparison.tex: Appendix D (Figure D.1 caption: "the three spots that local refinement separates in $I_{\mathrm{rect}}$ match three beads of the validation image"; Figure D.3 caption: "two beads where $I_{\mathrm{rect}}$ shows the two cores of the line profile"; Figure D.4 caption: two close beads $I_{\mathrm{rect}}$ does not separate).
  - candidate-outputs/figures-source/validation_2_7_sparse_chicken/selected/assets/validation_zoom_2.png, local_zoom_2.png, global_zoom_2.png (the spacing measured above).
  - research-context/result-provenance/fig_validation_eyedrop_dense6.yaml and fig_validation_chicken_sparse.yaml (registration, refinement, limitations).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §5.6 (no intensity conservation), §13 (no automatic test that a feature is a real bead).
  - candidate-outputs/figures-source/17_6_dense6_eyedrop/selected/metadata/trio-recipe.json and candidate-outputs/figures-source/2_7_sparse_chicken/selected/metadata/trio-recipe.json (validation point pairs and saved transforms); scripts/figure-preparation/README.md (the validation capture is used "for registration and common-field crop selection").
  - supporting-material/defense/concepts.md: C-013 (score, floor, window), C-014 (backward warp, re-indexing at $q=1$).
- **Concede or defend:** Concede that there is no null test, so the local stage is not shown in general never to sharpen what is not there, and that the warp can sharpen and move features. Defend with Appendix D: in both insets named, the validation camera, which bypasses the gel and the tissue and is not used by the reconstruction, shows the same number of beads as $I_{\mathrm{rect}}$, and for Figure 5.3 the same spacing to a fraction of a pixel. Also defend that the three spots of Figure 5.1 are absent from the template $G$, and that for Figure 5.3 $G$ already gives two peaks.
- **Traps:**
  - Say "the validation image shows three beads there", not "the three spots are three beads": the validation image is a reference with its own optics, compared by eye.
  - Do not say the validation camera shows that the local stage creates no artifacts anywhere; it confirms the named insets.
  - Do not say the registration is independent of the reconstruction: it is one global transform fitted to $G$, and for Figure D.1 a further scale fitted to $I_{\mathrm{rect}}$ (Q-064).
  - Do not say the warp conserves intensity or cannot change shape; Appendix A.2 says it can.
  - Do not call the local score a confidence; it is rescaled per pixel and is not comparable across pixels (method note §5.4).
  - Do not quote the per-inset correlations in the figure manifests as a metric; they are diagnostics.
- **Follow-ups:**
  - Would smoothing the displacement fields help? The implementation can smooth them afterwards, but no run did (Appendix A.2); it would suppress per-pixel noise at the cost of following sharp changes, and it was not tested.
  - Why is each view part of its own reference? $G$ is the mean of all aligned views, so each view has weight 1/49 in it (Appendix A.1). Shum and Szeliski downweight for the same reason (C-012); the thesis runs one pass and does not correct for it.
  - Is agreement by eye enough? It settles the count in these insets. The spacing was measured only for the Figure 5.3 pair (above); a bead-by-bead match over all four fields would make it a number, and was not done.
- **Status:** needs-author-evidence
- **Tasks:** T-003, T-004, T-005
- **Concepts:** C-013, C-014
- **Text note:** Appendix A.2 states the risk ("can change the local shape and spacing of features"); Chapter 5 reads the inset spots as beads, and Appendix D now backs that reading for the orange inset of Figure 5.1 and the cyan inset of Figure 5.3. Section 5.3's "splits the elongated patch of the first cyan inset into two cores" is the author's call: along the profile $G$ already gives two peaks with a dip to about 0.74. Information only.
- **Readiness:** not yet

### Q-002: Why is the validation camera only a reference, in an appendix?

- **Tier:** A
- **Kind:** weakness
- **Seats:** optics, microscopy, evaluation, audience
- **Question:** You built a second objective below the slide that images the beads without their light crossing the gel or the tissue, which is close to a ground truth. Why is it shown only in an appendix and compared by eye, instead of being used in Chapter 5 to measure bead count, spacing and position error in $I_{rect}$?
- **Variants:**
  - optics (R-optics-10): Why are its images not used to check bead positions, separations and counts in $I_{rect}$, given that the local warp can change shape and spacing?
  - evaluation (R-evaluation-01): It is the one ground truth for the tissue scenes; what would it show for Figures 5.3 and 5.4? If it could not be used, why not image the bare bead slide at the same field before adding the gel or the tissue?
  - audience (R-audience-14): That is your ground truth; why is it not in Chapter 5?
- **Trigger:** Appendix D, first paragraph (e_validation_comparison.tex): "It adds no scene and no result." and "as a reference for reading the figures of \cref{ch:results}"; Appendix D, third paragraph: "we scale, rotate and shift it onto the pixel grid of the reconstruction until its beads line up with those of the reconstruction"; Section 5.1 (05_results.tex): "A third camera, behind a second objective on the other side of the slide, images the beads without the aberrating layer".
- **Why it bites:** The thesis now shows the closest thing it has to ground truth, but only as a supplementary appendix judged by eye, registered to the reconstruction it is meant to check. An examiner will ask why it is not the evaluation, and whether lining it up with the reconstruction makes the agreement circular.
- **Short answer:** It is in the thesis: Appendix D shows the validation image beside all four Chapter 5 figures, and Section 5.1 and every Chapter 5 caption point to it. It sees the beads from below the slide, so its light crosses neither the gel nor the tissue, and the reconstruction does not use it. I use it as a reference for where the beads are and how many, not as a ground truth: it has its own objective, filter, exposure and focus, it uses the full aperture, and the excitation still comes through the sample. It agrees with $I_{\mathrm{rect}}$ in the insets of Chapter 5, and in Figure D.4 it shows two close beads that $I_{\mathrm{rect}}$ does not separate. The comparison is by eye; I did not turn it into a count or position-error metric.
- **Full answer:** What it is. A second N40X-PF objective faces the sample from the other side and images it, through a 100 mm lens and a 510/10 nm bandpass, onto its own camera (Appendix C.1). In the chicken samples the stack is slide, beads, chicken, with the shared objective above, so the validation objective collects fluorescence that does not cross the tissue (Appendix C.4); under gel it likewise looks from the slide side. Appendix C.1 now ends: "The reconstruction does not use its images; they appear only in Appendix D, as a reference beside the figures of Chapter 5."

  What the thesis shows (Appendix D, added 2026-12-17). Each Chapter 5 figure again, same fields, insets and display windows, with the validation image as a fourth column. Figure D.1: three beads in the orange inset where $I_{\mathrm{rect}}$ shows three spots and $G$ one patch; the same four beads in the cyan inset. Figure D.2: a group of beads around one bright bead in the cyan inset, as in $G$ and $I_{\mathrm{rect}}$, where the conventional image shows merged streaks. Figure D.3: two beads where $I_{\mathrm{rect}}$ shows the two cores of the line profile, 9.2 px apart against 9.1 px in $I_{\mathrm{rect}}$ (derived, Q-001); one bead under the remaining halo in the orange inset. Figure D.4: one bead in the orange inset; in the cyan inset two close beads that $I_{\mathrm{rect}}$ shows as one compact center (Q-063).

  How it is registered (Q-064). One global transform per figure. The trio pipeline orients the capture, downsamples it by a factor from matching bead pairs (0.0734 to 0.0773 over the four scenes), rotates it by the angle between $-2^\circ$ and $2^\circ$ that best correlates with $G$, and shifts it to the peak of the normalized cross-correlation with $G$. For Figure D.1 only, a further scale of 1.045 and shift of $(-0.5,0)$ px were fitted by whole-field correlation with $I_{\mathrm{rect}}$, because that scene's factor (0.0734) was about 4.5% below the other three (about 0.077). A global transform cannot add, remove or rearrange beads inside an inset, so the counts are not fitted; it can hide a uniform scale, rotation or offset of $I_{\mathrm{rect}}$ (Q-019).

  Why only by eye. Results are judged visually, with no evaluation protocol (author, 2026-11-25). The validation camera was first kept out of the thesis (2026-11-24) and the claim that external cameras provide evaluation was retired (2026-11-26); on 2026-12-17 the author added Appendix D as a supplementary reference, with no new scene or result (`planning/revised-thesis-structure.md`, departure table). Why it was not used earlier is not recorded (T-005(b)). The archive also holds `validate_rectification` folders for the July chicken captures, with validation workspaces, overlays and difference images, including the 13 July folder of Figure 5.4 (`research-context/datasets-and-runs-broad.md`); no result from them is recorded.

  What it does not give. Absolute positions: $I_{\mathrm{rect}}$ keeps the mean geometry of the views, a displacement common to all views is never corrected (C-008), and the global registration absorbs any uniform part of it. Brightness: the excitation crosses the sample and sets each bead's brightness (C-002), and the validation path has its own filter and exposure. Its own imaging through the slide is not characterized; the slide thickness is not recorded. No image of the bare bead slide at the same field, before adding the gel or tissue, is recorded (T-008).
- **Evidence:**
  - overleaf/main/e_validation_comparison.tex: Appendix D (first paragraph: supplementary, no new scene or result; second: what the camera sees and its limits, "The reconstruction does not use the validation image"; third: registration and display; Figures D.1 to D.4 captions).
  - overleaf/main/05_results.tex: Section 5.1 (the third camera, pointing to Appendix D); captions of Figures 5.1 to 5.4 (pointers to Appendix D).
  - overleaf/main/d_system_details.tex: Appendix C.1, Validation camera (hardware; images used only in Appendix D); Appendix C.4, Chicken breast (stack order; validation objective below the slide).
  - research-context/result-provenance/fig_validation_eyedrop_dense6.yaml, fig_validation_eyedrop_dense7.yaml, fig_validation_chicken_sparse.yaml, fig_validation_chicken_dense.yaml (registration, Figure D.1 refinement, display, limitations).
  - candidate-outputs/figures-source/validation_*/validation-recipe.json and selected/manifest.json (inputs and hashes; per-inset correlations as diagnostics).
  - planning/revised-thesis-structure.md: departure row 2026-12-17 (Appendix D added at the author's request).
  - planning/open-questions.md: row "Does the Validation Camera appear in the thesis at all?" (resolved 2026-11-24, updated 2026-12-17).
  - planning/claim-tracker.md: row "ThorCam and Validation Camera comparisons…" (retired 2026-11-26).
  - research-context/datasets-and-runs-broad.md: rows "July dense chicken validation" and "July sparse chicken validation" (`validate_rectification` workspaces, overlays, difference images).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §11.3 (validation workspaces; an oracle used for selection is not independent).
  - supporting-material/defense/concepts.md: C-002, C-008.
- **Concede or defend:** Concede that the comparison is by eye and supplementary, with no bead count or position-error metric, and that the registration lines the validation image up with the reconstruction ($G$ for all four figures, and for Figure D.1 a further scale fitted to $I_{\mathrm{rect}}$). Defend that it is shown for every scene, that the reconstruction never uses it, that a global transform cannot create agreement in counts or in arrangements within an inset, and that it is reported where it disagrees (Figure D.4).
- **Traps:**
  - Do not call it ground truth without the caveats (other objective, filter, exposure and focus, full aperture, excitation through the sample, uncharacterized slide).
  - Do not say it was registered independently of the reconstruction (Q-064).
  - Do not say Appendix D shows new results; it repeats the Chapter 5 scenes.
  - Do not imply the July `validate_rectification` overlays were compared and agreed; no outcome from them is recorded. If you looked at them, say what you saw.
  - Do not wait to be asked about Figure D.4: say that the validation image shows two beads there that $I_{\mathrm{rect}}$ does not separate (Q-063).
- **Follow-ups:**
  - Did the validation camera guide the choice of parameters or scenes? The sweep code has an optional validation-oracle path (method note §11.3); the provenance of the four runs does not say whether it was used. Answer from your own record (T-005); if it was used, it is not independent evidence on those scenes.
  - Is the validation image itself aberration-free? It images through the slide with a dry objective, and the slide's thickness is not recorded, so its own aberration is not characterized. Some of its beads are out of focus (Figure D.2; Q-065).
  - Why only in an appendix? Chapter 5 reports observations within its page budget, and the validation column is a reference for reading its figures, not a fourth result; Section 5.1 and every Chapter 5 caption point to it.
  - Why was Figure D.1's scale refined, and against which image? Q-064.
- **Status:** needs-author-evidence
- **Tasks:** T-003, T-005
- **Concepts:** C-008
- **Text note:** Appendix D's third paragraph says the validation image is moved "until its beads line up with those of the reconstruction", and the Figure D.1 caption says "registered to the reconstruction". The trio registration is to $G$; only Figure D.1's extra scale is fitted to $I_{\mathrm{rect}}$. Naming which image each step uses would pre-empt the circularity question (Q-064). Information only.
- **Readiness:** not yet

### Q-003: Is the gain over a stopped-down microscope only the light?

- **Tier:** A
- **Kind:** weakness
- **Seats:** microscopy, evaluation, prior-art, audience, seed
- **Question:** Your reconstruction has the resolution of an NA 0.1 view, but its baseline is an NA 0.75 image downsampled to 2 µm pixels. A microscope stopped down to $NA_{view}\approx0.1$, or simply the central view, has the same resolution and much less aberration blur. Why does Chapter 5 not show the central view alone, the plain average of the unaligned views, or a conventional image through an iris closed to NA 0.1, and is your gain over them more than the $N^2$ light?
- **Variants:**
  - evaluation (R-evaluation-05): How much of the improvement from the conventional image to $G$ comes from the small aperture alone (deeper focus, less aberration per segment) rather than from alignment?
  - prior-art (R-prior-art-18): For a single light-field capture the natural baselines are the plain average of unaligned views and refocusing with one depth parameter; why is neither shown?
  - audience (R-audience-02): An unaberrated 2 µm bead at NA 0.75 is a disc several resolution elements wide; it looks like a dot only at the resolution of a view. What is the right baseline? Show the central view next to $I_{rect}$.
  - seed (R-seed-03): A microscope stopped down to $NA_{view}\approx0.1$ has the same resolution and little aberration blur; is the gain over it only the $N^2$ light?
- **Trigger:** Section 5.1 (05_results.tex): "We compare each reconstruction with this conventional image, registered to it."; Figure 5.1 caption (fig:trio-eyedrop-dense6, PDF p. 32): "the conventional image, downsampled and registered to the reconstruction"; talk slide 2, notes: "in a good image it should be a small dot".
- **Why it bites:** It questions what the method adds at all. Each view already has $NA_{view}\approx0.1$ and so little aberration blur; if the central view alone looks like $I_{\mathrm{rect}}$, the gain is light, not correction, and the comparison with a full-NA image downsampled to 2 µm pixels flatters the method.
- **Short answer:** In sharpness, no: the best $I_{\mathrm{rect}}$ can reach is the sharpness of one view, the same as a microscope stopped down to $NA_{view}$; the thesis says the resolution is that of a view. The two baselines show two different gains. Against the stopped-down microscope or the central view the gain is light, not sharpness: the views inside the $7\times7$ grid cover about 42 times the pupil area of the central view, so a stopped-down microscope would need that much longer exposure for the same signal. Against the conventional image the gain is sharpness, not light: it collects the same photons, but those from the outer segments land in the wrong place. Only the aligned average has both, and the alignment is what turns the outer segments' light into signal instead of blur. I did not show the central view or the unaligned mean next to $G$ and $I_{\mathrm{rect}}$, and I should have; those are the fair baselines for the light.
- **Full answer:** Resolution. Each view is a conventional microscope of aperture $NA_{view}$ (Section 3.3), and averaging recovers no spatial frequencies beyond a view's (Section 6.2; C-005). So $I_{\mathrm{rect}}$ cannot be sharper than one unaberrated view, and a microscope stopped down to $NA_{view}\approx0.1$ has the same limit. The thesis does not claim otherwise.

  Light. A stopped-down microscope uses one segment of the pupil; the FLFM records all of them at once. The pupil image is 22.5 mm across and the $7\times7$ grid 21 mm, so the views inside the grid cover about $381~\text{mm}^2$, about 42 times one 3 mm segment (derived from Appendices B.2 and C.1; a pupil-area count, ignoring the vignetting of Appendix C.2 and the dimmer edge views). At shot noise that is about $\sqrt{42}\approx6.5$ times the signal-to-noise ratio of the central view at the same exposure (derived). Aligning first is what lets the outer views add to the central one without blurring it. That is the gain, and it matters for the short exposures used (680 µs under gel, Table C.2).

  Why the light is information, not only brightness. A view's OTF is the autocorrelation of its segment, the same disc centred at zero frequency wherever the segment sits; the segment's position adds only a linear phase, the tilt, which is the shift (C-005). Once the shifts are removed, every view is an independent noisy measurement of the same band, and averaging raises the signal-to-noise ratio at every frequency in it. Near the view's cutoff, where the OTF is small and a single short exposure leaves those frequencies in the noise, this can make detail usable that one view cannot show: the cutoff is unchanged, but the practical resolution within it can improve (derived; not measured in the thesis).

  Two baselines, two gains. The stopped-down microscope has the view's sharpness and one segment's light; the conventional image has all the light and the full-pupil blur, since its outer-segment photons are displaced by their own tilts (Section 4.1, aberrations as shifts). The aligned average has the view's sharpness and the light of the whole grid. So against the first the gain is light, and against the second it is sharpness. What neither the FLFM nor the alignment recovers is the band above the view's cutoff: it comes from interference between segments, which the views never record (C-005).

  Aberration. Each view still carries its own segment's tilt, which varies across the field, so the central view alone is a sharp but warped image, displaced by its own segment's tilt field; $I_{\mathrm{rect}}$ keeps the mean geometry of the views instead (C-008). Neither is the true geometry.

  Baselines. The conventional image is what the same microscope gives at full NA, so it shows what a user would otherwise record, but it is a separate capture, downsampled to the 1.99 µm grid (Q-015). The central view and the plain mean of the unaligned views share the capture with $G$ and $I_{\mathrm{rect}}$ and are the fairer comparison; neither is shown (T-001). Ng and Hanrahan compared their light-field correction with a reduced-aperture image of comparable light-gathering power, the same kind of baseline. An iris closed to NA 0.1 would add the same comparison with a second capture.
- **Evidence:**
  - overleaf/main/03_light_field_microscope.tex: Section 3.3 (each view a conventional microscope of aperture $NA_{view}$), Section 3.6 ($NA_{view}\approx0.1$).
  - overleaf/main/04_image_reconstruction.tex: Section 4.1 (aberrations as shifts; the full-aperture image as the sum of shifted views).
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.2 ("Its resolution is that of a view … averaging recovers no lost spatial frequencies").
  - overleaf/main/b_derivations.tex: Appendix B.2 (22.5 mm pupil image, 3 mm pitch, ratio 7.5).
  - overleaf/main/d_system_details.tex: Appendix C.2 (vignetting), Appendix C.5 ($7\times7$ grid), Table C.2 (680 µs, 24 ms).
  - overleaf/main/05_results.tex: Section 5.1 and Figure 5.1 caption (conventional image downsampled and registered).
  - literature/notes/ng-hanrahan-digital-correction-light-field-aberrations.md ("Weighted correction is compared against a reduced-aperture conventional image with comparable light-gathering power").
  - supporting-material/defense/concepts.md: C-005, C-008.
- **Concede or defend:** Concede that the sharpness gain over a stopped-down microscope is nil by construction, and that the central view and the unaligned mean are not shown. Defend the light: the full aperture's photons at the view's resolution from one exposure, which a stopped-down microscope cannot have.
- **Traps:**
  - Do not claim $I_{\mathrm{rect}}$ is sharper than a perfect view, or that averaging raises the resolution limit; it can only make frequencies below the view's cutoff stand out of the noise.
  - Do not quote "49 times the light": the corner views are dark and the edge views dimmer (Figure 3.4 caption) and partial (Appendix B.2); the pupil-area count is about 42, and no photon ratio was measured.
  - Do not say the conventional image is the right baseline for resolution; it is the baseline for what a user would otherwise record.
  - Do not present the in-band SNR gain as a result: no SNR was measured and no central view at matched exposure is shown (T-001). It is the reason for the method, not evidence for it.
- **Follow-ups:**
  - Are the outer segments then only extra photons? For the 2D image, yes: after alignment they measure the same band as the central view. Their shifts carry more (the wavefront slope at each segment, and parallax in a 3D sample), but the method uses that only to align and then averages it away (C-008).
  - Is the light all a stopped-down microscope lacks? For the 2D scenes of Chapter 5, yes. It also lacks the other perspectives: one view has no parallax, so it cannot separate depths, while one FLFM capture separates about $N$ depth planes (Section 6.3; Q-020). Joint 3D reconstruction and aberration correction is future work and not shown here.
  - Then why not simply use a stopped-down microscope with a longer exposure? Because the exposure is what the single capture is for: dynamics and photobleaching. That argument is not tested in the thesis, which has no moving sample (Q-004).
  - How much of the improvement from the conventional image to $G$ is the small aperture alone? Not measured; the central view beside $G$ would show it (T-001).
- **Status:** needs-author-evidence
- **Tasks:** T-001
- **Concepts:** C-005
- **Text note:** The thesis states the resolution cost (Section 6.2) but never states the light gain over a single view, which is the method's actual advantage at equal resolution. Information only.
- **Readiness:** not yet

### Q-004: Which result supports "high-speed", and which "high-fidelity"?

- **Tier:** A
- **Kind:** claim
- **Seats:** microscopy, vision, evaluation, prior-art, audience, seed
- **Question:** The title promises high-speed, high-fidelity recovery, but the thesis reports no frame rate, no reconstruction time, no time series or moving sample, and no fidelity measure against a known scene, while the method gives up a factor $N=7$ in resolution. Which result supports "high-speed", and which supports "high-fidelity"?
- **Variants:**
  - microscopy (R-microscopy-20): What frame rate does the light-field camera reach at full frame, how long does one reconstruction take, and in what sense is the method high-speed?
  - vision (R-vision-25): The local stage searches 289 candidates for each of 49 views with Gaussian filters up to σ = 20 px; what is the reconstruction time per frame, and how does it scale with q > 1?
  - prior-art (R-prior-art-25): Tissue exposures are 24 ms while Section 2.3 cites 1,000 volumes per second [34]; is high-speed the acquisition, the reconstruction, or neither?
  - audience (R-audience-01): Which experiment supports each word; is the run time compatible with the "real time" of slide 30 (now backup B9)?
  - seed (R-seed-02): No runtime and no fidelity measure is reported.
- **Trigger:** Title page (misc/thesis-fields.tex; PDF p. 1): "Light Field Microscopy for High-Speed High-Fidelity Recovery of Aberrated Fluorescent Scenes" ("2D" was removed on 2026-12-16; the limit to flat bead scenes is Q-036, 3D is Q-020).
- **Why it bites:** The title makes two claims and the thesis measures neither: no frame rate, no reconstruction time, no moving sample, no fidelity measure. An examiner can ask the author to point to the result behind each word, and there is none in the usual sense.
- **Short answer:** "High-speed" in the title means a single capture: one exposure, with no scanning, no trial images and no measurement per region, unlike the AO and pupil-segmentation methods of Chapter 2. Our light-field exposures were 680 µs under gel and 24 ms in tissue. I did not image a moving sample or report a reconstruction time, so I claim nothing about processing speed. "High-fidelity" is supported only by the four scenes: compact spots where the conventional image is blurred, and two line profiles. There is no fidelity measure against a known scene; I concede the title states the goal more strongly than the evidence.
- **Full answer:** Speed. The thesis sets itself against methods that need several exposures: sensorless AO took 23 images to correct 11 modes (Débarre et al., Section 2.2), Ji et al. and Scrimgeour and Curtis image one pupil segment at a time, and Wu et al. scan (Section 2.3). Here one exposure holds every view, and the correction runs afterwards (Chapter 1, last paragraph). The exposures are in Table C.2: 680 µs for the gel scenes, 24 ms for the tissue scenes. That is the sense of "high-speed" (talk design, `docs/superpowers/specs/2026-12-06-seminar-talk-design.md`, Constraints). The camera's frame rate and the reconstruction time are not in the thesis; I can state them if measured (T-002). The 1,000 volumes per second in Section 2.3 are Wang et al.'s, with their own system, not ours.

  Fidelity. The evidence is visual: in all four scenes the reconstruction turned the field-varying blur into compact spots (abstract), and two line profiles give numbers for one bead pair each (dips 0.72, 0.60, 0.45 under gel; no dip, 0.74, 0.58 in tissue). Results are judged visually by decision (`planning/open-questions.md`). There is no ground truth comparison and no per-bead statistic (Q-014). What the method avoids by construction is the artifact of a wrong PSF, since none is used (Section 6.2); that is a design property, not a measured fidelity.

  Cost. The method gives up a factor $N=7$ in resolution (Section 6.2); "high-fidelity" here means faithful at the view's resolution, not full-NA resolution.
- **Evidence:**
  - overleaf/misc/thesis-fields.tex (title), as quoted in the trigger.
  - overleaf/main/02_literature_review.tex: Section 2.2 (Débarre et al., 23 images for 11 modes), Section 2.3 (one segment at a time; Wu et al. several exposures; Wang et al. 1,000 volumes per second).
  - overleaf/main/01_introduction.tex: last paragraph ("from a single capture, without scanning").
  - overleaf/main/d_system_details.tex: Table C.2 (680 µs, 24 ms).
  - overleaf/main/05_results.tex: Sections 5.2, 5.3 (line-profile dips).
  - overleaf/front/abstract.tex ("In all four scenes …").
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.2 (no PSF; resolution of a view).
  - planning/open-questions.md: row on evaluation metrics (results judged visually, 2026-11-25).
  - docs/superpowers/specs/2026-12-06-seminar-talk-design.md, Constraints ("High-speed" refers to the single capture; no claim about processing time).
- **Concede or defend:** Concede that neither word is backed by a measurement: no frame rate, no runtime, no moving sample, no fidelity metric. Defend the single-exposure acquisition, which is what the method needs and what the competing methods do not have.
- **Traps:**
  - Do not quote a frame rate, a reconstruction time or "real time"; none was measured. Backup slide B9 on real-time neuronal imaging is a vision, not a result.
  - Do not adopt Wang et al.'s 1,000 volumes per second as ours.
  - Do not define "high-fidelity" as "no artifacts" without saying that this was not measured.
- **Follow-ups:**
  - How long does one reconstruction take? Not reported in the thesis; give the measured number if T-002 is done, otherwise say it was not measured and that the local stage scores 289 candidates per pixel for each of 49 views (Appendix A.2).
  - Would you change the title? The author's call; a defensible reading is single-capture acquisition at the view's resolution.
- **Status:** needs-author-evidence
- **Tasks:** T-002
- **Concepts:** none
- **Text note:** Neither "high-speed" nor "high-fidelity" is defined anywhere in the thesis text; the meaning used here comes from the talk design. A sentence in Chapter 1 saying what the title means would pre-empt this question. Information only.
- **Readiness:** not yet

### Q-005: How were the per-scene parameters chosen?

- **Tier:** A
- **Kind:** weakness
- **Seats:** vision, evaluation, audience
- **Question:** Table A.1 sets the parameters per scene: $\sigma_\ell$ from 11.5 to 20 px, a global threshold of 0.10 or 0.15, $b$ of 88 or 54, and $\beta=2$ for Figure 5.4 only. With no ground truth, on what criterion were they chosen, if not the same visual impression you then report as the result? How sensitive are the results to them; what does Figure 5.4 look like with the settings of Figure 5.1?
- **Variants:**
  - evaluation (R-evaluation-06): How do you guard against tuning toward what you expected to see, and what rule would a user apply to a new sample with no ground truth?
  - audience (R-audience-19): Which parameter is the result most sensitive to, and what does Figure 5.3 look like at half and at double that value?
- **Trigger:** Chapter 5 opening (05_results.tex): "For each scene we set the reconstruction parameters individually."; Appendix A.3: "The settings were chosen for each run"; Table A.1 (tab:reconstruction-settings, PDF p. 44).
- **Why it bites:** With no ground truth, if the parameters were chosen by looking at the result, the result cannot also be the evidence. The examiner can ask for a rule a user could apply, and for sensitivity, and the thesis has neither.
- **Short answer:** They were chosen per run [author: by eye, from sweep rankings, or both], and I concede that if the outputs guided the choice, the same judgment chose the settings and judges the result. What limits the damage is how little changes: the search range ($m=8$, $q=1$) and the local threshold (0.05) are the same in every run; what varies is $\sigma_\ell$ from 11.5 to 20 px, the global threshold 0.15 or 0.10, the global bound 88 or 54 px, and $\beta=2$ in one scene. I have no sensitivity study and no rule for a new sample; rerunning one scene at half and double $\sigma_\ell$ is the obvious test.
- **Full answer:** What the thesis says. "For each scene we set the reconstruction parameters individually" (Chapter 5 opening) and "The settings were chosen for each run" (Appendix A.3). It does not claim they are optimal, and it does not mention parameter sweeps or their scores (`planning/open-questions.md`, the sweep-score row).

  What the records add. The run folders are named `sigma_11d5_maxdisp_8` (both gel scenes), `regular_sigma_15_best` (Figure 5.3) and `power_compare/power_2` (Figure 5.4) (provenance records). The archive holds parameter sweeps whose default ranking is a composite of image-sharpness metrics (total variation, squared gradient, Laplacian variance, Haar energy; method note §10.3). If that ranking chose a setting, it rewards sharp, compact output, which is the same bias the examiner is worried about; whether it did is for the author to state (T-005).

  What each parameter does. $\sigma_\ell$ sets the scale over which the local displacement can vary, about 23 to 40 µm here (derived, C-013); the thresholds decide which pixels take part in matching (Appendices A.1 and A.2); $b$ bounds the global search; $\beta>1$ makes the local matching follow bright structure (Appendix A.2), and was used only for Figure 5.4. The global threshold and $b$ differ between the gel and tissue runs, which also confounds Q-006.

  Sensitivity and a rule. Neither is in the thesis. The rerun asked for (half and double $\sigma_\ell$ on Figure 5.3; Figure 5.4 with the Figure 5.1 settings) is cheap on existing data (T-004). For a new sample I would start from the gel settings and change one parameter at a time, but that is a proposal, not a tested rule.
- **Evidence:**
  - overleaf/main/05_results.tex: chapter opening ("For each scene we set the reconstruction parameters individually").
  - overleaf/main/a_reconstruction_method.tex: Appendix A.3 and Table A.1; Appendix A.2 (effect of $\beta$; thresholds).
  - research-context/result-provenance/fig_trio_eyedrop_dense6.yaml, fig_trio_eyedrop_dense7.yaml, fig_trio_chicken_sparse.yaml, fig_trio_chicken_dense.yaml (run folders; "chosen for this run; not claimed optimal").
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §10.2–10.3 (image metrics and the default composite ranking).
  - planning/open-questions.md: sweep-score row (resolved 2026-11-26: the thesis does not mention sweeps).
  - supporting-material/defense/concepts.md: C-012, C-013.
- **Concede or defend:** Concede that the choice of parameters and the evaluation share one visual criterion, and that there is no sensitivity study or rule for new samples. Defend that the core of the method ($m$, $q$, local threshold) was fixed across all runs and that the varied settings are few and have stated roles.
- **Traps:**
  - Do not say the parameters are optimal or were chosen blind.
  - Do not deny that sweeps exist; the run folder names show them. Say what role they played, from your own record.
  - Do not claim the result is insensitive to $\sigma_\ell$ without the rerun.
- **Follow-ups:**
  - Which parameter is the result most sensitive to? Not measured; $\sigma_\ell$ and $\beta$ are the likeliest, since they set what the local stage can follow and which structure it follows.
  - Why $\beta=2$ only in Figure 5.4? Because that run followed bright structure better there [author: confirm]; Appendix A.2 states the cost, that dim features may be sacrificed.
- **Status:** needs-author-evidence
- **Tasks:** T-004, T-005
- **Concepts:** C-012, C-013
- **Text note:** Appendix A.3 says only that "the settings were chosen for each run"; it does not say by what criterion. One clause (by inspection, or from a sweep ranking) would answer the first half of this question in the text. Information only.
- **Readiness:** not yet

### Q-006: Is the gel-versus-tissue balance a property of the samples?

- **Tier:** A
- **Kind:** claim
- **Seats:** evaluation, prior-art, audience
- **Question:** The abstract attributes the different roles of the two stages to how the aberration varies under gel and in tissue. With two fields per sample type, and different parameters, exposures, dilutions and dates per scene, how do you separate the sample effect from these confounders? You have the local displacement fields of every view; why not show their magnitude, spread or correlation length in gel against tissue, instead of inferring the variation from how the images look?
- **Variants:**
  - prior-art (R-prior-art-19): Under the gel one shift per view removed most of the blur, so that aberration was close to isoplanatic and the field-varying claim rests on two tissue fields judged by eye; what shows that the local stage corrects a field-varying aberration and not residual misregistration? And if one shift per view collapses both the wide arcs at the top of Figure 5.1 and the short streaks at the bottom, why did the conventional blur differ so much across the field?
  - audience (R-audience-22): Under the gel a single AO correction would have done much the same; can you show the local displacement fields themselves, in gel against tissue? With one drop and two slices reconstructed with different $\sigma_\ell$ and $\beta$, how do you rule out the settings?
- **Trigger:** Section 5.3 (05_results.tex): "In tissue, more of the improvement comes from local refinement than under the gel."; Abstract (front/abstract.tex): "In tissue, where the tissue's structure, and with it the aberration, changes from one bead to the next, local refinement produced the clearest changes."; Section 6.1 (06_discussion_and_conclusions.tex): "Under the gel, this stage alone brought most of the improvement" and "Thus, both stages improved both sample types, in proportions that follow how much of the aberration the field shares."
- **Why it bites:** Section 5.3 now states the comparison outright, with no measure of "improvement", and the abstract and Section 6.1 present the gel-versus-tissue balance as a property of the samples. With two fields per sample type and different parameters, exposures and dilutions per scene, the inference is weak, and the direct measurement, the displacement fields, exists but is not shown.
- **Short answer:** It is an interpretation of four scenes, not a measured property, and I should present it that way. The pattern I report is that under gel $G$ already removes most of the blur, while in tissue the clearest changes come from the local stage; Section 6.1 explains it by how finely the structure varies. The scenes also differ in $\sigma_\ell$, $\beta$, thresholds, exposure and dilution, so I cannot separate the sample from those confounders with this data. The displacement fields would test it directly; their statistics are already recorded per run and I can tabulate them.
- **Full answer:** What is observed. Under gel, global alignment collapses most coma-like structures into compact spots (Section 5.2); in tissue, local refinement gives the clearest changes (Section 5.3; Section 6.1). The abstract states the explanation: a smooth, homogeneous drop gives an aberration that changes gradually, tissue one that changes "from one bead to the next".

  The confounders, from Tables A.1 and C.2. Gel runs: $\sigma_\ell=11.5$, global threshold 0.15, $b=88$, $\beta=1$, exposure 680 µs, dilution 1:40, both fields from one drop on one day. Tissue runs: $\sigma_\ell=15$ and 20, global threshold 0.15 and 0.10, $b=54$, $\beta=1$ and 2, exposure 24 ms, dilution 1:60, two slices on two days. Any of these could shift the balance between the stages.

  The gel is not isoplanatic either. In Figure 4.2, a gel capture, the mean local displacements left after global alignment are $(-4.6,-4.5)$ px in one region of view (2,2) and $(1.6,2.7)$ px in another, about 9.5 px apart, about 19 µm (derived). So under gel the shifts also vary across the field; what differs is how much of the visible blur one shift per view removes. Part of such a residual may also be instrument distortion that differs between views (C-008; Q-012).

  The direct test. Every run records the magnitude statistics of its local fields (mean, standard deviation, 95th percentile, fraction above 2 px; method note §10.2), and the workspaces hold the fields themselves. Comparing them across the four runs (T-007), then recomputing them with one common $\sigma_\ell$ and $\beta$, would measure the variation instead of inferring it from images.
- **Evidence:**
  - overleaf/front/abstract.tex (gel: "changes gradually"; tissue: "changes from one bead to the next").
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.1, paragraphs 1–2.
  - overleaf/main/05_results.tex: Section 5.2; Section 5.3 ("more of the improvement comes from local refinement than under the gel").
  - overleaf/main/a_reconstruction_method.tex: Table A.1.
  - overleaf/main/d_system_details.tex: Table C.2 (exposures and dates); Appendix C.4 (samples and dilutions).
  - overleaf/main/04_image_reconstruction.tex: Figure 4.2 caption (global shift (16, 32) px; mean local displacements $(-4.6,-4.5)$ and $(1.6,2.7)$ px).
  - research-context/result-provenance/fig_alignment_evolution.yaml (Figure 4.2 capture: gel, workspace with displacement fields).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §10.2 (field-magnitude statistics recorded per run).
  - supporting-material/defense/concepts.md: C-007, C-008.
- **Concede or defend:** Concede that four scenes with different settings cannot establish a sample property, and that the abstract states it more firmly than the evidence allows. Defend the physical explanation (Section 6.1, the lateral scale of the index structure, citing Ji 2017) as the hypothesis the observations fit, and the existence of a cheap direct test.
- **Traps:**
  - Do not put a share or percentage on "more of the improvement" (Section 5.3); it is judged by eye.
  - Do not say the gel aberration is field-invariant; Figure 4.2 shows residuals of several pixels in opposite directions under gel, whether from the gel or the instrument.
  - Do not argue from the distance of the aberrating structure; see Q-010.
  - Do not claim the parameters were the same across samples.
- **Follow-ups:**
  - If one shift per view collapses both the wide arcs and the short streaks of Figure 5.1, why does the conventional blur differ so much across the field? The views see the aberration only at their own resolution and record no interference between segments (C-005), so structure that changes the full-NA blur can leave the view shifts nearly alike; the local fields of that scene would show how far they differ. Not measured.
  - What would falsify your explanation? Local fields under gel as varied as in tissue at a common $\sigma_\ell$ (T-007).
- **Status:** needs-author-evidence
- **Tasks:** T-004, T-007
- **Concepts:** C-007
- **Text note:** The abstract's last sentences on gel and tissue are worded as findings about the samples; Section 6.1 words the same point as an expectation ("so we expect the aberration to vary far more gradually under the gel"). The abstract could match Section 6.1. Information only.
- **Readiness:** not yet

### Q-007: What is new beyond scene-based Shack–Hartmann sensing?

- **Tier:** A
- **Kind:** prior-art
- **Seats:** optics, microscopy, evaluation, prior-art, audience, seed
- **Question:** Solar adaptive optics has used correlating Shack–Hartmann sensors for decades: each sub-aperture images an extended scene, its shift is found by cross-correlation against a reference sub-image, and field dependence is measured by correlating sub-fields; plenoptic cameras have also corrected aberrations by resampling rays. Your global stage is that correlation and your local stage its sub-field version, followed by shift-and-add. What exactly is new, and why is this literature absent from Chapter 2?
- **Variants:**
  - optics (R-optics-24): Which of solar extended-scene sensing, plenoptic wavefront sensors, astronomical shift-and-add and Wu et al.'s DAO did you consider, and what is new beyond applying them to an FLFM bead image? Why estimate per pixel rather than per isoplanatic patch?
  - microscopy (R-microscopy-21): Apart from being done in a microscope, what in your method would someone from solar AO not already have done?
  - evaluation (R-evaluation-23): Extended-scene correlation, per-pixel block matching across views as in light-field disparity estimation, and Wu et al. shifting angular images back: what is new beyond applying these to one FLFM capture?
  - prior-art (R-prior-art-01): Given scene-based sensing since the 1990s and Poyneer's 2003 analysis, what in your instrument is not simply a wide-field scene-based Shack–Hartmann sensor; is averaging the sub-images instead of driving a corrector enough to claim the gap?
  - prior-art (R-prior-art-09): Plenoptic sensors have been studied as wavefront sensors (Clare and Lane, 2005) and used to image through turbulence by registering sub-aperture images (Wu, Ko and Davis, about 2016); why is none of this in Chapter 2?
  - seed (R-seed-04): Extended-scene sensors in solar AO and Ng and Hanrahan's digital correction in light-field photography: what is new?
- **Trigger:** Chapter 1 (01_introduction.tex): "Unlike a Shack--Hartmann sensor, which images a point-like guide star, each FLFM lenslet forms a view of the extended scene."; Chapter 2 opening (02_literature_review.tex): "none of the methods corrects a spatially varying aberration from a single exposure without a PSF, a corrector or scanning"; Section 6.2: "For 2D scenes, this fills the gap identified in".
- **Why it bites:** An examiner from astronomy or AO will see the global stage as a correlating Shack–Hartmann sensor and the local stage as its sub-field version, and Chapter 2 cites none of that literature. Chapter 1 even contrasts the FLFM with a sensor that "images a point-like guide star", which is only the classical case.
- **Short answer:** The sensing principle is not new and I don't claim it is: a lenslet array at the pupil, image shifts per segment, measured by correlation on an extended scene. Ji et al., whom I cite for the shift, already correlate images of complex samples, and Scrimgeour and Curtis note that the idea comes from astronomy. What the thesis claims is narrower: the views are used as the image, not as a sensor; they are aligned per pixel, from the same single exposure, and averaged, with no PSF, corrector or wavefront reconstruction. The solar-AO and plenoptic-sensor literature is missing from Chapter 2, and I concede that.
- **Full answer:** What is shared. The FLFM has the Shack–Hartmann geometry: lenslets in a pupil plane, each image displaced by its segment's mean tilt (Chapter 1; C-009). Measuring that displacement by correlating an extended image is also established: Ji et al. find it "by image correlation for complex samples" (Ji note, p. 2), and Scrimgeour and Curtis register each segment image against the central one by normalized cross-correlation in wide-field fluorescence and trace segmented-pupil recentring of sub-aperture images to astronomy (Scrimgeour note, pp. 14535, 14537). Chapter 1's "point-like guide star" sentence describes the classical sensor, not every sensor.

  What the thesis does differently.
  - It images with the views instead of sensing with them: no wavefront is reconstructed and nothing drives a corrector; the aligned views are averaged into the image (Sections 4.2 and 6.2).
  - The field dependence comes from the same exposure, at every pixel, by a bounded local search against $G$ (Eq. 4.2); Ji et al. say more local measurements would be needed for regions that differ from the average (Ji note, Discussion, p. 6), but take them with separate hardware corrections.
  - No PSF is modelled or inverted (Section 6.2).
  Per pixel rather than per isoplanatic patch: the decision is made at each pixel, but the evidence is pooled over a Gaussian window $\sigma_\ell$ wide, about 23 to 40 µm (derived), so it acts as a sliding patch without a tiling chosen in advance (C-013).

  What I have not read. Scene-based Shack–Hartmann sensing in solar AO (including Poyneer's 2003 analysis), plenoptic cameras as wavefront sensors, and registration of plenoptic sub-aperture images to image through turbulence are not in my reading notes (T-009). Until they are, I would not claim that none of them averages registered sub-aperture images into the final image; the claim the thesis makes is the gap sentence of Chapter 2, for fluorescence microscopy.
- **Evidence:**
  - overleaf/main/01_introduction.tex: paragraph 5 (Shack–Hartmann geometry; "point-like guide star").
  - overleaf/main/02_literature_review.tex: opening (gap sentence); Section 2.3 (Ji et al.; Scrimgeour and Curtis; Levoy et al.).
  - overleaf/main/04_image_reconstruction.tex: Section 4.2 (Eqs. 4.1–4.3).
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.2.
  - literature/notes/ji-2010-adaptive-optics-pupil-segmentation.md (p. 2, correlation for complex samples; Discussion p. 6, local measurements).
  - literature/notes/scrimgeour-2012-segmented-pupil-image-interferometry.md (p. 14535, origin in astronomy; p. 14537, normalized cross-correlation against the central segment).
  - literature/notes/booth-2007-adaptive-optics-in-microscopy.md (p. 2834, Shack–Hartmann needs a point-like reference in the classical form).
  - supporting-material/defense/concepts.md: C-009, C-013.
- **Concede or defend:** Concede that the geometry and correlation-based shift sensing are established, that solar-AO and plenoptic-sensing work is absent from Chapter 2, and that Chapter 1's guide-star contrast is the classical case only. Defend the specific combination: single exposure, per-pixel field dependence, the views as the image, no PSF and no corrector.
- **Traps:**
  - Do not say "first" or "new" about sensing tilt from image shifts.
  - Do not describe papers you have not read (Poyneer, Clare and Lane, Wu, Ko and Davis); say they are on your reading list.
  - Do not defend the Chapter 1 sentence as a statement about all Shack–Hartmann sensors.
- **Follow-ups:**
  - You say "no added hardware" (Section 6.2), and the talk's table says "no active hardware". Is the FLFM itself not extra hardware? Relative to a conventional microscope, yes: a lenslet array, relays and a camera of its own (Appendix C.1). The claim is narrower: correcting the aberration adds no corrector, wavefront sensor or guide star to the light-field microscope.
  - Is averaging instead of driving a corrector enough for a thesis? It is the point: it removes the corrector and the per-region measurement, at the price of the view's resolution (Section 6.2).
  - Why not reconstruct the wavefront from the shifts? It is possible (about 96 slope numbers per field point, C-009) and would be needed for deconvolution (Q-013); the thesis deliberately stops at the shifts.
- **Status:** needs-author-evidence
- **Tasks:** T-009
- **Concepts:** C-009
- **Text note:** Chapter 1 contrasts the FLFM with a Shack–Hartmann sensor "which images a point-like guide star"; extended-scene correlating sensors exist, and Ji et al. (cited in Chapter 4) correlate complex images. A qualifier ("a classical Shack–Hartmann sensor") would remove the opening. Information only.
- **Readiness:** not yet

### Q-008: Board: from a segment's tilt to a view's shift, in numbers

- **Tier:** A
- **Kind:** concept
- **Seats:** optics, microscopy, vision, evaluation, prior-art, audience, seed
- **Question:** At the board, starting from the Fourier-transform relation between the object plane and the back pupil, derive why a linear phase over one pupil segment shifts the whole view, and write the object-space shift in terms of the phase slope, $\lambda$ and the focal lengths. How many waves of tilt across one segment move a view by one $\Delta x_{LF}$, and how many across the full pupil move the conventional image by the same distance? Then convert the (16, 32) px global shift of view (2,2) in Figure 4.2 into waves of tilt.
- **Variants:**
  - microscopy (R-microscopy-06): Write the shift in terms of the wavefront slope, the objective focal length and $\lambda$, and say when this first-order picture breaks down.
  - vision (R-vision-13): Derive the shift from the Fourier shift theorem, convert it to object-space pixels for your instrument, and say what the shift model discards and how that shows up in a view.
  - evaluation (R-evaluation-10): Derive the shift from a phase ramp across one segment and state how steep a ramp moves a view by one $\Delta x_{LF}$; the (16, 32) px shift is about 70 µm in object space; how much is sample aberration rather than defocus or a grid offset?
  - prior-art (R-prior-art-12): Show that one $\Delta x_{LF}$ is about one wave of tilt across the segment; what wavefront precision do integer-pixel shifts give at $p\approx2$ µm?
  - audience (R-audience-08): Make the shift theorem quantitative for one segment and for the full pupil, then convert the (16, 32) px shift: aberration, defocus, or the 400 px extraction grid?
  - seed (R-seed-06): Explain why a tilt over one pupil segment shifts the whole view.
- **Trigger:** Section 4.1 (04_image_reconstruction.tex): "Within each view's segment, we approximate the phase by a linear ramp of the same mean slope. This ramp tilts the segment's light and so shifts the whole view"; Figure 4.2 caption (fig:single-view-alignment, PDF p. 30): "Global alignment applies the same shift, $(16,32)$ px (row, column), in both regions".
- **Why it bites:** It is the central physical step of the thesis, asked at the board with numbers. It needs the lens Fourier transform, the shift theorem, the units of the slope, two scalings (segment and full pupil) and a conversion of a measured shift that is not purely aberration.
- **Short answer:** The objective's back pupil holds the Fourier transform of the in-focus field, so an emitter at $x_0$ arrives as a linear phase across the pupil. A linear ramp added over one segment is the same kind of phase, so by the shift theorem it moves that segment's image: $\Delta x=f_{obj}\,g$ for a wavefront slope $g$. With $\Delta x_{LF}=\lambda f_{obj}/d$, one wave of tilt across a segment moves the view by one $\Delta x_{LF}$, 2.58 µm here, and it takes $N$ waves across the full pupil to move the conventional image as far. One camera pixel is about 0.77 waves. The (16, 32) px shift of view (2,2) is about 12 and 25 waves, but I would not call that aberration: it also contains defocus and an offset of the 400 px extraction grid.
- **Full answer:** At the board, in order (derivation in C-003):
  - Lens: with the object in the front focal plane, the field in the back focal plane is an exact Fourier transform (Goodman §6.2.2, Eq. 6-24, p. 165). An emitter at $x_0$ gives a plane wave $e^{-i2\pi x_0u/(\lambda f_{obj})}$ in the pupil coordinate $u$ (Section 4.1, "a plane wave, with a linearly varying phase").
  - Ramp: over segment $k$, write the wavefront (a length) as $W\approx W_k+g_k(u-u_k)$ (Section 4.1, Figure 4.1). Its phase $2\pi g_ku/\lambda$ has the form of an emitter moved by $|\Delta x|=f_{obj}|g_k|$, and every emitter whose light meets the same ramp moves alike: the whole view shifts (Ji et al. 2010, cited in Section 4.1).
  - Units: $\Delta x_{LF}=\lambda/(2NA_{view})$ (Eq. 3.3) and $NA_{view}=d/(2f_{obj})$ for a segment of width $d$, so $\Delta x_{LF}=\lambda f_{obj}/d$. A tilt of $m$ waves across the segment, $g=m\lambda/d$, moves the view by $m\,\Delta x_{LF}$. Across the full pupil, one wave moves the conventional image by $\Delta x_o$, so moving it by $\Delta x_{LF}=N\Delta x_o$ takes $N$ waves: the same slope.
  - Numbers: the segment in the back pupil is $7.5/7.5=1.0$ mm (7.5 lenslets across the 7.5 mm pupil), so $\Delta x_{LF}=0.515~\mu\text{m}\times5~\text{mm}/1.0~\text{mm}\approx2.58~\mu$m, as in Appendix B (derived). One pixel, $p\approx1.99~\mu$m, is $1/\alpha\approx0.77$ waves across a segment, so integer shifts measure the tilt in steps of about 0.77 waves (derived).
  - Figure 4.2: $(16,32)$ px is about $(31.8,63.7)~\mu$m, 71 µm in all, or about 12 and 25 waves across the segment of view (2,2) (derived).

  What that shift contains. Views are matched to the central view, so a common tilt is invisible (C-008). Defocus and depth give shifts proportional to the view's position, the same pattern as refocusing (Section 4.1). And the views are cut on a 400 px grid (Appendix C.5), while the lenslet pitch imaged onto the sensor is $3~\text{mm}\times0.375/2.74~\mu\text{m}\approx411$ px (derived from Appendix C.1; recorded in `planning/open-questions.md`). View (2,2) is two cells from the centre, so its content would sit about 21 px off its cell along each axis, a shift of the same size and, under the convention of Appendix A.1, the same sign as the measured one (inference from design values, C-003). So part, possibly most, of the (16, 32) px may be the grid, not the gel.

  Where the picture breaks: when the phase within a segment is no longer close to linear, so a view changes shape as well as position (Q-009; Section 6.2).
- **Evidence:**
  - literature/Joseph W. Goodman - Introduction to Fourier Optics (2017, W. H. Freeman) - libgen.li.pdf: §6.2.2, p. 165, Eq. 6-24 (front-focal-plane input gives an exact Fourier transform).
  - overleaf/main/04_image_reconstruction.tex: Section 4.1 (plane wave with linear phase; mean-slope ramp; refocusing), Figure 4.2 caption ((16, 32) px, view (2,2)).
  - overleaf/main/03_light_field_microscope.tex: Eq. 3.3 (`eq:lateral-lf`).
  - overleaf/main/b_derivations.tex: Appendix B.1 ($p\approx1.99~\mu$m, $\alpha\approx1.29$), Appendix B.2 and its table (2.58 µm; ratio 7.5).
  - overleaf/main/d_system_details.tex: Appendix C.1 ($f_{obj}=5$ mm, pupil 7.5 mm, 3 mm pitch, $M_{cam}=0.375$, 2.74 µm pixels), Appendix C.5 (400 px grid).
  - overleaf/main/a_reconstruction_method.tex: Appendix A.1 (translation convention).
  - planning/open-questions.md: the sampling row (about 411 px predicted, 400 px used).
  - literature/notes/ji-2010-adaptive-optics-pupil-segmentation.md (p. 2, shift per segment).
  - supporting-material/defense/concepts.md: C-003, C-008, C-010.
- **Concede or defend:** Defend the derivation, which is standard and exact for a linear phase. Concede that the measured global shift is not a measurement of sample aberration: it also holds defocus, a common-tilt reference and a likely grid offset, which the thesis does not separate.
- **Traps:**
  - Do not present 12 and 25 waves as the gel's aberration.
  - Do not cite the thesis for the 411 px figure; it is derived from Appendix C.1 values and recorded in the open questions, not stated in the text.
  - Do not call the relation "the Shack–Hartmann formula"; Platt and Shack give no formula, and Chapter 4 cites Ji et al. (C-003).
- **Follow-ups:**
  - How would you separate the grid offset from defocus? Both are radial and linear in view index (C-008); measuring the actual view pitch from a capture, or a no-sample run, would (T-008).
  - When does the first-order picture break down? When the residual within a segment blurs the view; see Q-009.
- **Status:** answerable
- **Tasks:** T-008
- **Concepts:** C-003, C-010
- **Text note:** The Figure 4.2 caption gives the (16, 32) px shift without saying what it contains; a reader may take it for the gel's aberration. Information only.
- **Readiness:** not yet

### Q-009: When does a segment stop being "close to a tilt"?

- **Tier:** A
- **Kind:** concept
- **Seats:** optics, evaluation, prior-art, audience
- **Question:** At the board, show how the phase left within one segment after removing its tilt scales with $N$ for a smooth aberration such as defocus or spherical aberration, and give a criterion, for example a Maréchal-type RMS bound per segment, beyond which a view changes shape and not only position. Where do your gel and tissue samples sit relative to that bound, and where does the thesis state or test it?
- **Variants:**
  - optics (R-optics-01): For a few waves of primary spherical aberration $W_{040}\rho^4$ at NA 0.75, remove piston and tilt over the outermost segment of the 7×7 split and estimate the residual RMS; at what $W_{040}$ does that view stop being diffraction-limited? Did you check that a bead in one view is as small as 2.58 µm?
  - prior-art (R-prior-art-03): What is the criterion, segment width against the correlation length of the wavefront, and what do published measurements of specimen-induced aberration (Schwertner, Booth and Wilson; Ji) say about your samples?
  - audience (R-audience-10): Write the defocus phase, split one segment's phase into its mean tilt and the remainder, and give the condition under which the remainder can be ignored; apply it to spherical aberration at the outermost segment.
- **Trigger:** Abstract (front/abstract.tex): "over such a small segment the aberrated wavefront is close to a tilt"; Section 4.1: "shifting them back before averaging removes the aberration, up to the phase variation within each segment"; Section 6.2: "Under severe aberration, the image of a point then differs between views in shape, not only in position".
- **Why it bites:** The whole method rests on "close to a tilt", and the thesis states no criterion, no number and no test of where its samples sit. The examiner can make the author derive the bound at the board and then ask where the gel and the tissue are relative to it.
- **Short answer:** Remove a segment's mean tilt and what is left is the curvature of the wavefront across the segment, which shrinks as $1/N^2$. For defocus it is exactly the view's own defocus, $W_{20}/N^2$, the same in every view; with the thesis's blur-equals-spot convention that is harmless up to about $N^2\lambda/8$, about 6 waves at the pupil edge for $N=7$, and a Maréchal bound gives about 8. Spherical aberration fails first in the outer views: at the outermost whole segment the leftover defocus is about $0.09\,W_{40}$, so the model holds to about 1.4 waves. Where our samples sit I did not measure; I concede that.
- **Full answer:** Expansion (C-004). In normalized pupil coordinates with segment half-width $1/N$, $W(\rho_k+t)=W(\rho_k)+W'(\rho_k)t+\tfrac12W''(\rho_k)t^2+\dots$. The constant does nothing to an intensity image, the linear term is the shift (Q-008), and the rest is what Section 4.1 calls "the phase variation within each segment".

  Defocus, $W_{20}\rho^2$: the slope grows with the segment's position (parallax, refocusing), and the residual $W_{20}t^2$ reaches $W_{20}/N^2$ at the segment edge in every view. A view $N$ times narrower tolerates $N^2$ times more defocus, which is Eq. 3.4. With the thesis's convention (Eq. 3.1: range where geometric blur equals the diffraction limit, $W_{20}=\lambda/8$ at the edge), the residual is harmless while $W_{20}\le N^2\lambda/8\approx6$ waves (derived). Maréchal ($\lambda/14$ RMS) gives the same order: the RMS of $W_{20}(t_x^2+t_y^2)$ over a square segment is $\sqrt{8/45}\,W_{20}/N^2\approx0.42\,W_{20}/N^2$, so $W_{20}\lesssim8$ waves (derived). With the instrument's 7.5 lenslets, $N^2=49$ becomes about 56.

  Spherical, $W_{40}\rho^4$: the residual is led by $6W_{40}\rho_k^2t^2$, a local defocus growing with $\rho_k^2$, plus an odd, coma-like $4W_{40}\rho_kt^3$. At the outermost whole segment, $\rho_k=6/7$, the local defocus is $6\rho_k^2W_{40}/N^2\approx0.09\,W_{40}$ at the edge, so the $\lambda/8$ criterion gives $W_{40}\lesssim1.4$ waves along the radius (derived, paraxial). The partial edge views reach $\rho\approx1$ and fail first.

  Beyond the bound, views differ in shape, not only in position, and no alignment makes them agree (Section 6.2, citing Chung et al. 2019, who saw sub-aperture kernels change shape under severe aberration).

  Where the samples sit: not measured. The shifts measure only the tilt part; the thesis has no estimate of the residual, and a view's own bead image was not compared with 2.58 µm (it is pixel-limited to about 4 µm anyway, Q-025). Published sample-aberration measurements are not in my notes beyond Booth 2007's summary (Schwertner et al.'s interferometry), so I would not place our samples on that scale.
- **Evidence:**
  - overleaf/main/04_image_reconstruction.tex: Section 4.1 ("up to the phase variation within each segment"; defocus; refocusing).
  - overleaf/main/03_light_field_microscope.tex: Eqs. 3.1 and 3.4 (`eq:conventional`, `eq:dof-lf`).
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.2 ("Under severe aberration, the image of a point then differs between views in shape").
  - overleaf/front/abstract.tex ("over such a small segment the aberrated wavefront is close to a tilt").
  - overleaf/main/b_derivations.tex: Appendix B.2 (ratio 7.5; partial edge views).
  - literature/notes/chung-2019-cacao-fb.md (Sec. 3.B, p. 657: kernels with distinct shapes as well as shifts).
  - literature/notes/furieri-2022-aberration-large-field-of-view.md (Maréchal bound, as used in C-004).
  - literature/notes/booth-2007-adaptive-optics-in-microscopy.md (p. 2831, Schwertner et al.).
  - supporting-material/defense/concepts.md: C-004 (derivation and numbers).
- **Concede or defend:** Defend the scaling and the bounds as derived from the thesis's own conventions. Concede that the thesis never states a criterion and never estimates where the samples sit; "close to a tilt" is an assumption checked only by the result looking right.
- **Traps:**
  - Do not claim the gel or tissue aberration is below the bound; it was not measured.
  - Do not say shifting corrects defocus completely; the $W_{20}/N^2$ part stays as each view's own defocus.
  - Do not promise that more views always help: the residual falls as $1/N^2$ but each view coarsens by $N$.
- **Follow-ups:**
  - Which residual term moves the correlation peak away from the centroid? The odd, coma-like term $4W_{40}\rho_kt^3$ skews the view's point image (C-004); the thesis neither names nor measures the difference.
  - Could you detect the failure from data? In principle by views that still disagree after alignment; each run records the cross-view standard deviation after rectification (method note §10.2), but it was not analysed.
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-003, C-004
- **Text note:** "Close to a tilt" (abstract) and "up to the phase variation within each segment" (Section 4.1) are never given a scale. One sentence with the $W_{20}/N^2$ residual would anchor them. Information only.
- **Readiness:** not yet

### Q-010: Does the shared patch grow with the distance of the aberrating structure?

- **Tier:** A
- **Kind:** concept
- **Seats:** optics, microscopy, evaluation, prior-art, audience
- **Question:** At the board, take one thin aberrating layer at height $h$ above two emitters $\Delta x$ apart, with index structure of correlation length $\ell$, draw the footprint of one segment's light on the layer, and derive how far apart the emitters can be before their views shift differently. Does that distance depend on $h$, as Section 6.1 says, or only on $\ell$, as for full-pupil correction? Reconcile it with astronomy, where the isoplanatic angle shrinks as the layer rises, and say whether your $\sigma_\ell$ of 11.5 to 20 px (about 23 to 40 µm) matches it.
- **Variants:**
  - optics (R-optics-20): Compare the derived separation with $\sigma_\ell$ and the ±8 px search bound; is the local window matched to the physics of your samples? For tissue lying on the beads, which depth of the slab dominates the field variation?
  - microscopy (R-microscopy-18): Use the footprint to justify that the aberration varies slowly under the gel and quickly in tissue; in the limit $h\to0$, does the argument still predict strong variation across the field?
  - evaluation (R-evaluation-22): Explain with the footprint why nearby emitters share more of the aberration the farther the structure lies, and reconcile this with the astronomical isoplanatic angle.
  - audience (R-audience-03): Derive how the shared patch scales with $h$, NA, $N$ and the size of the index fluctuations; for tissue directly on the beads, is it larger or smaller than one 2 µm pixel?
- **Trigger:** Section 6.1 (06_discussion_and_conclusions.tex): "The light that reaches one pupil segment crosses the structure over a patch that widens with distance" and "Two nearby emitters therefore cross largely the same part of the structure, the more so the farther it lies, and their views shift alike"; Figure 4.1 caption (fig:aberration-segments, PDF p. 28): "past the sample, the distortion is carried unchanged".
- **Why it bites:** Section 6.1 says nearby emitters share more of the aberration "the more so the farther it lies". In the simplest model an examiner can draw, that is not so, and the clause is the thesis's own uncited reasoning. A careful examiner will derive it at the board and wait.
- **Short answer:** In the simplest model, one thin layer and rays, no: the patch does not grow with the distance $h$, and I would qualify that clause of Section 6.1. A segment's light crosses the layer over a footprint about $2hNA_{view}$ wide, and the view shift is $h$ times the mean deflection over that footprint. The intuition is right that two emitters' footprints overlap more as $h$ grows, so their mean deflections agree better; but the lever arm $h$ multiplies the shift by the same factor and cancels the gain. The correlation length of the shift field stays about the structure's scale $\ell$, and at a fixed tolerance the patch shrinks as $1/h$ until it saturates, when the footprint exceeds $\ell$. What stands is the first factor of 6.1: how finely the index varies.
- **Full answer:** The model (derivation in C-007). One thin layer at height $h$ above the emitters with phase $\varphi(\xi)$, paraxial rays. The ray through pupil coordinate $u$ crosses the layer at $\xi=x+hu/f_{obj}$, so one segment of width $d$ sees a footprint $w=hd/f_{obj}=2hNA_{view}$, about $0.2h$ here (derived).

  The shift. The mean pupil slope over the segment is the phase difference between the ends of the footprint over $d$; with Q-008 this gives $s=\frac{\lambda h}{2\pi}\langle\varphi'\rangle_{\text{footprint}}$: the layer deflects each ray, and seen from a lever arm $h$ that moves the emitter's image by $h$ times the mean deflection. $N$ and $NA_{view}$ cancel (derived).

  Two emitters $\Delta x$ apart. Their footprints overlap more as $h$ grows, and once $w\gg\ell$ the difference of their mean slopes falls as $1/w$. That is the part of Section 6.1 that is right. But the shift carries the factor $h$, and $w\propto h$, so the gain cancels.
  - $w\ll\ell$: $|\Delta s|\approx\frac{\lambda h}{2\pi}|\varphi''|\Delta x$; for a tolerance $\delta$ (one pixel, say) the views shift alike within $\Delta x\sim2\pi\delta\ell^2/(\lambda h\sigma_\varphi)$, which shrinks as $1/h$.
  - $w\gg\ell$: the patch saturates at $\Delta x\sim2\pi\delta\ell/(\Delta x_{LF}\sigma_\varphi)$, independent of $h$.
  - Normalized by the size of the shifts, the correlation length of the shift field is about $\ell$ at any $h$ (all derived).

  Consistency. Mertz et al. find the full-pupil patch "independent of the location z of the phase screen" (Mertz note, Sec. III). Astronomy differs because the stars are at infinity: two stars $\Delta\theta$ apart cross a layer at height $h$ a distance $h\Delta\theta$ apart, so the isoplanatic angle shrinks as the layer rises. In a telecentric microscope two emitters cross the layer $\Delta x$ apart at any height. In the limit $h\to0$ the lever arm vanishes and so does the shift.

  What I would say. The clause is my own reasoning, recorded as uncited (`planning/open-questions.md`, the 6.1 row), and in this model it does not hold; a volume of scatterers may behave differently, which I have not derived. The gel-versus-tissue contrast stands on the lateral scale: the drop's smooth surface has a large $\ell$, the tissue a small one (Ji 2017, as cited in 6.1). The window $\sigma_\ell$ of 23 to 40 µm (derived from Table A.1) was chosen per run, not matched to a measured $\ell$; through a 100 to 200 µm slice the footprint at the top of the slice is about 20 to 40 µm (derived), of the same order, which is a coincidence I would not build on.
- **Evidence:**
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.1, paragraph 1 (the distance clause); line 10 comment (own reasoning, no source).
  - planning/open-questions.md: row on the 6.1 distance dependence (resolved 2026-12-09: clause kept as own reasoning, uncited; Mertz dropped).
  - literature/notes/mertz-2015-conjugate-ao-field-of-view.md (Sec. III: patch independent of the screen's location; $\sqrt2\,l_\varphi/\sigma_\varphi$).
  - overleaf/main/04_image_reconstruction.tex: Section 4.1 and Figure 4.1 caption.
  - overleaf/main/a_reconstruction_method.tex: Table A.1 ($\sigma_\ell$ 11.5–20 px); overleaf/main/b_derivations.tex: Appendix B.1 ($p\approx1.99~\mu$m).
  - overleaf/main/d_system_details.tex: Appendix C.4 (slices about 100–200 µm by eye; drop thickness not recorded).
  - supporting-material/defense/concepts.md: C-007 (full derivation), C-003.
- **Concede or defend:** Concede that, in the thin-layer ray model, the distance clause of Section 6.1 fails: the lever arm cancels the larger overlap, and the clause is uncited own reasoning. Defend the first factor, the lateral scale of the index structure, which carries the gel-versus-tissue argument on its own.
- **Traps:**
  - Do not defend "the farther, the more shared" by the overlap argument alone; the examiner will add the lever arm.
  - Do not invoke the astronomical isoplanatic angle in support; it points the other way and for a different geometry.
  - Do not claim $\sigma_\ell$ was matched to the physics of the samples.
- **Follow-ups:**
  - For tissue lying on the beads, which depth dominates? In this model the shift grows with $h$, so the upper part of the slice gives the larger shifts and, at a fixed tolerance, the smaller patch (derived, model-dependent).
  - Would a thick volume change the conclusion? Possibly; I have only the thin-layer result and would not guess at the volume case.
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-007
- **Text note:** Section 6.1's clause "the more so the farther it lies" does not hold in a thin-layer ray model (C-007); it is recorded as the author's own reasoning in `planning/open-questions.md` and will be raised with the author separately. Information only.
- **Readiness:** not yet

### Q-011: In chicken tissue, aberration or scattering?

- **Tier:** A
- **Kind:** scope
- **Seats:** optics, microscopy, evaluation, prior-art, audience
- **Question:** A 100 to 200 µm slice of chicken breast is one to several scattering mean free paths at 515 nm, and after global alignment a wide, faint halo still surrounds each bead. How much of the blur and halo is scattered light, which no shift of any view can remove, rather than aberration? What does a per-pixel shift model do to scattered light: can it align random grains into compact cores? Is chicken breast then a test of aberration correction?
- **Variants:**
  - optics (R-optics-19): The tissue views in Figure 3.4 look granular; can the local stage align random grains and manufacture compact cores, and is that texture shot noise at a 24 ms exposure?
  - microscopy (R-microscopy-15): What fraction of the bead signal is ballistic? If the halo were scattering it should look much the same in every view; did you check?
  - evaluation (R-evaluation-19): How do you separate what the method corrects from the halo it cannot, and know the cores are beads and not aligned speckle? Did you measure the peak-to-halo ratio in $G$ and $I_{rect}$?
  - prior-art (R-prior-art-21): How does "aberrations as shifts" relate to the optical memory effect, in particular the shift-shift memory effect of forward-scattering tissue (Judkewitz et al., 2015), and which part of the light does the method correct?
  - audience (R-audience-21): What fraction of each bead's light is in the core and in the halo, before and after, and how would the method behave at 300 or 500 µm?
- **Trigger:** Section 5.3 (05_results.tex): "$G$ restores a compact core in most beads, but within a wide, faint halo" and "The tissue itself is heterogeneous in structure, so even a slice of uniform thickness aberrates the light of neighboring beads differently"; Figure 3.4(b, c) (fig:raw-capture, PDF p. 25).
- **Why it bites:** Chicken breast scatters as well as aberrates, the tissue results show a halo the method does not remove, and the local stage could in principle align random grains into cores. If the tissue result is partly aligned speckle, the strongest evidence for the local stage weakens.
- **Short answer:** The thesis does not separate scattering from aberration, and I concede that chicken breast tests aberration correction in the presence of scattering, not apart from it. A shift per view can only move light, so diffuse scattered light that reaches every segment stays as a halo, which is what we see around the cores after global alignment. Could the local stage align grains into cores? In principle yes; thresholding and the wide window make it less likely, but I ran no test. I have no measured scattering coefficient for the slices, so I would not say how many mean free paths they are.
- **Full answer:** What the thesis reports. In the first tissue sample, global alignment gives most beads a compact core "but within a wide, faint halo"; in the second it leaves the beads above the bright cluster diffuse (Section 5.3). Section 5.3 attributes the bead-to-bead change to aberration by a heterogeneous structure and does not mention scattering. The slices are about 100 to 200 µm by eye, not measured, and both the excitation and the detected fluorescence cross them (Appendix C.4).

  What the model can and cannot do. The method corrects displacements of views (Section 4.1), and a two-dimensional warp cannot represent multiple scattering or lost signal (method note §13). Light scattered in many directions reaches every segment and adds a diffuse background to every view, which no shift concentrates (C-002, reasoning). AO likewise corrects aberration, not scattering (Hampson et al., p. 28). The halo is therefore expected to survive, and it may even grow after local refinement: for the capture of Figure 5.3 (`2_7_26`, sparse chicken, 24 ms) the chicken curation note records that the local output raised the bright support by about 41.8% over the global one, which "may mean stronger halo/background rather than compactness", and recommends presenting that scene as separation rather than compactness. That is a rough check on embedded presentation panels, in a candidate note, and the deck's run may differ from the thesis run (`research-context/experiment-summaries/chicken-result-aggregation.md`). The peak-to-halo ratio in $G$ and $I_{\mathrm{rect}}$ was not measured (T-006).

  Aligned speckle. The local stage could match grain to grain: it is a per-pixel argmax with no smoothness term (Appendix A.2). Three things work against it: matching copies are thresholded at 5% of each image's maximum, so dim texture is zeroed; the Gaussian window of 15 or 20 px (about 30 or 40 µm, derived) pools evidence over many grains; and the warp only re-indexes pixels of the same view within $\pm8$ px (C-014). Whether the granular texture in Figure 3.4 is speckle or shot noise at 24 ms was not analysed. A check would be whether the halo looks the same in every view, as diffuse light should, and whether the validation camera, which sees the beads without the tissue, puts beads at the cores (T-003).

  Prior art. The shift-shift memory effect of forward-scattering tissue (Judkewitz et al. 2015) is the natural link, but I have not read it, so I won't characterize it (T-011). At 300 or 500 µm I expect more scattered light and fewer bead images that the views can match; not tested.
- **Evidence:**
  - overleaf/main/05_results.tex: Section 5.3 ("but within a wide, faint halo"; "leaves the beads above it diffuse"; "The tissue itself is heterogeneous in structure").
  - overleaf/main/d_system_details.tex: Appendix C.4 (slice thickness by eye; light paths through the slice), Table C.2 (24 ms).
  - overleaf/main/a_reconstruction_method.tex: Appendix A.2 (thresholds, argmax, no smoothing), Table A.1 ($\sigma_\ell$ 15 and 20).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §13 ("A two-dimensional warp cannot represent … multiple scattering, or lost signal").
  - literature/notes/hampson-2021-adaptive-optics-primer.md (p. 28: AO corrects aberrations, not scattering).
  - literature/notes/jacques-2013-optical-properties-biological-tissues.md (definitions only; no value for this tissue).
  - research-context/experiment-summaries/chicken-result-aggregation.md (candidate note): row `2_7_26\ppt\beads_2um_sparse_chicken_24kus` (bright support about +41.8% local against global; possible stronger halo; frame as separation); research-context/result-provenance/fig_trio_chicken_sparse.yaml (Figure 5.3 capture in `2_7_26`).
  - supporting-material/defense/concepts.md: C-002, C-007, C-014.
- **Concede or defend:** Concede that scattering and aberration are not separated, that the halo is scattered or otherwise uncorrected light the method cannot remove, and that aligned speckle was not excluded by a test. Concede also that, in the Figure 5.3 capture, a rough curation check suggests the local stage may strengthen the halo. Defend that the method claims only to undo view displacements, and that the core-and-halo pattern is what that model predicts.
- **Traps:**
  - Do not quote a mean free path or scattering coefficient for chicken breast; the repository has none.
  - Do not describe the memory effect from memory; it is unread.
  - Do not call the tissue result "scattering correction".
- **Follow-ups:**
  - What fraction of the light is in the core? Not measured; a core-against-annulus ratio per bead in $G$ and $I_{\mathrm{rect}}$ would give it (T-006).
  - Why use chicken at all? As a realistic, heterogeneous medium in which the aberration changes from bead to bead (Section 5.3); the cost is that scattering comes with it.
- **Status:** needs-author-evidence
- **Tasks:** T-006, T-011
- **Concepts:** C-002, C-007
- **Text note:** The thesis calls the tissue effect aberration throughout and mentions the halo only as an observation (Section 5.3); one sentence in Chapter 6 saying that the halo is light the shift model cannot concentrate would pre-empt the question. Information only.
- **Readiness:** not yet

### Q-012: How much of what you correct comes from your own setup?

- **Tier:** A
- **Kind:** weakness
- **Seats:** optics, microscopy, vision, prior-art, audience
- **Question:** Your instrument has aberrations of its own: a dry objective normally corrected for a 0.17 mm cover glass, used with no coverslip and through a gel drop of unrecorded thickness; a 250 mm tube lens instead of the nominal 200 mm; and a 50 mm footprint at a Fourier lens and filters whose clear apertures are about 45 to 46 mm. Where is the capture of the same bead slide without gel or tissue, through both paths, that separates the instrument's aberration from the sample's? If it also showed arcs toward one side of the field, how much of what the method corrects belongs to the instrument?
- **Variants:**
  - optics (R-optics-08): Where is the control experiment, the same beads dry or under a proper coverslip, that separates the instrument's own field-dependent aberration from the sample's?
  - microscopy (R-microscopy-05): A slightly defocused PSF through a pupil vignetted off axis is itself lopsided; did you image the slide without the gel through both paths, and what did the local displacement fields look like?
  - microscopy (R-microscopy-17): How much spherical aberration does the objective contribute with no coverslip and a gel of unknown thickness within 0.66 mm of working distance? Is that why both gel fields lie near the drop's edge, and is the field-invariant part the global stage removed mostly this mismatch?
  - vision (R-vision-16): Off-axis lenslets, the Fourier lens and the vignetted outer views give field-dependent view displacements that are the same for every sample; did you run the pipeline on a slide with no gel or tissue? Is the opposite residual in the two regions of Figure 4.2 the gel or the instrument?
  - prior-art (R-prior-art-15): A Shack–Hartmann sensor measures slopes against a flat-wavefront calibration; how much of the (16, 32) px shift is sample, and how much the extraction grid (400 px against about 411), lenslet placement and relay?
  - audience (R-audience-13): Estimate at the board how many waves of spherical aberration the missing coverslip introduces at NA 0.75, then what the gel adds.
- **Trigger:** Appendix C.1 (d_system_details.tex): "No coverslip is used: the gel drop or the chicken slice lies directly on the beads" and "The tube lens has $f_{TL}=250$~mm rather than the objective's nominal 200~mm"; Appendix C.2, Vignetting: "so the outermost views lose part of the field edge"; Section 5.2: "most beads appear as coma-like structures rather than spots".
- **Why it bites:** The method aligns every view to the central one, so it corrects whatever displaces the views, instrument included. The bench has several departures from the objective's design conditions, and there is no no-sample control, so the examiner can ask how much of the correction is the sample's at all.
- **Short answer:** I can't split it: no capture of the bare bead slide is recorded, so the instrument's share is unmeasured. The method corrects every displacement of the views relative to the central one, from the sample or the microscope, and the abstract says aberrations come from both. What suggests the sample dominates is that the same instrument gives very different conventional blur under gel and in tissue, and under gel the blur changes across the field along the drop's edge; that is suggestive, not a control. A bare-slide run through both paths would settle it.
- **Full answer:** The departures, all in Appendix C. No coverslip: the gel or slice lies directly on the beads (C.1). The tube lens is 250 mm instead of the objective's nominal 200 mm (C.1). The beam at the Fourier lens and filters has a 50.0 mm footprint against clear apertures of 45.7 and 45.2 mm, so the outermost views lose part of the field edge; observed, not measured (C.2). Whether the N40X-PF is corrected for a cover glass is not recorded in the repository; if it is, leaving it out adds spherical aberration of the instrument's own (Booth 2007, p. 2831, on cover-glass spherical aberration designed into objectives). The gel thickness is not recorded (C.4).

  What the method sees. Every element before the array enters each field point's light as a pupil phase and shifts the views; the lenslets and camera relay act after the segmentation and blur or distort each view by a fixed amount (C-001). All views are matched to $V_{cc}$, so the common tilt and the instrument's own offsets are never separated from the sample's (C-008, C-009). Two instrument effects can look exactly like sample aberration: the extraction grid (400 px against about 411 px predicted, derived) adds a shift growing with the view's distance from the centre, the defocus pattern (Q-008); and a magnification or distortion that differs between views makes displacements that vary across each view, which the local stage absorbs. The opposite residuals of the two regions in Figure 4.2 could be partly that (inference, C-008).

  What argues for the sample. Gel and tissue go through the same optics, yet the conventional images differ in kind: arcs under gel, soft patches in tissue, and under gel the arcs change across the field along a curve attributed to the drop's edge (Sections 5.2 and 5.3). Both gel fields are near that edge (Section 5.2).

  The control. A bare bead slide, or one from the archive, reconstructed with the Figure 5.1 settings, would measure the instrument's global shifts and local fields directly (T-008).
- **Evidence:**
  - overleaf/main/d_system_details.tex: Appendix C.1 (no coverslip; 250 mm tube lens against the nominal 200 mm; lens spacings not recorded), C.2 (Fourier lens and vignetting: 50.0 mm against 45.7 and 45.2 mm), C.4 (drop thickness not recorded), C.5 (400 px grid).
  - overleaf/front/abstract.tex ("introduced by the sample and by the microscope itself").
  - overleaf/main/05_results.tex: Section 5.2 (arcs and streaks; "which we attribute to the edge of the drop"; "two fields near the edge of the drop"), Section 5.3 (soft patches).
  - overleaf/main/04_image_reconstruction.tex: Figure 4.2 caption (opposite residuals).
  - literature/notes/booth-2007-adaptive-optics-in-microscopy.md (p. 2831 refractive-index mismatch and cover-glass spherical aberration; p. 2832 system aberrations).
  - research-context/physical-system-composition.md (objective record: N40X-PF, NA 0.75, working distance 0.66 mm; no cover-glass correction recorded).
  - planning/open-questions.md: the sampling row (about 411 px).
  - supporting-material/defense/concepts.md: C-001, C-008, C-009.
- **Concede or defend:** Concede that there is no no-sample control, so the instrument's share of the correction is unknown, and that the thesis attributes the field dependence to the samples without one. Defend that the method is meant to correct both sources, as the abstract says, and that the sample dependence of the conventional blur points to the sample as the main source.
- **Traps:**
  - Do not state the objective's cover-glass correction or estimate waves of spherical aberration from the missing coverslip at the board; neither the correction nor the formula is in your sources.
  - Do not say the instrument is aberration-free or that the 250 mm tube lens is harmless; neither was tested.
  - Do not attribute the (16, 32) px shift to the gel.
- **Follow-ups:**
  - Is the field-invariant part the global stage removed mostly the coverslip mismatch? Unknown; it also holds defocus and the grid offset. A bare-slide run would show it (T-008).
  - Does vignetting matter for the method? It dims and crops the edge views (Appendix C.2); if it truncates a view's pupil segment differently across the field it can also shift that view's point image, but this was not examined.
- **Status:** needs-author-evidence
- **Tasks:** T-008
- **Concepts:** C-001, C-008
- **Text note:** The abstract counts the microscope among the sources of aberration, while Chapter 5 and Section 6.1 interpret the field dependence through the samples only. A sentence saying the correction includes the instrument's contribution, unmeasured, would align them. Information only.
- **Readiness:** not yet

### Q-013: Why accept a view's resolution instead of deconvolving the full-NA image?

- **Tier:** A
- **Kind:** weakness
- **Seats:** prior-art, audience, seed
- **Question:** Deconvolution from wavefront sensing records a Shack–Hartmann frame together with the full-aperture image and corrects in software, with no corrector and no scanning, and Chung et al. [32] likewise estimate the pupil from sub-aperture images and then restore the full aperture. Your FLFM is a wavefront sensor, and your bench already has a full-NA conventional camera behind the same objective. Why not estimate the field-dependent wavefront from the views and deconvolve the NA 0.75 image, instead of settling for the NA 0.1 resolution of one view? Is "without a PSF" a requirement users have, or a criterion that puts the closest competitors outside your gap?
- **Variants:**
  - audience (R-audience-24): Add the missing resolution row to your requirements table: AO restores NA 0.75 and deconvolution keeps the full-NA band where the OTF stays above noise; for what aberration strength does your method give the better image? Did you try a simple blind deconvolution of your conventional images?
  - seed (R-seed-05): Each view resolves 2.58 µm against 2 µm beads, $N$ times coarser than the objective; why accept that?
- **Trigger:** Section 6.2 (06_discussion_and_conclusions.tex): "Its resolution is that of a view, $N$ times coarser than the diffraction limit of the full objective, since averaging recovers no lost spatial frequencies"; Chapter 2 opening: "none of the methods corrects a spatially varying aberration from a single exposure without a PSF, a corrector or scanning"; Section 3.6: "so each view resolves 2.58~$\mu$m laterally".
- **Why it bites:** It names an established alternative that keeps the full NA, needs no corrector and no scanning, and fits the bench as it is. If the author cannot say why it was not done, the "without a PSF" criterion looks chosen to exclude it, and the resolution cost of Section 6.2 looks unnecessary.
- **Short answer:** It is a valid alternative and the thesis does not test it, so I can't claim my approach gives the better image. I chose not to model a PSF: a deconvolution needs the PSF at every point of the field, and the views give only one mean slope per segment at each field point, about 96 numbers, with the phase inside each segment lost; Chapter 2 cites how errors in the PSF and noise limit deconvolution. My bench would also need a simultaneous full-NA image, and the conventional capture here is taken separately. "Without a PSF" is a design choice, not a user requirement, and I concede that it also keeps the closest snapshot competitors outside the gap.
- **Full answer:** What the alternative would need.
  - A field-dependent pupil phase: from the views one gets one mean slope per segment at each field point, two numbers for each of about 48 off-centre views (C-009). That fixes the wavefront only to low order; the phase inside each segment and any piston between segments are not measured (C-005). Chung et al. estimate a sub-aperture kernel per tile from many aperture-scanned images, then deconvolve (Chung note).
  - A full-NA image of the same instant: the conventional path is switched in by a flip mirror and captured "one after the other, not at the same time" (Appendix C.1), so it would need a beam splitter or an unchanged sample.
  - A deconvolution robust to PSF error and noise: Section 2.1 records that any PSF error appears as artifacts and that the inversion amplifies noise, and Section 2.2 cites Liu et al. on aberration pushing parts of the OTF below the noise floor.

  What the thesis method gives instead. No PSF and no inversion, so no artifact from a wrong PSF, at the price of the view's resolution (Section 6.2). At $N=7$ that is 2.58 µm optically, and about 4 µm with our pixels (Appendix B.1, Q-025), against 2 µm beads.

  The trade. Strong field-varying aberration makes a PSF model hard to estimate and invert; then the view's resolution may be the better result. Weak aberration, or one that a few Zernike terms describe, favours deconvolution of the full-NA image. Where the crossover lies was not studied, and no simple blind deconvolution of the conventional images is reported (a script for one sits in the data archive with no recorded result, so I would not cite it).

  On the gap. Chapter 2's sentence excludes methods with a PSF model. That puts out of scope the deconvolution-from-wavefront-sensing family and the snapshot light-field methods with digital AO, such as Lu et al.'s virtual-scanning LFM (2023), which reconstructs from one exposure with DAO inside a PSF-based tomography and a network trained on scanned data (Lu et al. 2023, local PDF, pp. 736, 740). I would say plainly that the criterion is mine.
- **Evidence:**
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.2 (resolution of a view; no PSF).
  - overleaf/main/02_literature_review.tex: opening (gap sentence), Section 2.1 (PSF errors appear as artifacts; ill-posed inversion; a PSF for every region), Section 2.2 (Liu et al., OTF below the noise floor), Section 2.3 (Chung et al., shape change).
  - overleaf/main/03_light_field_microscope.tex: Section 3.6 ("each view resolves 2.58 µm").
  - overleaf/main/d_system_details.tex: Appendix C.1, Conventional-image path (flip mirror; captures one after the other).
  - overleaf/main/b_derivations.tex: Appendix B.1, Undersampling.
  - literature/notes/chung-2019-cacao-fb.md (aperture scanning, tiles, deconvolution).
  - literature/lu 2023 Virtual-scanning light-field microscopy for robust snapshot high-resolution volumetric imaging.pdf (p. 736: Vs-Net trained on sLFM data, PSFs imposed as a physical prior, multi-site DAO kept; p. 740: DAO within the reconstruction).
  - research-context/database-inventory-notes.md (archive root `blind_deconvolution.m`, "Ad hoc ThorCam/microscope blind deconvolution experiment"; no result recorded).
  - supporting-material/defense/concepts.md: C-005, C-009.
- **Concede or defend:** Concede that deconvolution of a full-NA image is a valid, untested alternative, that the thesis cannot say which gives the better image, and that "without a PSF" is the author's criterion, which also excludes VsLFM-type snapshot methods. Defend the choice for strong, field-varying aberration: no PSF to estimate, nothing to invert, one capture, no separate full-NA image needed.
- **Traps:**
  - Do not say deconvolution "cannot" work here; it was not tried.
  - Do not cite the archive's blind-deconvolution script as evidence of anything.
  - Do not describe the conventional and light-field captures as simultaneous.
  - Do not claim that the views determine the full wavefront.
- **Follow-ups:**
  - Could you combine the two, using your shifts to seed a deconvolution? Yes in principle; the global and local fields are saved per run and give the tilt part of the pupil phase per field point. Not done.
  - Why should a user accept a resolution of 2.58 to 4 µm? When the aberration varies too fast for a PSF to be estimated, a sharp image at that resolution beats a blurred one at full NA; that is an argument, not a measurement.
- **Status:** needs-author-evidence
- **Tasks:** T-001, T-009
- **Concepts:** C-005, C-009
- **Text note:** Chapter 2's gap sentence makes "without a PSF" a criterion without saying why a user would want it; Section 6.2 gives the reason (no wrong-PSF artifacts) but four chapters later. Information only.
- **Readiness:** not yet

### Q-014: Why is there no quantitative evaluation?

- **Tier:** A
- **Kind:** weakness
- **Seats:** vision, evaluation, audience
- **Question:** The evaluation is visual plus two line profiles, each normalized to its own maximum, on beads you chose. For a registration method the standard test is synthetic: render views, apply a known field-varying displacement, and report the error of the recovered field and image. And the beads are near-point sources of known size, so a statistic over every bead of a field (FWHM, peak intensity, peak-to-background) for the conventional image, $G$ and $I_{rect}$ is cheap. Why is neither in the thesis?
- **Variants:**
  - evaluation (R-evaluation-04): Why does Chapter 5 report no per-bead width or peak-to-background statistic over all beads? With $2p\approx4$ µm, what FWHM do you expect in $I_{rect}$, and how close do the spots come?
  - evaluation (R-evaluation-21): Section 4.2 lists the assumptions; why is there no simulation of a known scene through known, field-varying aberrations that maps where each assumption fails, so a user could tell in advance whether a sample is in the regime where the method helps?
  - audience (R-audience-20): Figure 5.1 alone shows well over a hundred beads, yet the quantitative evidence is one hand-picked profile per figure; why not a distribution of FWHM, peak intensity or encircled energy?
- **Trigger:** Abstract (front/abstract.tex): "In all four scenes, the reconstruction turned the field-varying blur of the conventional image into compact spots."; Figure 5.1 caption (PDF p. 32): "each profile normalized to its own maximum"; Section 4.2: "both stages assume that corresponding structure is visible in enough views".
- **Why it bites:** It is the most obvious gap for a registration method: no synthetic test with known displacements, and no statistic over the hundreds of near-point sources the scenes already contain. The two profiles are each normalized to their own maximum and picked by the author, so they show a pattern, not a rate.
- **Short answer:** Because I decided to judge the results visually, and I concede that is the thesis's main weakness as evidence. The four scenes show the pattern, and two line profiles put numbers on one bead pair each; they are not statistics. A per-bead width and peak-to-background over a whole field is cheap and needs no ground truth, and I would do that first. A synthetic test with known field-varying displacements would test the registration itself. For the width: with our pixels I expect, as a rough estimate, spots no narrower than about 2 px, about 4 µm ($2p$ is a two-point resolution, not a spot FWHM), and I did not measure them.
- **Full answer:** What the thesis has. Visual comparison of conventional image, $G$ and $I_{\mathrm{rect}}$ in four scenes, and two line profiles each normalized to its own maximum: under gel the dip between two beads goes from 0.72 (conventional) to 0.60 ($G$) to 0.45 ($I_{\mathrm{rect}}$); in tissue from no dip to 0.74 to 0.58 (Sections 5.2, 5.3). That results are judged visually and that there is no evaluation protocol was an explicit decision (`planning/open-questions.md`, 2026-11-25).

  What a per-bead statistic would give. 2 µm beads are near-point sources at the view's resolution, so over all the beads of one field (Figure 5.1 shows well over a hundred), FWHM along two axes, peak, and peak-to-halo for the conventional image, the central view, $G$ and $I_{\mathrm{rect}}$, with counts of beads that became more compact, split, merged or vanished from $G$ to $I_{\mathrm{rect}}$, would replace the chosen profile by a distribution (T-006). It needs no ground truth.

  What width to expect. Appendix B.1: at $\alpha\approx1.29$ the pixel limits the resolution to about $2p\approx4~\mu$m, not the optical 2.58 µm. As a rough estimate, a 2 µm bead convolved with that blur would not come out narrower than about 2 px ($2p$ is a two-point resolution, not a spot FWHM); the measured FWHM in $I_{\mathrm{rect}}$ is unknown (Q-025).

  The synthetic test. Rendered views with a known displacement field that varies across the field, reconstructed, and the error of the recovered fields and image reported; the shift model itself would then be tested where its assumptions hold, and a second set with within-segment residuals (Q-009) would map where they fail. Section 4.2 lists the assumptions such a test would probe: a flat scene, corresponding structure visible in enough views, shifts within the search bounds, and a suitable central reference.
- **Evidence:**
  - overleaf/main/05_results.tex: Sections 5.2, 5.3 (line-profile dips); Figure 5.1 caption ("each profile normalized to its own maximum").
  - overleaf/front/abstract.tex ("In all four scenes …").
  - overleaf/main/04_image_reconstruction.tex: Section 4.2 (assumptions).
  - overleaf/main/b_derivations.tex: Appendix B.1, Undersampling ($2p\approx4~\mu$m).
  - planning/open-questions.md: evaluation-metrics row (visual judgment, no protocol; author 2026-11-25).
  - planning/claim-tracker.md: row on the four trios (supported visually; profile values).
  - supporting-material/defense/concepts.md: C-011.
- **Concede or defend:** Concede that the evaluation is visual, on chosen fields, with two normalized profiles and no per-bead statistic or synthetic test, and that this limits every claim of improvement to "in these scenes, by eye". Defend that the pattern is consistent across four scenes and two sample types, and that the cheap statistic can be added without new data.
- **Traps:**
  - Do not quote an FWHM, resolution or bead count for $I_{\mathrm{rect}}$.
  - Do not present the profile dips as resolution measurements; they are one pair each, normalized per curve.
  - Do not say there was no time; say it was a decision you now see as a gap, if that is true.
- **Follow-ups:**
  - Would encircled energy be better than FWHM? For beads with a halo (tissue), yes: it measures how much light the core holds, which FWHM ignores.
  - Is a normalized profile misleading? It hides absolute peak height; $I_{\mathrm{rect}}$ is a mean of re-indexed pixels, so its peak can rise only by gathering light, which the per-bead peak would show.
- **Status:** needs-author-evidence
- **Tasks:** T-006
- **Concepts:** C-011
- **Text note:** Chapter 5 does not say that the evaluation is visual by design; a reader learns it only from the absence of numbers. One sentence in the imaging-setup preface would state it. Information only.
- **Readiness:** not yet

### Q-015: Is the conventional image a fair baseline?

- **Tier:** A
- **Kind:** weakness
- **Seats:** optics, microscopy, vision, evaluation
- **Question:** The conventional image goes through a different achromat to a different camera, at a different moment from the light-field capture, with a depth of field of about half a micrometer against more than twenty micrometers per view, and is then downsampled and registered to the reconstruction. How did you make the two paths parfocal and choose the focus of the conventional image, how was it registered and downsampled, and how sure are you that part of its coma-like blur is not plain defocus, drift between the captures, or the registration itself?
- **Variants:**
  - optics (R-optics-09): Was its focus the best for every region of the field? Since global alignment generalizes refocusing, would a conventional focal stack, with the best plane chosen per region, have matched $G$ under the gel?
  - microscopy (R-microscopy-09): Different cameras, exposures (680 µs against 0.8 ms in Figure 5.1, 24 ms against 120 ms in Figure 5.3), display windows and per-profile normalization: which differences survive once both images are in photoelectrons on one scale?
  - vision (R-vision-20): How was the registration done, and could its error or the downsampling kernel widen the conventional beads? How wide should an unaberrated 2 µm bead be there and in one view?
  - evaluation (R-evaluation-15): Was it focused independently for the sharpest image, and how was it registered? Under a curved drop the best focus moves across the field.
- **Trigger:** Appendix C.1, Conventional-image path (d_system_details.tex): "the conventional image and the light-field image are taken one after the other, not at the same time"; Figure 5.1 caption (PDF p. 32): "the conventional image, downsampled and registered to the reconstruction"; Table C.2 (tab:acquisitions, PDF p. 55).
- **Why it bites:** The conventional image is the only full-NA reference, and every "before" in Chapter 5 is that image. It comes from a different path, at a different time, with a depth of field fifty times smaller, and is resampled to the reconstruction. If part of its blur is focus, drift or resampling, the improvement is overstated.
- **Short answer:** It is the image a user of the same microscope would otherwise record, but it is not a controlled baseline, and I concede the differences. It goes through a 300 mm achromat to another camera, taken before or after the light-field capture, and its depth of field is about 0.46 µm against more than 20 µm per view, so focus errors and field curvature under a curved drop blur it more than the views. It was downsampled about ninefold with a Gaussian prefilter of about 1 µm, so the resampling does not widen 2 µm beads much, and registered to $G$ with a rotation, translation and scale. How it was focused I have not written down; I should.
- **Full answer:** The path and timing. A flip mirror sends the light through a 300 mm achromat to a CS2100M camera; "the conventional image and the light-field image are taken one after the other" (Appendix C.1). Exposures differ: 680 µs against 0.8 ms and 2.8 ms under gel, 24 ms against 120 ms and 50 ms in tissue (Table C.2). How it was focused and how much time passed is not recorded (T-005).

  Focus. Its depth of field is about 0.46 µm against about 22.4 µm per view at ideal fill, 25.8 µm in our instrument (Section 3.3; Appendix B.2 table). Under a curved drop the best focus can move across the field, and one conventional focus plane cannot follow it; the views tolerate it. So part of the conventional blur may be defocus. Because global alignment includes refocusing (Section 4.1), a focal stack with the best plane per region might come closer to $G$ under gel; that was not tried.

  Registration and resampling (figure pipeline, not in the thesis text). The conventional image is prefiltered with a Gaussian of $\sigma=1/(2\times\text{factor})$ and resampled bilinearly by a factor of about 0.113 in all four figures, about one ninth; one conventional pixel is then about 0.23 µm in object space and the prefilter about 4.4 conventional pixels, about 1.0 µm (derived from the recipes and $p\approx1.99~\mu$m). It is then rotated and translated onto $G$ by a normalized cross-correlation search (rotation range −2° to 2° in 0.25° steps). All four selected recipes saved a rotation of −2°, the end of that range, so the best rotation may lie outside it (T-005). Registration error shifts the conventional image as a whole; it does not widen a bead.

  Display. Each image has its own display window (Table C.3) and each profile is normalized to its own maximum, so brightness is not compared; shape and spacing are.

  What would be fairer. The central view and the unaligned mean, which share the capture (T-001); a conventional focal stack; or both images in photoelectrons on one scale.
- **Evidence:**
  - overleaf/main/d_system_details.tex: Appendix C.1, Conventional-image path (flip mirror, 300 mm achromat, CS2100M; "taken one after the other"); Table C.2 (exposures); Table C.3 (display windows).
  - overleaf/main/03_light_field_microscope.tex: Section 3.3 (0.46 µm and 22.4 µm).
  - overleaf/main/b_derivations.tex: Appendix B.2 table (25.8 µm, our instrument), Appendix B.1 ($p\approx1.99~\mu$m).
  - overleaf/main/05_results.tex: Figure 5.1 caption ("downsampled and registered to the reconstruction"; profiles normalized).
  - overleaf/main/04_image_reconstruction.tex: Section 4.1 (refocusing).
  - candidate-outputs/figures-source/17_6_dense6_eyedrop/selected/metadata/trio-recipe.json, candidate-outputs/figures-source/17_6_dense7_eyedrop/selected/metadata/trio-recipe.json, candidate-outputs/figures-source/2_7_sparse_chicken/selected/metadata/trio-recipe.json, candidate-outputs/figures-source/13_7_dense_chicken/selected/metadata/trio-recipe.json (downsample factors 0.1127–0.1135; anti-alias formula; bilinear; `thorcamRotationDegrees` −2).
  - scripts/figure-preparation/README.md (rotation search −2° to 2° in 0.25° steps with normxcorr2; Gaussian prefilter $\sigma=1/\text{downsampleFactor}/2$; registration reference the global average).
  - supporting-material/defense/concepts.md: C-006, C-008.
- **Concede or defend:** Concede that the conventional image differs in path, time, exposure and depth of field, that its focus choice is unrecorded, and that some of its blur may be defocus. Defend it as the realistic alternative a user would record, and the resampling as too mild (about 1 µm) to explain the blur.
- **Traps:**
  - Do not claim the two paths are parfocal or the captures simultaneous.
  - Do not claim the conventional image was focused per region or optimally.
  - Do not cite the thesis for the registration method; it is in the figure pipeline only.
- **Follow-ups:**
  - How wide should an unaberrated bead be in the conventional image after resampling? At NA 0.75 the optical blur is well below the 2 µm bead, so its width is set by the bead, the 1 µm prefilter and the 1.99 µm pixels: one to two pixels (estimate, not measured).
  - Did registration use the sharpest structures? It used the global average as reference (README); point pairs were used for the validation image.
- **Status:** needs-author-evidence
- **Tasks:** T-001, T-005
- **Concepts:** C-006, C-008
- **Text note:** The thesis says only "downsampled and registered"; the resampling factor, prefilter and registration method are in the figure pipeline and the recipes, not in Appendix C. Information only.
- **Readiness:** not yet

### Q-016: How were the fields chosen, and where does the method fail?

- **Tier:** A
- **Kind:** weakness
- **Seats:** vision, evaluation
- **Question:** How many samples, fields and captures did you acquire in total, how did you choose the four fields and the insets shown, and were there captures in which the reconstruction did not help or made the image worse? In the fields shown, what fraction of the beads became more compact from $G$ to $I_{rect}$, and what fraction got worse, split or vanished?
- **Variants:**
  - vision (R-vision-24): You show four scenes and no failure; show a case where the local stage makes the image worse than $G$. Can the method detect failure from the data alone, for example with a per-pixel confidence map from the score $J$?
- **Trigger:** Section 5.3 (05_results.tex): "We show one field from each sample."; Section 5.2: "We show two fields near the edge of the drop."; Section 6.1: "Thus, both stages improved both sample types".
- **Why it bites:** Four scenes and no failure case invite the suspicion of selection. The repository holds many more captures, and the curation notes record scenes in which the local stage did not help. The examiner may also ask for a failure detector, which the thesis does not have.
- **Short answer:** I chose the four fields from a larger set of captures, by eye, and I concede the thesis does not say so or show a failure. In other captures the local stage sometimes changed little or nothing over global alignment, and rough checks on two tissue captures scored it slightly less sharp than the global result. Within the fields shown I did not count how many beads improved, split or vanished; a per-bead count is the right answer and is cheap. The method has no failure detector: the score $J$ is rescaled at each pixel, so it is not a confidence. The spread of the views after alignment, which every run records, could serve as one.
- **Full answer:** What the thesis says. "We show two fields near the edge of the drop" (Section 5.2), "We show one field from each sample" (Section 5.3); the selection rule is not stated. The provenance records say the author selected each scene for the thesis on 2026-11-26.

  What exists. The archive holds many captures: for example a 10 June sweep over seven dense eyedrop datasets, sweeps over ten dense chicken datasets on 21 to 24 June, a 20 April sweep over 13 datasets, and July chicken folders with validation runs (`research-context/datasets-and-runs-broad.md`). The total of samples, fields and captures reconstructed is for the author to state (T-005).

  Where it did not help. The chicken curation note (a candidate note; rough checks on embedded presentation panels, not output metrics) records: for `12_7_26` sparse1, local not visibly better than global, edge sharpness about −3.4% against global; for `15_7_26` dense2, support about −10.9% but sharpness about −1.6%, "local may be suppressing support without improving bead definition"; for `15_7_26` dense3, global and local nearly identical. For the Figure 5.3 capture itself (`2_7_26` sparse) it records sharpness about +8.6% but bright support about +41.8%, possibly a stronger halo, and advises framing it as separation rather than compactness (`research-context/experiment-summaries/chicken-result-aggregation.md`). So the record does contain mildly unfavourable cases, though none in which the image is clearly broken; failures were not looked for systematically. A backup slide of one such case is T-012. Appendix A.2 says what can go wrong: the warp can change the shape and spacing of features, and $\beta>1$ can sacrifice dim features.

  Failure detection. $J$ has the denominator $D+0.1M$ (Eq. A.5), and the implementation then rescales it separately to 0–1 over the candidate shifts at each pixel (method note §5.4), so it is not comparable across pixels (C-013) and is not a confidence. Each run records the cross-view standard deviation after rectification (method note §10.2); views that still disagree after alignment are a sign that the shift model failed there. It was not analysed.
- **Evidence:**
  - overleaf/main/05_results.tex: Section 5.2 ("We show two fields near the edge of the drop"), Section 5.3 ("We show one field from each sample").
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.1 ("both stages improved both sample types").
  - research-context/result-provenance/fig_trio_eyedrop_dense6.yaml (and the three other trio records): author selection on 2026-11-26.
  - research-context/datasets-and-runs-broad.md (10 June eyedrop sweep over seven datasets; 21 to 24 June sweeps over ten chicken datasets; 20 April sweep over 13 datasets; July folders).
  - research-context/experiment-summaries/chicken-result-aggregation.md (candidate note, rough embedded-panel checks): rows `12_7_26\ppt\beads_2um_sparse1_chicken_47kus` (not visibly better; sharpness about −3.4%), `15_7_26\ppt\beads_2um_dense2_chicken_38kus` (sharpness about −1.6%), `15_7_26\ppt\beads_2um_dense3_chicken_24kus` (nearly identical), `2_7_26\ppt\beads_2um_sparse_chicken_24kus` (bright support about +41.8%; frame as separation).
  - overleaf/main/a_reconstruction_method.tex: Appendix A.2 (shape and spacing; $\beta$; floor).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §5.4 (score not comparable across pixels), §10.2 (cross-view standard deviation recorded).
  - supporting-material/defense/concepts.md: C-013.
- **Concede or defend:** Concede that the four fields were chosen by the author from many captures, that the selection rule and the failures are not in the thesis, and that no per-bead count exists. Concede that the curation record holds scenes where the local stage did not help or scored slightly worse, and one note that it may strengthen the halo in the Figure 5.3 capture. Defend that these are rough, candidate observations of small effects, and that the method's claim is limited to the scenes shown.
- **Traps:**
  - Do not say every capture improved, or quote a success rate.
  - Do not offer $J$ as a confidence map.
  - Do not quote counts of captures from memory; give the archive examples or the author's own count.
- **Follow-ups:**
  - Show a case where the local stage made it worse. Show the backup slide if made (T-012): `12_7_26` sparse1, where the local result is not visibly better and scores slightly less sharp in a rough check. Otherwise name it and say failures were not searched for systematically.
  - Why fields near the drop's edge? There the conventional blur changes most across the field (Section 5.2), which is the case the method targets; that is also a selection.
- **Status:** needs-author-evidence
- **Tasks:** T-005, T-006, T-012
- **Concepts:** C-013
- **Text note:** `planning/claim-tracker.md` (the row on the four trios) says the scenes were chosen by eye, "which Chapter 5 states", but Chapter 5 states only how many fields are shown, not how they were chosen. Either the tracker or Chapter 5 should change. Information only.
- **Readiness:** not yet

### Q-017: What remains different from Wu et al.'s digital adaptive optics?

- **Tier:** A
- **Kind:** prior-art
- **Seats:** prior-art
- **Question:** Wu et al. [33] already estimate the aberration from disparities between angular images and shift the images back, which is your core idea, and the same group's later meta-imaging sensor (Nature, 2022) corrects spatially non-uniform aberrations over large fields in the same way. If you strip their scanning and their deconvolution, what remains that is different from your method? Did you look for an unscanned, snapshot variant of their DAO, and what does the reader gain by dropping a step that recovers resolution you then lack?
- **Variants:** none
- **Trigger:** Section 2.3 (02_literature_review.tex): "They estimated the aberration from the disparities between angular images and shifted the images back. However, their microscope takes several exposures per volume, and the correction runs inside an iterative, tiled 3D reconstruction that relies on a PSF model".
- **Why it bites:** Wu et al. measure disparities between angular images and shift them back, which is the thesis's core, and their 2022 sensor handles spatially varying aberration over large fields. If the remaining difference is only "no scanning, no deconvolution", the examiner can say the thesis removed the steps that buy resolution and called the result new.
- **Short answer:** The core, measuring view disparities and shifting the views back, is theirs, and I say so in Chapter 2. What remains different is narrow: a Fourier light-field microscope with one exposure, no scanning; correction per pixel rather than per block; and no PSF, no deconvolution, no training. Their 2022 meta-imaging sensor scans an image-plane array, corrects block by block, and deconvolves with estimated PSFs. The closest snapshot variant I know is the same group's virtual-scanning LFM (2023): one exposure, but a network trained on scanned data and a PSF-based reconstruction. It is not in Chapter 2, and it should be. Dropping deconvolution costs resolution; what it buys is no PSF model to get wrong and a far simpler pipeline.
- **Full answer:** DAOSLIMIT (Wu et al. 2021, Cell). A scanning light-field microscope; aberration estimated from disparities between angular images; correction inside an iterative, tiled 3D reconstruction with a PSF model (Section 2.3; Wu 2021 note). The shift-estimation details are in the online STAR Methods, which I have not read (T-010).

  Meta-imaging sensor (Wu et al. 2022, Nature). A microlens array at the image plane on the sensor, vibrated by a piezo (5×5 scanning in most experiments; 1×1, the plain light-field camera, only for comparison). Aberration estimated from the relative lateral shifts of the same structure across views (p. 63), the field cut into blocks with a uniform aberration per block, Zernike phase estimated iteratively and applied in a wave-optics deconvolution; system aberration by a smooth non-rigid registration (Methods). It is a photography and telescope sensor, not a microscope.

  VsLFM (Lu et al. 2023, Nat. Methods). One exposure, no physical scanning: a network trained on 3×3 scanned acquisitions as ground truth fills in the views, then iterative tomography with DAO and PSFs as a physical prior (pp. 736, 740). Of the gap's four tests it meets three (single exposure, no corrector, spatially varying) and fails one (a PSF). It is listed in my bibliography candidates and reading plan but not cited.

  What remains different.
  - Snapshot without training: the views are used as captured.
  - Per-pixel displacement with window pooling, against per-block uniform aberration (C-013).
  - No PSF and no inversion: align and average, 2D (Section 6.2).
  - The Fourier configuration, where each view is a whole small-aperture image (Section 3.2).
  Cost: the view's resolution, 2.58 µm optically and about 4 µm with our pixels, not the full-NA band the deconvolution recovers. Gain: nothing to model or invert, so no PSF-mismatch artifacts, and one capture.
- **Evidence:**
  - overleaf/main/02_literature_review.tex: Section 2.3 (Wu et al.: disparities, several exposures, iterative tiled 3D reconstruction with a PSF model).
  - literature/notes/wu-2021-digital-adaptive-optics-daoslimit.md (scanning; tiled; STAR Methods unread).
  - literature/wu lu 2022 An integrated imaging sensor for aberration-corrected 3D photography.pdf (p. 63: shifts across views; Methods: blocks with uniform aberration, scanning periods, wave-optics DAO, non-rigid system registration).
  - literature/lu 2023 Virtual-scanning light-field microscopy for robust snapshot high-resolution volumetric imaging.pdf (p. 736: Vs-Net trained on sLFM, PSFs as physical prior, multi-site DAO; p. 740).
  - planning/reference-reading-plan.md: item 6, gap-claim check (Lu 2023 unchecked).
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.2.
  - supporting-material/defense/concepts.md: C-005, C-009, C-013.
- **Concede or defend:** Concede that the core idea is Wu et al.'s, that the novelty is the combination (snapshot FLFM, per pixel, no PSF, no training), and that VsLFM, a snapshot method with DAO, is missing from Chapter 2. Defend the combination as a different point in the trade: simpler, with no model, at lower resolution.
- **Traps:**
  - Do not say Wu et al. cannot handle spatially varying aberration; the 2022 sensor does, block by block.
  - Do not describe DAOSLIMIT's shift estimator in detail; its Methods are unread.
  - Do not claim the thesis is the first snapshot method with digital AO; VsLFM is one.
- **Follow-ups:**
  - Why not add their deconvolution after your alignment? It would need a PSF per region; possible, not done, and it would reintroduce the model the thesis avoids (Q-013).
  - Is per-pixel better than per-block? Not shown; it follows variation finer than a block at the cost of no smoothness constraint (Q-001).
- **Status:** answerable
- **Tasks:** T-010
- **Concepts:** C-005, C-009
- **Text note:** Chapter 2 does not cite the 2022 meta-imaging sensor or the 2023 VsLFM paper, both of which meet part of the gap sentence; VsLFM meets all of it except "without a PSF". Information only.
- **Readiness:** not yet

### Q-025: Is the resolution 2.58 µm or 4 µm, and was it measured?

- **Tier:** A
- **Kind:** weakness
- **Seats:** optics, microscopy, audience
- **Question:** You quote a lateral resolution of 2.58 µm, but your own Appendix B.1 says that at $\alpha\approx1.3$ the pixel, not the optics, sets the limit at about $2p\approx4$ µm, twice the bead diameter. Which number do the reconstructions actually achieve, did you measure it on any bead, for example as the FWHM of isolated beads across the field, and why did you choose to undersample?
- **Variants:**
  - optics (R-optics-17): Explain aliasing for an incoherent image sampled at $\alpha\approx1.3$; the 49 views sit at different sub-pixel offsets, so could sub-pixel shift-and-add have recovered the optical 2.58 µm instead of the pixel-limited 4 µm?
  - microscopy (R-microscopy-10): Why undersample, and what is the measured resolution of $I_{rect}$? What blur does whole-pixel quantization add after averaging 49 views?
- **Trigger:** Section 3.6 (03_light_field_microscope.tex): "so each view resolves 2.58~$\mu$m laterally"; Appendix B.1, Undersampling (b_derivations.tex): "If $\alpha<2$ the pixel, not the optics, limits the lateral resolution, which becomes about $2p$ instead of $\Delta x_{LF}$". The talk no longer quotes a resolution (since 2026-12-22); the notes of slide 18a point here if asked.
- **Why it bites:** The thesis quotes two resolutions for the same view, and the body quotes the better one. An optics examiner will read Appendix B.1 and ask which one the images reach; the answer is that neither was measured, and the body's sentence overstates it.
- **Short answer:** The optics of a view give 2.58 µm; our pixels limit what we record to about $2p$, about 4 µm, twice the bead diameter. Section 3.6 quotes 2.58 µm as if the view achieved it, and that overstates it; the sampled resolution is about 4 µm, as Appendix B.1 says. I did not measure either on the beads. The undersampling was not the design target: the design aimed at $\alpha\approx1.9$ for a 550 µm field, and the stock 55 mm lenslets fill only two thirds of each view's cell, so sampling fell to about 1.3, still inside the 1 to 2 range the design accepts (Appendix C.2). Sub-pixel alignment could in principle recover some of the gap; it is implemented but not used.
- **Full answer:** The two numbers. Optics: $\Delta x_{LF}=\lambda/(2NA_{view})$, 2.58 µm with 7.5 lenslets across the pupil (Section 3.6; Appendix B.2 table). Sampling: one pixel covers $p\approx1.99~\mu$m, so $\alpha=\Delta x_{LF}/p\approx1.29$; below Nyquist ($\alpha\ge2$) "the pixel, not the optics, limits the lateral resolution, which becomes about $2p$", about 4 µm, $2/\alpha\approx1.55$ times coarser (Appendix B.1). On 2026-11-25 I decided to keep the optical value in the body and the pixel limit in the appendix (`planning/writing-log.md`), but Section 3.6 then reads as if 2.58 µm were achieved; that is error E-001 in this dossier.

  Why undersample. The design accepts $1\le\alpha\le2$ (Section 3.4; Appendix B.1) and its table aimed near the top of that range, $\alpha\approx1.9$, for a 550 µm field (Table C.1, Appendix C.3). The stock array at a 3 mm pitch has a measured 55 mm focal length, so the field fills about two thirds of each view's cell and the sampling drops from about 1.9 to about 1.3 (Appendix C.2). So 1.29 is a consequence of the stock part, not a choice; what I defend is the 1 to 2 target range, which trades sampling for field (Eq. 3.6). The camera was not the binding constraint: at this field and camera the sampling bound is about 2.9 (Appendix B.1), and the lenslet focal length may go up to about 82 mm before the views overlap (Appendix C.2). A longer-focal-length array or a larger camera relay could have sampled near Nyquist at the same field; since $\alpha$ scales with $f_{MLA}$, an 82 mm array would give about $1.29\times82/55\approx1.9$ (derived).

  What the reconstruction can reach. Averaging recovers no frequencies beyond a view's (Section 6.2). Integer shifts ($q=1$) leave each view up to half a pixel, about 1.0 µm per axis, from its true alignment, which widens the averaged spot a little further (derived). The 49 views sit at different sub-pixel offsets, so sub-pixel alignment ($q>1$, implemented but unused, Appendix A.2) followed by averaging on a finer grid could in principle recover detail between $2p$ and 2.58 µm, since the pixel aperture still passes frequencies up to the optical cutoff (reasoning, not tested). It cannot go below 2.58 µm.

  Measurement. No FWHM of isolated beads was measured in any image (T-006). 2 µm beads are not much smaller than either number, so their measured width would be a bead convolved with the system blur.
- **Evidence:**
  - overleaf/main/03_light_field_microscope.tex: Section 3.6 ("so each view resolves 2.58~$\mu$m laterally"; $\alpha\approx1.3$; 550 µm per view); Eq. 3.6 (`eq:fov-pixels`).
  - overleaf/main/b_derivations.tex: Appendix B.1 ($p\approx1.99~\mu$m, $\alpha\approx1.29$, $\kappa\approx\eta\approx0.67$, bound about 2.9, target range $1\le\alpha\le2$, Undersampling paragraph: $2p\approx4~\mu$m); Appendix B.2 table (2.58 µm).
  - overleaf/main/d_system_details.tex: Appendix C.2, Lenslet focal length (cap about 82 mm, Eq. `eq:app-fmla-cap`; stock 55 mm array, field fills about two thirds of each cell, "the sampling drops from about 1.9 to about 1.3"); Appendix C.3, Table C.1 (sampling target 1.9 "near the top of $1\le\alpha\le2$"; 550 µm; result 1.29).
  - overleaf/main/a_reconstruction_method.tex: Appendix A.2 ($q>1$ available, not used).
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.2.
  - planning/writing-log.md: 2026-11-25 row (pixel-limited value kept in Appendix B; optical value in the body).
  - supporting-material/defense/errors-found.md: E-001.
  - supporting-material/defense/concepts.md: C-011.
- **Concede or defend:** Concede plainly that the body's 2.58 µm is the optical figure, that the recorded views are pixel-limited to about 4 µm, and that neither was measured. Defend the design's $1\le\alpha\le2$ target range as a trade of sampling for field; do not defend 1.29 itself as a choice, since it follows from the stock 55 mm lenslets (Appendix C.2).
- **Traps:**
  - Do not say the reconstruction resolves 2 µm beads individually at 2.58 µm.
  - Do not say sub-pixel alignment would beat 2.58 µm.
  - Do not defend Section 3.6's sentence as correct; own E-001.
- **Follow-ups:**
  - Why not sample at Nyquist? The camera was not the limit: the bound at this field and camera is about 2.9 (Appendix B.1). A lenslet array of longer focal length (up to about 82 mm, Appendix C.2) or a larger camera relay would have raised $\alpha$ at the same field; the stock 55 mm array was what was used.
  - Does undersampling cause aliasing artifacts in $I_{\mathrm{rect}}$? Frequencies between the pixel Nyquist and the optical cutoff fold back in each view; averaging views at different offsets partly averages them out. Not examined.
- **Status:** answerable
- **Tasks:** T-006
- **Concepts:** C-011
- **Text note:** E-001: Section 3.6 (03_light_field_microscope.tex) says each view "resolves 2.58 µm"; with $\alpha\approx1.3$ the sampled resolution is about $2p\approx4~\mu$m (Appendix B.1). Suggested fix in `errors-found.md`.
- **Readiness:** not yet

### Q-064: Is Appendix D circular, since the validation image is registered to the reconstruction?

- **Tier:** A
- **Kind:** weakness
- **Seats:** seed
- **Question:** Appendix D says the validation image is scaled, rotated and shifted "until its beads line up with those of the reconstruction", and for Figure D.1 you refined its scale by 4.5% to best match $I_{\mathrm{rect}}$. If the reference is fitted to the result, what is left of the comparison?
- **Variants:** none
- **Trigger:** Appendix D, third paragraph (e_validation_comparison.tex): "we scale, rotate and shift it onto the pixel grid of the reconstruction until its beads line up with those of the reconstruction"; Figure D.1 caption: "registered to the reconstruction".
- **Why it bites:** A reference tuned to the output cannot confirm the output. If the author cannot say which image each registration step used and what a global fit can and cannot hide, the whole appendix reads as self-confirming.
- **Short answer:** The registration is one global transform per figure: a scale, a rotation and a shift for the whole field. The trio pipeline fits it to $G$, not to $I_{\mathrm{rect}}$: scale from matching bead pairs, rotation and shift by correlation with $G$. Only for Figure D.1 did I refine the scale by 4.5% and the shift by half a pixel against $I_{\mathrm{rect}}$, because that scene's downsample factor was 0.0734 against about 0.077 in the other three; their ratio, about 1.049, gives nearly the same correction without looking at $I_{\mathrm{rect}}$. A global transform cannot add a bead, remove one or rearrange beads inside an inset, so the counts and local arrangements are not fitted. What it can hide is a uniform scale, rotation or offset of $I_{\mathrm{rect}}$, and Appendix D says nothing about those.
- **Full answer:** The trio registration (all four figures). The capture is oriented ($-90^\circ$ in the recipes), then downsampled by a factor estimated from matching bead pairs: 0.0734 (Figure D.1), 0.0771 (D.2), 0.0768 (D.3), 0.0773 (D.4). It is then rotated by the angle, from $-2^\circ$ to $2^\circ$ in steps of $0.25^\circ$, that best correlates with $G$, and shifted to the peak of the normalized cross-correlation with $G$ (`+triofig/preparePanels.m`). The transform is saved in each trio recipe and replayed unchanged; the same registration crops the Chapter 5 figures.

  The Figure D.1 refinement. With the trio transform, the beads of D.1's upper insets were off by up to about four pixels, growing toward the field edge, the signature of a scale error. A grid search (scale 0.95 to 1.05 in steps of 0.005, shift in 0.5 px steps) maximizing the correlation of the whole common field with $I_{\mathrm{rect}}$ gave scale 1.045 and shift $(-0.5,0)$ px; the whole-field correlation rose from 0.457 to 0.630, and both insets then agree within 1 px (validation recipe note). The other three scenes have no refinement. The ratio of the factors, $0.077/0.0734\approx1.049$, predicts the same correction from the bead-pair calibration alone, so the refinement fixed the calibration of one scene rather than bending the reference toward the result. Refitting the scale against $G$ would show this directly (T-018).

  What a global fit can and cannot do. Four numbers for the whole field (two for D.1's refinement) cannot create a bead in an inset, remove one, or change the arrangement of beads inside it: the counts and local spacings of Appendix D are not fitted. They can absorb any uniform scale, rotation or offset of $I_{\mathrm{rect}}$ relative to the sample, so Appendix D cannot test absolute geometry (Q-019).
- **Evidence:**
  - overleaf/main/e_validation_comparison.tex: Appendix D, third paragraph (registration); Figure D.1 caption.
  - scripts/figure-preparation/+triofig/preparePanels.m (orientation, downsampling, rotation sweep and normalized cross-correlation against the global-stage average, or the saved transform).
  - scripts/figure-preparation/validation_figure.m (`refineValidation`: scale about the crop center, then shift, validation column only).
  - candidate-outputs/figures-source/validation_17_6_dense6_eyedrop/validation-recipe.json (`validationRefinement`: scale 1.045, shift (-0.5, 0), search and correlation in its note).
  - candidate-outputs/figures-source/17_6_dense6_eyedrop/trio-recipe.json and the three other trio recipes (`cameraPreparation.validation.downsampleFactor`; saved validation rotation and translation).
  - research-context/result-provenance/fig_validation_eyedrop_dense6.yaml (registration and refinement recorded).
- **Concede or defend:** Concede that the registration uses the reconstruction ($G$ for all four figures, $I_{\mathrm{rect}}$ for Figure D.1's refinement) and that Appendix D cannot detect a uniform scale, rotation or offset error of $I_{\mathrm{rect}}$. Defend that a global transform cannot create agreement in bead counts or in arrangements within an inset, which is all Appendix D claims, and that D.1's refinement matches the ratio of the calibration factors.
- **Traps:**
  - Do not say the validation image was registered independently of the reconstruction.
  - Do not say every figure was refined; only Figure D.1 was.
  - Do not quote the per-inset correlations of Figure D.1 as agreement: its scale was fitted by the same kind of correlation.
  - Do not claim Appendix D validates absolute positions or distances across the field (Q-019).
- **Follow-ups:**
  - Why not register by bead centroids with a similarity transform? It would give a residual per bead, a distortion map; not done.
  - Why register to $G$ and not to the conventional image? The conventional beads are coma-like arcs (Section 5.2), a poor target; $G$ has compact spots and is not produced by the local stage.
  - What were the inset correlations? In all eight insets the final image correlates better with the validation image than $G$ does, for example 0.80 against 0.72 in the orange inset of Figure D.1 (manifests); diagnostics only, and D.1's are biased by its refinement.
- **Status:** answerable
- **Tasks:** T-018
- **Concepts:** none
- **Text note:** Appendix D's registration paragraph says only "until its beads line up with those of the reconstruction", and the Figure D.1 caption "registered to the reconstruction". Naming $G$ for the trio step and $I_{\mathrm{rect}}$ for D.1's refinement, with the factor ratio, would answer this question in the text. Information only.
- **Readiness:** not yet

## Tier B

### Q-018: Board: the OTF of the averaged views against the full pupil

- **Tier:** B
- **Kind:** concept
- **Seats:** optics, microscopy, evaluation, prior-art, audience
- **Question:** At the board, draw the incoherent OTF of the full pupil, of one segment, and of the average of all perfectly aligned segment images. Where do the spatial frequencies between $2NA_{view}/\lambda$ and $2NA/\lambda$ go, what quantity would you need to recover them, and can the relative piston between segments ever be measured from intensity-only view shifts? Is $N$-fold coarser resolution a limit of pupil segmentation or only of averaging?
- **Variants:**
  - microscopy (R-microscopy-07): Show which part of the frequency plane the views never record; given that, is your reconstruction more than a microscope stopped down to NA 0.1 with about 49 times the light?
  - evaluation (R-evaluation-17): Explain why averaging aligned views cannot extend the support beyond $2NA_{view}/\lambda$ and what averaging $N^2$ views does buy; could sub-pixel registration of 49 undersampled views recover the pixel-limited resolution, as in multi-frame super-resolution?
  - prior-art (R-prior-art-22): Why does the piston between segments, which a segmented telescope must phase, not matter to you? At what aberration strength does the aberrated full-NA image stop beating your NA 0.1 image, and where do your scenes sit?
  - audience (R-audience-06): Which contributions to the full-pupil OTF does the FLFM never record, and what does $I_{rect}$ gain over a microscope whose aperture is closed to NA 0.1 and exposed 49 times longer?
- **Trigger:** Section 6.2 (06_discussion_and_conclusions.tex): "since averaging recovers no lost spatial frequencies"; talk slide 9a, notes: "each view is a little blurrier than the full image" (the factor $N$ is only on backup B1).
- **Why it bites:** Section 6.2 says that averaging "recovers no lost spatial frequencies" without showing where they go. An optics examiner will want the frequency-plane picture, the role of piston, and whether the loss is forced by segmenting the pupil or chosen by averaging; a vague answer suggests the author does not know why the method stops at $NA_{view}$.
- **Short answer:** The full-pupil OTF reaches $2NA/\lambda$; one segment's reaches $2NA_{view}/\lambda$, 7.5 times less, and the average of aligned views, a sum of segment OTFs, has the same support. The band between comes from interference between segments, which needs their relative phase. The FLFM records each segment separately, so that band is lost, and piston, which leaves every view unchanged, cannot be seen. The loss comes from separate recording, not from averaging; averaging buys light (Q-003).
- **Full answer:** The board (C-005).
  - The incoherent OTF is the normalized autocorrelation of the pupil (Goodman, p. 199). Full pupil $P$: support out to $2NA/\lambda$. Segment $P_k$: $P_k\star P_k$ is centred on zero frequency wherever the segment sits, with support out to $2NA_{view}/\lambda$; $NA/NA_{view}=7.5$ (Appendix B.2).
  - With $P=\sum_kP_k$: $P\star P=\sum_kP_k\star P_k+\sum_{k\ne l}P_k\star P_l$ (derived). The cross terms sit at the separations between segments and carry the band up to $2NA/\lambda$. A view records only its own $P_k\star P_k$; the average of perfectly aligned views is $\frac{1}{N^2}\sum_kP_k\star P_k$ (each normalized), whose support is that of one segment.

  What would recover the band. The cross terms need the segments' light to interfere on one detector, with the relative phase of each segment known: piston plus the phase left within each segment. Scrimgeour and Curtis do this in hardware: after correcting each segment's tilt from its image shift, they step its phase against the central segment and keep the phase of constructive interference (pp. 14537–14538). Hampson et al. describe the same order: tilt from image shifts, then piston from intensity measurements (p. 11).

  Piston. Multiplying $P_k$ by $e^{i\phi}$ leaves the view's intensity unchanged (derived), so no shift between separately recorded views can measure it. It matters only when segments interfere, which they never do in the FLFM; that is why it does not matter here and does matter for a segmented telescope.

  Segmentation or averaging. The limit comes from recording the segments separately, as incoherent intensity images. Segmentation alone does not force it (Scrimgeour recombines coherently). Averaging does not cause it: no linear processing of the 49 images reaches beyond their common support (derived). Within that support, sub-pixel registration of the undersampled views could in principle recover the gap between the pixel-limited, about 4 µm, and the optical 2.58 µm (Q-025, C-011), not more.

  What averaging buys: light at the view's resolution, from one capture; the views inside the grid cover about 42 times one segment's pupil area (Q-003), not 49. Against a stopped-down microscope exposed 49 times longer, the difference is the single capture; nothing in the thesis compares the two. Where the aberrated full-NA image stops beating an NA 0.1 image: aberrations never raise the contrast of any frequency but can lower the effective cutoff (Goodman, p. 207); where the thesis's scenes sit on that scale is not measured (Q-013).
- **Evidence:**
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.2 ("averaging recovers no lost spatial frequencies"; resolution of a view).
  - overleaf/main/b_derivations.tex: Appendix B.1 (undersampling, about $2p$) and B.2 (ratio 7.5).
  - literature/Joseph W. Goodman - Introduction to Fourier Optics (2017, W. H. Freeman) - libgen.li.pdf: Chapter 7, book p. 199 (OTF as the normalized autocorrelation of the amplitude transfer function) and p. 207 (aberrations cannot increase the contrast of any frequency).
  - literature/notes/scrimgeour-2012-segmented-pupil-image-interferometry.md (p. 14537 tilt from shifts; pp. 14537–14538 phase stepping).
  - literature/notes/hampson-2021-adaptive-optics-primer.md (PDF p. 11: tilt from shifts, then piston from intensity).
  - supporting-material/defense/questions.md: Q-003 (about 42 times the pupil area), Q-013, Q-025.
  - supporting-material/defense/concepts.md: C-005, C-011.
- **Concede or defend:** Concede that $I_{\mathrm{rect}}$ has the frequency support of one view, the support of a microscope stopped down to $NA_{view}$, and that no frequency-domain measurement was made. Defend the trade as stated in Section 6.2: it keeps the light of the whole pupil at that resolution, in one capture, with the views brought into agreement under a field-varying aberration.
- **Traps:**
  - Do not say "49 times the light"; the pupil-area count is about 42 and no photon ratio was measured (Q-003).
  - Do not suggest that deconvolution or sub-pixel registration could recover the band beyond $2NA_{view}/\lambda$.
  - Do not say the method corrects or estimates piston; it cannot see it and does not need it.
- **Follow-ups:**
  - Could the segments be made to interfere? Only with a different instrument, as in Scrimgeour's SLM scheme, which steps each segment's phase against the central one.
  - At what aberration strength does the conventional image lose? Not measured (Q-013).
  - Could sub-pixel alignment reach 2.58 µm? In principle, toward it; not tried (Q-025, Q-026).
- **Status:** answerable
- **Tasks:** T-001
- **Concepts:** C-005
- **Text note:** none
- **Readiness:** not yet

### Q-019: Which bead positions in the final image are true?

- **Tier:** B
- **Kind:** concept
- **Seats:** optics, microscopy, vision, evaluation, prior-art, audience
- **Question:** At the board: you measure only relative shifts between views. Show that the component common to all views, the mean tilt of the wavefront over the pupil, is unobservable from them, and tell us what fixes the geometry of $I_{rect}$. Your abstract says aberrations displace features as well as blur them; does the method correct the displacement or only the blur, and how would you measure the remaining field-dependent distortion?
- **Variants:**
  - optics (R-optics-11): Which aberration modes are invisible to the method, and how large is the residual geometric distortion of $I_{rect}$? Does the local stage, which aligns to $G$, move features away from their positions after the global stage, and why would the new position be the true one?
  - microscopy (R-microscopy-22): Write each view's shift as the gradient of the pupil phase, split it into a tilt common to all views, a defocus-like part linear in segment position and the rest; which does the method measure, which can it not see, and which is confounded with depth?
  - evaluation (R-evaluation-18): All views are aligned to the central view, itself aberrated; in what sense are the bead positions in $I_{rect}$ correct, and would the mean position over all views be a better reference?
  - prior-art (R-prior-art-14): Where does each bead end up in $I_{rect}$ relative to its true position, and which of your cameras could have measured this distortion?
  - audience (R-audience-09): Does $I_{rect}$ put each bead at its true position, or only make the views agree? Can a distance measured between two beads be trusted?
- **Trigger:** Section 4.2 (04_image_reconstruction.tex): "The global stage finds one translation for each entire view, with the central view $V_{cc}$ as the reference." and "and that the central view is a suitable reference"; Abstract: "blur fluorescence images and displace their features".
- **Why it bites:** The abstract says aberrations "displace" features, but the method measures only shifts between views. If the author cannot say whose geometry $I_{\mathrm{rect}}$ has, the examiner can argue that bead positions and distances in the results are uncontrolled, and that the conventional image, distorted the same way, cannot reveal it.
- **Short answer:** Relative shifts cannot see what all views share. The global stage anchors the image to the central view only on average over the field. Locally, every view is matched to $G$, so $I_{\mathrm{rect}}$ puts each bead near the mean of its 49 view positions, roughly where the full-pupil mean tilt puts it. The field-varying part of that tilt stays as distortion. Appendix D now shows the validation camera, which bypasses the sample, beside every figure: after one global scale, rotation and shift, its beads agree with $I_{\mathrm{rect}}$ to about a pixel or two in the insets, so the field-varying distortion is small there. That global fit absorbs any uniform scale, rotation or offset, so the common part stays unmeasured, and the full field was not measured.
- **Full answer:** The model. View $k$ shows an emitter at $x$ at $x+s_k(x)$, with $s_k$ proportional to the mean wavefront slope over segment $k$ at that field point (C-003; Section 4.1).

  What is unobservable. Eq. 4.1 compares each view with $V_{cc}$ and Eq. 4.2 with $G$; both compare views with each other. Adding one $c(x)$ to every $s_k$ changes no difference between views and so no score (derived). The common part is the mean of $s_k$ over segments, which for equal segments is the mean slope over the whole pupil, the full-pupil tilt $T(x)$ (derived; intensity-weighted if views differ in brightness).

  Where $G$ puts a bead. The global shift $d^g_k$ maximizes one correlation over the whole view, so it is roughly the field average, weighted toward bright structure, of $s_k-s_{cc}$. $G$ then holds 49 copies at $x+s_k(x)-d^g_k$. Averaged over the field, these sit where $V_{cc}$ sits; at a given point they sit at different places wherever the aberration varies across the field.

  Where $I_{\mathrm{rect}}$ puts it. Every aligned view, the central one included, is matched to $G$ (Appendix A.1: "each view also contributes to its own local reference"; Figure 4.2 caption). Where the copies overlap, $G$'s spot lies near their mean, and the warp brings each view there, so to first order $I_{\mathrm{rect}}$ places the emitter at $x+[T(x)-\langle T\rangle]+\langle s_{cc}\rangle$, with $\langle\cdot\rangle$ the field average (derived; assumes the local stage converges to $G$'s spot). $I_{\mathrm{rect}}$ thus keeps $G$'s geometry, the mean over views; the central view contributes only the constant offset $\langle s_{cc}\rangle$, and its own field-varying displacement enters as one copy in 49. C-008 states it the same way.

  Consequences.
  - Isoplanatic aberration: $T$ is constant and $I_{\mathrm{rect}}$ is the true image translated as a whole.
  - Field-varying aberration: the distance between two beads is off by the difference of $T$ between them (derived). Its size was not measured.
  - The centroid of a full-pupil image also moves with the mean pupil slope (C-004), so the conventional image carries roughly the same distortion; registering it to $I_{\mathrm{rect}}$ does not reveal it.
  - The local stage does move features from their post-global positions, toward $G$ (Figure 4.2: mean local displacements $(-4.6,-4.5)$ and $(1.6,2.7)$ px). The new position is the mean view's, not proven true.
  - Depth parallax adds a defocus-like map and is confounded with the aberration (Q-020).

  Measuring it. Appendix D now shows the validation camera beside every Chapter 5 figure. It looks from below the slide and collects fluorescence that crosses neither the gel nor the tissue (Appendix C.4). It is registered by one global transform: a scale from bead point pairs, a rotation and shift by correlation with $G$, and for Figure D.1 a further scale (1.045) and shift fitted to $I_{\mathrm{rect}}$ over the whole field (Q-064). That fit absorbs whatever part of the distortion is a uniform scale, rotation or shift; the field-varying part would show as offsets between the validation beads and the reconstructed ones. By eye the inset beads agree to about a pixel or two (about 2 to 4 µm at $p\approx1.99$ µm), and for the Figure 5.3 pair the spacing is 9.2 px in the validation image against 9.1 px in $I_{\mathrm{rect}}$ (derived, Q-001). So in the insets the field-varying distortion is at most a pixel or two; over the full field it was not measured. A bead-by-bead fit of the validation image to $I_{\mathrm{rect}}$ by a similarity transform would turn the residuals into a distortion map; it was not done. Before Figure D.1's refinement, its upper insets were off by up to about four pixels, growing toward the field edge; that scene's downsample factor was 0.0734 against about 0.077 in the other three, so the offset is most simply a registration scale error, which a uniform rescaling removed (T-018 would confirm it without $I_{\mathrm{rect}}$). Using the central view instead of $G$ as the local reference, an option of the implementation (method note §6), would keep the central view's own distortion instead of the mean.
- **Evidence:**
  - overleaf/main/04_image_reconstruction.tex: Section 4.1 (shifts from segment slopes); Section 4.2, Eqs. 4.1–4.3 ("with the central view $V_{cc}$ as the reference"; "the central view is a suitable reference"); Figure 4.2 caption (local stage uses $G$ including the selected view; mean local displacements).
  - overleaf/main/a_reconstruction_method.tex: Appendix A.1 (equal-weight mean; "each view also contributes to its own local reference"), A.2.
  - overleaf/main/d_system_details.tex: Appendix C.1 (validation camera; its images appear only in Appendix D), C.4 (validation objective below the slide; fluorescence that does not cross the tissue; gel over the beads).
  - overleaf/main/e_validation_comparison.tex: Appendix D (registration paragraph; Figures D.1 to D.4).
  - research-context/result-provenance/fig_validation_eyedrop_dense6.yaml (Figure D.1 refinement: scale 1.045, shift (-0.5, 0) px, fitted to the final image; insets within 1 px after it).
  - overleaf/front/abstract.tex ("blur fluorescence images and displace their features").
  - candidate-outputs/figures-source/17_6_dense6_eyedrop/selected/metadata/trio-recipe.json and the other three trio recipes (validation capture, rotation and translation used to register the figures).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §6 (reference modes `global_average`, `center_view`).
  - supporting-material/defense/panel/merge-record.md (R-optics-11, R-evaluation-18 merged here).
  - supporting-material/defense/concepts.md: C-003, C-004, C-008.
- **Concede or defend:** Concede that the method does not put beads at their true positions: the field-varying common tilt remains, it was checked only by eye in the insets of Appendix D, and any uniform part of it is absorbed by the registration and so unmeasured. The abstract's "displace" is answered only for the part that differs between views. Defend that this part is what blurs the average, that no self-referenced method can see the common part, that the remaining distortion is roughly the one the conventional image already has, and that in the insets the validation camera puts it at a pixel or two.
- **Traps:**
  - Do not say $I_{\mathrm{rect}}$ keeps the central view's geometry; only the field-average offset comes from it.
  - Do not say registration to the conventional image validates bead positions; both carry roughly the same distortion.
  - Do not claim distances between beads are accurate; they are not measured.
  - Do not say Appendix D shows that $I_{\mathrm{rect}}$ puts beads at their true positions: a global registration absorbs uniform scale, rotation and offset, and for Figure D.1 the scale was fitted to $I_{\mathrm{rect}}$.
- **Follow-ups:**
  - How large can the distortion be? In the insets of Appendix D, a pixel or two by eye; over the full field, not measured.
  - Why is the validation camera only a reference, compared by eye? Q-002; why it was left out earlier is an author fact (T-005(b)).
  - Would a mean-of-views reference be better than $V_{cc}$? The local stage already uses one in effect; the global anchor only sets a constant offset.
- **Status:** needs-author-evidence
- **Tasks:** T-003, T-005, T-018
- **Concepts:** C-008
- **Text note:** Section 4.2 introduces $V_{cc}$ as "the reference" and closes on the assumption "that the central view is a suitable reference", but never says whose geometry $I_{rect}$ keeps; since the local stage uses $G$ as the reference for every aligned view, the central one included, it follows the mean over views, and saying so would block the reading that $I_{rect}$ inherits the central view's own field-varying displacement.
- **Readiness:** not yet

### Q-020: Can depth be told from aberration, and what supports the 3D sentence?

- **Tier:** B
- **Kind:** scope
- **Seats:** optics, evaluation, prior-art, audience
- **Question:** Section 6.2 says the alignment cannot tell depth parallax from aberration shifts, and the defocus part of an aberration produces exactly the parallax pattern of a change in depth; yet the abstract ends by extending the method to 3D scenes and Section 6.3 says it could correct the aberration within a focal stack from the views alone. How do you separate the two without a model, and what will the local stage do to a sample 10 µm thick: flatten it silently, or fail?
- **Variants:**
  - optics (R-optics-23): Which aberration mode is fundamentally indistinguishable from a change in emitter depth? Would a fiducial layer at known depth, a second emission wavelength or a sample model break the ambiguity, and at what cost to the single-capture claim?
  - evaluation (R-evaluation-24): What in the thesis supports the abstract's 3D sentence? For two emitters at different depths inside one Gaussian window, which shift does the local stage choose?
  - audience (R-audience-25): The method assumes every emitter lies within $\Delta z_{LF}$, about 3.2 µm, of one plane, while a cell monolayer is 5 to 10 µm thick; would anything in the displacement fields warn a user that the scene was not flat?
- **Trigger:** Abstract (front/abstract.tex): "Since depth also shifts the views, the same alignment could extend the method to 3D scenes."; the title (misc/thesis-fields.tex), which since 2026-12-16 no longer says "2D"; Section 6.2: "the alignment cannot tell these shifts from those of the aberration"; Section 6.3: "it could correct the aberration within such a stack from the views alone".
- **Why it bites:** The abstract ends on a 3D extension that the thesis supports with no experiment, while Section 6.2 states the ambiguity that undermines it. A thick sample is the normal case in biology, so the examiner asks what the method does there today.
- **Short answer:** Without a model or a prior, I cannot: depth parallax and the defocus part of an aberration draw the same map of view shifts (C-008), as Section 6.2 says. For a flat scene that is harmless. In a thick sample I expect the local stage to pull each window's dominant emitter into register, flattening the sample silently, and to favour the brighter emitter where two depths share a window; I have no experiment. The abstract's 3D sentence is a proposal from Section 6.3, not a result.
- **Full answer:** The ambiguity. An emitter $\Delta z$ from focus is shifted by $\Delta z\tan\theta$ in each view (Section 3.3); paraxially this is proportional to the view's position, which is the defocus map $2W_{20}(\xi_k,\eta_k)$ (C-008). At one field point the alignment sees only the sum. Breaking it needs information the views alone lack: a fiducial at known depth, a second wavelength, or a sample model. The thesis assumes a flat scene, all emitters within about $\Delta z_{LF}$ of one plane, so that depth shifts them by less than one resolution element (Section 4.1), and tests none of these.

  A 10 µm sample. The axial resolution $\Delta z_{LF}$, the flatness bound, is 3.43 µm with the instrument's 7.5 lenslets (3.2 µm in the ideal design), while a view's axial range is 25.8 µm (22.4 µm; Appendix B.2 table), so emitters spread over 10 µm stay sharp in each view but are shifted by parallax by more than one resolution element. For the outer whole views, centred near $\sin\theta=0.6$, an emitter 5 µm from the mean plane moves by about $5\times0.75\approx3.8$ µm, about 2 px (derived, $p\approx1.99$ µm), inside the local search range of $\pm8$ px. So where one depth dominates a Gaussian window, the local stage would align that emitter in every view, an all-in-focus result, which Section 6.3 calls a direct generalization. Where two depths share a window ($\sigma_\ell$ 11.5 to 20 px) and their shifts differ by more than a spot width, the argmax picks one emitter's shift, not a compromise: at each pixel, the emitter that dominates the window by Gaussian weight and brightness, more so with $\beta=2$ (Appendix A.2). The brighter one's shift wins at both unless their brightness is close, and how close grows quickly with their lateral separation: about 5% for emitters 10 µm apart and about 30% at one $\sigma_\ell$ (at $\sigma_\ell=11.5$ px; derived, simplified, Q-028). Outside that margin the other emitter stays misaligned and blurs; inside it, each keeps its own shift near its own pixels, with an abrupt switch between them (Q-028). This is reasoning from the method, not tested.

  Warning signs. Local displacement fields that grow linearly with view position and change sign across the field would point to depth; the implementation records the spread across views after rectification (method note §10.2), but none of this was inspected for depth.

  What supports the 3D sentence. Nothing in Chapter 5; Section 6.3 states it as future work ("could correct the aberration within such a stack from the views alone").
- **Evidence:**
  - overleaf/front/abstract.tex (last sentence: "could extend the method to 3D scenes").
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.2 ("the alignment cannot tell these shifts from those of the aberration"), Section 6.3 (all-in-focus as a direct generalization; focal stack).
  - overleaf/main/03_light_field_microscope.tex: Section 3.3 (parallax $\Delta z\tan\theta$).
  - overleaf/main/b_derivations.tex: Appendix B.2 table (3.20/3.43 µm, 22.4/25.8 µm; whole views end at $\sin\theta=0.7$).
  - overleaf/main/04_image_reconstruction.tex: Section 4.1 (flat scene, within about $\Delta z_{LF}$ of one plane).
  - overleaf/main/a_reconstruction_method.tex: Appendix A.2 ($\pm m$, $\beta$), Table A.1 ($\sigma_\ell$).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §10.2 (recorded metrics).
  - supporting-material/defense/concepts.md: C-006, C-008.
- **Concede or defend:** Concede that the 3D sentence has no supporting experiment, that the method assumes a flat scene, and that it cannot tell depth from defocus without extra information. Defend the 2D scope of the results and the ambiguity as the known one between refocusing and defocus, which a fiducial or a prior can break.
- **Traps:**
  - Do not call the method inherently 2D, and do not call it a 3D method: it was demonstrated on flat scenes, and 3D is proposed.
  - Do not say the method works in 3D or would fail visibly on a thick sample; neither was tested.
  - Do not confuse the flatness bound $\Delta z_{LF}$, about 3.2 µm (axial resolution), with a view's axial range, about 22.4 µm.
  - Do not offer a fix as if it were done; none of the remedies was tried.
- **Follow-ups:**
  - Your title does not say 2D. Do you claim 3D? No. The title names the problem; the abstract, Chapter 1 and Chapter 6 give the demonstrated scope as 2D scenes. The shift model is not specific to a plane, so 3D is the natural extension, but the alignment as it stands cannot separate depth from aberration, and no 3D scene was tested (scope of the title: Q-036).
  - How would you test it? Beads at two known depths; none recorded.
  - Does a fiducial break the single-capture claim? No, if it is in the same capture; it adds a sample requirement.
  - Why not a stopped-down microscope instead? It has one perspective and no parallax, so it cannot separate depths; see Q-003 (two baselines, and 3D as what the single capture adds beyond light).
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-006, C-008
- **Text note:** The abstract's last sentence states the 3D extension without the condition that Section 6.2 implies: the depth–defocus ambiguity must first be broken. One clause would connect them. Information only.
- **Readiness:** not yet

### Q-021: How much of the gel correction is just refocusing?

- **Tier:** B
- **Kind:** claim
- **Seats:** optics, evaluation
- **Question:** You say global alignment generalizes refocusing, and shift-and-add refocusing with one depth parameter is the standard light-field baseline. How much of the measured 7×7 map of global shifts is explained by one defocus term plus a common tilt, and how much is left for a general aberration? If defocus dominates under the gel, is the gel result mainly a refocusing result, already available from Levoy et al. [25]?
- **Variants:**
  - optics (R-optics-13): A dome of gel over the beads is a weak plano-convex lens that adds defocus, field curvature and off-axis coma; split the shift fields into a part linear in view position and the remainder. Does the gel experiment then support correcting general field-varying aberrations, or only field curvature?
- **Trigger:** Section 6.1 (06_discussion_and_conclusions.tex): "one shift per view removes whatever displaces a view as a whole, defocus included, so global alignment generalizes refocusing"; Section 5.2: "The drop is dome-shaped".
- **Why it bites:** Section 6.1 credits the global stage with most of the gel improvement. If one defocus term plus a common translation explains most of the 49 global shifts, the gel result is light-field refocusing (Levoy et al.), and the gel figures do not show a general aberration being corrected.
- **Short answer:** I cannot say; I did not fit it. The 49 global shifts are saved, and fitting a translation plus defocus, then astigmatism and coma, is a small task (T-013, shared with Q-022 and Q-023). Two cautions: a gel dome may act mostly as a weak lens, and our view-grid offset adds a radial term that looks exactly like defocus. If defocus dominates, the global stage under the gel is mostly refocusing done by alignment.
- **Full answer:** What the thesis says. Section 4.1: a single depth sets the shifts of all views, so refocusing undoes them; a general aberration needs each shift measured. Section 6.1: one shift per view removes whatever displaces a view as a whole, defocus included, so global alignment generalizes refocusing; under the gel it brought most of the improvement. Refocusing is one depth plus a common translation, 3 numbers, against the global stage's 96 (C-008).

  What is not known. How much of the measured map the 3-number model explains. No fit is recorded in the thesis or the repository; the shifts are saved per run in the workspace similarity matrix (method note §4.1).

  Confounds.
  - Grid pitch: the views are extracted 400 px apart against about 411 px predicted (`planning/open-questions.md`), which adds about 10.6 px of radial shift per view of distance from the centre (C-008, derived): a defocus signature. Separating it needs the pitch measured (T-008(b)).
  - Field curvature: a gel lens would defocus differently across the field; one refocus, or one shift per view, cannot follow that, and the local stage would take it up. So "mostly defocus" globally does not reduce the local stage to refocusing.

  One observation. Figure 4.2's view (2,2) is two cells from the centre along both axes (one-based indices, centre (4,4)). The grid alone predicts about $2\times10.6\approx21$ px per axis for this view, both components positive under the convention of Appendix A.1 (C-003; inference from design values), roughly the size of the whole measured $(16,32)$ px. The residual, about $(-5,+11)$ px (derived), is small and not radial, so in this view the radial part may be mostly grid, not gel. The non-radial rest could come from the sample, from a rotation of the grid by only about 0.6° (an 11 px tangential residual at about 1160 px from the centre, derived), or from unequal row and column pitches (about 408 and 416 px would give $(16,32)$ alone, derived). One view and design values decide nothing about the map.

  The gel as a lens (R-optics-13): plausible from Section 5.2's dome, but defocus, field curvature and coma were not measured. Section 5.2 itself describes the blur as coma-like structures; the mode fit would say whether coma appears in the global map.
- **Evidence:**
  - overleaf/main/04_image_reconstruction.tex: Section 4.1 (refocusing; general aberration needs measured shifts); Figure 4.2 caption ((16, 32) px, one-based indices).
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.1 ("generalizes refocusing"; gel global stage did most).
  - overleaf/main/05_results.tex: Section 5.2 (dome-shaped drop; coma-like structures).
  - planning/open-questions.md: view-extraction grid, 400 px against about 411 px.
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §4.1 (similarity matrix holds displacements).
  - literature/notes/levoy-2009-recording-controlling-4d-light-field.md (refocusing by shearing).
  - supporting-material/defense/concepts.md: C-003, C-008.
  - supporting-material/defense/author-tasks.md: T-008, T-013.
- **Concede or defend:** Concede that the split between refocusing and the rest is unmeasured, that it is cheap to measure, and that the radial term is confounded with the grid offset. Defend that the global stage contains refocusing by construction (Section 6.1 says "defocus included"), and that field curvature and field-varying parts are beyond one refocus in any case.
- **Traps:**
  - Do not claim the gel aberration is mostly non-defocus; it is not measured.
  - Do not quote the (16, 32) px shift as the gel's aberration; it includes the grid offset (C-008).
  - Do not dismiss Levoy et al.; refocusing is a special case of the global stage.
- **Follow-ups:**
  - What fraction would make the gel result "just refocusing"? Answer with T-013's numbers, not a guess.
  - How do you separate the grid offset from defocus? The pitch measurement of T-008(b).
- **Status:** needs-author-evidence
- **Tasks:** T-013, T-008
- **Concepts:** C-008
- **Text note:** none
- **Readiness:** not yet

### Q-022: Do the measured shifts form one wavefront?

- **Tier:** B
- **Kind:** weakness
- **Seats:** optics, vision, audience
- **Question:** At each pixel the 49 local displacement vectors should sample the gradient of one wavefront across the pupil, so around any loop of neighboring views their discrete curl should vanish. Did you check this, or fit low-order Zernike modes and look at the residual? Otherwise, what stops the local stage from fitting 98 free numbers per pixel to noise?
- **Variants:**
  - vision (R-vision-12): Explain at the board why the field must be curl-free and how a Shack–Hartmann reconstructor turns shifts into a wavefront; why estimate 49 independent displacement fields instead of one wavefront per field point?
  - audience (R-audience-15): Fitting the 49 global shifts to Zernike modes is a free test of your physical model and would tell us what the aberration is; why does the thesis never show a measured wavefront or aberration map?
- **Trigger:** Section 4.2, Eq. (4.2) (04_image_reconstruction.tex): "the maximum is taken independently at each pixel"; Section 4.1: "The lenslets therefore fit the wavefront piecewise linearly."
- **Why it bites:** If the shifts are gradients of one wavefront, consistency across views is a free check of both the physics and the estimates. Without it, nothing shows that the 98 numbers chosen per pixel are measurements rather than noise, and nothing shows the aberration itself.
- **Short answer:** No: I did not check the curl or fit modes, and the thesis shows no wavefront. Nothing makes the 49 vectors at a pixel one gradient field; each view's shift is chosen alone. What restrains noise is the Gaussian window, tens of micrometres wide, the thresholds and the bounded search, none of which ties the views together. Both checks are cheap on saved data (T-013, shared with Q-021 and Q-023).
- **Full answer:** Why the field should be curl-free. Each shift is proportional to the mean slope of $W$ over its segment (Section 4.1: "The lenslets therefore fit the wavefront piecewise linearly"; C-003). Gradients of one function have zero discrete curl around a loop of neighbouring segments, up to sampling error (derived). A Shack–Hartmann reconstructor fits $W$ to the slopes by least squares, zonally or with a few Zernike modes (C-009); Ji et al. reconstruct the phase from the gradient array and argue for zonal correction because cortical wavefronts need many modes (Discussion, p. 6).

  What the thesis does instead. Eq. 4.1 estimates each global shift independently against $V_{cc}$, with no joint consistency across view pairs (method note §4.1). Eq. 4.2 takes the argmax "independently at each pixel" for each view. Degrees of freedom per pixel: 98 for the 49 local vectors, against 48 for a curl-free field on $7\times7$ segments (49 phase values less piston) and about ten for a low-order modal fit (derived).

  What restrains noise: the Gaussian window ($\sigma_\ell$ 11.5 to 20 px, Table A.1), the 0.05 local threshold, the $\pm8$ px bound and the $0.1M$ floor (C-013). None of these couples one view to another.

  Why free fields may still be defensible: they also absorb effects that are not a pupil-plane wavefront, such as partial edge views and magnification differences between views (C-008). A curl check would show where those occur. Why the thesis has no modal fit or wavefront map: [author: reason, if any]; none is recorded.

  The test (T-013): fit modes to the 49 global shifts, compare the residual with about 0.29 px RMS expected from integer rounding (derived), and compute the curl of the summed global and local shifts at a few pixels.
- **Evidence:**
  - overleaf/main/04_image_reconstruction.tex: Section 4.1 (piecewise-linear fit), Section 4.2, Eqs. 4.1–4.2 ("the maximum is taken independently at each pixel").
  - overleaf/main/a_reconstruction_method.tex: Appendix A.2, Table A.1.
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §4.1 (no joint consistency across view pairs).
  - literature/notes/ji-2010-adaptive-optics-pupil-segmentation.md (zonal reconstruction from the gradient array; Discussion, p. 6).
  - supporting-material/defense/concepts.md: C-003, C-008, C-009, C-013.
  - supporting-material/defense/author-tasks.md: T-013.
- **Concede or defend:** Concede that no consistency check, modal fit or wavefront map exists, and that the per-pixel fields are unconstrained across views. Defend the free form as a choice that also absorbs non-wavefront effects, while agreeing that the curl check is the right test of it.
- **Traps:**
  - Do not say the Gaussian window enforces physical consistency; it smooths in space, not across views.
  - Do not present a wavefront or mode content; none was computed.
  - Do not call the fields measurements of the aberration without the check.
- **Follow-ups:**
  - What would a large curl mean? Noise, a wrong match, or an effect that is not a pupil wavefront.
  - Would a modal constraint have helped the tissue results? Unknown; tissue may need many modes (Hampson, PDF p. 8).
- **Status:** needs-author-evidence
- **Tasks:** T-013
- **Concepts:** C-008, C-009
- **Text note:** none
- **Readiness:** not yet

### Q-023: Board: the 7×7 shift maps of low-order aberrations

- **Tier:** B
- **Kind:** concept
- **Seats:** evaluation, prior-art
- **Question:** At the board, sketch the 7×7 map of view shifts that tilt, defocus, astigmatism and coma each produce, as a Shack–Hartmann slope map. Which of these does light-field refocusing remove, and which only your free per-view shifts? The global stage has $2(N^2-1)$ free parameters where a modal reconstruction fits a handful of Zernike slopes; on a sparse bead scene, what stops the free fit from following noise?
- **Variants:**
  - evaluation (R-evaluation-12): Explain how the map of global shifts, like a Shack–Hartmann measurement, samples the wavefront gradient at the segment centres; did you fit low-order modes to the measured $d^g$?
- **Trigger:** Section 6.1 (06_discussion_and_conclusions.tex): "one shift per view removes whatever displaces a view as a whole, defocus included, so global alignment generalizes refocusing"; Chapter 1: "The pupil-plane placement of the FLFM is also the geometry of the Shack--Hartmann sensor used in AO".
- **Why it bites:** The chapter rests on the Shack–Hartmann analogy and the claim that the global stage generalizes refocusing; drawing the maps tests whether the author knows which aberrations each correction can remove, and why 96 free numbers are better than a few modes on a sparse scene.
- **Short answer:** Tilt moves all views alike; defocus moves each in proportion to its position, radially; astigmatism linearly, not radially; coma quadratically (C-008). Refocusing removes tilt and defocus; the global stage's free shift per view removes any of these maps. Each shift pools one correlation over the whole view, which restrains noise in bright views; in a dark view the peak can follow noise. I did not fit modes to $d^g$ (T-013, shared with Q-021 and Q-022).
- **Full answer:** The maps (board from C-008). With view $k$ at normalized pupil position $(\xi_k,\eta_k)$, its shift is proportional to $\nabla W$ there:
  - tilt: equal arrows;
  - defocus: $2W_{20}(\xi_k,\eta_k)$, radial and linear;
  - astigmatism: $2W_{22}(\xi_k,-\eta_k)$, linear, not radial;
  - coma: $W_{31}(3\xi_k^2+\eta_k^2,\,2\xi_k\eta_k)$, quadratic.
  The pupil-plane lenslets make the views a Shack–Hartmann slope map sampled at the segment centres (Chapter 1; C-009).

  What removes what. Refocusing shears the views by one depth (Levoy et al.), so with a common translation it removes tilt and defocus. The global stage has $2(N^2-1)=96$ free numbers, with $d^g_{cc}=(0,0)$ (Eq. 4.1), so it removes any map sampled at the segment centres, astigmatism and coma included, and also the grid offset (C-008). Only the field-varying parts remain for the local stage.

  What stops the free fit from following noise. Each global shift is the peak of one raw cross-correlation of thresholded copies summed over the whole 400×400 view (Appendix A.1), so in a view with many beads it averages over all of them. It is not protected where a view is nearly dark (the corner views, Figure 3.4) or where a sparse, repeating bead pattern offers a second match within $\pm b$ (88 px under the gel, 54 in tissue). A blank pair returns the first candidate, $(-b,-b)$ (method note §4.2). A modal fit would constrain these views; the thesis does not fit, and the measured $d^g$ are not tabulated (T-013 flags any shift on the bound).
- **Evidence:**
  - overleaf/main/01_introduction.tex (pupil-plane placement as in the Shack–Hartmann sensor).
  - overleaf/main/04_image_reconstruction.tex: Section 4.1, Eq. 4.1.
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.1 ("generalizes refocusing").
  - overleaf/main/a_reconstruction_method.tex: Appendix A.1, Table A.1 ($b$, thresholds).
  - overleaf/main/03_light_field_microscope.tex: Figure 3.4 caption (corner views dark).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §4.1, §4.2 (blank pair gives $(-p,-p)$, $p$ the search bound).
  - supporting-material/defense/concepts.md: C-008, C-009.
  - supporting-material/defense/author-tasks.md: T-013.
- **Concede or defend:** Concede that no modal fit was done and that dark views are unprotected. Defend the free per-view shift as the general form that contains refocusing and the low-order modes, with each shift pooled over a whole view.
- **Traps:**
  - Do not draw coma as linear; it is quadratic in view position.
  - Do not say refocusing removes astigmatism.
  - Do not claim the measured map is low order; it is not fitted.
- **Follow-ups:**
  - Which map does a grid-pitch error draw? Radial and linear, like defocus (C-008, Q-034).
  - What would you do with a modal fit? Report the aberration and use it to check or replace outlying views (T-013).
- **Status:** answerable
- **Tasks:** T-013
- **Concepts:** C-008, C-009
- **Text note:** none
- **Readiness:** not yet

### Q-024: What does "resolved" mean in the line profiles?

- **Tier:** B
- **Kind:** claim
- **Seats:** optics, evaluation
- **Question:** The only numbers in Chapter 5 are dip ratios along one hand-placed segment per figure, each profile normalized to its own maximum. What criterion do you use for resolved, how much do the ratios change if the segment moves by one pixel or the conventional image is registered one pixel differently, and what is the smallest bead separation you show resolved in $I_{rect}$, given that the profiled pairs are about 10 and 18 µm apart?
- **Variants:**
  - optics (R-optics-18): For two equal points at the Rayleigh separation the dip is about 0.73 for a circular pupil and higher for a square one, so a dip to 0.72 already counts as resolved; why normalize each profile to its own maximum rather than compare absolute peaks in $G$ and $I_{rect}$, which share one display window?
- **Trigger:** Section 5.2 (05_results.tex): "between them, the intensity falls only to about 0.72 of the maximum, hardly below the fainter bead itself"; Figure 5.1 caption (PDF p. 32): "each profile normalized to its own maximum"; Section 5.3: "$G$ shows two peaks about 9 pixels apart".
- **Why it bites:** The dip ratios are the only numbers in Chapter 5. If "resolved" has no stated criterion, the segments were placed by hand, the pairs are far above the resolution limit and the normalization hides the absolute peaks, the examiner can say the numbers illustrate rather than measure.
- **Short answer:** No formal criterion: resolved means a visible dip between two peaks. The 0.72 is against the brighter bead; the fainter peaks at about 0.78, so the conventional dip is only 7% below it, which is why Section 5.2 says the two beads "form one wide hump". Against the fainter peak, $G$ dips to about 0.66 and $I_{\mathrm{rect}}$ to 0.52 (derived). The pairs, about 10 and 18 µm apart, are far above the 4 µm limit, and the segment was not varied. The profiles illustrate; they do not measure resolution.
- **Full answer:** The values (plotted data). Eyedrop pair: conventional fainter peak about 0.78, dip 0.72, brighter 1.0; $G$ fainter 0.92, dip 0.60; $I_{\mathrm{rect}}$ fainter 0.86, dip 0.45. Dip over fainter peak: about 0.93, 0.66 and 0.52 (derived). Chicken pair: $G$ peaks 1.00 and 0.99 with a dip of 0.74; $I_{\mathrm{rect}}$ 1.00 and 0.95 with 0.58 (Section 5.3; plotted data).

  The Rayleigh comparison. The Rayleigh dip, about 0.73 for a circular pupil and $2\,\mathrm{sinc}^2(1/2)=8/\pi^2\approx0.81$ for a square one (derived), is for two equal points at the limit. These pairs are neither: the peaks are unequal, and they are about 4.75 px and 9 px apart, about 9.5 and 18 µm at $p\approx1.99$ µm (derived; the provenance records note that the object-space pixel size is not confirmed), against a resolution of about 4 µm (Appendix B.1). The dips show the views brought into register, not resolution (C-011).

  Normalization. Each profile is divided by its own maximum (Figure 5.1 caption). The raw columns, on one scale for $G$ and $I_{\mathrm{rect}}$, show that from $G$ to $I_{\mathrm{rect}}$ the peaks rose about 19% and 27% (eyedrop) and 18% and 14% (chicken), while the dips fell about 6% and 8% (derived). Most of the deeper normalized dip is therefore higher peaks: light gathered into the beads. The warp does not conserve intensity (C-014), so this is consistent with better registration but does not prove it.

  Sensitivity. Each image's segment was fitted through that image's own bead peaks after a local registration (provenance records), so a one-pixel registration error of the conventional image is absorbed by the fit. Moving the segment across the beads was not tested; none is recorded. The smallest separation resolved in $I_{\mathrm{rect}}$ was not measured; per-bead statistics would replace one hand-chosen pair (T-006).

  The Figure 5.3 follow-up (R-evaluation-14): the conventional profile is one hump between $G$'s two peaks, so the profile alone cannot exclude that the reconstruction placed the beads apart. Appendix D settles it: Figure D.3's validation image shows two beads there, 9.2 px apart against 9.1 px in $I_{\mathrm{rect}}$ and 8.8 px in $G$ (derived, Q-001), and that figure's registration is fitted to $G$, not to $I_{\mathrm{rect}}$. The reconstruction did not push them apart.
- **Evidence:**
  - overleaf/main/05_results.tex: Section 5.2 (0.72, 0.60, 0.45, "hardly below the fainter bead itself"), Section 5.3 (two peaks about 9 pixels apart; 0.74 and 0.58), Figure 5.1 caption (each profile normalized to its own maximum).
  - overleaf/figures/ch05/profile-eyedrop-dense6.csv and overleaf/figures/ch05/profile-chicken-sparse.csv (plotted values).
  - candidate-outputs/figures-source/profile_17_6_dense6_eyedrop/selected/profiles.csv and candidate-outputs/figures-source/profile_2_7_sparse_chicken/selected/profiles.csv (raw columns).
  - research-context/result-provenance/fig_profile_eyedrop_dense6.yaml and research-context/result-provenance/fig_profile_chicken_sparse.yaml (segment chosen by inspection; per-image fit through bead peaks; normalization; pixel size not confirmed).
  - overleaf/main/d_system_details.tex: Table C.3 ($G$ and $I_{\mathrm{rect}}$ share one display window, in camera counts).
  - overleaf/main/b_derivations.tex: Appendix B.1 (about $2p\approx4$ µm).
  - planning/claim-tracker.md: profile row (safe for these two segments; not field-wide).
  - supporting-material/defense/panel/merge-record.md (R-optics-18 misreading merged here).
  - supporting-material/defense/concepts.md: C-011, C-014.
  - overleaf/main/e_validation_comparison.tex: Figure D.3 caption ("two beads where $I_{\mathrm{rect}}$ shows the two cores of the line profile").
  - candidate-outputs/figures-source/validation_2_7_sparse_chicken/selected/assets/validation_zoom_2.png and local_zoom_2.png (the spacing).
- **Concede or defend:** Concede that there is no formal criterion, that each figure has one hand-chosen segment, that the pairs are far above the resolution limit, and that sensitivity was not tested. Defend the narrow claim the text makes, a deeper dip along these segments, consistent with the insets, that the raw peaks support the same reading, and that for Figure 5.3 the validation camera shows the two beads at the same spacing.
- **Traps:**
  - Do not compare 0.72 with the Rayleigh 0.73; it is measured against the brighter bead and the conventional pair is not resolved.
  - Do not call the profiles a resolution measurement.
  - Do not cite the dip deepening without the peak rise.
- **Follow-ups:**
  - Why normalize at all? For display; the raw values are in the provenance files and tell the same story.
  - What is the smallest separation you resolve? Not measured (T-006).
  - Did the reconstruction place the Figure 5.3 beads apart? No: the validation image shows the same two beads at the same spacing (Figure D.3).
- **Status:** answerable
- **Tasks:** T-006, T-003
- **Concepts:** C-011
- **Text note:** The text gives the dip as a fraction of the brighter bead's maximum (0.72) and only then compares it with the fainter bead, which invites comparing 0.72 with the equal-peak Rayleigh dip, although the fainter peak in the plotted data is about 0.78 (overleaf/figures/ch05/profile-eyedrop-dense6.csv), so the dip is only about 7% below it.
- **Readiness:** not yet

### Q-026: Why integer shifts only?

- **Tier:** B
- **Kind:** weakness
- **Seats:** vision, evaluation
- **Question:** Every run uses $q=1$ and stride one, so all global and local displacements are integers and the linear interpolation of the warp only ever samples at integer offsets. With $\alpha\approx1.3$ pixels per resolution element, each view keeps up to half a pixel, about 1 µm, of misalignment. How much blur does this quantization add to $I_{rect}$, and why no sub-pixel estimate, such as the $q>1$ option you implemented or a parabolic fit to the score peak?
- **Variants:**
  - evaluation (R-evaluation-16): Did you try $q=2$ on any scene, and did the spots in the insets change?
- **Trigger:** Appendix A.2 (a_reconstruction_method.tex): "every run has $q=1$ and stride one"; Appendix A.1: "maximizes the raw cross-correlation over a bounded range of integer shifts".
- **Why it bites:** Integer shifts leave each view up to half a pixel off, in an undersampled system where half a pixel is a large fraction of the resolution. The implementation has a sub-pixel option, so the examiner will ask why it was never used and what the cost is.
- **Short answer:** Every run used $q=1$, so each view is aligned to the nearest pixel. Spread evenly over $\pm0.5$ px, the leftover is about 0.29 px RMS per axis, about 0.6 µm, which widens a 4 µm spot by about 6% (derived): small against the pixel limit. No $q=2$ run is recorded. A quadratic fit to the score peak would be cheap; $q=2$ as implemented needs about 2.8 GB per search tensor.
- **Full answer:** The blur. Rounding to the nearest pixel leaves a residual in $[-0.5,0.5]$ px per axis; uniform, its variance is $1/12$ px$^2$, RMS about 0.29 px, about 0.57 µm at $p\approx1.99$ µm (derived). Averaging 49 copies with such offsets convolves the image with a kernel of that spread; the spread does not shrink with 49. A spot of FWHM 2 px ($\sigma\approx0.85$ px) grows to $\sigma\approx0.90$ px, about 6% (derived; assumes a Gaussian spot and independent, uniform residuals).

  What $q=1$ gains. Linear interpolation at integer shifts reads exact pixels, so the warp adds no resampling blur (C-014). A sub-pixel warp would add interpolation blur unless it is done carefully.

  The options. The implementation's $q>1$ upsamples the matching, and the fields are resized and divided by $q$ (method note §5.5). The sweep tool's defaults include $q=1$ and 2 (method note §9.2); whether any recorded sweep used $q=2$ is not recorded. Memory: one float32 search tensor of $4q^2HWD^2$ bytes is about 2.79 GB for a $400\times400$ view at $q=2$, $m=8$ (a calculation, not a measurement; method note §13). Cheaper standard routes: a quadratic fit to the score peak, as Jeon et al. refine depth labels (pp. 1550–1551), or upsampled-DFT registration for the global stage (Guizar-Sicairos et al.). Neither is implemented; the global stage has "no continuous refinement" of the maximum (method note §4.1). Why $q=1$ throughout: [author: reason] (T-005(f)).

  The global stage is integer too, but the local stage re-aligns every view to $G$ at integer shifts, so the residual that reaches $I_{\mathrm{rect}}$ is the local one.
- **Evidence:**
  - overleaf/main/a_reconstruction_method.tex: Appendix A.1 (integer shifts), A.2 ("every run has $q=1$ and stride one"), Table A.1.
  - planning/open-questions.md: stride 1 in every run, resolved from run configs.
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §4.1, §5.5, §9.2, §13 (2.79 GB calculation).
  - literature/notes/jeon-2015-lenslet-light-field-depth.md (sub-pixel shifting; quadratic sub-label refinement, pp. 1550–1551).
  - literature/notes/guizar-sicairos-2008-efficient-subpixel-registration.md.
  - overleaf/main/b_derivations.tex: Appendix B.1 ($p\approx1.99$ µm; about 4 µm).
  - supporting-material/defense/concepts.md: C-011, C-014.
- **Concede or defend:** Concede that sub-pixel alignment was not used or tested and that a quadratic peak fit would have been cheap. Defend that the estimated quantization blur is small against the pixel-limited resolution and that integer shifts avoid interpolation blur.
- **Traps:**
  - Do not claim quantization blur was measured; the 6% is a derivation under stated assumptions.
  - Do not say $q=2$ was infeasible; it costs memory, and no run tried it.
- **Follow-ups:**
  - Would $q=2$ change the insets? Unknown; T-004 can add a $q=2$ rerun of one scene.
  - Is 0.29 px the right model of the residual? Only if the true shifts are spread evenly over pixel fractions.
- **Status:** needs-author-evidence
- **Tasks:** T-004, T-005
- **Concepts:** C-011, C-014
- **Text note:** none
- **Readiness:** not yet

### Q-027: Why weight dark and clipped views equally?

- **Tier:** B
- **Kind:** weakness
- **Seats:** optics, microscopy, vision, audience
- **Question:** The corner views in Figure 3.4 are nearly dark and the edge views clipped and vignetted, yet both averages weight all 49 views equally, zero-valued borders included. Why not weight views by signal or by registration confidence, or drop those whose correlation peak is not significant? Near the borders, after global shifts of tens of pixels, how many views contribute real data to each output pixel, and does that leave an intensity ramp in $G$ and $I_{rect}$?
- **Variants:**
  - optics (R-optics-22): At equal exposure, what is the SNR of $I_{rect}$ relative to the conventional image once read noise from 49 views is counted, and would weighting by aperture area or inverse variance do better?
  - microscopy (R-microscopy-08): Walk through the photon budget of one capture: what fraction reaches the light-field sensor, how it splits among the views, and what equal-weight averaging does to shot and read noise.
  - audience (R-audience-16): What shift does cross-correlation return for a view with no signal, what does it add besides noise, and did you try dropping or weighting the partial views?
- **Trigger:** Appendix A.1 (a_reconstruction_method.tex): "Both stage averages weight every view equally, including the zero-valued borders that alignment introduces."; Figure 3.4 caption (fig:raw-capture, PDF p. 25): "so the corner views are dark and the views at the edge of the grid are dimmer".
- **Why it bites:** Equal weights let dark and partial views add noise and possibly wrong copies at full weight, and zero borders dim the edges. Weighting is a textbook improvement, so its absence looks like an oversight, and the photon budget question exposes that no noise numbers exist.
- **Short answer:** Both averages weight all 49 views equally, zero borders included; I tried no other weights, and none is recorded. A nearly dark view adds little signal and its noise at 1/49 weight, and its correlation peak can follow noise. Weighting by signal or inverse variance would lower the noise; dropping the four corner views would lose almost no light (derived). Near the borders fewer views carry data, so both averages dim; I did not measure how much, and no photon budget is recorded.
- **Full answer:** What the outer views hold. The pupil image is 22.5 mm across and the $7\times7$ grid 21 mm (C-010). A corner cell's inner corner lies at $\sqrt{7.5^2+7.5^2}\approx10.6$ mm from the centre, inside the 11.25 mm radius, so only a sliver of the cell receives light (derived). Edge views are partial (Appendix B.2) and their field edges vignetted, by an unmeasured amount (Appendix C.2).

  What the alignment does with them. The global shift is the raw correlation peak of copies thresholded at 0.15 (0.10 for Figure 5.4) of the view's own maximum (Table A.1); in a nearly dark view the threshold keeps its brightest noise pixels, so the peak follows noise (derived). An all-zero correlation returns the first candidate, $(-b,-b)$ (method note §4.2). In the local stage, dim regions fall under the $0.1M$ floor and are scored by raw correlation (C-013); all-zero raw scores give zero displacement (Appendix A.2), although the method note's probe on a wholly blank view gave non-finite scores and a shift of one pixel (method note §14). The global shifts are saved but not tabulated; T-013 would list the dark views' shifts.

  Borders. Each global shift brings in a zero border (Appendix A.1), and the mean is not renormalized by the number of views with data, so the edges of $G$ and $I_{\mathrm{rect}}$ are dimmer (method note §4.2, §13). Figure 4.2's view (2,2) alone shifts by (16, 32) px; how many views contribute at each border pixel was not computed.

  Noise. For independent noise, the equal-weight mean has variance $\frac{1}{49^2}\sum_k\sigma_k^2$; weights proportional to each view's signal over its noise variance would lower it (derived). Read noise and photon counts are not in the thesis, and the laser power is not recorded (Appendix C.1; Table C.2 caption); the conventional image is taken on a different camera with a different exposure (Table C.2). So no SNR comparison at equal exposure can be made from the data.
- **Evidence:**
  - overleaf/main/a_reconstruction_method.tex: Appendix A.1 (equal weights, zero borders), A.2 (zero scores give zero displacement), Table A.1.
  - overleaf/main/03_light_field_microscope.tex: Figure 3.4 caption (corner views dark, edge views dimmer).
  - overleaf/main/b_derivations.tex: Appendix B.2 (partial views used).
  - overleaf/main/d_system_details.tex: Appendix C.1 (laser power not recorded), C.2 (vignetting not measured), Table C.2 (exposures; laser power not recorded).
  - overleaf/main/04_image_reconstruction.tex: Figure 4.2 caption ((16, 32) px).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §4.2 (zero borders in the mean; blank pair), §13, §14 (blank-input probe).
  - supporting-material/defense/concepts.md: C-010, C-013.
- **Concede or defend:** Concede that weighting or dropping views was not tried, that the dark views add noise and unchecked shifts, that border dimming was not measured, and that no photon budget exists. Defend that their weight is 1/49 each and that the corner views are four of 49.
- **Traps:**
  - Do not quote an SNR or a photon fraction; none is recorded.
  - Do not say the global shift of a blank view is zero; the tie rule gives $(-b,-b)$, a corner of the search range (method note §4.2). In the local stage all-zero scores do keep zero displacement (Appendix A.2).
- **Follow-ups:**
  - Would dropping the corner views change the figures? Likely little; not tested.
  - Why not normalize by the number of views with data? Not implemented (method note §13).
- **Status:** answerable
- **Tasks:** T-013
- **Concepts:** C-010
- **Text note:** none
- **Readiness:** not yet

### Q-028: How "pixel by pixel" is the local stage?

- **Tier:** B
- **Kind:** claim
- **Seats:** vision, prior-art, audience
- **Question:** You describe the local stage as refining the alignment pixel by pixel, but $\sigma_\ell$ is 11.5 to 20 px (about 23 to 40 µm) and the Gaussian is truncated at five $\sigma$, so each decision pools evidence from a window up to 200 px wide in a 400 px view. What is the effective spatial resolution of the displacement field, and how does it compare with the bead spacing in tissue, where you say the aberration changes from one bead to the next and where $\sigma_\ell$ was largest?
- **Variants:**
  - prior-art (R-prior-art-17): What is the smallest isoplanatic patch the displacement field can resolve, compared with the AO tiling criticized in Section 2.2? When two beads fall inside one window, whose shift does the window choose?
  - audience (R-audience-23): What is the actual spatial resolution of the displacement field? If two beads 10 µm apart need opposite shifts, can a window of that size give each its own?
- **Trigger:** Abstract (front/abstract.tex): "a local stage refines the alignment pixel by pixel"; Section 6.1: "here at every pixel and from the same capture"; Appendix A.2: "truncated at five standard deviations"; Table A.1 (PDF p. 44).
- **Why it bites:** "Pixel by pixel" in the abstract suggests per-pixel correction, while the windows span tens of micrometres. Tissue, where the text says the aberration changes from bead to bead, used the largest windows, so the claim and the setting pull in opposite directions.
- **Short answer:** The decision is per pixel; the evidence is not. Each score pools a Gaussian window, $\sigma_\ell$ 11.5 to 20 px, about 23 to 40 µm (derived), and each pixel takes the one candidate shift that best matches it, not a compromise. Two beads 10 µm apart needing different shifts each keep their own only if within a few percent in brightness (derived, simplified); otherwise the brighter bead's shift wins at both. So "pixel by pixel" overstates it; the tissue runs used the widest windows.
- **Full answer:** Numbers (Table A.1; $p\approx1.99$ µm). $\sigma_\ell=11.5$ px under the gel, 15 px for Figure 5.3 and 20 px for Figure 5.4: about 23, 30 and 40 µm (derived). Truncated at five standard deviations, the windows span about 115, 150 and 200 px, up to half a 400 px view; their FWHM, $2.355\sigma_\ell$, is about 27, 35 and 47 px, about 54, 70 and 94 µm (derived).

  Effective resolution. The argmax is winner-take-all over discrete candidates, so the field does not blend: it holds one candidate's shift and can switch abruptly between neighbouring pixels (Q-029). What the window sets is which structure dominates each pixel's choice, and that dominance changes on the scale of $\sigma_\ell$ (C-013). It was not measured.

  Two beads in one window (derived, Eq. A.5). Take a pixel on bead A, bead B 5 px (about 10 µm) away, and candidate shifts $s_A$ and $s_B$ that differ by more than a spot width, so each aligns one bead only. $\mathcal G[R]$ does not depend on $s$; assume the whole denominator is the same for both candidates, which holds for dim beads under the $0.1M$ floor, or when $s_A-s_B$ is roughly perpendicular to the line between the beads. Then the choice is between the numerators. A's overlap carries Gaussian weight 1 and B's $e^{-25/2\sigma_\ell^2}$, about 0.91, 0.95 and 0.97 for $\sigma_\ell$ 11.5, 15 and 20 px. For $\beta=1$ each overlap scales as the bead's brightness squared (it appears in both $R$ and $V_s$), so B's shift wins at A's own pixel once B is brighter than A by more than about 5%, 3% and 2%; with $\beta=2$ (Figure 5.4) the product goes as brightness cubed and the margin at $\sigma_\ell=20$ px falls to about 1%. In general the $\beta=1$ margin is $e^{d^2/4\sigma_\ell^2}-1$ for beads $d$ apart, so it grows quickly with separation: about 30% at $d=\sigma_\ell$. For bright beads, where the misaligned bead's place in the window also changes $\mathcal G[V_s^2]$, the margin runs from about zero to about twice these values, depending on the direction of $s_A-s_B$ (derived numerically for shift differences up to 8 px). Beads closer in brightness each keep their own shift near their own pixels, with an abrupt switch between them. If the two shifts differ by less than a spot width, both beads overlap under both candidates and the outcome is a shared shift, which may still sharpen both. Assumptions: equal brightness ratio in $R$ and in the view, compact spots, no third structure in the window; none of this was measured.

  Against AO tiling (Section 2.2). The window is a soft tile that slides with every pixel instead of a fixed grid; its size, not the pixel, sets the smallest patch it can follow (C-007).

  Tissue. Section 5.3 says the aberration changes from one bead to the next, and the tissue runs had $\sigma_\ell$ 15 and 20 px. How these were chosen is an author fact (T-005(c)); a rerun at half and double $\sigma_\ell$ would show what the choice does (T-004).
- **Evidence:**
  - overleaf/front/abstract.tex ("a local stage refines the alignment pixel by pixel").
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.1 ("here at every pixel and from the same capture").
  - overleaf/main/a_reconstruction_method.tex: Appendix A.2 (Gaussian truncated at five standard deviations; $\beta$), Table A.1 ($\sigma_\ell$).
  - overleaf/main/05_results.tex: Section 5.3 (aberration changes from one bead to the next).
  - overleaf/main/02_literature_review.tex: Section 2.2 (correction per tile).
  - overleaf/main/b_derivations.tex: Appendix B.1 ($p\approx1.99$ µm).
  - supporting-material/defense/concepts.md: C-007, C-013.
- **Concede or defend:** Concede that the abstract's "pixel by pixel" overstates the resolution of the correction, and that the widest windows were used where the text says the aberration varies fastest. Defend the per-pixel decision as a sliding window, finer than a fixed tiling, and the visible tissue improvement as what the setting achieved.
- **Traps:**
  - Do not say each bead gets its own shift, or that two beads get an averaged shift; the argmax picks one candidate.
  - Do not quote an effective resolution as measured; it is of order $\sigma_\ell$.
- **Follow-ups:**
  - Why not a smaller window in tissue? Author fact (T-005(c)); T-004 would show the effect.
  - What sets the lower limit on the window? Enough signal per window for a reliable peak; not studied.
- **Status:** needs-author-evidence
- **Tasks:** T-004, T-005
- **Concepts:** C-007, C-013
- **Text note:** The abstract's "pixel by pixel" and Section 6.1's "at every pixel" say where the decision is made, but neither says that the evidence comes from a Gaussian window $\sigma_\ell$ wide, tens of micrometres (Appendix A.2, Table A.1). One clause would prevent reading them as pixel-resolution correction. Information only.
- **Readiness:** not yet

### Q-029: Why a winner-take-all argmax with no regularization?

- **Tier:** B
- **Kind:** weakness
- **Seats:** vision, prior-art
- **Question:** At the board, write the local stage as an energy with a data term and a smoothness term on the displacement field, and show that your estimator is the case with zero smoothness weight. Which failure modes does that invite, and why is the Gaussian window a sufficient substitute for a regularizer? Show the full displacement field of one view: where does it jump between neighboring pixels, and what does the warped view look like there?
- **Variants:**
  - prior-art (R-prior-art-16): The local stage is particle image velocimetry in all but name, and that field settled sub-pixel peak fitting, peak locking, iterative window deformation and outlier validation; which did you adopt, and without outlier validation what stops a wrong argmax in a dim pixel from moving light to where there is no bead?
- **Trigger:** Appendix A.2 (a_reconstruction_method.tex): "the maximum is taken independently at each position" and "The implementation can also smooth the displacement fields afterwards, an option not used in this thesis."
- **Why it bites:** A dense field from an unregularized per-pixel argmax is the weakest form of the estimator in the vision literature, and the thesis shows no full field. Without outlier handling, a wrong match in a dim pixel can move light where there is no bead, which bears directly on whether the spots in Chapter 5 are beads.
- **Short answer:** Yes: as an energy, the local stage is a data term with zero smoothness weight, an argmax at each pixel (C-013). That invites jumps between neighbours, skipped or duplicated pixels in the warp, and in dim regions a wrong peak that moves light. The Gaussian window only makes neighbouring scores similar; it is not a regularizer. I adopted no PIV-style sub-pixel fitting or outlier validation, and no full field is shown (T-007, T-014).
- **Full answer:** The energy. $E(d)=\sum_{\mathbf x}-J(\mathbf x;d(\mathbf x))+\lambda\sum_{\mathbf x}\psi(\nabla d(\mathbf x))$; the thesis has $\lambda=0$, so the minimum decouples into an independent argmax per pixel (C-013; Appendix A.2: "the maximum is taken independently at each position"). Scharstein and Szeliski call this a local window method with winner-take-all; global methods add the smoothness term. Horn and Schunck add one because a single local measurement does not fix two unknowns.

  Failure modes.
  - Jumps: where two candidates score alike, neighbouring pixels can pick different shifts; the backward warp then skips or duplicates input pixels (C-014), which "can change the local shape and spacing of features" (Appendix A.2).
  - Flat scores (edges, uniform regions): the tie rule picks the first candidate in row-major order (method note §5.5).
  - Dim pixels: under the $0.1M$ floor the score is raw correlation with $G$ (C-013), which is small where $G$ is dark; a bright bead within $\pm8$ px can still win and be copied into the dim pixel. How often this happens was not measured.

  What the window does. Overlapping windows make neighbouring scores similar, so fields are smooth where one structure dominates; nothing penalizes a jump where it does not. The implementation can smooth the fields afterwards, an option not used (Appendix A.2; `disp_gauss_sigma` 0 in every run, `planning/open-questions.md`).

  PIV. None of its methods was adopted; the PIV literature is unread (T-014). Shifts are integer ($q=1$; Q-026).

  The full field. Figure 4.2 shows the fields of view (2,2) as arrows over two regions only; the whole $400\times400$ field and the warped view at its jumps are not shown (T-007(c)).
- **Evidence:**
  - overleaf/main/a_reconstruction_method.tex: Appendix A.2 (independent maximum; optional smoothing unused; shape and spacing can change; tie rules).
  - overleaf/main/04_image_reconstruction.tex: Figure 4.2 caption (two regions).
  - planning/open-questions.md: `disp_gauss_sigma` 0 in every run.
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §5.5 (tie rule, optional smoothing), §5.6, §13.
  - literature/notes/scharstein-2002-dense-stereo-taxonomy.md (local window methods, winner-take-all, global smoothness).
  - literature/notes/horn-schunck-1981-determining-optical-flow.md (smoothness term; one measurement, two unknowns).
  - supporting-material/defense/concepts.md: C-013, C-014.
- **Concede or defend:** Concede that the estimator is unregularized winner-take-all, that no outlier validation exists, that the failure modes are plausible and unmeasured, and that no full field is shown. Defend the window as an implicit local smoothing that works where one bright structure dominates, as in the bead scenes.
- **Traps:**
  - Do not call the Gaussian window a regularizer.
  - Do not claim the fields are smooth; they were not inspected for jumps.
  - Do not claim knowledge of PIV practice beyond the panel's description.
- **Follow-ups:**
  - Why not turn on the existing smoothing? Author fact (T-005(f)); not tested.
  - Would regularization change the insets? Unknown.
- **Status:** needs-author-evidence
- **Tasks:** T-007, T-014, T-005
- **Concepts:** C-013
- **Text note:** none
- **Readiness:** not yet

### Q-030: Why is each view part of its own reference, in a single pass?

- **Tier:** B
- **Kind:** weakness
- **Seats:** vision
- **Question:** The local reference $G$ is the mean of the globally aligned views, so it is blurred by exactly the residual misalignment you are trying to remove, and each view is part of its own reference. Why a single pass rather than iterating with $I_{rect}$ as the new reference, and why not a leave-one-out reference? If you iterated, what would keep the views from converging to a sharp but wrong image?
- **Variants:** none
- **Trigger:** Appendix A.1 (a_reconstruction_method.tex): "Since $G$ contains every aligned view, each view also contributes to its own local reference."
- **Why it bites:** A blurred, self-including reference and a single pass are both known weaknesses of registration to a mean. The examiner wants to see that the author knows the bias, the cheap fix, and the danger of iterating without an anchor.
- **Short answer:** One pass; I tried neither iteration nor leave-one-out, and none is recorded. Each view weighs 1/49 in its own reference, a small but real pull toward itself; Shum and Szeliski downweight for the same reason. Leave-one-out is one line: $(49G-V_k)/48$. Iterating on $I_{\mathrm{rect}}$ would sharpen the reference, but with no regularization or anchor the views could lock onto a sharp, wrong image.
- **Full answer:** Self-reference. $G$ is the equal-weight mean of all aligned views, so each view is matched to a reference that contains it with weight $1/N^2=1/49$ (Appendix A.1; C-012). Where 48 other views carry the structure, the bias is small; where few views carry it, near borders or in dim parts, the view's own copy weighs relatively more (derived). Shum and Szeliski meet the same effect in mosaicking and downweight the local motion by $n/(n+1)$ (p. 957). The implementation has no leave-one-out (method note §6); $G_{-k}=(N^2G-V^g_k)/(N^2-1)$ is a one-line change (derived).

  Blurred reference. $G$ is blurred by what the global stage leaves. Matching to a blurred spot still places each view near the spot's centre, the mean position, if the blur is roughly symmetric (derived, first order); its cost is a flatter score, so less precise shifts.

  Iterating. A second pass with $I_{\mathrm{rect}}$ as the reference would match to a sharper target. With $\lambda=0$ (C-013) nothing stops the pass from reinforcing whatever the first pass made, for example a bead duplicated by a converging field (C-014): all views would agree on it, and agreement is what the score rewards. Guards: keep one view fixed (the implementation's `center_view` mode, method note §6), add smoothness, stop after a fixed number of passes, or check against an independent image (the validation camera; T-003). None was tried.

  Why one pass: [author: reason] (T-005(f)). T-004 would add a leave-one-out run and a second pass on one scene.
- **Evidence:**
  - overleaf/main/a_reconstruction_method.tex: Appendix A.1 ("each view also contributes to its own local reference"), A.2.
  - overleaf/main/04_image_reconstruction.tex: Figure 4.2 caption ($G$ includes the selected view).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §6 (reference modes; the global-average reference includes the moving view), §8.
  - literature/notes/shum-1998-panoramic-mosaics-global-local.md (p. 957, $n/(n+1)$).
  - supporting-material/defense/concepts.md: C-012, C-013, C-014.
- **Concede or defend:** Concede the self-reference, the single untested pass and the missing leave-one-out. Defend that the bias is 1/49 where the structure is shared, and that iterating without an anchor or a regularizer would be riskier than one pass.
- **Traps:**
  - Do not say iterating would certainly improve the result.
  - Do not say the self-reference was corrected; it was not.
- **Follow-ups:**
  - How large is the self-pull in practice? Not measured; the leave-one-out rerun of T-004 would show it.
  - What about the turbulence literature's iterated references? Unread (T-014; Q-031).
- **Status:** needs-author-evidence
- **Tasks:** T-004, T-005, T-014
- **Concepts:** C-012
- **Text note:** none
- **Readiness:** not yet

### Q-031: Registration to the mean is the turbulence-imaging pipeline

- **Tier:** B
- **Kind:** prior-art
- **Seats:** vision, prior-art
- **Question:** Registering each frame non-rigidly to the average and then averaging is the standard pipeline for imaging through anisoplanatic atmospheric turbulence (for example Zhu and Milanfar), its rigid half is classical shift-and-add from speckle astronomy, and Gaussian-windowed per-pixel correlation is the core of digital image correlation and PIV. Chapter 2 cites none of this, and Chapter 1 cites panoramic mosaicking instead. With views in the pupil in place of frames in time, what does your method do that this literature does not?
- **Variants:**
  - vision (R-vision-22): Those methods moved from per-pixel block matching to regularized flow or B-spline warps because of noise and a blurred reference; which of their lessons apply to your 49 views, and which do not because your views differ in blur, not only in position?
- **Trigger:** Chapter 1 (01_introduction.tex): "Our reconstruction method estimates and undoes these shifts in one global-then-local sequence"; Section 6.2: "For 2D scenes, this fills the gap identified in".
- **Why it bites:** If the method is a known pipeline from other fields, the novelty claim in Section 6.2 shrinks to an application, and a thesis that cites none of that literature looks unaware of it.
- **Short answer:** I have not read that literature; it should be checked and, if it fits, cited (T-014). As you describe it, registering to the mean and averaging is theirs. What differs is the data: our 49 views are simultaneous, through known pupil segments, so their shifts are wavefront slopes at known positions and can be checked against one wavefront; and no view is sharper than $NA_{view}$. The contribution is the application, a snapshot FLFM without a PSF, not the registration algorithm.
- **Full answer:** What I cite. Chapter 1 cites Shum and Szeliski for the global-then-local structure (global adjustment, then local deghosting flow averaged across image pairs). Bergen et al. is in the notes for hierarchical global-plus-local motion. Turbulence imaging, speckle shift-and-add, and DIC or PIV are not in the notes or the bibliography (T-014); everything said about them here is from the panel's description.

  What differs, from the thesis side.
  - Simultaneity: one exposure (Chapter 2); the views differ by pupil segment, not by time.
  - Known geometry: each view's shift is the mean slope over a known segment (Section 4.1; C-003), so the 49 shifts must be consistent with one wavefront, a constraint the thesis has not used (Q-022, T-013).
  - Parallax: the views also shift with depth (Section 3.3), which time frames of a static scene do not.
  - Blur: every view has the small aperture $NA_{view}$ and the same diffraction blur; the views differ mainly in position, up to the phase within each segment (Section 4.1). No view is sharper than the others.

  Lessons that apply: a regularized field and outlier validation (Q-029), a reference that is not blurred or self-including, or is iterated with care (Q-030), and sub-pixel estimates (Q-026). None was adopted.

  The contribution. Section 6.2 says the method fills the gap of Chapter 2 for 2D scenes; that claim is about FLFM and single-exposure correction without a PSF, not about the registration algorithm, which should be credited to this older literature once read.
- **Evidence:**
  - overleaf/main/01_introduction.tex (global-then-local sequence; Shum and Szeliski).
  - overleaf/main/02_literature_review.tex (gap sentence).
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.2 ("For 2D scenes, this fills the gap").
  - overleaf/main/04_image_reconstruction.tex: Section 4.1.
  - overleaf/main/03_light_field_microscope.tex: Section 3.3.
  - literature/notes/shum-1998-panoramic-mosaics-global-local.md (pp. 955–957).
  - supporting-material/defense/concepts.md: C-003, C-012.
  - supporting-material/defense/author-tasks.md: T-014 (the turbulence, shift-and-add and PIV literature is unread).
- **Concede or defend:** Concede that the registration-to-the-mean pipeline predates the thesis, that its literature is unread and uncited, and that its lessons were not adopted. Defend the application: simultaneous views with known geometry in a snapshot FLFM, a setting where a wavefront-consistency check is available.
- **Traps:**
  - Do not describe Zhu and Milanfar or PIV methods in detail; they are unread.
  - Do not claim the registration algorithm is new.
- **Follow-ups:**
  - Which of their methods would you try first? Answer after T-014.
  - Is the known geometry used anywhere? Not yet; T-013 would use it.
- **Status:** needs-author-evidence
- **Tasks:** T-014
- **Concepts:** C-012
- **Text note:** Chapters 1 and 2 cite panoramic mosaicking for the global-then-local structure but no work on registration to a mean in turbulence imaging, speckle shift-and-add, or PIV; whether to add them depends on T-014. Information only.
- **Readiness:** not yet

### Q-032: Is the abstract's "multiple exposures" sentence true?

- **Tier:** B
- **Kind:** claim
- **Seats:** prior-art
- **Question:** The abstract states that every method that measures a field-varying aberration needs multiple exposures. Solar multi-conjugate AO reads field-dependent slopes from several sub-fields of one wide-field correlating Shack–Hartmann frame, deconvolution from wavefront sensing records the sensor and the image in the same instant, and single-image space-variant blind deconvolution exists. Is the sentence true as written, which word would you change, and does the gap still stand after that change?
- **Variants:** none
- **Trigger:** Abstract (front/abstract.tex): "Methods that measure an aberration that varies across the field, in hardware or computationally, do so from multiple exposures."
- **Why it bites:** The abstract's sentence is the thesis's motivation in one line. If one counterexample breaks it, the examiner questions the gap; a prior-art examiner will know several.
- **Short answer:** Not as written. Chapter 2's gap sentence is narrower and is what I defend: no method I read corrects a spatially varying aberration from a single exposure without a PSF, a corrector or scanning. Without those conditions the sentence fails at least for VsLFM (Lu et al. 2023): multi-site digital AO from one snapshot, using PSFs and training on scanned data. I would make the abstract match Chapter 2. Your examples I have not read (T-009).
- **Full answer:** The two sentences. Abstract: "Methods that measure an aberration that varies across the field, in hardware or computationally, do so from multiple exposures." Chapter 2: "none of the methods corrects a spatially varying aberration from a single exposure without a PSF, a corrector or scanning."

  The counterexample I have read. VsLFM: one exposure, no physical scanning, "multi-site digital adaptive optics" (Lu et al. 2023, p. 736), with a network trained on scanned acquisitions and PSFs as a physical prior in the reconstruction (pp. 736, 740). It breaks the abstract's sentence but not Chapter 2's ("without a PSF"). It is not cited in the thesis (Q-017).

  The panel's examples, unread. Solar multi-conjugate AO, deconvolution from wavefront sensing and single-image space-variant blind deconvolution are not in the notes. As the panel describes them, the first uses correctors and the second a wavefront sensor and a deconvolution; the third estimates PSFs. If so, they fall outside the Chapter 2 sentence too, but that is to be checked (T-009). Chapter 2 mentions multiconjugate AO only through Hampson et al. ("several correctors").

  The fix. Replace the abstract's sentence with one that carries Chapter 2's conditions, for example: methods that correct an aberration varying across the field need several exposures, a PSF model or a hardware corrector. Then the gap is what Chapter 2 claims, for the methods it reviews.
- **Evidence:**
  - overleaf/front/abstract.tex ("do so from multiple exposures").
  - overleaf/main/02_literature_review.tex (gap sentence; multiconjugate AO "several correctors").
  - literature/lu 2023 Virtual-scanning light-field microscopy for robust snapshot high-resolution volumetric imaging.pdf (p. 736: snapshot, multi-site DAO, Vs-Net trained on sLFM; p. 740: PSF-based tomography with DAO).
  - literature/notes/hampson-2021-adaptive-optics-primer.md (PDF p. 6, multiconjugate AO).
  - planning/reference-reading-plan.md: item 6, gap-claim challenge check.
  - supporting-material/defense/errors-found.md (introduction: this sentence is treated as debatable, not as an error).
  - supporting-material/defense/concepts.md: C-009.
- **Concede or defend:** Concede that the abstract's sentence is too broad and that VsLFM breaks it. Defend the Chapter 2 gap, with its conditions, for the methods reviewed, pending the reading of T-009.
- **Traps:**
  - Do not defend the abstract's wording.
  - Do not describe MCAO, DWFS or blind deconvolution methods as read.
  - Do not claim to be the first snapshot method with field-varying digital AO; VsLFM is one.
- **Follow-ups:**
  - Why does "without a PSF" matter? No PSF model to get wrong (Section 6.2; Q-013).
  - Is VsLFM's training on scanned data a second exposure? For training, yes; not at imaging time.
- **Status:** needs-author-evidence
- **Tasks:** T-009
- **Concepts:** C-009
- **Text note:** The abstract's sentence is broader than the Chapter 2 gap sentence ("from a single exposure without a PSF, a corrector or scanning"); VsLFM (Lu et al. 2023, p. 736), not cited in the thesis, contradicts the abstract's wording but not Chapter 2's. Information only; errors-found.md treats the sentence as debatable.
- **Readiness:** not yet

### Q-033: Which tilt does the correlation measure?

- **Tier:** B
- **Kind:** concept
- **Seats:** optics, audience
- **Question:** Your model replaces each segment's wavefront by its mean slope, the G-tilt that a sub-image centroid follows, but your estimator is the peak of a cross-correlation, which follows the peak of the sub-aperture PSF, closer to the best-fit plane (Z-tilt); with coma inside a segment the two differ. Explain at the board which tilt the cross-correlation measures, which one the reconstruction actually removes, and whether the difference matters once the views are averaged.
- **Variants:**
  - optics (R-optics-03): You zero every pixel below 15% of the maximum before correlating; which part of an asymmetric sub-aperture PSF then drives the estimated shift?
- **Trigger:** Figure 4.1 caption (fig:aberration-segments, PDF p. 28): "within each segment, the approximation is a tilted plane with the segment's mean slope, which shifts that view"; Section 4.1: "we approximate the phase by a linear ramp of the same mean slope".
- **Why it bites:** The shift model and the shift estimator are described in different terms, mean slope and correlation peak. An optics examiner who knows G-tilt from Z-tilt will check whether the author knows which one the method removes and what the difference does to the average.
- **Short answer:** The model removes the mean slope, the tilt a centroid follows. The estimator is a correlation peak of thresholded copies, which follows the bright core; with coma inside a segment the two differ (C-004). The reconstruction removes what the correlation measures, so views are aligned on their cores; after averaging the cores coincide and the skewed tails add to a halo. I did not measure the difference.
- **Full answer:** Two tilts. G-tilt is the mean gradient of $W$ over the segment, and it moves the centroid of the view's point image. Z-tilt is the best-fit plane. With only even residuals inside the segment (defocus, astigmatism), the point image is symmetric and both coincide with the peak. An odd residual, coma-like, skews it, so peak and centroid separate (C-004).

  What the estimator follows. The global shift maximizes the raw cross-correlation of copies thresholded at 0.15 (0.10 for Figure 5.4) of each view's own maximum (Appendix A.1); the local score uses a 0.05 threshold (Table A.1). Correlation is dominated by bright overlap, and the threshold removes the dim tail of an asymmetric image, so the estimate leans toward the core (derived). It is also relative: each view is matched to $V_{cc}$, then to $G$, which carry their own skew. Ji et al. use the centroid for isolated objects and correlation for complex scenes (note, p. 2).

  What is removed. The applied shifts are the measured ones (Eqs. 4.1–4.3), so the reconstruction removes a core-following tilt, not exactly the mean slope of Figure 4.1's caption.

  After averaging. Aligned on cores, the 49 copies stack their peaks, and their tails, skewed in different directions in different views, spread around the spot. Aligned on centroids, the cores would scatter instead. For compact spots, core alignment is the better choice; for integrated position or photometry, the centroid would be (derived, qualitative). The size of the difference depends on the residual within a segment, which the thesis does not estimate (C-004).
- **Evidence:**
  - overleaf/main/04_image_reconstruction.tex: Section 4.1 ("we approximate the phase by a linear ramp of the same mean slope"), Figure 4.1 caption (mean slope), Eqs. 4.1–4.3.
  - overleaf/main/a_reconstruction_method.tex: Appendix A.1 (raw cross-correlation of thresholded copies), Table A.1 (thresholds).
  - literature/notes/ji-2010-adaptive-optics-pupil-segmentation.md (centroid for isolated objects, correlation for complex samples).
  - supporting-material/defense/concepts.md: C-003, C-004.
- **Concede or defend:** Concede that the model is stated as mean slope while the estimator follows the core, that the thesis does not say so, and that the difference is unmeasured. Defend core alignment as the choice that makes spots compact, which is what the results show.
- **Traps:**
  - Do not say the correlation measures the centroid.
  - Do not quantify the difference; there is no estimate of the residual.
- **Follow-ups:**
  - Would a lower threshold move the estimate toward the centroid? Plausibly; not tested.
  - Does this matter for the local stage? Yes, the same way, per window.
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-003, C-004
- **Text note:** Section 4.1 and the Figure 4.1 caption model each shift as the segment's mean slope, while Eq. 4.1 estimates it by a correlation peak of thresholded copies; the thesis does not say that the two can differ when the residual within a segment is odd (C-004). Information only.
- **Readiness:** not yet

### Q-034: Is the view grid pitch 400 or 411 pixels?

- **Tier:** B
- **Kind:** weakness
- **Seats:** optics, vision
- **Question:** With a 3 mm lenslet pitch and $M_{cam}=0.375$, neighboring views should be 1.125 mm, about 411 pixels of 2.74 µm, apart on the sensor, yet the extraction grid uses 400. Which is right? A grid error of about 10 px per lenslet produces a shift linear in view index, exactly the signature of defocus, which the global stage absorbs; how much of the (16, 32) px shift of view (2,2) is that?
- **Variants:**
  - vision (R-vision-03): A pitch error in the grid, a small defocus and a field-independent aberration all produce shifts that grow with distance from the center; regress the 49 global shifts on view position: what fraction is the linear term, and does the residual exceed the integer-pixel quantization?
- **Trigger:** Appendix C.5 (d_system_details.tex): "$7\times7$ views spaced 400~pixels apart, centered at column 2723, row 2346 of the sensor"; Appendix C.1: "$M_{cam}=0.375$"; Appendix B.1: "$p\approx1.99~\mu$m".
- **Why it bites:** The design numbers of Appendix C.1 put neighbouring views about 411 px apart on the sensor, and Appendix C.5 cuts them 400 px apart. The difference is a shift that grows linearly with view index, the same map as defocus, so part of what the global stage "corrects", and part of the (16, 32) px of Figure 4.2, may be the extraction grid and not the sample.
- **Short answer:** I don't know which is right. The design predicts about 411 px, 3 mm times 0.375 over 2.74 µm; the grid uses 400; no measurement of the pitch is recorded. For the images it hardly matters: a grid offset translates each view by about 10.6 px per cell, which the global stage removes. For reading the shifts it matters: in view (2,2) the grid alone predicts about 21 px per axis, against the measured (16, 32), leaving about (−5, +11).
- **Full answer:** The two numbers. The design gives a view pitch on the sensor of $d_{MLA}M_{cam}=3~\text{mm}\times0.375=1.125$ mm, about 410.6 px of 2.74 µm (C-010, derived from Appendix C.1). The extraction grid is 400 px (Appendix C.5). The 411 px is not in the thesis; `planning/open-questions.md` records the difference, about 3%, and closed the sampling check on 2026-11-29 without a pitch measurement. A 400 px pitch would mean $M_{cam}\approx400\times2.74/3000\approx0.365$, 2.6% below 0.375 (derived). The design value is not a measurement either: the part number of the 400 mm relay lens and the lens spacings are not recorded (Appendix C.1). How the 400 px was set: [author: by hand, or from the detected view circles] (T-005(g)). The interactive extraction path derives the pitch from the radius of detected circles, a software default and not a lattice fit (method note §3.2); whether this grid came from it is not recorded. The grid is also axis-aligned (method note §3.3), so a rotation of the array on the sensor would add a tangential term (Q-021).

  What it does to the reconstruction. If the true pitch is about 410.6 px, the content of view $(i,j)$ sits about $10.6\,(i-4,\,j-4)$ px off the centre of its cell, outward (one-based indices, centre (4,4)): up to about 32 px per axis in the outer views (derived). That is a translation per view, inside the global bounds of 54 and 88 px (Table A.1), so the global stage removes it with whatever else displaces the view. The field, about 276 px (C-010), plus 32 px still lies inside the 400 px cell ($138+32=170<200$; derived, design values), so the grid cuts off no part of the field. $G$ and $I_{\mathrm{rect}}$ are therefore not expected to change much with the right pitch, apart from the zero borders.

  What it does to the interpretation. The offset is radial and linear in view index, the defocus map of C-008, so the 49 global shifts cannot separate it from defocus. For view (2,2), two cells from the centre on both axes, the grid alone predicts about $(21,21)$ px against the measured $(16,32)$ px, leaving about $(-5,+11)$ px (Q-021; C-003; derived from design values, one view). A second view points the same way. The provenance of Figure 3.4 records a normalized cross-correlation of crops of views (4,4) and (1,4) of the Figure 5.3 capture: about 24 px up and 8 px left, where the grid alone predicts about 32 px up (three cells) and nothing sideways (derived). Read as grid alone, both views give about 8 px per cell along the rows, a row pitch near 408 px (derived). But both also hold defocus and sample aberration, and two views of two scenes decide nothing.

  The regression of the vision variant (the 49 global shifts against a translation plus terms linear in view position, the residual against about 0.29 px RMS from integer rounding) is T-013(a); none is recorded. Its linear term would hold the grid offset, defocus and any grid rotation together; only the pitch measurement of T-008(b) separates the grid from defocus.
- **Evidence:**
  - overleaf/main/d_system_details.tex: Appendix C.1 ($M_{cam}=0.375$; 2.74 µm pixels; 3 mm pitch; part number of the 400 mm lens and the lens spacings not recorded), Appendix C.5 ($7\times7$ views, 400 px apart, centre (2723, 2346); axis set by "center, pitch and orientation").
  - overleaf/main/a_reconstruction_method.tex: Appendix A.1 (shift convention), Table A.1 (bounds $b$).
  - overleaf/main/04_image_reconstruction.tex: Figure 4.2 caption ((16, 32) px; one-based indices).
  - planning/open-questions.md: sampling row (400 px against about 411 px, about 3%; closed 2026-11-29).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §3.2 (pitch from the detected circle radius, a software default), §3.3 (axis-aligned square grid).
  - research-context/result-provenance/fig_raw_capture_chicken_sparse.yaml: view_choice (about 24 px up and 8 px left between views (4,4) and (1,4)).
  - supporting-material/defense/concepts.md: C-003, C-008, C-010.
  - supporting-material/defense/author-tasks.md: T-005, T-008, T-013.
- **Concede or defend:** Concede that no pitch measurement is recorded, that the grid offset and defocus are confounded in the global shifts, and that Figure 4.2's shift is not a clean measure of the gel. Defend that a pitch error is a pure translation per view, removed by the global stage and leaving the field inside its cell, so the reconstructed images hardly depend on it.
- **Traps:**
  - Do not cite the thesis for 411 px; it appears only in the planning record and in this derivation.
  - Do not say that 400 px is wrong; neither number is measured.
  - Do not present (16, 32) px, or the 24 px of view (1,4), as sample aberration.
  - Do not say the grid offset degrades $G$ or $I_{\mathrm{rect}}$.
- **Follow-ups:**
  - How would you measure the pitch? Locate the centres of the 49 views in one capture and fit a lattice (T-008(b)).
  - Would the right grid change the figures? Little: the global shifts would change by the offset and the zero borders with them; the alignment itself would not (derived).
- **Status:** needs-author-evidence
- **Tasks:** T-005, T-008, T-013
- **Concepts:** C-008, C-010
- **Text note:** Appendix C.5 gives the 400 px grid and Appendix C.1 the numbers that predict about 411 px, but the thesis does not mention the difference. `planning/open-questions.md` (sampling row) says it is "stated in Appendix D", the former name of Appendix C; the current Appendix C.5 does not state it. One sentence there would pre-empt the question. Information only.
- **Readiness:** not yet

### Q-035: Was the pupil relay ever verified?

- **Tier:** B
- **Kind:** weakness
- **Seats:** optics, microscopy
- **Question:** The whole FLFM model assumes the lenslets sit in a plane conjugate to the back pupil, yet that pupil lies inside the objective, the tube lens is not the 200 mm the objective was designed for, and the lens spacings were never recorded. How did you verify that the array is at the pupil image and the system telecentric, and what would a misplacement do to the views: would the global and local stages silently absorb it as aberration?
- **Variants:**
  - optics (R-optics-15): How did you verify that the intermediate image sits at the front focal plane of the Fourier lens and that the camera relay images the lenslets' focal plane? Each misplacement leaves a signature: a non-collimated beam at the array, pupil wander with field, or defocused views.
- **Trigger:** Appendix C.1 (d_system_details.tex): "The lens spacings and camera positions are not recorded either: each was set by optical alignment of the bench, not by a measured distance."
- **Why it bites:** The shift model assumes the array sits in a plane conjugate to the back pupil. Appendix C.1 says the spacings were set by alignment and not recorded, and the tube lens is not the objective's design length. If the array is off the pupil image, the instrument itself makes shifts that vary across the field, and the method would correct them as if they came from the sample.
- **Short answer:** No verification is recorded. The lens spacings were set by aligning the bench, not by measured distances; the relays are meant to be 4f, and no collimation or telecentricity check is on file. Indirect signs fit the design: Figure 3.4 shows a round pupil image about 7.5 lenslets wide, and $G$ forms compact spots. A misplaced array would make the shifts vary across the field, and yes, the stages would absorb that as aberration.
- **Full answer:** What is recorded. The lens spacings and camera positions were set by optical alignment of the bench, not by measured distances, and the design values come from paraxial ray-tracing scripts (Appendix C.1). The tube lens is 250 mm against the objective's nominal 200 mm, for room on the bench (Appendix C.1). The author's design account calls the relays "true 4f systems", a stated intention, not a measurement (`research-context/physical-system-composition.md`, Design intent). How the array was placed at the pupil image and the camera focused on the lenslet focal plane: [author: procedure, and any collimation or telecentricity check] (T-005(g)); none is recorded.

  Indirect signs, not verification. Figure 3.4 shows a round pupil image about 7.5 lenslets wide over the grid, with dark corner views, as the design predicts for a 22.5 mm pupil image on a 3 mm pitch (C-010). Global alignment turns most beads into compact spots under the gel (Section 5.2), which suggests the views are not badly defocused. The outermost views show a smaller field, which Appendix C.2 attributes to the Fourier lens and filters exceeding their clear apertures. None of this measures where the array sits along the axis.

  What a misplacement would do (reasoning, none measured; C-001).
  - Array off the pupil image: a lenslet sees a different part of the pupil for different field points, so the segment behind each view drifts across the field. Even a field-uniform aberration such as defocus then gives view shifts that vary across the field, because each shift is the mean slope over the part of the pupil the light actually crosses (C-003). Vignetting would also vary across the field.
  - Native image off the front focal plane of the Fourier lens: the beam at the array is no longer collimated. Through the axial magnification $M^2=2500$ (as used in Appendix B.2), an offset $\delta$ of the native image acts like an object defocus of about $\delta/M^2$, 0.4 µm per mm (derived). Focusing the sample compensates it; what is left appears mainly as a radial, defocus-like map of view shifts, which the global stage absorbs with the sample's defocus (C-008). Blur within the views appears only beyond a view's axial range, about 26 µm from diffraction alone (Table B.1) or about 46 µm with the pixel term (Appendix B.3), that is, a native-image offset of about 65 to 115 mm (derived, $26\times2500$ µm and $46\times2500$ µm). If the offset comes from a misplaced Fourier lens, the pupil image also moves along the axis, with the effect of the first bullet.
  - Camera off the lenslet focal plane: each view is defocused on the sensor, a blur within every view that no shift removes.
  - Unequal magnification between views: a displacement that grows across each view, which one translation cannot follow and the local stage absorbs (C-008).

  Would the stages absorb it? Yes, for anything that displaces a view relative to the central view, as a whole or across the field; no, for blur. They report it as part of the correction, together with the sample's (Q-012). A bare-slide capture reconstructed with the same settings (T-008(a)) would measure the instrument's own shifts, relay errors included.
- **Evidence:**
  - overleaf/main/d_system_details.tex: Appendix C.1 (spacings and camera positions set by alignment, not recorded; 250 mm tube lens against 200 mm nominal; design values from ray-tracing scripts), Appendix C.2 (outermost views show a smaller field; loss not measured).
  - overleaf/main/03_light_field_microscope.tex: Section 3.5 (relays), Figure 3.3, Figure 3.4 caption (round pupil image about 7.5 lenslets wide; corner views dark).
  - overleaf/main/05_results.tex: Section 5.2 (compact spots in $G$).
  - research-context/physical-system-composition.md: Design intent (author, 2026-11-18: the relays are "true 4f systems"; stated, not measured).
  - supporting-material/defense/concepts.md: C-001, C-003, C-008, C-010.
  - supporting-material/defense/author-tasks.md: T-005, T-008.
- **Concede or defend:** Concede that no measurement verifies the pupil relay, that a misplacement would make shifts the stages absorb without telling them from the sample's, and that blur from a misplaced camera would stay. Defend that the raw frame matches the design's pupil image and that the beads form compact spots in $G$, which a badly defocused system would not allow.
- **Traps:**
  - Do not claim the system is telecentric or the array exactly at the pupil image; neither is measured.
  - Do not say the 4f arrangement was checked; it is the design intent.
  - Do not say the method cannot be fooled by the instrument; it corrects instrument shifts without separating them.
- **Follow-ups:**
  - How would you check it now? A bare-slide run (T-008(a)): with no sample, shifts that vary across the field, beyond the grid offset of Q-034, point to the instrument.
  - Does the 250 mm tube lens matter? It sets $M=50$ and the size of the pupil image; whether it adds aberration with this objective is not recorded.
- **Status:** needs-author-evidence
- **Tasks:** T-005, T-008
- **Concepts:** C-001
- **Text note:** none
- **Readiness:** not yet

### Q-036: Beyond sparse beads: what about real biological scenes?

- **Tier:** B
- **Kind:** scope
- **Seats:** microscopy, vision, evaluation
- **Question:** Your scenes are bright point emitters on a dark background, the easiest case for block matching, while the title promises "aberrated fluorescent scenes" with no limit and the abstract "2D fluorescent scenes". For a line-like or extended structure, local correlation suffers from the aperture problem, and in uniform regions it has no information. What would the local stage return along an edge or inside a uniform region, and why should we expect the method to work beyond beads?
- **Variants:**
  - microscopy (R-microscopy-19): The method resolves about 4 µm and was shown only on dried 2 µm beads lying under, not inside, the aberrating material; which concrete biological measurement would it enable today, at what labeling density, and what would you image first?
  - evaluation (R-evaluation-20): What evidence do you have for extended or dense structure, and inside one Gaussian window of $\sigma_\ell=11.5$ px, how much contrast does the score need to pick the right shift?
- **Trigger:** Title page (misc/thesis-fields.tex): "Recovery of Aberrated Fluorescent Scenes"; Section 6.3 (06_discussion_and_conclusions.tex): "Our bead scenes are sparse, with bright, point-like emitters on a dark background, so each bead is easy to find in every view."; Chapter 1: "such as subcellular processes".
- **Why it bites:** The title names fluorescent scenes in general, the abstract 2D ones, and every result is a sparse, flat bead field. Block matching is known to fail along edges and in flat regions, so the examiner asks whether the method generalizes at all and what biological use it has now.
- **Short answer:** The title names the problem; what I demonstrated is flat bead scenes. My evidence is beads only, and Section 6.3 says so: sparse, bright emitters on a dark background are the easy case. Along an edge the score is flat in the edge direction, so noise or the tie rule sets that component; in a uniform region both, which does no harm inside but can move its boundaries. I have no evidence for extended structure; Section 6.3's stripe illumination is a proposal, with no test recorded.
- **Full answer:** What the title covers. It names the aim, correcting aberrated fluorescent scenes, and since 2026-12-16 no longer says "2D", because nothing in the shift model is specific to a plane and 3D is the natural extension (`planning/writing-log.md`, 2026-12-16). The demonstrated scope is stated in the text: the abstract and Chapter 1 say 2D, and Chapter 6 opens with "2D fluorescent scenes" and closes on "2D bead scenes". So the title is wider than the evidence, and the text says by how much. The 3D side is Q-020.

  What the thesis shows. Four scenes, all 2 µm beads dried on a slide, under gel or under chicken tissue (Appendix C.4). Section 6.3 states the limit: "Our bead scenes are sparse, with bright, point-like emitters on a dark background, so each bead is easy to find in every view", while biological samples are dimmer, denser and extended and "give the alignment less contrast". Chapter 1's "subcellular processes" motivates the field; it is not a claim of the thesis. The abstract names the beads after its claim.

  What the local stage returns (C-013; method note §5.5, §13).
  - Along an edge or a line: shifting along it barely changes the score, so the component along the line is set by noise or, on exact ties, by the first candidate in row-major order, which biases ambiguous matches toward negative shifts. The component across the line is well determined.
  - In a uniform region: the score is flat in both directions. All-equal scores take the first candidate; all-zero raw scores keep zero displacement (Appendix A.2). Inside a truly uniform region a wrong shift copies equal values and does no visible harm; at its boundaries and along textured lines it can move or duplicate content (C-014; derived). The method note's summary: "A field can exist without reliable correspondence."
  - Mixed structure: each pixel's shift follows the brightest structure in a Gaussian window of $\sigma_\ell$ 11.5 to 20 px, about 23 to 40 µm (derived); for two features a few pixels apart, a brightness difference of a few percent decides (Q-028, derived).

  Evidence for denser scenes. Only bead clusters: the cyan inset of Figure 5.1, where $G$ already shows four spots, and the bright cluster of Figure 5.4, which the global stage separated (Sections 5.2, 5.3). No extended or line-like scene is in the thesis, and no study of how much contrast the score needs is recorded.

  Why expect it to work beyond beads. As it stands, only for scenes that keep what beads give: isolated bright features in every view. Neither the shift model nor the global stage needs beads, only structure to match. At a pixel-limited resolution of about 4 µm per view (C-011; E-001), the method suits sparse, bright labels; Section 6.3's stripe illumination is the proposed route to denser scenes, and no biological measurement is shown.
- **Evidence:**
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.3 (sparse bead scenes; biological samples give the alignment less contrast; stripe illumination).
  - overleaf/main/01_introduction.tex ("such as subcellular processes").
  - overleaf/misc/thesis-fields.tex (title); overleaf/front/abstract.tex (2D fluorescent scenes; beads under gel and tissue).
  - overleaf/main/06_discussion_and_conclusions.tex: opening ("We corrected aberrations in 2D fluorescent scenes"), last paragraph ("2D bead scenes").
  - planning/writing-log.md: row 2026-12-16 (title without "2D"; "2D" kept in the abstract and Chapter 1).
  - overleaf/main/d_system_details.tex: Appendix C.4 (beads dried on the slide).
  - overleaf/main/a_reconstruction_method.tex: Appendix A.2 (tie rules), Table A.1 ($\sigma_\ell$).
  - overleaf/main/05_results.tex: Sections 5.2, 5.3 (the densest cases are bead clusters).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §5.5 (row-major tie, bias toward negative shifts), §13 (weak texture: "A field can exist without reliable correspondence").
  - supporting-material/defense/concepts.md: C-011, C-013, C-014.
- **Concede or defend:** Concede that all evidence is sparse beads, that edges and uniform regions leave the local shift undetermined in one or both directions, and that no biological use is demonstrated. Defend that Section 6.3 states the limit itself, and that neither the shift model nor the global stage depends on the scene being beads, only on there being structure to match.
- **Traps:**
  - Do not read the title as a claim that dense, extended or 3D scenes were corrected; give the demonstrated scope in the same sentence.
  - Do not claim the method works on cells or tissue structure; no such scene is in the thesis.
  - Do not say the Gaussian window solves the aperture problem; it pools evidence but cannot create texture along a line.
  - Do not quote a contrast threshold; none is recorded.
- **Follow-ups:**
  - What would you image first? Something that keeps what beads give, bright isolated features in every view; Section 6.3's stripe illumination is the route to denser scenes.
  - Would a smoothness term help along edges? It would fill the undetermined component from the neighbours, as regularized flow does (Q-029); not implemented.
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-013
- **Text note:** With "2D" gone from the title, the abstract's "2D fluorescent scenes" is the first place a reader meets the scope. The abstract states the correction for "2D fluorescent scenes" without a limit; it names the beads later in the abstract, and Section 6.3 states the sparse-bead limit, but the claim sentence itself carries none. Information only.
- **Readiness:** not yet

### Q-037: What did you compare the local stage against?

- **Tier:** B
- **Kind:** weakness
- **Seats:** vision
- **Question:** What did you compare your local stage against? Registering each view to $G$ with a standard dense method, such as pyramidal Lucas–Kanade, Farnebäck or TV-L1 optical flow, or simply refocusing with a shift proportional to view position, would show whether your particular score and winner-take-all matter. How much of the gain of $G$ over the conventional image would refocusing at the best single depth already give?
- **Variants:** none
- **Trigger:** Section 4.2 (04_image_reconstruction.tex): "selects a displacement at each pixel"; Section 6.1: "so global alignment generalizes refocusing".
- **Why it bites:** Without a baseline, nothing shows whether the custom score and winner-take-all matter, or whether a textbook optical flow or plain refocusing would do as well. Section 6.1 says global alignment generalizes refocusing, which invites the question of how much more it does.
- **Short answer:** Only against $G$, the global-stage average from the same run: comparing $G$ with $I_{\mathrm{rect}}$ isolates what the local stage adds. No standard dense-flow or refocusing baseline is recorded. So I cannot say whether my score and winner-take-all matter, or how much of $G$'s gain one refocusing depth gives. Two cheap checks: a refocusing fit to the global shifts with a refocused mean (T-013, T-001), and a Farnebäck or TV-L1 run on one scene (T-004).
- **Full answer:** What the thesis compares. The conventional image, $G$ and $I_{\mathrm{rect}}$ (Chapter 5). $G$ and $I_{\mathrm{rect}}$ come from the same run, and "Comparing $G$ with $I_{\mathrm{rect}}$ from the same run therefore isolates what local refinement adds" (Section 4.2). That is an ablation of the local stage, not a comparison with another method.

  Dense flow. No pyramidal Lucas–Kanade, Farnebäck or TV-L1 run is recorded, and these methods are not in the repository notes. In Scharstein and Szeliski's terms the local stage is a local window method with winner-take-all; Horn and Schunck add a smoothness term because one local measurement cannot fix two unknowns (Q-029). Whether a regularized flow does better or worse on sparse beads is not recorded; T-004 can add one such run on one scene.

  Refocusing. Refocusing fits one depth plus a common translation, 3 numbers, against the global stage's 96 (C-008). How much of $G$'s gain one depth gives is not measured. One reason to expect less: under the gel the conventional image shows coma-like blur that changes across the field (Section 5.2), and a coma shift map is beyond what one refocus removes (C-008). One caution: a refocusing baseline also absorbs the extraction-grid offset, which is radial and linear like defocus (Q-034). T-013(a) gives the share of the 49 global shifts that a refocusing model explains; T-001's optional refocused mean gives the image.

  The gain over the conventional image also mixes in a different camera and exposure (Table C.2; Q-015). The cleaner comparisons all come from one capture: the unaligned mean, a refocused mean, $G$ and $I_{\mathrm{rect}}$ (T-001).
- **Evidence:**
  - overleaf/main/04_image_reconstruction.tex: Section 4.2 (comparing $G$ with $I_{\mathrm{rect}}$ isolates local refinement), Section 4.1 (refocusing).
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.1 ("generalizes refocusing").
  - overleaf/main/05_results.tex: Section 5.2 (coma-like blur changing across the field).
  - overleaf/main/d_system_details.tex: Table C.2 (conventional image on another camera and exposure).
  - literature/notes/scharstein-2002-dense-stereo-taxonomy.md (local window methods, winner-take-all); literature/notes/horn-schunck-1981-determining-optical-flow.md (smoothness term).
  - supporting-material/defense/concepts.md: C-008, C-013.
  - supporting-material/defense/author-tasks.md: T-001, T-004, T-013.
- **Concede or defend:** Concede that the local stage was compared only with $G$, that no standard flow or refocusing baseline is recorded, and that the value of the specific score is therefore unknown. Defend $G$ against $I_{\mathrm{rect}}$ as a clean ablation within one run, and the global stage as a strict generalization of refocusing.
- **Traps:**
  - Do not claim the score beats standard optical flow; no comparison is recorded.
  - Do not guess the refocusing share; T-013 gives it.
  - Do not describe Farnebäck or TV-L1 in detail; they are not in the notes.
- **Follow-ups:**
  - Would a refocused mean already separate the gel beads? Unknown; it is the optional image of T-001.
  - Is $G$ against $I_{\mathrm{rect}}$ fair to the local stage? Yes for what it adds on top of the global stage; it says nothing about alternatives.
- **Status:** answerable
- **Tasks:** T-001, T-004, T-013
- **Concepts:** C-008, C-013
- **Text note:** none
- **Readiness:** not yet

### Q-038: Space-variant deconvolution after 2001, and the "beads only" criticism

- **Tier:** B
- **Kind:** prior-art
- **Seats:** prior-art
- **Question:** Section 2.1 rests the case against space-variant deconvolution on Kam et al. finding it intractable in 2001 and on a blind method that took two hours in 2010. Efficient space-variant blur models have existed for years, for example PSF interpolation (Nagy and O'Leary), anisoplanatic deconvolution of AO images (Flicker and Rigaut) and efficient filter flow (Hirsch and colleagues). Why does the review stop where it does? And you fault Kam et al. for demonstrating on beads only, while your four scenes are beads only; how is that consistent?
- **Variants:** none
- **Trigger:** Section 2.1 (02_literature_review.tex): "found full space-variant deconvolution intractable for 3D data and demonstrated the approach on beads only" and "one such scheme took about two hours for a $128^3$ volume".
- **Why it bites:** A review that stops at 2001 and 2010 looks dated to anyone who knows the space-variant deconvolution literature, and faulting Kam et al. for "beads only" reads as a double standard when all four of the thesis's scenes are beads.
- **Short answer:** The review's argument is the PSF, not the cost: it concludes that space-variant deconvolution needs a known or estimated PSF for every region. The methods you name, as you describe them, are efficient ways to represent or apply such PSFs; I have not read them and should cite them (T-015). The two-hour figure is for a blind, shift-invariant scheme, not a space-variant one. On beads you are right: my four scenes are beads too, and the clause should change.
- **Full answer:** What Section 2.1 argues. Its conclusion is a requirement, not a cost: "correcting a spatially varying aberration by deconvolution requires a known or estimated PSF for every region of the field." The two numbers the question names sit in different places. The two-hour figure belongs to blind estimation, in the first paragraph; Kenig et al. assume a shift-invariant model and put spatially variant blur outside their scope (Kenig note, pp. 2193, 2198, 2200). "Intractable" is Kam et al.'s word for point-by-point space-variant deconvolution of 3D data in 2001 (Kam note, p. 3794). Their own piecemeal version, a PSF per subvolume, took 142 s on nine workstations against 68 s for a space-invariant run (pp. 3794–3795). Kam's piecemeal version was cheap; obtaining a PSF per region, from a refractive-index map, was the harder requirement.

  The later methods. Nagy and O'Leary, Flicker and Rigaut, and Hirsch et al.'s efficient filter flow are not in the repository notes, and I have not read them (T-015). As the panel describes them, they are efficient ways to represent, interpolate or estimate a PSF that varies across the field. If so, they answer "intractable" but not "needs a PSF", and the review should cite them under the requirement it already states. Depth-variant methods in the notes fit the same pattern: Preza and Conchello interpolate between PSFs computed at stratum boundaries (pp. 1594–1595), and Kim and Naemura fit a parametric PSF and report 27.5 hours for their depth-variant run (p. 4).

  Beads. Kam et al. demonstrated on 0.1 µm beads under an oil droplet in glycerol and say that restoring biological images needs more work (Kam note, pp. 3793–3794). My four scenes are 2 µm beads too, under gel and under chicken tissue, and Section 6.3 states the sparse-bead limit. The aberrating medium in two of my scenes is tissue, a real difference, but the objects are beads in all four, so the clause as worded applies to me as well.
- **Evidence:**
  - overleaf/main/02_literature_review.tex: Section 2.1 (two-hour blind scheme, first paragraph; Kam et al. and the requirement sentence, third paragraph).
  - literature/notes/kam-2001-computational-adaptive-optics.md (pp. 3793–3795: beads under an oil droplet; point-by-point space-variant deconvolution intractable; piecemeal timing).
  - literature/notes/kenig-2010-blind-deconvolution-machine-learning.md (pp. 2193, 2198, 2200: shift-invariant model; spatially variant blur out of scope; about two hours).
  - literature/notes/preza-2004-depth-variant-ml-restoration.md (pp. 1594–1595); literature/notes/kim-2015-blind-depth-variant-deconvolution.md (p. 4).
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.3 (sparse bead scenes).
  - supporting-material/defense/author-tasks.md: T-015.
- **Concede or defend:** Concede that the review discusses no efficient space-variant method after 2001 (Preza and Conchello 2004 is cited only for PSF errors), that the panel's examples are unread, and that "beads only" applies to the thesis's own scenes. Defend that the section's argument is the PSF requirement, which efficient space-variant models do not remove, and that the two-hour figure is cited for blind estimation, where it belongs.
- **Traps:**
  - Do not describe Nagy and O'Leary, Flicker and Rigaut or efficient filter flow as read.
  - Do not defend "intractable" as a current statement; it is Kam et al.'s, from 2001.
  - Do not argue that the tissue makes the thesis's beads different in kind from Kam's.
- **Follow-ups:**
  - Would space-variant deconvolution with an estimated PSF beat your method on these scenes? Possibly in resolution, since it works on the full-aperture image; it needs the PSF per region, which the method avoids (Section 6.2; Q-013).
  - Why are they not cited? None is in the reading notes; T-015.
- **Status:** answerable
- **Tasks:** T-015
- **Concepts:** none
- **Text note:** Section 2.1 says Kam et al. "demonstrated the approach on beads only", which is also true of the thesis's four scenes (Section 6.3). Naming what Kam et al. imaged the beads under, an oil droplet in glycerol (Kam note, pp. 3793–3794), would keep the contrast with the thesis's tissue scenes without the double standard. Information only.
- **Readiness:** not yet

### Q-039: Scrimgeour and Curtis had no guide star either; where is the single-capture advantage shown?

- **Tier:** B
- **Kind:** prior-art
- **Seats:** prior-art
- **Question:** Scrimgeour and Curtis [31] worked in wide-field fluorescence, where there is no isolated guide star. What did they use as the reference for the segment shifts, and if it was the extended scene itself, is your contribution only that the segments are recorded in parallel and the shift estimated per pixel? Which of those two does Chapter 5 show to matter? Under the gel, where one shift per view did most of the work, a single full-pupil correction of their kind would have kept NA 0.75.
- **Variants:** none
- **Trigger:** Section 2.3 (02_literature_review.tex): "but both image one segment at a time and correct in hardware".
- **Why it bites:** If Scrimgeour and Curtis already registered segment images of an extended scene, the novelty narrows to recording the segments in parallel and estimating the shift per pixel. Chapter 5's scenes are static, so the single-capture advantage is argued rather than shown, and under the gel a full-pupil correction would have kept the objective's resolution.
- **Short answer:** Their reference was the central segment's image of the sample, matched by normalized cross-correlation, so extended-scene sensing is not mine. They record one segment at a time, about 400 images in two minutes, and apply one hardware correction to the whole field; I record all segments in one exposure and shift per pixel. Chapter 5 shows only the per-pixel part; its scenes are static. And yes, under the gel their correction would keep NA 0.75 where it holds.
- **Full answer:** What they did (Scrimgeour note). A liquid-crystal SLM in the pupil splits it into a $5\times5$ grid, and the segments are switched on one at a time. Each segment's image is registered against the central segment's image by normalized cross-correlation, after background subtraction (pp. 14536–14537). The central segment is the reference because it is the brightest and assumed least aberrated. The samples were 0.5 µm microspheres and BPAE cells, so the reference was the scene itself, not a guide star. Each detected shift is removed with a grating on that segment, and a phase-stepping step then brings the segments into constructive interference (pp. 14537–14538). One static pattern serves the whole field. The full correction took about 2 minutes, 20 s of it capturing 400 images (p. 14539). They corrected the SLM's own backplane curvature, a system aberration; the paper discusses sample aberration only as an extension (pp. 14540–14541). Their corner segments were too dim to correct.

  What the thesis adds and loses. All segments in one exposure, 680 µs under the gel and 24 ms in tissue (Table C.2), no hardware, and a shift at every pixel (Section 6.2). It loses the phase step: the views never interfere, so the image keeps a view's resolution (C-005), pixel-limited to about 4 µm against an optical $\Delta x_o=\lambda/(2NA)\approx0.34$ µm for the full aperture (C-011; derived).

  What Chapter 5 shows. The per-pixel part: the insets where $I_{\mathrm{rect}}$ separates what $G$ leaves merged (Figures 5.1, 5.3, 5.4; judged visually). The single-capture part is not shown: the scenes are static beads, which a sequential method could also record. The advantage for moving or light-sensitive samples is argued in Chapters 1 and 2, and no reconstruction time is recorded (T-002).

  Under the gel. The global stage did most of the work (Section 6.1), so a full-pupil correction of the shared part would have kept NA 0.75 within the region where one correction holds. Section 5.2 describes blur that changes across the field along the drop's edge, so one correction would not hold everywhere: one per patch, as in Section 2.2.
- **Evidence:**
  - literature/notes/scrimgeour-2012-segmented-pupil-image-interferometry.md (pp. 14536–14541: central-segment reference, normalized cross-correlation, microspheres and cells, phase step, about 2 minutes and 400 images, system aberration only, dim corner segments).
  - overleaf/main/02_literature_review.tex: Section 2.3 ("both image one segment at a time and correct in hardware"), Section 2.2 (one correction per isoplanatic patch).
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.1 (the global stage did most under the gel), Section 6.2.
  - overleaf/main/05_results.tex: Sections 5.2, 5.3.
  - overleaf/main/d_system_details.tex: Table C.2 (exposures).
  - overleaf/main/b_derivations.tex: Appendix B.1 (about 4 µm).
  - supporting-material/defense/concepts.md: C-005, C-009, C-011.
- **Concede or defend:** Concede that registering segment images of an extended scene is theirs, that Chapter 5 does not demonstrate the single-capture advantage, and that a hardware correction keeps the full NA wherever one correction holds. Defend parallel recording and per-pixel correction as the difference, with the per-pixel part visible in the insets.
- **Traps:**
  - Do not say Scrimgeour and Curtis needed a guide star; they registered images of the sample.
  - Do not say they corrected sample aberration; they corrected the SLM's.
  - Do not claim Chapter 5 shows a speed advantage; the scenes are static and no time is recorded.
- **Follow-ups:**
  - What would show the single-capture advantage? A moving or bleaching sample, or a recorded time budget; neither is in the thesis.
  - Could you add their phase step digitally? No: the views are intensity images, and the piston between segments cannot be read from them (C-005).
- **Status:** answerable
- **Tasks:** T-002
- **Concepts:** C-009
- **Text note:** none
- **Readiness:** not yet

### Q-040: Levoy et al. needed a model; measured shifts replace it

- **Tier:** B
- **Kind:** prior-art
- **Seats:** prior-art
- **Question:** Ng and Hanrahan corrected lens aberrations digitally from a single plenoptic capture by re-sorting rays in 2006, and Levoy et al. [25] did the same for index mismatch in a microscope. You dismiss [25] because it needs a model of the aberration. If that model is replaced by shifts measured from the data, which a Shack–Hartmann correlation supplies directly, what part of your method is new? Does [25] itself discuss measuring the aberration from the light field, for example from a guide bead?
- **Variants:** none
- **Trigger:** Section 2.3 (02_literature_review.tex): "corrected a mild refractive-index mismatch by resampling rays between microlenses, but needed a model of the aberration".
- **Why it bites:** The thesis sets Levoy et al. aside because they needed a model. If shifts measured from the data replace the model, and measuring segment shifts is Shack–Hartmann practice, the examiner wants to know what is left that is new.
- **Short answer:** Replacing the model by measured shifts is not new: Ji et al. measure segment shifts directly, and Wu et al. estimate them from the disparities between angular images and shift the images back, as Chapter 2 says. What is left is narrow: one FLFM exposure, shifts per pixel, and no PSF or iterative reconstruction. Whether Levoy et al. discuss measuring the aberration from the light field, say from a bead, I have not checked.
- **Full answer:** What the earlier work did. Levoy et al. resample rays from neighbouring microlenses according to a correction model; under a glycerol-induced mismatch the mild case improves and the strong case fails (Levoy note, Fig. 17). Ng and Hanrahan map aberrated rays to ideal ones with a map ray-traced from a known lens design (Ng note, pp. 3–4); the aberration is an input, not estimated from the views (the note's inference). Ng and Hanrahan is in `thesis.bib` but not cited in the text.

  Measured shifts in place of the model. Chapter 2 says it already: "Pupil segmentation removes that need by measuring the displacements directly" (Ji et al.; Scrimgeour and Curtis). And Wu et al. "estimated the aberration from the disparities between angular images and shifted the images back", with several exposures per volume and an iterative, tiled 3D reconstruction that relies on a PSF model. So replacing the model by shifts measured in a light field is not new; it is Wu et al.'s digital AO (Q-017).

  What is left (Section 6.2; Q-017). An FLFM, so one exposure and no scanning; a shift at every pixel rather than per tile; no PSF, deconvolution or training. In an FLFM each view is a whole image at the camera's sampling, so one translation per view and integer-pixel matching apply directly (Q-041); in Levoy's LFM a view has one sample per microlens (C-001).

  The guide-bead question. Whether Levoy et al. discuss measuring the aberration from the light field, for example from a bead, is not in the reading note, and the paper is not among the local PDFs; unverified (T-015).
- **Evidence:**
  - overleaf/main/02_literature_review.tex: Section 2.3 (Levoy et al. "needed a model of the aberration"; pupil segmentation measures the displacements directly; Wu et al.).
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.2.
  - literature/notes/levoy-2009-recording-controlling-4d-light-field.md (ray resampling with a correction model; Fig. 17).
  - literature/notes/ng-hanrahan-digital-correction-light-field-aberrations.md (pp. 3–4: correction map ray-traced from a known lens design).
  - overleaf/back/thesis.bib (`ngHanrahan2006digitalCorrection`, not cited in the text).
  - supporting-material/defense/concepts.md: C-001, C-008.
  - supporting-material/defense/author-tasks.md: T-010, T-015.
- **Concede or defend:** Concede that measuring shifts in place of a model is established, by pupil segmentation and, in a light field, by Wu et al., and that the guide-bead point about Levoy et al. is unchecked. Defend the narrow claim: one FLFM exposure, per-pixel shifts, no PSF.
- **Traps:**
  - Do not say Levoy et al. never considered measuring the aberration; it is unchecked.
  - Do not present measured shifts as the thesis's idea.
  - Do not cite Ng and Hanrahan as a thesis reference; the text does not cite it.
- **Follow-ups:**
  - Then what is the contribution? The application in a snapshot FLFM, per pixel, without a PSF (Q-007, Q-017).
  - Could Levoy's resampling use your measured shifts? In principle; in an LFM the shifts come in steps of a microlens pitch (Q-041).
- **Status:** answerable
- **Tasks:** T-010, T-015
- **Concepts:** C-008
- **Text note:** none
- **Readiness:** not yet

### Q-041: FLFM because it is simpler, or because the method needs it?

- **Tier:** B
- **Kind:** concept
- **Seats:** audience
- **Question:** At the board, draw the views that a conventional LFM and an FLFM form of the same emitter, and say whether your global-then-local alignment would work at all on LFM views and what in their sampling would break it. If the method in fact requires the FLFM, why does the thesis give convenience as the only reason?
- **Variants:** none
- **Trigger:** Chapter 1 (01_introduction.tex): "We chose the FLFM because it is simpler to build."
- **Why it bites:** Chapter 1 gives convenience as the only reason for the FLFM. If the method in fact depends on the FLFM's sampling, the thesis misses its own argument; if it does not, the examiner asks whether it would work on the more common LFM.
- **Short answer:** Both. Chapter 1 gives simplicity, but the method also fits the FLFM: each view is a whole image at the camera's sampling, and a sideways move shifts alike in every view. In an LFM a view has one pixel per microlens, so its shifts come in microlens-pitch steps, too coarse for integer matching, and near the native plane the views sample the same positions. The shifts exist in both designs; my method as built suits the FLFM.
- **Full answer:** Board (C-001). LFM: the array at the native image plane, each microlens imaging the pupil; a view is the same pixel behind every microlens, so it is sampled at the microlens pitch and the views are interleaved (Chapters 1 and 2). FLFM: the array at a pupil-conjugate plane, each lenslet forming a whole image of the field at the camera's pixels, the views side by side; "a point moved sideways shifts alike in every view" (Chapter 2, citing Guo et al.).

  Would the method work on LFM views? The shifts are there: Chapter 1 says either design records the direction of the light, and Levoy et al. corrected by resampling rays between microlenses (Q-040). What would break, by reasoning (no LFM test is recorded):
  - Sampling: a one-pixel shift in an LFM view is one microlens pitch in the image, so the integer searches of both stages would be far coarser than in the FLFM, where a pixel is about 1.99 µm, below the view's optical 2.58 µm (Appendix B.1). Sub-pixel matching would be needed.
  - Redundancy: near the native object plane all views sample the same positions, so detail finer than the microlens pitch is lost (Chapter 2; Guo note, p. 25574).
  - Position dependence: the LFM PSF varies with where a point falls relative to the microlenses (Chapter 2), so one shift per view describes the scene less well.

  So the method does not strictly require the FLFM, but its two stages, integer translations of whole views and per-pixel matching at camera sampling, assume the FLFM's views. Chapter 1's "simpler to build" is the reason given for the choice; the fit argument is in Chapter 2's comparison but is not tied to the choice.
- **Evidence:**
  - overleaf/main/01_introduction.tex ("We chose the FLFM because it is simpler to build"; "Either design also records the quantity that aberrations distort"; LFM views by sorting pixels).
  - overleaf/main/02_literature_review.tex: Section 2.3 (interleaved LFM views; LFM PSF varies with position relative to the microlenses; same positions near the native object plane; in the FLFM a point shifts alike in every view).
  - overleaf/main/03_light_field_microscope.tex: Section 3.2 (each lenslet forms one view).
  - overleaf/main/b_derivations.tex: Appendix B.1 ($p\approx1.99$ µm; $\Delta x_{LF}=2.58$ µm).
  - literature/notes/guo-2019-fourier-light-field-microscopy.md (p. 25574: uneven, redundant LFM sampling near the native image plane).
  - supporting-material/defense/concepts.md: C-001.
- **Concede or defend:** Concede that the thesis gives only convenience, that the method-fit argument is not made, and that no LFM test is recorded. Defend that the shifts exist in both designs, as Chapter 1 says, and that the FLFM's whole, uniformly sampled views are what the two stages assume.
- **Traps:**
  - Do not say the method cannot work with an LFM; no test is recorded and the shifts exist there.
  - Do not quote LFM microlens pitches or view sizes; none is in the thesis.
- **Follow-ups:**
  - Would sub-pixel matching rescue the LFM? Perhaps away from the native plane; near it the views add no independent samples. No test is recorded.
  - Is FLFM sampling uniform with depth? Guo et al. report it uniform across the depth of focus (Guo note, abstract and pp. 25574, 25576).
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-001
- **Text note:** Chapter 1 gives simplicity as the only reason for the FLFM, while Chapter 2 already states the property the method uses (a point moved sideways shifts alike in every view). One clause in Chapter 1 linking the two would answer this question. Information only.
- **Readiness:** not yet

### Q-042: Are 49 shifts per pixel not a PSF?

- **Tier:** B
- **Kind:** claim
- **Seats:** audience
- **Question:** You claim "no PSF". But your local stage returns 49 displacement vectors at every pixel, and the incoherent sum of 49 shifted view PSFs is a space-variant PSF model. In what precise sense have you not estimated a PSF; is the real difference only that you never invert it? Is the sum of the 49 view PSFs the PSF of the full pupil?
- **Variants:** none
- **Trigger:** Section 6.2 (06_discussion_and_conclusions.tex): "no PSF is modeled, measured or inverted, which avoids the artifacts of an inaccurate PSF and the noise of the inversion"; Abstract: "It needs no PSF, wavefront corrector or scanning."
- **Why it bites:** "No PSF" is a headline claim of the abstract and Section 6.2. 49 displacement vectors per pixel look like a space-variant PSF model, so the examiner tests whether the claim is a real distinction or a relabelling.
- **Short answer:** Fair: the 49 displacement fields are a tilt-only model of the aberration, and with a view PSF they would define a space-variant PSF. What I do not do is model or measure the shape of any PSF, or invert anything: the views are re-indexed and averaged, so no noise is amplified and no lost frequency is claimed. And no, the sum of the 49 view PSFs is not the full-pupil PSF; it lacks the interference terms between segments.
- **Full answer:** What is estimated (C-002). One view is $V_{ij}(\mathbf x)=\sum_k a_k\,|h_{ij}(\mathbf x-\mathbf x_k-\mathbf s_{ij}(\mathbf x_k))|^2$. The two stages estimate where each view's copy lands, the global shift plus the local field (Eqs. 4.1–4.2). That is a tilt-only model of the aberration. With a view PSF it defines a space-variant PSF: $\frac{1}{N^2}\sum_{ij}|h_{ij}(\mathbf x-\mathbf s_{ij})|^2$ is the PSF of the plain, unaligned mean of the views near that pixel (derived). In that sense the question is right.

  What is not done. The shape of $h_{ij}$, including the phase within each segment (C-004), is neither modelled nor estimated; it stays in the image as the view's own blur. Nothing is inverted: each view is re-indexed by the backward warp (at $q=1$ a pure re-indexing; C-014) and the views are averaged. An error in a shift moves a copy but cannot create deconvolution artifacts, and nothing divides by a small transfer function to amplify noise (Section 6.2). The price is the view's resolution (C-005). So the difference is two things, not one: no PSF shape, and no inversion.

  The full pupil. The full-pupil PSF is $|\sum h_{ij}|^2=\sum|h_{ij}|^2+\sum_{(ij)\ne(kl)}h_{ij}h_{kl}^*$; the views record only the first sum. The cross terms, the interference between segments, carry the frequencies between $2NA_{view}/\lambda$ and $2NA/\lambda$ (C-002, C-005). So the sum of the view PSFs is not the conventional image's PSF.

  The wording. Section 6.2 says "no PSF is modeled, measured or inverted". "Measured" is the contestable word: the shifts measure where each view's PSF lands. The defensible form: no PSF shape is modelled or measured, and nothing is inverted.
- **Evidence:**
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.2 ("no PSF is modeled, measured or inverted"; averaging recovers no lost spatial frequencies).
  - overleaf/front/abstract.tex ("It needs no PSF, wavefront corrector or scanning").
  - overleaf/main/04_image_reconstruction.tex: Section 4.1 (a view as the sum of emitter images; shift model), Eqs. 4.1–4.3.
  - overleaf/main/a_reconstruction_method.tex: Appendix A.2 ($q=1$; backward warp).
  - supporting-material/defense/concepts.md: C-002, C-004, C-005, C-014.
- **Concede or defend:** Concede that the displacement fields are an aberration model, tilt only, and that "measured" in Section 6.2 is arguable. Defend that no PSF shape is modelled or estimated and nothing is inverted, which spares the method PSF-model artifacts and inversion noise, at the cost of a view's resolution.
- **Traps:**
  - Do not say the method knows nothing about the PSF; it estimates where each view's copy lands.
  - Do not say the sum of the view PSFs equals the full-pupil PSF.
  - Do not claim the averaging restores the full NA.
- **Follow-ups:**
  - Then why not deconvolve with that model? It would also need the shape of each view's PSF, and inversion brings its noise; Section 6.2 gives the method's reasons (Q-013).
  - Is the unaligned mean's PSF the conventional image's? No; the conventional image has the cross terms (C-002).
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-002, C-005
- **Text note:** Section 6.2 says no PSF is "modeled, measured or inverted"; the displacement fields arguably measure where each view's PSF lands. "No PSF shape is modelled or measured, and nothing is inverted" would be exact. Information only.
- **Readiness:** not yet

### Q-043: How can an array at the pupil see field-varying aberration?

- **Tier:** B
- **Kind:** concept
- **Seats:** seed
- **Question:** Every field point sends its light through the whole pupil, and the lenslet array sits in a plane conjugate to it. Explain how such an array still sees an aberration that varies across the field, and what in each view carries the field dependence.
- **Variants:** none
- **Trigger:** Section 4.1, last paragraph (04_image_reconstruction.tex): "In a complex, heterogeneous sample, an emitter elsewhere follows a different path and meets a different aberration".
- **Why it bites:** Every field point fills the whole pupil, which is exactly why a pupil-plane AO correction holds only within an isoplanatic patch. A pupil-plane array seems to share that limit, so the examiner checks that the author can say where the field dependence lives.
- **Short answer:** Each field point fills the whole pupil, but its position is carried by the direction of its beam there, and each lenslet turns that direction back into a position in its view. Each field point also brings its own pupil phase, so in view $k$ it moves by the mean slope of its own wavefront over segment $k$. The view index gives the segment; the position in the view gives the field point. So each view is warped, not translated.
- **Full answer:** Where the field position goes (C-001). An emitter at $\mathbf x$ sends a beam that fills the whole back pupil; its field position becomes the direction of that beam ($u=f_{obj}\sin\theta$ maps angle to pupil height, and position in the specimen becomes direction at the pupil). Each lenslet takes one segment of every beam and focuses it to a point whose position in the view is set by the beam's direction, so every lenslet forms a whole image of the field (Section 3.2).

  Where the aberration goes (C-007). Each field point brings its own pupil phase $W(u;\mathbf x)$, because its light crosses the sample along its own path (Section 4.1, last paragraph; Figure 4.1b). By C-003, view $k$ shows the emitter moved by $\mathbf s_k(\mathbf x)=f_{obj}\langle\partial W/\partial u\rangle_k(\mathbf x)$, the mean slope of that emitter's wavefront over segment $k$. The view is the incoherent sum of all emitters (C-002), so it is warped by the field $\mathbf s_k(\mathbf x)$. The view index says which segment; the position in the view says which field point. That is why $d^\ell_{ij}(y,x)$ in Eq. 4.2 depends on both.

  Against a pupil-plane corrector. A deformable mirror in the pupil applies one phase to every field point, so it cancels only what they share, within an isoplanatic patch (Section 2.2). The lenslet array corrects nothing in the pupil; it splits the pupil, and each view separates the field points again, where the shifts are measured and undone.

  In a thin-layer model (C-007) the shift is $\frac{\lambda h}{2\pi}$ times the layer's mean phase gradient over the footprint that the segment's light crosses, $w\approx2hNA_{view}$, so emitters further apart than the structure's correlation length shift differently. The local stage follows that variation only on the scale of its window, $\sigma_\ell$ 11.5 to 20 px (C-013; Q-028).
- **Evidence:**
  - overleaf/main/04_image_reconstruction.tex: Section 4.1 (last paragraph), Figure 4.1, Eq. 4.2.
  - overleaf/main/03_light_field_microscope.tex: Section 3.2 (each lenslet forms one view of the specimen).
  - overleaf/main/02_literature_review.tex: Section 2.2 (isoplanatic patch).
  - overleaf/main/a_reconstruction_method.tex: Table A.1 ($\sigma_\ell$).
  - supporting-material/defense/concepts.md: C-001, C-002, C-003, C-007, C-013.
- **Concede or defend:** Concede that the local stage resolves the field variation only on the scale of its Gaussian window, not per pixel: its argmax is winner-take-all and can switch abruptly between neighbouring pixels, and the window sets which structure dominates each pixel's choice. Defend the principle: the field dependence lives in the position within each view, where one capture records it.
- **Traps:**
  - Do not say the array measures one aberration for the whole field.
  - Do not say each pixel gets its own wavefront measurement; the window pools tens of micrometres.
- **Follow-ups:**
  - What sets the patch over which the shifts agree? In the thin-layer model, the structure's correlation length, not its distance from the beads (C-007; Q-010).
  - Why does AO need one correction per patch and you not? AO corrects in the pupil, before the field points are separated; the FLFM corrects after (Section 6.1, last paragraph).
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-001, C-007
- **Text note:** none
- **Readiness:** not yet

### Q-044: Board: the design chain

- **Tier:** B
- **Kind:** concept
- **Seats:** microscopy
- **Question:** At the board, starting only from NA 0.75, a 5 mm objective focal length, a 250 mm tube lens, a 750 mm Fourier lens, a lenslet array of 3 mm pitch and 55 mm focal length, a 0.375 camera relay and 2.74 µm pixels, derive the pupil image diameter, the number of views, $NA_{view}$, the largest field per view, the object-space pixel and $\alpha$. If the array had a 2 mm pitch, what would change, and what else would you change to keep a 550 µm field?
- **Variants:** none
- **Trigger:** Section 3.6 (03_light_field_microscope.tex): "A 250~mm tube lens ($M=50$) and a 750~mm Fourier lens, chosen to fit our optical table, give a pupil image 22.5~mm across"; Table C.1 (tab:design-parameters, PDF p. 54).
- **Why it bites:** It tests directly whether the author owns the design: every number of Table C.1 follows from a few given parts. The 2 mm variant checks that he knows which steps move, and why the stock lenslets left $\alpha\approx1.3$.
- **Short answer:** Pupil $2\cdot0.75\cdot5=7.5$ mm; $M=50$; pupil image $2\cdot0.75\cdot750/50=22.5$ mm; $22.5/3=7.5$, so 7 whole views across; $NA_{view}=50\cdot3/1500=0.1$, $\Delta x_{LF}\approx2.58$ µm; no-overlap field $3\cdot750/(55\cdot50)\approx818$ µm; $M_T\approx1.38$, $p\approx1.99$ µm, $\alpha\approx1.29$. At 2 mm: 11 views across, $NA_{view}\approx0.067$, $\Delta x_{LF}\approx3.9$ µm, and 55 mm lenslets allow only 545 µm, so the lenslet focal length must drop to 54.5 mm or less.
- **Full answer:** The chain (C-010; Table C.1).
  - Pupil: $D_{pupil}=2NA\,f_{obj}=2\cdot0.75\cdot5=7.5$ mm (Section 3.4).
  - Magnification: $M=f_{TL}/f_{obj}=250/5=50$.
  - Pupil image: $D_{proj}=2NA\,f_{FL}/M=2\cdot0.75\cdot750/50=22.5$ mm (Eq. 3.8).
  - Views: $22.5/3=7.5$, so by Eq. B.5 $N=7$ whole views across and a $7\times7$ grid, with a quarter pitch left unused at each end; off the axes the round pupil image cuts the outer views, which are partial but used, and the corner views are dark (Appendix B.2; Figure 3.4).
  - $NA_{view}=M\,d_{MLA}/(2f_{FL})=50\cdot3/1500=0.1$ (Eq. B.4), so $\Delta x_{LF}=\lambda/(2NA_{view})\approx2.58$ µm at 515 nm.
  - Largest field per view without overlap: $FOV_{max}=d_{MLA}f_{FL}/(f_{MLA}M)=3\cdot750/(55\cdot50)\approx818$ µm (Eq. B.2). The objective's own field, about 0.63 mm, is smaller (Appendix C.2). The design field is 550 µm, $\kappa\approx0.67$.
  - Object-space pixel: $M_T=M\,f_{MLA}M_{cam}/f_{FL}=50\cdot55\cdot0.375/750\approx1.38$ and $p=2.74/1.38\approx1.99$ µm, so $\alpha=\Delta x_{LF}/p\approx1.29$ (Eq. B.1).

  A 2 mm pitch (derived; C-010 gives the first three steps).
  - $22.5/2=11.25$, so $N=11$ ($11\le11.25<13$), 121 views.
  - $NA_{view}=50\cdot2/1500\approx0.067$ and $\Delta x_{LF}\approx3.9$ µm: each view about 1.5 times coarser, with about 2.25 times the axial range (Eqs. 3.3–3.4).
  - With 55 mm lenslets, $FOV_{max}=2\cdot750/(55\cdot50)\approx545$ µm, below 550 µm, so the views would overlap. Eq. 3.9 then needs $f_{MLA}\le2\cdot750/(0.55\cdot50)\approx54.5$ mm.
  - At that cap the field fills its cell ($\kappa\approx1$, no guard band) and $\alpha\approx1.9$. Keeping today's two-thirds fill needs $f_{MLA}\approx36.5$ mm and leaves $\alpha\approx1.29$, because $\alpha=\eta\kappa N_{px}\Delta x_o/FOV$ (Eq. B.3) does not depend on the pitch. The camera relay can stay: the pupil image, and so $\eta\approx0.67$, is unchanged.
  - So a 2 mm array buys finer wavefront sampling at the price of a coarser view, and needs shorter lenslets to keep the field.
- **Evidence:**
  - overleaf/main/03_light_field_microscope.tex: Sections 3.4–3.6 (Eqs. 3.3, 3.4, 3.8, 3.9; design values; $N=7$ for $NA_{view}\approx0.1$).
  - overleaf/main/b_derivations.tex: Appendix B.1 (Eqs. B.1–B.3; $\kappa$, $\eta$, $M_T$, $p$, $\alpha$; bound about 2.9), Appendix B.2 (Eqs. B.4–B.5; 7.5 lenslets; partial edge views).
  - overleaf/main/d_system_details.tex: Appendix C.1 (parts; measured 55 mm), Appendix C.2 (Eq. C.1, cap about 82 mm; objective field about 0.63 mm), Table C.1.
  - research-context/physical-system-composition.md: Design intent (55 mm is a limit of the lenslets offered at a 3 mm pitch; author, 2026-11-19).
  - supporting-material/defense/concepts.md: C-010, C-011.
- **Concede or defend:** Concede that the stock 55 mm lenslets, not a field choice, set $\alpha\approx1.29$, and that the views are pixel-limited to about 4 µm. Defend the chain as reproducible at the board from the given parts, every number as in Table C.1.
- **Traps:**
  - Do not call 7.5 the number of views; it is the ratio $NA/NA_{view}$.
  - Do not say $\alpha\approx1.29$ was chosen to keep the field (C-011).
  - When asked for the largest field, do not forget the objective's own field, about 0.63 mm.
- **Follow-ups:**
  - Why not 82 mm lenslets? The supplier offers 55 mm at a 3 mm pitch (author's design account); an 82 mm array would give $\alpha$ about 1.9 (C-011).
  - Why $N=7$? To reach $NA_{view}\approx0.1$, balancing wavefront sampling against view resolution (Section 3.6).
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-010, C-011
- **Text note:** none
- **Readiness:** not yet

### Q-045: Which instrument aberrations does the shift model cover?

- **Tier:** B
- **Kind:** concept
- **Seats:** microscopy
- **Question:** Your abstract says the aberrations come from the sample and from the microscope itself. At the board, follow the light through Figure 3.3 and say which instrument aberrations enter as a phase in the pupil, so that the shift model covers them, and which, such as those of the lenslets or the camera relay, act inside each view after the pupil and cannot be undone by shifting. Would the Fourier lens, used beyond its specified clear aperture, appear as field-varying view shifts you cannot tell from the sample's?
- **Variants:** none
- **Trigger:** Abstract (front/abstract.tex): "Optical aberrations, introduced by the sample and by the microscope itself, blur fluorescence images and displace their features."; Figure 3.3 (fig:flfm-full-path, PDF p. 24).
- **Why it bites:** The abstract says the aberrations come from the sample and from the microscope itself, but only a phase that arrives before the lenslets becomes a view shift. The Fourier lens is used beyond its clear aperture, so instrument shifts that vary across the field are plausible, and the thesis has no control to tell them from the sample's.
- **Short answer:** Everything before the lenslet array, objective, tube lens, Fourier lens, filters and sample, adds to each field point's pupil phase, so its tilt part becomes view shifts the stages remove. After the array, what the lenslets and camera relay do alike in every view is invisible to alignment and stays; what differs between views, such as relay distortion in the outer views, is absorbed as aberration. The Fourier-lens edge: yes, indistinguishable without a bare-slide run.
- **Full answer:** Follow the light (Figure 3.3; Appendix C.1): objective, 250 mm tube lens (the objective is designed for 200 mm), native image with a 2-inch stop, Fourier lens with two band-pass filters right after it, lenslet array, camera relay of 400 and 150 mm, sensor.

  Before the array (C-001). Every element that a field point's light crosses before the array adds to that point's wavefront at the array, which is its pupil phase. Per segment, the tilt part shifts the view (C-003) and is removed relative to the central view; the tilt common to all views is invisible (C-008); the phase within each segment stays as blur (C-004). An element in a plane conjugate to the pupil would add the same phase for every field point. Elements away from it, the sample, the off-axis behaviour of the objective and tube lens, and the Fourier lens, can add a phase that varies across the field, which the local stage follows as it does the sample's.

  After the array (reasoning, nothing measured). Each lenslet receives a given field point's beam at the same angle, so the lenslets blur or distort all views alike: common to all views, invisible to relative alignment, and left in the image. The camera relay images the outer views further from its axis than the central one, so its distortion can differ between views; that difference is a displacement, which the stages absorb as if it were aberration, while its blur stays.

  The Fourier lens. Its footprint, the pupil image plus the image of the field, is 50.0 mm against clear apertures of 45.7 mm (achromat) and 45.2 mm (filters); the outermost views lose part of the field edge, observed but not measured (Appendix C.2). Beyond its clear aperture the lens is unspecified. Light from different field points crosses different zones of it, so any phase error there varies across the field and appears as field-varying view shifts, which one capture cannot tell from the sample's. A bare-slide reconstruction (T-008(a)) would measure the instrument's own shifts; the sample's are then the rest, if the two add (Q-012).
- **Evidence:**
  - overleaf/front/abstract.tex ("introduced by the sample and by the microscope itself").
  - overleaf/main/03_light_field_microscope.tex: Figure 3.3 (full path).
  - overleaf/main/d_system_details.tex: Appendix C.1 (parts; 250 mm tube lens against 200 mm nominal; filters right after the Fourier lens), Appendix C.2 (50.0 mm footprint against 45.7 and 45.2 mm clear apertures; outermost views show a smaller field; loss not measured).
  - supporting-material/defense/concepts.md: C-001, C-003, C-004, C-008.
  - supporting-material/defense/author-tasks.md: T-008.
- **Concede or defend:** Concede that instrument aberrations before the array are corrected only in their tilt part and not separated from the sample's, that relay distortion between views would be absorbed silently, and that blur common to all views stays. Defend that the abstract's claim holds for the tilt part of anything before the array, which is what the method corrects.
- **Traps:**
  - Do not say the blur of the lenslets or the relay is corrected.
  - Do not say the Fourier lens's contribution is small; no measurement is recorded.
  - Do not claim the instrument and sample parts were separated; no bare-slide run is recorded.
- **Follow-ups:**
  - How would you separate them? A bare-slide run (T-008(a)), then compare its shifts with those of the sample scenes.
  - Does the 250 mm tube lens add aberration? Not recorded; it lies before the array, so its tilt part is corrected with the rest.
- **Status:** answerable
- **Tasks:** T-008
- **Concepts:** C-001, C-004
- **Text note:** none
- **Readiness:** not yet

### Q-046: Is a gel drop under a dry objective a representative aberration?

- **Tier:** B
- **Kind:** scope
- **Seats:** microscopy
- **Question:** Under the gel, the aberration you correct comes mainly from the curved air-gel surface above the beads, an interface that a water-dipping objective would largely remove. Is this sample representative of the aberrations a biologist actually faces, and why did you choose a dry objective? With a water-dipping objective of similar NA, which of your four scenes would still show a clear improvement?
- **Variants:** none
- **Trigger:** Section 5.2 (05_results.tex): "with surfaces of different tilt and thickness"; Section 6.1: "the gel drop aberrates mainly through its smooth surface above the beads".
- **Why it bites:** The gel scenes are half the evidence. If their aberration is mostly a curved air–gel surface that an immersion objective would largely remove, the examiner can argue that they show a problem the right objective avoids, not one biologists face.
- **Short answer:** It is a model aberrator, a curved index step, much as Kam et al. used an oil droplet. Curved interfaces are a real source in biology: strong curvature, as in zebrafish larvae, shrinks the isoplanatic patch to a few micrometres (Section 2.2); the gel's broad dome is the gentle end of that case. A water-dipping objective would reduce the air-gel term; the chicken slice also faces air. No such test is recorded. Why a dry objective: [author].
- **Full answer:** The sample. One drop of Systane gel over beads dried on a slide, no coverslip, drop thickness not recorded (Appendices C.1, C.4). Section 5.2: the drop is dome-shaped, light crosses "surfaces of different tilt and thickness", and the blur changes across the field along a curve attributed to the drop's edge. Section 6.1 reads the gel as aberrating "mainly through its smooth surface above the beads"; the abstract calls the drop homogeneous.

  Is it representative? Partly. A smooth curved interface gives an aberration that varies gradually across the field, a large correlation length in C-007's terms. Curved interfaces are a real source in biology: Section 2.2 notes that the isoplanatic patch shrinks to "a few micrometers in highly curved samples such as zebrafish larvae" (Hampson et al.). The gel's broad dome is the gentle end of that case, consistent with global alignment doing most of the work under the gel (Section 6.1). It lacks the fine heterogeneity of tissue, which the chicken scenes supply; the thesis uses the two as the gradual and the varying case (Section 6.1). Kam et al.'s test sample was likewise beads under an oil droplet (Kam note, pp. 3793–3794).

  The dry objective. An N40X-PF, NA 0.75, working distance 0.66 mm (Appendix C.1). Why a dry objective: [author: reason] (T-005(g)). Under it, both samples have an air interface above the beads: the gel's dome and the top of the chicken slice, since no coverslip is used. Index mismatch also adds spherical aberration that grows with depth, mismatch and NA (Preza note, p. 1593); here the depth is the drop's or slice's thickness, which varies across the field.

  With a water-dipping objective (reasoning; no such test is recorded). The surface terms would shrink in both samples, by amounts set by the gel's and the tissue's indices, which are not recorded. What remains in the tissue is its internal heterogeneity (Section 5.3), so the tissue scenes are the more likely to keep a clear improvement; the gel scenes might keep little if the drop is as homogeneous as the abstract says. That is a prediction, not a result.
- **Evidence:**
  - overleaf/main/05_results.tex: Section 5.2 (dome-shaped drop; surfaces of different tilt and thickness; blur changing along the drop's edge), Section 5.3 ("The tissue itself is heterogeneous in structure, so even a slice of uniform thickness aberrates the light of neighboring beads differently").
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.1 ("mainly through its smooth surface above the beads").
  - overleaf/front/abstract.tex ("the smooth surface of a homogeneous drop").
  - overleaf/main/02_literature_review.tex: Section 2.2 (patches of a few micrometres in highly curved samples such as zebrafish larvae).
  - overleaf/main/d_system_details.tex: Appendix C.1 (N40X-PF, NA 0.75, working distance 0.66 mm; no coverslip), Appendix C.4 (drop thickness not recorded).
  - literature/notes/preza-2004-depth-variant-ml-restoration.md (p. 1593).
  - literature/notes/kam-2001-computational-adaptive-optics.md (pp. 3793–3794: beads under an oil droplet).
  - supporting-material/defense/concepts.md: C-007.
  - supporting-material/defense/author-tasks.md: T-005.
- **Concede or defend:** Concede that the gel is a model aberrator, that a matched immersion objective would likely shrink its aberration, and that no immersion comparison is recorded. Defend the gel as the gradual, surface-dominated case beside the heterogeneous tissue, and curved surfaces as a real source in biology (Section 2.2).
- **Traps:**
  - Do not claim the gel mimics tissue.
  - Do not state which scenes would improve as a fact; no test is recorded.
  - Do not quote refractive indices for the gel or the tissue; none is recorded.
- **Follow-ups:**
  - Is the tissue result partly a surface effect too? Possibly: the slice's top faces air. Section 5.3 attributes the tissue aberration to its structure, saying that "even a slice of uniform thickness" would aberrate neighboring beads differently. That is an argument from the tissue's heterogeneity, not a measurement: the thickness was judged by eye (Appendix C.4), the slices were not shown to be uniform, and no test separates the surface from the interior.
  - Why no coverslip? Appendix C.1 records the fact, not a reason.
- **Status:** needs-author-evidence
- **Tasks:** T-005
- **Concepts:** C-007
- **Text note:** none
- **Readiness:** not yet

### Q-047: What could another student reproduce?

- **Tier:** B
- **Kind:** weakness
- **Seats:** microscopy
- **Question:** The chicken thickness was judged by eye; the drop thickness, bead concentration, laser power and lens spacings were not recorded; and the tissue was frozen supermarket meat cut with a scalpel. If another student wanted to reproduce Figure 5.3 next month, what exactly could they reproduce, and which of the unrecorded quantities could change your conclusion that global alignment dominates under the gel while local refinement dominates in tissue?
- **Variants:** none
- **Trigger:** Appendix C.4, Chicken breast (d_system_details.tex): "about 100--200~$\mu$m thick by eye; the thickness was not measured"; Appendix C.1: "neither the power at the sample nor the setting of each acquisition is recorded".
- **Why it bites:** Several sample and bench quantities are unrecorded and the tissue is a variable natural material. The examiner tests whether the main interpretive claim, the division of work between the stages, belongs to the samples or to four particular captures.
- **Short answer:** Reproducible: the reconstructions, from the saved captures, the grid of Appendix C.5 and the settings of Table A.1; the code commit is inferred. The instrument: its parts and design, with spacings set by alignment. The samples: the recipes, not the aberration. The stage balance rests on four fields, two under one gel drop and one in each of two chicken slices, with settings differing between gel and tissue; thickness and laser power could also shift it.
- **Full answer:** Recorded. Parts and design values (Appendices C.1–C.3); bead product F8827, dilutions 1:40 and 1:60, 30 µL aliquots, Systane gel, frozen supermarket chicken breast cut with a scalpel (Appendix C.4); dates and exposures (Table C.2); the view grid (Appendix C.5); the reconstruction settings (Table A.1). Each Chapter 5 figure has a provenance record with its capture files, its run folder and an `algo` commit inferred from file timestamps; the working-tree state at run time is unknown (`research-context/result-provenance/fig_trio_*.yaml`).

  Not recorded. Laser power at the sample (Appendix C.1; Table C.2); drop thickness, bead concentration and dilution convention (Appendix C.4); slice thickness, only "about 100–200 µm thick by eye"; lens spacings, and the part numbers of the tube lens and the 400 mm relay lens (Appendix C.1).

  What another student could reproduce. The four reconstructions, from the same data. The instrument's design, not its exact alignment. The sample recipes, but not the aberration of a particular drop or slice, which is what the figures show.

  What could change the conclusion (reasoning; no test recorded).
  - Thickness: in the thin-layer model the shift grows with the height of the aberrating structure above the beads, and the patch of equal shifts shrinks (C-007), so thicker slices give larger and more varied shifts; a thinner drop gives less spherical aberration (Preza note, p. 1593).
  - Bead density: denser scenes put more beads into each local window, where the brightest decides (Q-028).
  - Laser power: it sets the SNR, and with it which views and beads pass the thresholds (Q-027).
  - Settings: $\sigma_\ell$ is 11.5 px under the gel against 15 and 20 px in tissue, and $\beta=2$ only for Figure 5.4 (Table A.1), so the comparison mixes sample and settings; T-007(b) reruns all four with common settings.
  - Selection: the chicken curation note records other July tissue captures where local and global were nearly identical, or local not visibly better, at other settings (T-012).

  The claim's own wording is narrow: "both stages improved both sample types, in proportions that follow how much of the aberration the field shares" (Section 6.1), on four scenes.
- **Evidence:**
  - overleaf/main/d_system_details.tex: Appendix C.1 (laser power, lens spacings and two part numbers not recorded), Appendix C.4 (samples; drop thickness, bead concentration and dilution convention not recorded; slice thickness by eye), Appendix C.5 (grid), Table C.2.
  - overleaf/main/a_reconstruction_method.tex: Table A.1 (per-scene settings).
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.1.
  - research-context/result-provenance/fig_trio_chicken_sparse.yaml (and the three other trio records): capture files, run folder, inferred commit, working tree unknown.
  - research-context/experiment-summaries/chicken-result-aggregation.md (12 July sparse1: local not visibly better; 15 July dense3: local and global nearly identical).
  - literature/notes/preza-2004-depth-variant-ml-restoration.md (p. 1593).
  - supporting-material/defense/concepts.md: C-007.
  - supporting-material/defense/author-tasks.md: T-007, T-012.
- **Concede or defend:** Concede that the samples cannot be reproduced to the same aberration, that several quantities that could move the stage balance are unrecorded, and that the balance rests on four fields, two under one gel drop and one in each of two chicken slices, with settings that differ between gel and tissue and between the two tissue scenes (Table A.1). Defend that the reconstructions are reproducible from the saved data and settings, and that Section 6.1 states the balance as an observation on these scenes.
- **Traps:**
  - Do not present the gel-versus-tissue balance as a property of the materials (Q-006).
  - Do not say the code commit is recorded; it is inferred.
  - Do not quote a slice or drop thickness beyond "about 100–200 µm thick by eye".
- **Follow-ups:**
  - What would you record next time? Measured thicknesses, laser power, bead concentration and the alignment state: the gaps above.
  - Would common settings change the balance? Unknown; T-007(b).
- **Status:** answerable
- **Tasks:** T-007, T-012
- **Concepts:** C-007
- **Text note:** none
- **Readiness:** not yet

### Q-048: Why raw cross-correlation in the global stage?

- **Tier:** B
- **Kind:** weakness
- **Seats:** vision
- **Question:** Equation (A.1) picks each view's translation by maximizing the raw, unnormalized cross-correlation of thresholded copies, with zero outside the view. Raw correlation favors shifts that keep the brightest beads inside the overlap and is dominated by whichever bead carries the most energy. Why not normalized cross-correlation or phase correlation, and how do you know the peak you take is the true shift, for instance in the nearly dark corner views?
- **Variants:** none
- **Trigger:** Appendix A.1 (a_reconstruction_method.tex): "The translation of each view maximizes the raw cross-correlation over a bounded range of integer shifts".
- **Why it bites:** The global stage carries most of the gel result, and its estimator is the simplest possible. A vision examiner knows the biases of raw correlation and will ask how a wrong peak would be noticed, above all in the dark corner views.
- **Short answer:** Raw correlation of thresholded copies is what the code uses; no comparison with another measure is recorded. Near the true shift, normalized correlation would pick the same peak: while a view's bright content stays inside its 400 px cell, its sum and energy do not change with the shift (derived). Raw correlation is dominated by the brightest beads, so the global shift follows them. For the dark corner views no check of the peak is recorded.
- **Full answer:** The estimator. Eq. A.1: the argmax, over integer shifts within $\pm b$ ($b$ 88 or 54 px), of the raw cross-correlation of copies thresholded at 0.15 (0.10 for Figure 5.4) of each image's own maximum, with zero outside the view (Appendix A.1; Table A.1). No mean subtraction, no normalization, no sub-pixel refinement (method note §4.1).

  Normalized correlation would change little (derived). With zero outside the view, $\sum_\Omega\widetilde V_s$ and $\sum_\Omega\widetilde V_s^2$ do not depend on $s$ while the view's nonzero pixels stay inside $\Omega$, and the reference is fixed. A mean-subtracted, normalized correlation over $\Omega$ is then an increasing affine function of $C^g(s)$, with the same argmax. A view's field is about 276 px wide in its 400 px cell (C-010), so its content stays inside for shifts up to about 62 px per axis, less in the outer views by the grid offset (Q-034), and the true shift moves the content toward the centre of the cell. So the overlap bias does not arise near the peak; far shifts push content out of the cell and lose correlation, which only disfavours them.

  Brightest-bead dominance. Yes: the correlation weights each pixel pair by the product of intensities, and the threshold zeroes everything below 15% of the maximum, so the brightest beads set the global shift (derived). Where the aberration varies across the field, the global shift is that of the bright beads, not a field average. The local stage then re-aligns every view to $G$ within $\pm8$ px (Table A.1), so a global error of up to 8 px per axis can still be taken up locally; a larger one cannot (derived).

  Is the peak true? None is recorded: no test of peak significance, and the shifts are saved but not tabulated (method note §4.1). The dark corner views (Figure 3.4) can return a peak that follows noise, and a wholly blank view returns $(-b,-b)$ (method note §4.2; Q-027). Each such view enters $G$ with weight 1/49. T-013 lists the 49 shifts and flags any on the bound. No phase-correlation run is recorded.
- **Evidence:**
  - overleaf/main/a_reconstruction_method.tex: Appendix A.1 (Eq. A.1; thresholded copies; zero outside the view; equal weights), Table A.1 (thresholds, $b$, $m$).
  - overleaf/main/03_light_field_microscope.tex: Figure 3.4 caption (corner views dark).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §4.1 (raw correlation; no mean subtraction, normalization or refinement; displacements stored), §4.2 (a blank pair gives $(-p,-p)$).
  - supporting-material/defense/concepts.md: C-010, C-012.
  - supporting-material/defense/author-tasks.md: T-013.
- **Concede or defend:** Concede that no comparison with another measure is recorded, that the global shift follows the brightest beads, and that no check of the peak is recorded, least of all for the dark views. Defend that normalized correlation would select the same shift near the peak here, and that the local stage can take up global errors within its ±8 px.
- **Traps:**
  - Do not say the peak was validated in any view.
  - Do not claim normalized correlation would give different shifts here; near the peak it gives the same.
  - Do not say the corner views were excluded; all 49 enter both averages.
- **Follow-ups:**
  - Why threshold at all? So that noise and diffuse light do not steer the alignment (Appendix A.1); it also hands the decision to the bright beads.
  - Would phase correlation help the dark views? Unknown; no such run is recorded.
- **Status:** answerable
- **Tasks:** T-013
- **Concepts:** C-012
- **Text note:** none
- **Readiness:** not yet

### Q-063: Why does $I_{\mathrm{rect}}$ not separate the two beads of Figure D.4?

- **Tier:** B
- **Kind:** weakness
- **Seats:** seed
- **Question:** In Figure D.4 the validation camera shows two beads in the cyan inset, where $I_{\mathrm{rect}}$ shows one compact center, and Section 5.3 counts that inset among the beads that gain compact centers. Did the reconstruction fail there, and what is the smallest separation it resolves?
- **Variants:** none
- **Trigger:** Figure D.4 caption (e_validation_comparison.tex): "The cyan inset shows two beads close together, which $I_{\mathrm{rect}}$ does not separate: it shows them as one compact center."; Section 5.3 (05_results.tex): "leaves the beads above it diffuse. $I_{\mathrm{rect}}$ gives these beads compact centers (orange insets, and the cyan inset of the second sample)".
- **Why it bites:** It is the one place where the reference disagrees with the reconstruction, and Chapter 5 presents that inset as a success. The examiner can ask whether "compact center" hides a merged pair, and how many other spots are pairs.
- **Short answer:** It is the resolution limit, not a misalignment. The two beads are about 3.25 px of the reconstruction grid apart in the validation image, about 6.5 µm. A view resolves about 4 µm with our pixels, the average is no sharper than one view, and in tissue the views keep a residual halo, so two unequal beads 6.5 µm apart merge. The reconstruction gathers them into one compact center on the pair, not into a diffuse blob. The validation camera separates them because it uses the full aperture. I report the disagreement in the Figure D.4 caption, and Section 5.3 no longer calls them isolated beads (E-002).
- **Full answer:** The measurement (derived 2026-12-18). In the exported cyan inset of Figure D.4, upsampled four times by nearest neighbour, the two brightest local maxima of the validation image are 13 upsampled pixels apart: 3.25 px of the reconstruction grid, about 6.5 µm at $p\approx1.99$ µm (the provenance records note that the object-space pixel size is not confirmed). The fainter is about 0.63 of the brighter (display-mapped values, linear window). In $I_{\mathrm{rect}}$ the main peak lies within a pixel of the brighter validation bead, with a shoulder toward the fainter one; by eye it is one spot.

  Why they merge. A view's optical resolution is 2.58 µm, but sampled at $\alpha\approx1.3$ its pixels limit it to about $2p\approx4$ µm (Appendix B.1; C-011; E-001). Averaging aligned views recovers no lost spatial frequency, so $I_{\mathrm{rect}}$ is no sharper than one view (Section 6.2: "Its resolution is that of a view, $N$ times coarser than the diffraction limit of the full objective"). In tissue each view also keeps the blur that shifts do not remove, the halo of Section 5.3. Two 2 µm beads 6.5 µm apart, one brighter, then give one elongated center. The validation camera uses the full aperture, $N=7$ times finer optically (Section 3.3), and separates them.

  What it says about the method. The local stage aligns views; it does not raise resolution above a view's. Figure D.4 shows roughly where merging starts in tissue. Nothing points to misplacement: the merged spot sits on the pair.
- **Evidence:**
  - overleaf/main/e_validation_comparison.tex: Figure D.4 caption.
  - overleaf/main/05_results.tex: Section 5.3 ("the beads above it"; "compact centers (orange insets, and the cyan inset of the second sample)").
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.2 ("Its resolution is that of a view").
  - overleaf/main/b_derivations.tex: Appendix B.1 (about $2p\approx4$ µm).
  - candidate-outputs/figures-source/validation_13_7_dense_chicken/selected/assets/validation_zoom_2.png and local_zoom_2.png (the measurement; zoom ROI and 4x upsampling in candidate-outputs/figures-source/13_7_dense_chicken/trio-recipe.json).
  - research-context/result-provenance/fig_validation_chicken_dense.yaml.
  - supporting-material/defense/errors-found.md: E-001, E-002.
- **Concede or defend:** Concede that $I_{\mathrm{rect}}$ does not separate beads about 6.5 µm apart in this tissue field, and that Section 5.3 called them isolated beads until 2026-12-18. Defend that this is the expected view-resolution limit, not a failure of alignment: the merged center sits on the pair, and the thesis claims no resolution beyond a view's.
- **Traps:**
  - Do not say the pair is resolved, or that other parameters would resolve it; no run tested that.
  - Do not quote 2.58 µm as the view's resolution (E-001).
  - Do not blame the registration of the validation image: the main peak of $I_{\mathrm{rect}}$ sits within a pixel of the brighter bead.
- **Follow-ups:**
  - What is the smallest separation you do resolve? Not measured; the profiled pairs are about 9.5 and 18 µm apart (Q-024).
  - Are other spots of Chapter 5 merged pairs? Possibly, below about 6 µm; only the insets were compared with the validation image.
  - Would a deconvolution of the average separate them? Not tried; it would need a PSF, which the method avoids (Section 6.2).
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-011
- **Text note:** Until 2026-12-18 Section 5.3 said $G$ "leaves the isolated beads above it diffuse" and that $I_{\mathrm{rect}}$ "gives these beads compact centers (orange insets, and the cyan inset of the second sample)", but Figure D.4 shows that the cyan inset holds two close beads. Recorded as E-002; fixed 2026-12-18 ("isolated" removed).
- **Readiness:** not yet

### Q-066: Structured illumination already exists in an FLFM: what is left, and what does it cost?

- **Tier:** B
- **Kind:** prior-art
- **Seats:** seed
- **Question:** Section 6.3 proposes structured illumination to section a focal stack, and cites Zhai et al. 2022, who already built it into an FLFM and call it "speed-loss-free". What is left for you to do? You put the price at nine captures; where does nine come from if sectioning needs three? And if one capture records all the planes at once, what will make each plane of the stack free of light from the others?
- **Variants:** none
- **Trigger:** Section 6.3 (06_discussion_and_conclusions.tex): "First, it sections optically", citing Zhai et al. 2022, "and so would keep each plane of a focal stack free of light from other depths", citing Hinsdale et al. 2015; "The price is more captures: three phase-shifted images per orientation, usually repeated for three orientations, nine in all, instead of one."
- **Why it bites:** The section offers as future work something its own first citation has done, and the two citations section in different ways: one removes background from outside the whole volume, the other sections one plane at a time and pays for each. The nine captures come from a third technique. An examiner who knows structured illumination will pull these apart.
- **Short answer:** Structured illumination in an FLFM is not new, and I cite it as existing. What I propose is combining it with our correction: Zhai et al. reconstruct with a measured PSF and do not correct a sample aberration that varies across the field. Sectioning needs three images at three grid phases; nine is the usual count for doubling the lateral resolution, so three is the fairer price here. Their "speed-loss-free" reuses each image in neighbouring triplets, so the frame rate is kept, but each section still uses three captures. And sectioning every plane of a stack is harder than my sentence suggests: either the grid is refocused for each plane, or the simultaneous planes need a dedicated reconstruction. That is open work.
- **Full answer:** What Zhai et al. did. A digital micromirror device in the illumination path projects a fringe pattern at three phases, one orientation. The three frames are combined view by view into a sectioned image, and the volume is then reconstructed by Richardson–Lucy deconvolution with a PSF calibrated on beads. They report removing the out-of-focus background in larval zebrafish and mouse cortex in vivo at up to 40 Hz. They measured the PSF because of "the inevitable aberration in the system", and say that off-axis aberrations elsewhere in the field remain. No correction of a sample-induced, field-varying aberration is described.

  Why "speed-loss-free" does not contradict the price. With the phase stepped continuously, any three consecutive frames form a valid triplet, so $3n$ frames give $3n-2$ sectioned images instead of $n$. The rate of sectioned images approaches the camera's. Each one still combines three exposures, so the scene must hold still over three frames (derived). For one snapshot the price stays three captures.

  Three or nine. Sectioning by a projected grid uses three images at phases 0, 2π/3 and 4π/3 (Neil et al., p. 1905). Nine, three phases at three orientations, is Gustafsson's acquisition for doubling the lateral resolution (p. 84). Section 6.3 writes "usually repeated for three orientations", which describes that method; sectioning does not require it.

  Whole volume or each plane. Zhai et al. set the fringe period from the depth of field of their FLFM, about 90 µm, so the pattern marks the whole imaged volume and what is removed is the background outside it (my reading of their design). Within the volume, planes are separated by the light field and the deconvolution, not by the grid. Hinsdale et al. do section each plane, by refocusing the grid and the detection together with a tunable lens and taking three images per plane, for a stack of 30. For our about seven planes per capture that would be about 21 captures (derived), and the light field's single-capture depth is given up.

  Sectioning simultaneous planes. The closest case I know is Abrahamsson et al. 2017, who record nine focal planes at once under a three-beam pattern, 15 images for the volume. They had to reconstruct each plane separately, which gives "some rejection of out-of-focus light"; they expect that reconstructions with "true optical sectioning capability" can be found, and do not give one (their Section 6). An FLFM focal stack is computed from views rather than recorded plane by plane, so it would need a reconstruction of its own (reasoning).

  Under aberration. The sample also blurs the projected pattern. Débarre et al. show that the modes which change how the grid is imaged reduce the sectioned signal most, and corrected them with a deformable mirror, one correction per frame. Our alignment acts on the detected views only and cannot restore the pattern in the sample (C-002, reasoning). Section 6.3 says this "calls for further research".
- **Evidence:**
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.3, structured-illumination paragraphs.
  - literature/Zhi Kong 2022 background inhibited and speed loss free volumetric imaging in vivo structured illumination FLFM.pdf (local, Git-ignored; Zhai et al. 2022, doi 10.3389/fnins.2022.1004228): "Optical design" and Figure 1 (micromirror device, fringe period from the depth of field), "System calibration" (measured PSF, off-axis aberrations), "Optical sectioning algorithm" (three phases), "Interleaved reconstruction" ($3n-2$), "Discussions and conclusions" (40 Hz).
  - literature/Abrahamsson 2017 Multifocus structured illumination microscopy for fast volumetric super-resolution imaging.pdf (local; not cited in the thesis): Fig. 1 (nine planes, 15 images), Section 6 (plane-by-plane reconstruction).
  - literature/hinsdale 2015 Volumetric structured illumination microscopy enabled by a tunable-focus lens.pdf (local): three phase images per plane, 30-image stack.
  - literature/notes/neil-1997-structured-light-sectioning.md (p. 1905: three images).
  - literature/notes/gustafsson-2000-lateral-sim.md (p. 84: nine images, lateral resolution).
  - literature/notes/debarre-2008-adaptive-optics-sim.md (grid modes; one correction per frame).
  - overleaf/main/03_light_field_microscope.tex: Section 3.3 (about $N$ depth planes per capture).
  - supporting-material/defense/concepts.md: C-002.
- **Concede or defend:** Concede that structured illumination in an FLFM exists, that nine is the count for lateral super-resolution and sectioning needs three, and that per-plane sectioning of a stack from simultaneous views is unsolved here. Defend the direction: what I found in these papers does not combine sectioning with a PSF-free correction of a field-varying aberration, and Section 6.3 presents it as future work.
- **Traps:**
  - Do not say nobody has put structured illumination in an FLFM; Section 6.3 cites the paper that did.
  - Do not say that nobody has combined it with aberration correction; only these papers were read.
  - Do not repeat "nine captures" as the price of sectioning.
  - Do not say our alignment would repair the aberrated grid; it acts on the detection side only.
- **Follow-ups:**
  - Could it be done with fewer than three? Zhai et al. describe their own earlier version with two images, one structured and one uniform ("HiLo"), at half the speed of a plain FLFM.
  - Does structured illumination give up your single capture? Yes, for a snapshot. The second use in Section 6.3, breaking a dense scene into bright features to ease the alignment, needs only a pattern in the capture; whether one pattern is enough was not tested.
  - Would you gain resolution as well? That is a different use, with the nine images; it is not proposed in Section 6.3.
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-002
- **Text note:** Section 6.3's price sentence joins the three phases of sectioning (Neil et al.) to the nine images of lateral resolution doubling (Gustafsson). "The price is more captures: three phase-shifted images instead of one, for each plane the grid is focused on" would match the use proposed there. The same count appears on talk slide 29 ("about nine captures instead of one"). The author keeps both as they are (2026-12-22), so be ready to give the three-image count when asked. Information only.
- **Readiness:** not yet

## Tier C

### Q-049: Thresholding at a fraction of each image's maximum

- **Tier:** C
- **Kind:** weakness
- **Seats:** vision
- **Question:** Both stages match copies in which pixels below a fraction of the image's own maximum are zeroed. In a field with one very bright bead, as in Figure 5.3, the dim beads fall below the threshold and drop out of the matching. How are their displacements decided, how sensitive is the result to a single saturated or hot pixel setting the maximum, and which candidate wins when the scores tie?
- **Variants:** none
- **Trigger:** Appendix A.1 (a_reconstruction_method.tex): "pixels below a set fraction of the image's own maximum intensity are set to zero"; Appendix A.2: "a pixel whose scores are all numerically equal takes the first candidate in the search order"; fig:trio-chicken-sparse (PDF p. 34).
- **Why it bites:** The thresholds are set by one pixel, each image's maximum, and they decide which beads steer both searches. A dim bead can then be moved by a shift it did not help choose, by a rule the thesis states only for ties.
- **Short answer:** A bead below the threshold stops steering the match but is still warped and averaged. Globally it moves with its view's one shift, set by the bright beads. Locally its pixel takes the shift that best aligns the thresholded light in its window, so a brighter neighbour's shift wins; with no such light in the window every score is zero and it keeps its global alignment. Ties take the first candidate. No sensitivity test is recorded.
- **Full answer:** The thresholds. Global copies keep pixels above 0.15 of each image's own maximum (0.10 for Figure 5.4), local copies above 0.05 (Table A.1). The warps and both averages use the unthresholded intensities (Appendices A.1 and A.2), so a dim bead is never removed from $G$ or $I_{\mathrm{rect}}$; it only stops steering the shifts.

  How a dim bead's displacement is decided.
  - Global: one translation per view, the raw-correlation peak, which the brightest beads dominate (Q-048).
  - Local: the argmax of Eq. A.5 at its pixel, over a Gaussian window truncated at five $\sigma_\ell$, about 58 to 100 px in radius (derived from Table A.1). If thresholded light of a brighter bead lies in the window, that bead sets the winning shift (winner-take-all, Q-028), and the dim bead follows it. If no thresholded light reaches the window, every raw score is zero and the rule of Appendix A.2 keeps zero displacement: the dim bead keeps its global alignment. In dim regions the $0.1M$ floor turns the score into a raw correlation (C-013).

  A single saturated or hot pixel. The threshold scales with the maximum, so one outlier raises it and zeroes more of that view (derived). Each sensor image was dark-subtracted before the views were cut (Appendix C.5), which removes hot pixels that the dark frame also holds (reasoning). Whether any bead in the four captures is saturated is not recorded, and no run with other thresholds is recorded.

  Ties. A pixel whose scores are all equal takes the first candidate in the search order (Appendix A.2); in the code that is the first in row-major order, which biases ambiguous matches toward negative shifts (method note §5.5). A pixel whose raw scores are all zero keeps zero displacement instead (Appendix A.2). How often either rule fires is not recorded. In the global stage a wholly blank pair returns $(-b,-b)$ (method note §4.2).
- **Evidence:**
  - overleaf/main/a_reconstruction_method.tex: Appendix A.1 (thresholded copies relative to each image's maximum; translations applied to the original intensities), Appendix A.2 (local thresholds; Gaussian truncated at five standard deviations; zero-score and equal-score rules), Table A.1 (thresholds, $\sigma_\ell$).
  - overleaf/main/d_system_details.tex: Appendix C.5 (dark subtraction before the views were cut).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §4.2 (blank pair gives $(-p,-p)$), §5.5 (row-major tie rule, bias toward negative shifts; zero-score override).
  - supporting-material/defense/concepts.md: C-012, C-013.
  - supporting-material/defense/author-tasks.md: T-006.
- **Concede or defend:** Concede that dim beads do not steer the local shift and follow a brighter neighbour or keep the global shift, that one pixel sets each threshold, and that no threshold sensitivity or saturation check is recorded. Defend that the thresholds act only on the matching copies, so every bead stays in both averages, and that the fallback rules are fixed and stated in Appendix A.2.
- **Traps:**
  - Do not say dim beads are removed from the image; only from the matching.
  - Do not say a dim bead gets its own shift; it takes its window's winner or zero.
  - Do not claim no bead is saturated; it is not recorded.
- **Follow-ups:**
  - Why a fraction of the maximum rather than a noise level? Appendix A.1 gives the purpose, keeping noise and diffuse light from steering the alignment; no noise-based threshold is recorded.
  - How many beads fall below 5% of their view's maximum? Not counted; the per-bead peaks of T-006 would show it.
- **Status:** answerable
- **Tasks:** T-006
- **Concepts:** C-012, C-013
- **Text note:** none
- **Readiness:** not yet

### Q-050: Board: the local score

- **Tier:** C
- **Kind:** concept
- **Seats:** vision
- **Question:** Write the local score of Eq. (4.2) and Eqs. (A.3) to (A.5) at the board. The denominator uses $\mathcal G[\widetilde R]$, not $\mathcal G[\widetilde R^2]$, and nothing is mean-subtracted: what are its units, is it bounded by one through Cauchy–Schwarz, and does the reference term affect the argmax over $s$ at a fixed pixel at all? How was the floor $0.1M_{ij}$ chosen?
- **Variants:** none
- **Trigger:** Appendix A.2 (a_reconstruction_method.tex): "The local score of view $(i,j)$ is the Gaussian-smoothed product of the reference and the shifted copy, divided by an intensity normalization" and "The term $0.1M_{ij}$ bounds the denominator from below by a tenth of the largest normalization of the view."
- **Why it bites:** The score is not a textbook normalized correlation, and the examiner tests whether the author knows what it is. Claiming a bound of one, or that the reference term matters at a fixed pixel without the floor, is wrong at the board.
- **Short answer:** $J=\mathcal G[RV_s]/(\sqrt{\mathcal G[V_s^2]\,\mathcal G[R]}+0.1M)$. It has units of the square root of intensity and is not bounded by one; Cauchy–Schwarz bounds it by $\sqrt{\max R}$ (derived). Without the floor, $\mathcal G[R]$ is a common factor at a pixel and cannot change the argmax; with the floor it can, in dim regions. The 0.1 is a fixed constant of the code; how it was chosen is not recorded.
- **Full answer:** The score (Eqs. A.3 to A.5), with $R=\widetilde R^\ell$, the thresholded $G$, and $V_s=\widetilde V^g_{ij,s}$, the thresholded shifted view: $J=\mathcal G[RV_s]/(\sqrt{\mathcal G[V_s^2]\,\mathcal G[R]}+0.1M)$, where $M$ is the largest normalization of the view over all pixels and candidates (Eq. A.4). Eq. 4.2 is the same score without the floor and the thresholds. Nothing is mean-subtracted (method note §5.3).

  Units (derived). The numerator goes as intensity squared, the normalization as intensity to the 3/2, so $J$ has units of the square root of intensity. With $\beta\ne1$ the view enters as $V^\beta$ in the numerator and in $\mathcal G[V_s^{2}]$ alike, and the units stay the same.

  Bound (derived). With nonnegative weights, Cauchy–Schwarz gives $\mathcal G[RV_s]\le\sqrt{\mathcal G[R^2]\,\mathcal G[V_s^2]}$. Without the floor, $J\le\sqrt{\mathcal G[R^2]/\mathcal G[R]}\le\sqrt{\max R}$, since $\mathcal G[R^2]\le\max R\cdot\mathcal G[R]$. The bound depends on brightness, so $J$ is not a correlation coefficient (method note §5.3; C-013). With $\mathcal G[R^2]$ in place of $\mathcal G[R]$ it would be bounded by one.

  The reference term and the argmax. At a fixed pixel $\mathcal G[R]$ does not depend on $s$. Without the floor it factors out, and the argmax maximizes $\mathcal G[RV_s]/\sqrt{\mathcal G[V_s^2]}$, a correlation normalized by the candidate's own local energy, which penalizes candidates that bring light the reference lacks (C-013). The same holds for $\mathcal G[R^2]$, so the choice between the two does not change the argmax without the floor (derived). With the floor, $\mathcal G[R]$ decides where the normalization is large or small against $0.1M$, so it can change the argmax; where it is much smaller, $J$ is the raw correlation over $0.1M$ (derived).

  The 0.1. Appendix A.2 states what it does; the code has it as a fixed proportional stabilizer (method note §5.3), and no tuning is recorded. The code also rescales the scores over candidates to 0 to 1 at each pixel (method note §5.4); that is monotone, leaves the argmax unchanged, and makes scores incomparable across pixels.
- **Evidence:**
  - overleaf/main/a_reconstruction_method.tex: Appendix A.2 (Eqs. A.3 to A.5; the floor; $\beta$ applied to the shifted copy only).
  - overleaf/main/04_image_reconstruction.tex: Section 4.2 (Eq. 4.2, the simplified score).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §5.3 (smoothed reference, not its square; no mean subtraction; not NCC; proportional stabilizer), §5.4 (per-pixel min–max rescaling).
  - supporting-material/defense/concepts.md: C-013.
- **Concede or defend:** Concede that the score is not normalized cross-correlation, is not bounded by one, and that the 0.1 was not tuned or justified. Defend that only the argmax at each pixel matters, that in bright regions the score acts as a correlation normalized by the candidate's energy, and that the floor keeps small noisy numbers from being divided by small numbers.
- **Traps:**
  - Do not call it normalized cross-correlation.
  - Do not claim $J\le1$.
  - Do not say the 0.1 was optimized.
- **Follow-ups:**
  - Why $\mathcal G[R]$ and not $\mathcal G[R^2]$? It is the implemented normalization (method note §5.3); no reason is recorded. Without the floor both give the same argmax.
  - Can $J$ serve as a confidence map? No; the per-pixel rescaling makes it incomparable across pixels (method note §5.4).
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-013
- **Text note:** none
- **Readiness:** not yet

### Q-051: Board: backward warping with a non-smooth field

- **Tier:** C
- **Kind:** concept
- **Seats:** vision
- **Question:** At the board, explain backward warping by a displacement field, and what happens to the output where the field is discontinuous, converging or diverging: where are pixels duplicated, where do holes or folds appear, and is the total intensity of a view conserved? Did you compare it before and after the local warp?
- **Variants:** none
- **Trigger:** Appendix A.2 (a_reconstruction_method.tex): "output pixel $(y,x)$ takes the value at $(y,x)-d^\ell_{ij}(y,x)$, read with linear interpolation".
- **Why it bites:** The local warp is where the compact spots of $I_{\mathrm{rect}}$ are formed, and a winner-take-all field with no smoothing can jump. The examiner checks whether the author knows where a jump copies or drops content, and whether anything was checked.
- **Short answer:** Each output pixel reads the aligned view at $(y,x)-d(y,x)$, so there are no holes. Where the field jumps, input pixels are read twice or never: a forward warp's gap becomes a duplicate, its overlap dropped pixels. Total intensity is not guaranteed: it is kept where the integer field is one-to-one, as for a translation, and changes where the field jumps (derived). At $q=1$ reads are exact pixels. No before-and-after comparison is recorded.
- **Full answer:** The rule (Eq. 4.3; Eq. A.6). Output $(y,x)$ reads $V^g_{ij}$ at $(y,x)-d^\ell_{ij}(y,x)$ with linear interpolation, zero outside the view (Appendix A.2). Backward mapping samples every output pixel, so it leaves no holes, unlike forward mapping, which leaves cracks (Szeliski note; C-014).

  One dimension (C-014, derived). Content moves by $+d$. Let $d=+3$ left of $x_0$ and $-3$ from $x_0$ on, so content converges: output $x_0-1$ reads $x_0-4$ and output $x_0$ reads $x_0+3$, and the six inputs $x_0-3,\dots,x_0+2$ are never read; they vanish. Reverse the jump, so content diverges: the same six inputs are read twice, once from each side. So backward warping turns the overlap of a forward warp into dropped pixels and its gap into duplicated pixels.

  Two dimensions. Around a bead, a jump in the field either drops pixels from it or copies them, depending on its sign; either changes its apparent size, and the warp "can change the local shape and spacing of features" (Appendix A.2). The field is a per-pixel argmax with no smoothing (Appendix A.2), so jumps are expected where the dominant structure in the window changes (Q-028, Q-029).

  Intensity. There is no Jacobian correction and no renormalization, so the warp is not guaranteed to conserve integrated fluorescence (method note §5.6). Away from the borders it is conserved wherever the integer field is one-to-one, every input read exactly once: a pure translation, or a row-wise shear such as $d=(0,+3)$ above a row and $(0,-3)$ below it. Where the field jumps, duplicated pixels add intensity and dropped pixels remove it (derived).

  Interpolation. At $q=1$ every displacement is an integer (Appendix A.2), so linear interpolation reads exact pixel values and adds no resampling blur. The global and local warps are applied one after the other, not composed (method note §6); at integer shifts this changes only the zero borders (C-014).

  Comparison. No sum of a view before and after the local warp is recorded. The saved run arrays (method note §11.2) may allow it, and counting how often each input pixel is read follows directly from $d^\ell$.
- **Evidence:**
  - overleaf/main/a_reconstruction_method.tex: Appendix A.2 (Eq. A.6; backward read with linear interpolation; zero outside the view; $q=1$ in every run; no field smoothing; "can change the local shape and spacing of features").
  - overleaf/main/04_image_reconstruction.tex: Section 4.2 (Eq. 4.3).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §5.6 (backward map; no Jacobian correction; integrated fluorescence not conserved), §6 (warps not composed), §11.2 (saved arrays).
  - literature/notes/szeliski-computer-vision-draft-warping.md (forward against inverse warping).
  - supporting-material/defense/concepts.md: C-014.
- **Concede or defend:** Concede that the warp can duplicate or drop content where the field jumps, that intensity is not conserved, and that no before-and-after check is recorded. Defend that backward warping leaves no holes, that integer reads add no blur, and that one view's duplication enters the average at weight 1/49.
- **Traps:**
  - Do not say the warp conserves fluorescence.
  - Do not say backward warping leaves holes; it duplicates instead.
  - Do not say linear interpolation blurs the result at $q=1$.
- **Follow-ups:**
  - Would smoothing the field help? It would remove jumps at the cost of following bead-scale variation; the option exists and was not used (Appendix A.2).
  - Is a compact spot then evidence of a bead? Only of agreement among the views (Q-001).
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-014
- **Text note:** none
- **Readiness:** not yet

### Q-052: Wrong matches and the search bounds

- **Tier:** C
- **Kind:** weakness
- **Seats:** vision
- **Question:** With a local search of ±8 pixels and beads that in places lie closer than 8 pixels, a view can match the neighboring bead instead of its own. What prevents a wrong correspondence, how would you detect one in the output, and how were $m=8$ and $b=88$ or 54 chosen? What fraction of pixels select a shift on the boundary of the search square?
- **Variants:** none
- **Trigger:** Section 4.2 (04_image_reconstruction.tex): "that the shifts fall within the search bounds"; Table A.1 (tab:reconstruction-settings, PDF p. 44).
- **Why it bites:** Beads closer than the search range make a match to the wrong bead possible, and the method has no check against it. The examiner wants to know whether a wrong match would be visible and how the bounds were set.
- **Short answer:** Nothing in the score forbids it. Two things make it less likely: the global stage removes the large offset first, so the residual is small (mean local displacements under 5 px in the two illustrated regions of Figure 4.2), and each pixel matches its whole Gaussian window, not one bead. A wrong match would duplicate, drop or merge beads between $G$ and $I_{\mathrm{rect}}$. No check, no boundary count and no record of how $m=8$ and $b=88$ were chosen exist; 54 equals the configuration default, and whether it was left at default is not recorded.
- **Full answer:** What could go wrong. The local candidates are every integer shift in $\{-8,\dots,8\}^2$ (Appendix A.2), and the argmax at each pixel has no smoothness term and no outlier test (Appendix A.2; C-013). The two cores profiled in Figure 5.3 lie about 9 px apart (Section 5.3), so closer pairs elsewhere would lie within the range.

  What limits it.
  - Order: the global stage first removes the shift common to the whole view (C-012). In Figure 4.2 the global shift is (16, 32) px; the mean local displacements left are $(-4.6,-4.5)$ and $(1.6,2.7)$ px.
  - Window: the score sums over a Gaussian of $\sigma_\ell$ 11.5 to 20 px (Table A.1), so a shift onto a neighbour must also fit the rest of the window's pattern against $G$; the normalization penalizes candidates that bring light where $G$ has none (C-013).
  - None of these is a guarantee; the brightest structure in a window wins (Q-028).

  How to detect one (none was done). In the output, a bead duplicated, dropped or merged from $G$ to $I_{\mathrm{rect}}$ (C-014). In the fields, one view's displacement disagreeing with its neighbouring views; the shifts should form a gradient field, so the curl check of T-013(b) flags inconsistent views. Each run records field statistics, mean, 95th percentile, maximum and fraction above 2 px (method note §10.2), not tabulated (T-007(a)).

  The bounds. $b=54$ is the code's configuration default (method note §12.1). The gel runs used $b=88$, and all runs $m=8$; the gel run folder is named `sigma_11d5_maxdisp_8`, and its parameters are "chosen for this run; not claimed optimal" (fig_trio_eyedrop_dense6.yaml). How they were chosen: [author: reason] (T-005(c)). The fraction of pixels on the boundary was not computed; the maximum and 95th percentile of T-007(a) show whether the bound is reached, and T-013 flags global shifts on $\pm b$.
- **Evidence:**
  - overleaf/main/04_image_reconstruction.tex: Section 4.2 (assumption that shifts fall within the bounds), Figure 4.2 caption ((16, 32) px; mean local displacements).
  - overleaf/main/a_reconstruction_method.tex: Appendix A.2 (candidate set; per-pixel argmax; no smoothing), Table A.1 ($m$, $b$, $\sigma_\ell$).
  - overleaf/main/05_results.tex: Section 5.3 (peaks about 9 pixels apart).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §10.2 (field statistics recorded per run), §12.1 (global pad default 54).
  - research-context/result-provenance/fig_trio_eyedrop_dense6.yaml (run folder `sigma_11d5_maxdisp_8`; parameters chosen for this run, not claimed optimal).
  - supporting-material/defense/concepts.md: C-012, C-013, C-014.
  - supporting-material/defense/author-tasks.md: T-005, T-007, T-013.
- **Concede or defend:** Concede that no correspondence check exists, that how the bounds were chosen is not recorded, and that the boundary fraction is unknown. Defend that the global-first order and the window evidence make a neighbour match unlikely near the true shift, and that the saved fields allow the checks.
- **Traps:**
  - Do not claim a wrong match cannot happen.
  - Do not quote a boundary fraction; none was computed.
  - Do not say $m=8$ was optimized.
- **Follow-ups:**
  - Why not a larger $m$? The cost grows as $(2m+1)^2$ and a wider range admits more neighbours (C-012).
  - What if the true residual exceeds 8 px? The field stops at the bound, and the assumption of Section 4.2 fails there.
- **Status:** needs-author-evidence
- **Tasks:** T-005, T-007, T-013
- **Concepts:** C-012, C-013
- **Text note:** none
- **Readiness:** not yet

### Q-053: One reference and translation only, against Shum and Szeliski

- **Tier:** C
- **Kind:** prior-art
- **Seats:** vision
- **Question:** You cite Shum and Szeliski for global-then-local alignment, but their global stage adjusted a parametric motion jointly over all images, whereas you register each of the 49 views independently to the central view by a pure translation. Why one reference and only translation, when the outer views share the least signal with the center and a magnification or rotation difference between views would look like a displacement that grows across the field?
- **Variants:** none
- **Trigger:** Section 4.2 (04_image_reconstruction.tex): "The global stage finds one translation for each entire view, with the central view $V_{cc}$ as the reference."; Chapter 1: "estimates and undoes these shifts in one global-then-local sequence".
- **Why it bites:** The citation invites a comparison in which the thesis's global stage looks cruder than the cited one. The examiner asks whether the simpler model is justified by the optics or simply taken.
- **Short answer:** The citation is for the structure, a global model then local warps, not the estimator. Translation is the optical model: without aberration the views of a flat scene differ by one shift each (Section 4.1). Every lenslet images the same field, but vignetting trims the field edge in the outermost views (Appendix C.2), which are also dimmer. A small magnification difference grows across a view; the ±8 px local stage absorbs it. No joint adjustment is recorded.
- **Full answer:** What Shum and Szeliski did (Shum note, pp. 953–957). A block adjustment of each image's rotation and focal length over all overlapping pairs, then block-based flow between pairs, averaged and downweighted by $n/(n+1)$. Chapter 1 cites them for the global-then-local sequence; the note warns against attributing translation-only alignment or a per-pixel search to them.

  Why translation. Section 4.1: "Without aberration, the views of such a scene differ only by one global shift per view." Every lenslet forms a full image of the field at the same magnification $M_T$ (Eq. B.1), and a point moved sideways shifts alike in every view (Section 2.3, citing Guo). To first order an aberration adds one shift per view (Section 4.1). A magnification difference between views would need lenslets of different focal length; none is recorded. A fractional difference $\delta$ moves content at the edge of the 276 px field by about $138\delta$ px, about 1.4 px per percent (derived from C-010), inside the local $\pm8$ px (Table A.1). Rotating the array moves the cell centres, not the image within each cell (reasoning).

  Why one reference. The central view has no parallax (Section 3.3), and Section 4.2 assumes it is a suitable reference. Each view's translation is found independently; the code has no joint consistency step across pairs, although its interactive path can compute all pairs (method note §4.1). Optically every lenslet images the same field (C-001), unlike mosaic tiles that overlap only in part. But the 50.0 mm footprint at the Fourier lens exceeds the clear apertures of the lens and filters, so the outermost views lose part of the field edge; the outermost views show a smaller field than the central ones, and the loss was not measured (Appendix C.2). About 450 µm of the 550 µm reaching every view is a design estimate (planning/open-questions.md, vignetting row). The outer views are also partial and dimmer (Figure 3.4). So they share less signal with the centre at the field edge, not at its centre, and their correlation is noisier (Q-027, Q-048). A joint adjustment over neighbouring pairs would average that noise; none is recorded.
- **Evidence:**
  - literature/notes/shum-1998-panoramic-mosaics-global-local.md (pp. 953–957: block adjustment of rotation and focal length; pairwise flow; $n/(n+1)$; safe wording).
  - overleaf/main/01_introduction.tex (global-then-local sequence, citing Shum and Szeliski).
  - overleaf/main/04_image_reconstruction.tex: Section 4.1 (one global shift per view without aberration), Section 4.2 (central reference; assumptions).
  - overleaf/main/02_literature_review.tex: Section 2.3 (a point moved sideways shifts alike in every view).
  - overleaf/main/03_light_field_microscope.tex: Section 3.3 (no parallax in the central view), Figure 3.4 caption.
  - overleaf/main/b_derivations.tex: Eq. B.1 ($M_T$).
  - overleaf/main/d_system_details.tex: Appendix C.2, Vignetting (outermost views lose part of the field edge; smaller field observed; loss not measured).
  - planning/open-questions.md: vignetting row (about 450 µm of the 550 µm reaches every view, a design estimate).
  - overleaf/main/a_reconstruction_method.tex: Table A.1 ($m=8$).
  - research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md: §4.1 (no joint consistency optimization; all pairs only in the interactive path).
  - supporting-material/defense/concepts.md: C-001, C-010, C-012.
- **Concede or defend:** Concede that the global stage is simpler than Shum and Szeliski's, that no joint or pairwise adjustment is recorded, and that the dark, vignetted outer views are registered alone. Defend translation as the model the optics predict, the local stage as the place for anything that grows across a view, and the citation as one for the two-stage structure.
- **Traps:**
  - Do not attribute translation-only alignment or a per-pixel search to Shum and Szeliski.
  - Do not say every view records the whole field; vignetting trims the field edge in the outermost views (Appendix C.2).
  - Do not quote a measured magnification difference between views; none is recorded.
- **Follow-ups:**
  - Would a similarity transform in the global stage help? Only if the views differ in scale; the local fields would then show a ramp across each view (reasoning), not checked.
  - Why not downweight the self-reference as they do? Q-030.
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-012
- **Text note:** none
- **Readiness:** not yet

### Q-054: Square-pupil criteria for a round objective

- **Tier:** C
- **Kind:** concept
- **Seats:** optics
- **Question:** Derive the two-point resolution $\lambda/(2NA)$ for a square pupil and compare it with $0.61\lambda/NA$ for the circular pupil your objective actually has. With a round objective pupil, square lenslets and edge views clipped by the round pupil image, does $\Delta x_{LF}=N\Delta x_o$ still hold, and what does the PSF of a clipped corner view look like?
- **Variants:** none
- **Trigger:** Section 3.1 (03_light_field_microscope.tex): "for a square pupil, to match the square lenslets".
- **Why it bites:** The square criterion makes the conventional baseline 1.22 times finer than the round objective delivers, and it makes the factor $N$ exact. An optics examiner asks whether the choice was made to fit the result.
- **Short answer:** Goodman gives $1.22\lambda/(2NA)$ for a circular pupil and says a square pupil replaces 1.22 by unity (Eq. 7-50, pp. 217–218). The thesis uses the square form to match the square lenslets, and whole views do have square apertures. The round objective resolves about 0.42 µm, not 0.34 µm (derived), so our views are about 6.2, not 7.5, times coarser. Edge views, cut by the round pupil image, are coarser still and anisotropic (expected, not measured).
- **Full answer:** The derivation. A square pupil of width $D$ gives an incoherent PSF $\propto\mathrm{sinc}^2(Dx/\lambda f)$ along each side, first zero at $x=\lambda f/D=\lambda/(2NA)$ with $D=2NA\,f$; two points are resolved at that separation. A circular pupil gives the Airy pattern, first zero at $1.22\lambda/(2NA)=0.61\lambda/NA$ (Goodman Eq. 7-50, pp. 217–218; C-005).

  Numbers (derived, $\lambda=515$ nm, $NA=0.75$): about 0.34 µm square, about 0.42 µm circular.

  Does $\Delta x_{LF}=N\Delta x_o$ hold? With the square criterion on both sides, yes for whole views: each is a square sub-aperture $1/N$ of the pupil wide (Eq. 3.3). Against the round objective's own criterion the ratio is $N/1.22$, about 5.7 for the ideal fill and about 6.2 for the instrument, 2.58 µm over 0.42 µm (derived). Section 3.1 states the square choice.

  Clipped views. The pupil image is round and about 7.5 lenslets wide, so the corner views are dark and the edge views dimmer (Figure 3.4; Appendix B.2). An edge view's aperture is a square cut by an arc: smaller and not square, so its PSF is wider along the direction in which the aperture is narrowest, and anisotropic (reasoning, C-005; not measured). A corner view receives only a sliver. All enter both averages at weight 1/49 (Appendix A.1).

  In practice. Each view is pixel-limited to about 4 µm (Appendix B.1; E-001), so the factor 1.22 on the optical figure does not set what the views resolve.
- **Evidence:**
  - overleaf/main/03_light_field_microscope.tex: Section 3.1 (square-pupil criteria, Goodman pp. 217–218), Section 3.3 (Eq. 3.3), Figure 3.4 caption (corner views dark, edge views dimmer).
  - planning/writing-log.md: 2026-11-17 row (Goodman Eq. 7-50, pp. 217–218, square pupil).
  - literature/Joseph W. Goodman - Introduction to Fourier Optics (2017, W. H. Freeman) - libgen.li.pdf: Eq. 7-50 (1.22 replaced by unity for a square pupil).
  - overleaf/main/b_derivations.tex: Appendix B.1 (about 4 µm), Appendix B.2 (7.5 across; partial views used), Table B.1 (2.58 µm).
  - overleaf/main/a_reconstruction_method.tex: Appendix A.1 (equal weights).
  - supporting-material/defense/concepts.md: C-005, C-010.
  - supporting-material/defense/errors-found.md: E-001.
- **Concede or defend:** Concede that the square criterion understates the round objective's limit by 1.22, so the gap between a view and the objective is about 6.2 rather than 7.5, and that the clipped views' PSFs were not characterized. Defend the square criterion as the right one for square lenslet apertures, stated in Section 3.1, and note that the pixel limit sets what the views resolve.
- **Traps:**
  - Do not say $\Delta x_{LF}=N\Delta x_o$ holds against the circular criterion.
  - Do not describe a clipped view's PSF as measured.
- **Follow-ups:**
  - Which numbers would you quote? Optical 2.58 µm and pixel-limited about 4 µm for a view, against about 0.42 µm for the round objective; none measured.
  - Do the edge views hurt the average? Their weight is 1/49 each; not tested (Q-027).
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-005, C-010
- **Text note:** none
- **Readiness:** not yet

### Q-055: Defocus is not quadratic at NA 0.75

- **Tier:** C
- **Kind:** concept
- **Seats:** optics
- **Question:** At NA 0.75 the defocus wavefront is $\Delta z(1-\cos\theta)$, not a paraxial quadratic in the pupil coordinate. Show what this does to the statement that defocus shifts each view in proportion to its pupil position, and to the depth of field of the outermost view relative to the central one.
- **Variants:** none
- **Trigger:** Section 3.3 (03_light_field_microscope.tex): "in proportion to it in the paraxial approximation $\tan\theta\approx\sin\theta$"; Section 4.1: "Defocus, for example, adds a quadratic phase".
- **Why it bites:** At NA 0.75 the paraxial form is off by about half at the pupil edge, and Chapter 4's link between defocus, linear shifts and refocusing rests on it. The examiner checks whether the author can do the exact case.
- **Short answer:** The exact defocus path is $\Delta z(1-\cos\theta)$; its slope in $\sin\theta$ is $\Delta z\tan\theta$, the parallax of Section 3.3. So view shifts grow as $\tan\theta$: about 25% above linear at the outermost whole view, about 50% at the pupil edge (derived). The global stage takes a free shift per view and absorbs this. Within a segment the defocus grows as $1/\cos^3\theta$ radially, so the outer views have less depth of field (derived).
- **Full answer:** The exact form (derived; C-006). With $s=\sin\theta$, $W(s)=\Delta z(1-\sqrt{1-s^2})$ and $dW/ds=\Delta z\,s/\sqrt{1-s^2}=\Delta z\tan\theta$. With C-003 ($\Delta x=f_{obj}\,dW/du$, $u=f_{obj}\sin\theta$) the view shift is $\Delta z\tan\theta$, the object-space parallax of Section 3.3. The paraxial form gives $\Delta z\sin\theta$, linear in pupil position. The ratio is $1/\cos\theta$: 1.25 at $\sin\theta=0.6$, the centre of the outermost whole view, and 1.51 at 0.75, the pupil edge (Section 3.3: "exceeds $\sin\theta_{max}$ by half").

  For the method. Refocusing with one depth and linear shifts would leave a residual growing toward the edge. The global stage has a free shift per view (Eq. 4.1; C-008), so the nonlinearity costs it nothing. The flat-scene criterion of Section 4.1 uses the paraxial $\Delta z_{LF}$, which Section 3.3 calls conservative.

  Depth of field of a view (derived). The residual within a segment is $\tfrac12W''t^2$. Radially $W''=\Delta z/\cos^3\theta$, azimuthally the curvature is $W'/s=\Delta z/\cos\theta$, against $\Delta z$ on the axis. So an outer view sees more defocus per $\Delta z$, and astigmatically: its axial range shrinks by about $\cos^3\theta$ radially, about 0.51 at $\sin\theta=0.6$ and 0.29 at 0.75, and by $\cos\theta$ azimuthally, 0.80 and 0.66. At 0.29 the instrument's 25.8 µm becomes about 7.5 µm, still above $\Delta z_{LF}=3.43$ µm. Eq. 3.4 is paraxial and the same for every view (C-006).

  What the thesis says. Section 3.3 names the paraxial step; Section 4.1's "quadratic phase" is the paraxial form without saying so.
- **Evidence:**
  - overleaf/main/03_light_field_microscope.tex: Section 3.3 (parallax $\Delta z\tan\theta$; paraxial step; $\tan\theta_{max}$ exceeds $\sin\theta_{max}$ by half; Eq. 3.4).
  - overleaf/main/04_image_reconstruction.tex: Section 4.1 (quadratic phase; refocusing; flat scene within $\Delta z_{LF}$), Section 4.2 (Eq. 4.1).
  - overleaf/main/b_derivations.tex: Appendix B.2 (7.5 across; $\sin\theta=0.7$ for the whole views), Table B.1 (25.8 µm, 3.43 µm).
  - supporting-material/defense/concepts.md: C-003, C-006, C-008.
- **Concede or defend:** Concede that Section 4.1's statement is paraxial, that the view shifts grow as $\tan\theta$ rather than linearly, and that the outer views focus less deeply than Eq. 3.4 says; nothing was measured. Defend that the global stage does not assume linear shifts and that the thesis states the paraxial step and its direction.
- **Traps:**
  - Do not say the shift model fails at high NA; the shift is exactly $\Delta z\tan\theta$. What changes is the proportionality and each view's depth of field.
  - Do not quote an outer view's depth of field as measured.
- **Follow-ups:**
  - Does it matter for 2D scenes? Only through the flat-scene assumption and the residual within each view.
  - Which view is centred at $\sin\theta=0.6$? The outermost whole view, three pitches out of the 3.75 across the pupil radius (Appendix B.2).
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-006, C-008
- **Text note:** Section 4.1, "Defocus, for example, adds a quadratic phase, whose slope grows linearly with distance from the pupil center", is the paraxial form; Section 3.3 states the paraxial step, Section 4.1 does not. Information only.
- **Readiness:** not yet

### Q-056: Sine condition against the axial magnification $M^2$

- **Tier:** C
- **Kind:** concept
- **Seats:** optics
- **Question:** Your objective obeys the Abbe sine condition, which is why $D_{pupil}=2NA\,f_{obj}$. Explain why an aplanatic objective cannot also satisfy the Herschel condition, and why this makes the axial magnification $M^2$ of Eqs. (B.6) and (B.8) valid only for paraxial rays. Which axial numbers change materially at NA 0.75, and in which direction?
- **Variants:** none
- **Trigger:** Appendix B.3 (b_derivations.tex): "project the allowed range back to object space with the axial magnification $M^2$".
- **Why it bites:** The examiner probes whether the author knows the limit of the paraxial $M^2$ at an NA where it matters, and whether any number in Appendix B moves.
- **Short answer:** Under the sine condition the lateral magnification is $M$ for every ray, so an object defocus $\Delta z$ shifts a ray at angle $\theta$ by $M\Delta z\tan\theta$ in the image, which is an image defocus of $M^2\Delta z/\cos\theta$ (derived): no single axial magnification, so $M^2$ holds only paraxially. Eqs. B.6 and B.8 then overstate by $1/\cos\theta$: B.6's 3.74 µm becomes the 2.86 µm Appendix B.2 already gives, the cross-talk range about 1.1 mm.
- **Full answer:** The thesis's own scope: "Every relation is paraxial unless noted" (Appendix B, opening). $M^2$ appears in Eq. B.6 (central ray of the outermost view) and Eq. B.8 (cross-talk).

  The derivation (derived; dry objective, image space paraxial). Under the sine condition a ray at object angle $\theta$ leaves at image angle $\theta'$ with $\sin\theta'=\sin\theta/M$, and the lateral magnification is $M$ for every ray. An emitter $\Delta z$ out of focus is seen along that ray displaced by $\Delta z\tan\theta$ in the focal plane, so by $M\Delta z\tan\theta$ in the image plane. An image defocus $\Delta z'$ displaces the same ray by $\Delta z'\tan\theta'\approx\Delta z'\sin\theta/M$. Equal when $\Delta z'=M^2\Delta z/\cos\theta$: the axial magnification depends on the ray angle and equals $M^2$ only as $\theta\to0$. That an aplanatic lens cannot also satisfy the Herschel condition is the standard statement of this; it is not in the repository notes, so the derivation above is what to draw.

  Which numbers change. Projecting an image-space range back with $M^2$ overstates the object-space range by $1/\cos\theta$ (derived).
  - Eq. B.6, ideal fill: the central ray of the outermost view has $\sin\theta=0.75\times3/3.5\approx0.64$, $\cos\theta\approx0.77$, so 3.74 µm becomes about 2.86 µm, the value Appendix B.2 gives "without the paraxial step". The two routes agree.
  - Eq. B.8: the outermost whole lenslet lies 9 mm out in the 11.25 mm pupil-image radius, $\sin\theta=0.6$, $\cos\theta=0.8$: about 1.4 mm becomes about 1.1 mm and 0.45 mm about 0.36 mm, still far above the about 46 µm of Eq. B.7, so the cross-talk limit still does not bind.
  - Unchanged: Eqs. 3.4 and 3.5, set in object space (C-006), and every lateral quantity, which the sine condition keeps at $M$.

  Direction. Every axial number obtained through $M^2$ goes down: the paraxial estimate is conservative for the axial resolution (Section 3.3) and optimistic for the cross-talk range.
- **Evidence:**
  - overleaf/main/b_derivations.tex: Appendix B opening (paraxial unless noted), Appendix B.2 (Eq. B.6; 3.74 µm; 2.86 µm and 2.12 µm without the paraxial step), Appendix B.3 (Eq. B.7, about 46 µm; Eq. B.8, about 1.4 mm and 0.45 mm; $d_{max}=(N-1)d_{MLA}/2$).
  - overleaf/main/03_light_field_microscope.tex: Section 3.3 (Eq. 3.5; paraxial step conservative), Section 3.4 ($D_{pupil}=2NA\,f_{obj}$), Section 3.5 (Eq. 3.8, $D_{proj}$).
  - supporting-material/defense/concepts.md: C-001, C-006.
- **Concede or defend:** Concede that $M^2$ is paraxial and that the cross-talk range is overstated by about 25%. Defend that Appendix B says it is paraxial, that its non-paraxial values already contain the correction for Eq. B.6, and that no result depends on these numbers (Appendix B.3).
- **Traps:**
  - Do not cite a textbook for the Herschel statement unless you have checked one; draw the derivation instead.
  - Do not say the thesis states the sine condition; it states $D_{pupil}=2NA\,f_{obj}$ (Section 3.4), which is the sine-condition relation.
- **Follow-ups:**
  - Is the objective aplanatic? Its design data are not in the repository; $D_{pupil}=2NA\,f_{obj}$ assumes the sine condition (C-001).
  - Does it affect the results? No; the scenes are 2D and no result uses an axial number (Appendix B.3; Section 4.1).
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-006
- **Text note:** none
- **Readiness:** not yet

### Q-057: The 55 mm lenslet focal length

- **Tier:** C
- **Kind:** weakness
- **Seats:** optics
- **Question:** For a fused-silica plano-convex lenslet of 23.5 mm radius, $R/(n-1)$ at 515 nm gives about 51 mm, and the back focal distance through a 1 mm substrate is shorter still. How did you measure 55 mm, is it an effective or a back focal length, and how does the 8% difference propagate into $M_T$, $p$ and $\alpha$?
- **Variants:** none
- **Trigger:** Appendix C.1 (d_system_details.tex): "We measured its focal length as 55~mm (the paraxial estimate from the radius is about 51~mm)."
- **Why it bites:** The lenslet focal length sets $M_T$, $p$ and $\alpha$, and so every micrometre in the thesis that comes from pixels. An 8% gap from the paraxial estimate with no stated method invites doubt about all of them.
- **Short answer:** Measured in the lab (Appendix C.1); the method and which focal length it is are not recorded: [author: method] (T-016). With the curved side toward the light, the back focal length is under 1 mm shorter than the effective one (derived), so it cannot explain the gap. $NA_{view}$, $\Delta x_{LF}$ and the view pitch do not depend on it. At 51 mm, $M_T$ and $\alpha$ fall to about 1.28 and 1.20, and $p$ rises to about 2.15 µm (derived).
- **Full answer:** The record. Appendix C.1 gives 55 mm as measured and about 51 mm as the paraxial estimate from the radius; Table C.1's caption calls every number a design value "except the measured lenslet focal length". The system record says it "was measured in the lab" (physical-system-composition.md, author, 2026-11-18). How, from which surface, and with what uncertainty: [author: method] (T-016).

  The estimate. For a thin plano-convex lens $f=R/(n-1)$, about 51 mm (Appendix C.1). The flat side faces away from the incoming light (Appendix C.1), so the curved side meets the collimated beam; the back focal length is then $f-t/n$ for a substrate of thickness $t=1$ mm, shorter by under 1 mm (derived; standard thick-lens relation, not in the repository notes). A back-focal reading would lie below 51 mm, not above; the repository has no explanation of the 4 mm difference.

  Propagation (derived; Eqs. B.1, B.2, B.4; C-010).
  - Independent of $f_{MLA}$: $NA_{view}=M\,d_{MLA}/(2f_{FL})=0.1$ and $\Delta x_{LF}=2.58$ µm (Eq. B.4), and the view pitch on the sensor, $d_{MLA}M_{cam}$, about 411 px.
  - Proportional to $f_{MLA}$: $M_T=M\,f_{MLA}M_{cam}/f_{FL}$ and $\alpha=\Delta x_{LF}/p$. At 51 mm, $M_T\approx1.28$ and $\alpha\approx1.20$, still inside $1\le\alpha\le2$.
  - Inversely: $p=P/M_T\approx2.15$ µm and $FOV_{max}\approx882$ µm.
  - Every pixel-to-micrometre conversion in the thesis and the dossier, such as the about 4 µm pixel limit, $\sigma_\ell$ in micrometres or the 9 px spacing of Figure 5.3, scales with $p$, so by 8%. The reconstruction itself works in pixels (Table A.1).
- **Evidence:**
  - overleaf/main/d_system_details.tex: Appendix C.1 (array APO-Q-P3000-R23.5; 1 mm substrate; radius 23.5 mm; flat side away from the light; 55 mm measured, about 51 mm paraxial), Appendix C.2 (Eq. C.1; sampling 1.9 to 1.3), Table C.1 caption.
  - overleaf/main/b_derivations.tex: Eqs. B.1, B.2 and B.4; Appendix B.1 ($M_T\approx1.38$, $p\approx1.99$ µm, $\alpha\approx1.29$).
  - research-context/physical-system-composition.md (55 mm measured in the lab; supersedes the 51 mm paraxial estimate).
  - supporting-material/defense/concepts.md: C-010, C-011.
  - supporting-material/defense/author-tasks.md: T-016.
- **Concede or defend:** Concede that the method and the kind of focal length are not recorded and that the 4 mm gap from the paraxial estimate is unexplained, so every micrometre derived from pixels carries that uncertainty. Defend that the view's optical resolution and the view pitch do not depend on $f_{MLA}$, that even 51 mm keeps $\alpha$ inside the targeted range, and that the reconstruction works in pixels.
- **Traps:**
  - Do not describe a measurement method that is not recorded.
  - Do not say whether 55 mm is the effective or the back focal length.
  - Do not call the paraxial estimate wrong; the measurement supersedes it in the thesis.
- **Follow-ups:**
  - Would 51 mm change a conclusion? No result uses micrometres beyond the design statements; the comparisons are visual and in pixels.
  - Why trust 55 mm over 51 mm? It was measured; how is the author's to state (T-016).
- **Status:** needs-author-evidence
- **Tasks:** T-016
- **Concepts:** C-010, C-011
- **Text note:** Appendix C.1 gives the measured 55 mm but not how it was measured or whether it is the effective or the back focal length; one clause would answer this question. Information only.
- **Readiness:** not yet

### Q-058: Choosing $N$ as a wavefront sensor

- **Tier:** C
- **Kind:** concept
- **Seats:** optics
- **Question:** Treat your FLFM as a 7×7 Shack–Hartmann sensor with clipped corners. Roughly how many Zernike modes can it sense, and what happens to higher-order aberration beyond that: does it alias into the measured tilts? How would you choose $N$ from the expected aberration content rather than from the stock lenslet pitch?
- **Variants:** none
- **Trigger:** Section 3.6 (03_light_field_microscope.tex): "more views sample the wavefront more finely".
- **Why it bites:** The thesis motivates $N$ partly by finer wavefront sampling but never says how fine, or what happens to finer structure. An optics examiner frames the FLFM as a Shack–Hartmann sensor and asks for the numbers.
- **Short answer:** As a slope sensor: 49 segments give 98 slopes, 96 without the common tilt that relative shifts cannot see, so a modal fit can hold at most about 96 modes, fewer with the dark corners (C-009). Finer structure enters only through each segment's mean slope, so it aliases into the tilts; that misleads a wavefront reconstruction more than shift-and-average. What is left within a segment blurs the view. I would choose $N$ so that residual stays below about λ/8.
- **Full answer:** Counting (C-009, derived). $7\times7$ segments, two slopes each, 98 numbers; aligning to $V_{cc}$ loses the common tilt ($d^g_{cc}=(0,0)$, Eq. 4.1; C-008), leaving 96. The four corner views are nearly dark (Figure 3.4), so fewer are reliable. A modal fit needs no more modes than that; how many the noise allows is not known, and no fit is recorded (T-013(a) proposes one).

  Sensitivity. At $q=1$ shifts are whole pixels, and one pixel is $1/\alpha\approx0.77$ waves of tilt across a segment (C-003, derived), so tilts are measured in steps of about 0.77 waves.

  Higher orders. Each segment reports only its mean slope (Section 4.1). Structure finer than a segment changes the mean slopes as some lower-order pattern would: aliasing, as in Shack–Hartmann sensing (C-009). A wavefront reconstruction would assign it to the wrong modes. The thesis reconstructs no wavefront and undoes the measured shift directly (Section 6.2), so the aliased part is corrected as far as a tilt can correct it; what remains within the segment blurs the view and makes the views differ in shape (C-004; Section 6.2, citing Chung et al.).

  Choosing $N$ from the aberration (derived, C-004). For a residual within a segment below λ/8 at its edge: defocus needs $W_{20}\le N^2\lambda/8$, about 6 waves at the pupil edge for $N=7$; spherical aberration about $W_{40}\lesssim1.4$ waves at $N=7$ (paraxial). So $N\ge\sqrt{8W_{20}/\lambda}$ for an expected $W_{20}$. The price is $\Delta x_{LF}=N\Delta x_o$ (Eq. 3.3) and less light per view. Ji et al. report that fewer than 100 segments usually suffice for their correction (Ji note, pp. 1–2).

  What the thesis did. $N=7$ for $NA_{view}\approx0.1$ (Section 3.6), "wavefront sampling against the resolution of a view" (Table C.1); the stock 3 mm pitch then gave 7.5 across (Appendix B.2). No estimate of the samples' aberration content is recorded (C-004).
- **Evidence:**
  - overleaf/main/03_light_field_microscope.tex: Section 3.3 (Eq. 3.3), Section 3.6 (choice of $N=7$; "more views sample the wavefront more finely"), Figure 3.4 caption.
  - overleaf/main/04_image_reconstruction.tex: Section 4.1 (mean slope per segment; phase variation within each segment), Section 4.2 (Eq. 4.1).
  - overleaf/main/06_discussion_and_conclusions.tex: Section 6.2 (shifts only; shapes differ under severe aberration, citing Chung et al.).
  - overleaf/main/d_system_details.tex: Table C.1 (row "Views across the pupil $N$").
  - overleaf/main/b_derivations.tex: Appendix B.2 (7.5 across).
  - literature/notes/ji-2010-adaptive-optics-pupil-segmentation.md (pp. 1–2: N below 100 usually suffices).
  - supporting-material/defense/concepts.md: C-003, C-004, C-008, C-009.
  - supporting-material/defense/author-tasks.md: T-013.
- **Concede or defend:** Concede that the mode count is an upper bound, not a demonstrated capability, that $N$ was not chosen from an aberration budget, and that integer shifts limit the tilt sensitivity. Defend that aliasing matters most for wavefront reconstruction, which the method does not do, and that Table C.1 states the trade the choice of $N$ made.
- **Traps:**
  - Do not quote a number of modes the instrument "senses"; 96 is a count.
  - Do not say higher orders are invisible; they alias into the tilts and blur the views.
- **Follow-ups:**
  - What would $N=11$ give? With a 2 mm pitch, $NA_{view}\approx0.067$ and $\Delta x_{LF}\approx3.9$ µm (C-010; Q-044).
  - Would more views help the tissue scenes? Unknown; the residual within a segment was not estimated.
- **Status:** answerable
- **Tasks:** T-013
- **Concepts:** C-004, C-009
- **Text note:** none
- **Readiness:** not yet

### Q-059: Board: excitation aberration in wide-field

- **Tier:** C
- **Kind:** concept
- **Seats:** microscopy
- **Question:** You note that both the excitation and the fluorescence pass through the chicken slice. At the board, explain why in a wide-field fluorescence microscope an aberrated or scattered excitation does not change the detection PSF, and contrast that with a confocal or two-photon microscope. What does a speckled, non-uniform excitation do instead to bead brightness, to a threshold set relative to each view's maximum, and to a comparison with a conventional image taken at another moment?
- **Variants:** none
- **Trigger:** Appendix C.4, Chicken breast (d_system_details.tex): "so both the excitation and the fluorescence that reaches both cameras pass through the slice".
- **Why it bites:** The tissue sits in the excitation path too. The examiner checks whether the author separates the detection aberration, which the method corrects, from excitation effects, which change brightness and can bias the thresholds and the comparison.
- **Short answer:** In wide-field fluorescence each bead's image is its brightness times the detection PSF; the excitation sets only the brightness (C-002). In point-scanning confocal or two-photon imaging the excitation focus forms the image, so its aberration blurs it. Here a speckled excitation varies bead brightness and moves beads across the per-view thresholds, but equally in all 49 views. It differs from the conventional image only if the sample or beam changed between captures; that is not recorded.
- **Full answer:** Wide-field (C-002). $I(\mathbf x)=\sum_ka_k|h(\mathbf x-\mathbf x_k)|^2$: emitters add in intensity (Chapter 1), $a_k$ is set by the excitation at $\mathbf x_k$ and the dye, $h$ by the detection path. An aberrated or scattered excitation changes the $a_k$ and the background, not $h$; the view shifts of Section 4.1 belong to $h$.

  Contrast. In point scanning the image is built from the excitation focus as it scans, so an aberrated focus blurs the image; two-photon AO accordingly corrects the excitation focus (Rueckel, Marsh and Débarre 2009 notes). Lattice light-sheet AO corrects excitation and detection separately, because the two cross different regions of the specimen (Liu 2018 note, p. 1; Section 2.2). The confocal PSF as the product of excitation and detection PSFs is standard but not in the repository notes.

  Here. The shared objective is above the slice, so the excitation and the fluorescence that reaches both cameras cross it (Appendix C.4). Coherent 488 nm light through a heterogeneous slice can form speckle (reasoning); the excitation pattern was not imaged.

  Effects (reasoning).
  - Brightness: it varies from bead to bead, independently of the aberration being corrected.
  - Thresholds: they are fractions of each view's maximum (Table A.1). All 49 views see the same excitation, so the same beads are bright or dim in every view; a dimly lit bead drops out of the matching in all views alike and follows its window's winning shift (Q-049).
  - Comparison: the conventional image is taken through the flip mirror one after the other (Appendix C.1) with the same excitation path, so if nothing moved, the brightness pattern is shared. The time between the captures and any bleaching are not recorded; only the author can supply them. The display windows are separate (Table C.3), so the comparison is of shape and separation, not brightness.
- **Evidence:**
  - overleaf/main/d_system_details.tex: Appendix C.1 (flip mirror; captures one after the other; 488 nm laser), Appendix C.4 (excitation and fluorescence cross the slice; validation objective below the slide), Table C.3 (separate display windows).
  - overleaf/main/01_introduction.tex (incoherent emission adds in intensity).
  - overleaf/main/02_literature_review.tex: Section 2.2 (correction in the excitation path, the detection path or both, citing Liu et al.).
  - overleaf/main/a_reconstruction_method.tex: Table A.1 (thresholds).
  - literature/notes/rueckel-2006-coherence-gated-wavefront-sensing.md (corrected quantity is the excitation focus).
  - literature/notes/marsh-2003-adaptive-optics-multiphoton.md (correction applies to the excitation wavefront).
  - literature/notes/debarre-2009-image-based-adaptive-optics-two-photon.md (correction acts on the excitation path).
  - literature/notes/liu-2018-lattice-light-sheet-adaptive-optics.md (p. 1: independent AO for excitation and detection).
  - supporting-material/defense/concepts.md: C-002.
  - supporting-material/defense/author-tasks.md: T-003.
  - overleaf/main/e_validation_comparison.tex: Appendix D (validation images of all four scenes; a reference for positions and counts, not brightness).
- **Concede or defend:** Concede that the excitation was not characterized, that brightness variation is not separated from detection effects, and that the time between the two captures is not recorded. Defend that in wide-field imaging the excitation cannot blur a bead, and that all 49 views and, if nothing moved, both captures share the same excitation.
- **Traps:**
  - Do not present the confocal PSF product as taken from the repository's sources.
  - Do not say the excitation is uniform; only a design disc is recorded (Q-060).
- **Follow-ups:**
  - Could you see the excitation pattern? The validation camera below the slide records fluorescence that does not cross the tissue but is excited through it (Appendix C.4), so its bead brightnesses show the excitation without the detection aberration (reasoning). Its images are now beside every Chapter 5 figure in Appendix D; their brightness was not analysed.
  - Does the gel scene have the same issue? The drop lies over the beads (Appendix C.4); if the shared objective sits above it, as for the chicken, the excitation crosses the drop too (reasoning).
- **Status:** answerable
- **Tasks:** T-003
- **Concepts:** C-002
- **Text note:** none
- **Readiness:** not yet

### Q-060: What bounds the field of each view?

- **Tier:** C
- **Kind:** weakness
- **Seats:** microscopy
- **Question:** The excitation covers a disc of about 500 µm in the design, smaller than the 550 µm field, and nothing at the native image plane stops the field. What physically bounds the field of each view, how uniform is the illumination across it, and what does the fall-off at the edge do to a threshold set as a fraction of each view's maximum?
- **Variants:** none
- **Trigger:** Appendix C.1, Illumination (d_system_details.tex): "spread it over a disc about 500~$\mu$m across at the focal plane in the design, close to the 550~$\mu$m field of view"; Objective and Fourier relay: "A 2-inch stop at the native image plane passes about 1.02~mm of object field and does not limit the field."
- **Why it bites:** The thesis gives a design field but not what limits it in practice. With thresholds relative to each view's maximum, uneven illumination becomes uneven matching, and the examiner checks whether the author knows where the edge comes from.
- **Short answer:** Several limits overlap, none at the native image plane. The excitation lights a disc about 500 µm across in the design, with a soft Gaussian edge; the objective's own field is about 0.63 mm; each lenslet's cell, 818 µm, bounds what reaches a view without cross-talk; vignetting at the Fourier lens trims the outer views. No uniformity measurement is recorded. Beads in the dim margin fall below the thresholds first and follow brighter neighbours or keep the global shift.
- **Full answer:** The limits (Appendices C.1 and C.2; C-010).
  - Illumination: a 250 mm expanding lens and the objective spread the beam over a disc about 500 µm across at the focal plane in the design (Appendix C.1), about 250 px at $p\approx1.99$ µm (derived). The ray trace notes a soft Gaussian edge and a beam that focuses about 0.45 mm before the sample plane, so the size depends on the axial spacing (physical-system-composition.md). Only lit beads fluoresce, so this sets the useful field.
  - Objective field: about $25/40\approx0.63$ mm (Appendix C.2).
  - Lenslet cell: the no-overlap limit $FOV_{max}\approx818$ µm (Eq. B.2); light from beyond it enters the neighbouring view. The 400 px extraction cell spans about 796 µm (derived, $400\times1.99$ µm).
  - Native image plane: the 2-inch stop passes about 1.02 mm and does not limit the field (Appendix C.1).
  - Vignetting: the 50.0 mm footprint at the Fourier lens exceeds the 45.7 mm and 45.2 mm clear apertures, so the outermost views show a smaller field; the loss was not measured (Appendix C.2).
  - The 550 µm itself is the design field, set by the sampling target (Table C.1), not by a stop.

  Uniformity. None is measured or recorded; a Gaussian beam makes the edge dimmer than the centre (reasoning).

  Thresholds. They are fractions of each view's maximum (Table A.1), so a bead in the dim margin falls below 15% or 5% before one in the centre (reasoning). It still enters both averages; its local shift comes from a brighter bead in its window or stays at the global shift (Q-049). Near the field edge the outer views are also vignetted, so fewer views carry those beads, and the averages dim there (Q-027).
- **Evidence:**
  - overleaf/main/d_system_details.tex: Appendix C.1 (illumination disc about 500 µm in the design; 2-inch stop, about 1.02 mm), Appendix C.2 (objective field about 0.63 mm; 818 µm limit; vignetting not measured), Table C.1 (field set by the sampling target), Appendix C.5 (400 px cells).
  - overleaf/main/b_derivations.tex: Eq. B.2 ($FOV_{max}$), Appendix B.1 ($p\approx1.99$ µm).
  - overleaf/main/a_reconstruction_method.tex: Table A.1 (thresholds).
  - research-context/physical-system-composition.md: Illuminated field (soft Gaussian edge; beam focuses about 0.45 mm before the sample plane).
  - planning/03-04-design-chapter-workplan.md: Step 4 (the guard band keeps the soft illumination edge out of the neighbouring view, a side benefit).
  - planning/open-questions.md: vignetting row (proposed check on a dense field).
  - supporting-material/defense/concepts.md: C-010.
- **Concede or defend:** Concede that the lit field is smaller than the design field, that its uniformity was not measured, and that edge beads weigh less in the matching. Defend that each limit is known from the design, that the guard band keeps the soft edge out of the neighbouring views, and that the rule for dim beads is fixed and stated.
- **Traps:**
  - Do not say a field stop sets the 550 µm.
  - Do not quote an illumination profile; none is recorded.
- **Follow-ups:**
  - How would you measure the uniformity? On a densely covered field, compare the field-edge brightness of the corner and central views, as `planning/open-questions.md` proposes for the vignetting.
  - Does the guard band help? The 55 mm lenslets leave the field about two thirds of each cell ($\kappa\approx0.67$), which keeps the soft illumination edge out of the neighbouring view: a side benefit, not a reason (design workplan, Step 4).
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-010
- **Text note:** none
- **Readiness:** not yet

### Q-061: Who introduced the Fourier light-field microscope?

- **Tier:** C
- **Kind:** prior-art
- **Seats:** prior-art
- **Question:** You credit the pupil-plane lenslet microscope to Guo et al. 2019 [13]. The Fourier integral microscope of Martínez-Corral's group (Llavador et al., 2016) and the XLFM of Cong et al. 2017, which you cite as [28] for another point, came earlier. Who introduced the design, and did any of that earlier work discuss its Shack–Hartmann geometry or aberrations?
- **Variants:** none
- **Trigger:** Section 2.3 (02_literature_review.tex): "In Fourier LFM (FLFM), it sits at a pupil-conjugate plane and each microlens images the whole sample, so the views lie side by side".
- **Why it bites:** Crediting the design to a 2019 paper when 2016 and 2017 work exists looks like a gap in the review. If the earlier work discussed aberrations, the gap claim of Chapter 2 would also weaken.
- **Short answer:** Guo et al. do not claim to be first: they cite earlier Fourier schemes, Llavador et al. 2016, Scrofani et al. 2018 and Cong et al. 2017, and introduce FLFM with a complete wave-optics model (Guo, pp. 25574, 25578). The thesis cites Guo for the FLFM, not for priority. Cong et al. placed the array at a pupil-conjugate plane and assumed aberration-free optics. I have not read Llavador or Scrofani, so I cannot say what they discuss (T-017).
- **Full answer:** What the thesis says. Chapter 1, Section 2.3 and Section 3.2 cite Guo et al. for the FLFM placing the array at a plane conjugate to the pupil; no sentence calls them the first.

  Guo et al. 2019 (local PDF). On p. 25574 they write that "Fourier imaging schemes have been proposed" before, citing Llavador et al. 2016 (Opt. Express 24, 20792), Scrofani et al. 2018 (FIMic, Biomed. Opt. Express 9, 335) and Cong et al. 2017, and say the first two rely on the ray-optics integral model. Their stated contribution is a complete model of light propagation, image formation and reconstruction (p. 25574), in wave optics (p. 25578).

  Cong et al. 2017 (Cong note, p. 3). A lenslet array at a plane conjugate to the rear pupil, an approximately shift-invariant PSF, measured PSFs and deconvolution; the characterization assumes no aberration or scattering, and the word "Fourier" is not used.

  Shack–Hartmann geometry and aberrations. Guo's text does not mention Shack–Hartmann (text search of the local PDF); it describes the array as segmenting the wavefront (p. 25575) and says its model can include aberrations as phase terms (p. 25577), for modelling, not correction. Cong treats aberration only as a limitation. What Llavador et al. and Scrofani et al. discuss is unverified (T-017).

  So the earliest of these, as far as the repository's sources show, is Llavador et al. 2016, known only from its title and Guo's citation; the name FLFM and the wave-optics model are Guo's.
- **Evidence:**
  - overleaf/main/01_introduction.tex, overleaf/main/02_literature_review.tex: Section 2.3, overleaf/main/03_light_field_microscope.tex: Section 3.2 (FLFM cited to Guo et al.).
  - literature/Guo 2019 - Fourier Light-Field Microscopy.pdf: p. 25574 (earlier Fourier schemes, refs. 14–16; ray-optics integral model; "we introduce"), p. 25575 (the array segments the wavefront), p. 25577 (model compatible with aberrations as phase variations), p. 25578 (wave-optics model of FLFM), p. 25593 (refs. 14 and 15); no occurrence of "Shack".
  - literature/notes/guo-2019-fourier-light-field-microscopy.md.
  - literature/notes/platt-shack-2001-shack-hartmann-history.md (lenslet spots displaced by local wavefront tilt).
  - literature/notes/cong-2017-xlfm-zebrafish.md (p. 3: pupil-conjugate array; aberration-free characterization; no "Fourier").
  - planning/bibliography-candidates.md: Cong et al. row (predates Guo; check any first-or-novel wording).
  - supporting-material/defense/concepts.md: C-001.
  - supporting-material/defense/author-tasks.md: T-017.
- **Concede or defend:** Concede that earlier pupil-plane designs exist, that the thesis cites one of them only for another point, and that Llavador et al. and Scrofani et al. are unread. Defend that the thesis makes no priority claim, that FLFM as named and modelled is Guo's, and that none of the read sources uses the views to correct aberration.
- **Traps:**
  - Do not say Guo et al. invented the pupil-plane array.
  - Do not attribute content to Llavador et al. or Scrofani et al. beyond Guo's one-line description.
  - Do not call Cong et al.'s XLFM a Fourier light-field microscope.
  - Do not lean on Guo for the Shack–Hartmann geometry. Chapter 1 (01_introduction.tex:11) cites Guo beside Platt for the Shack–Hartmann sentence, but Guo never mentions Shack–Hartmann: Guo supports the segmentation (p. 25575), Platt the sensor. Guo also calls ref. 16 (Cong) "Another Fourier approach" (p. 25574).
- **Follow-ups:**
  - Does this affect the gap of Chapter 2? Only if earlier pupil-plane work corrected aberrations from the views; none of the read sources does, and two remain unread (T-017).
  - Why cite Guo, then? It names the FLFM and gives the design relations used in Chapter 3 (pp. 25582–25592 cited there).
- **Status:** answerable
- **Tasks:** T-017
- **Concepts:** C-001
- **Text note:** No sentence claims priority. Optionally, Section 2.3 could cite Cong et al. 2017 beside Guo for the pupil-conjugate placement; `planning/bibliography-candidates.md` flags the point. Information only.
- **Readiness:** not yet

### Q-062: Why does the axial range grow by $N^2$ but the resolution only by $N$?

- **Tier:** C
- **Kind:** concept
- **Seats:** seed
- **Question:** Explain why the axial range of a view grows by $N^2$ while its lateral resolution worsens only by $N$, and why one capture then separates about $N$ depth planes, not $N^2$.
- **Variants:** none
- **Trigger:** Section 3.3 (03_light_field_microscope.tex): "The more views divide the pupil, the coarser each view is, but the deeper its focus."; Section 3.6: "$N$ times coarser than the objective laterally and with $N^2$ times its axial range".
- **Why it bites:** A basic test of the factors of $N$. The traps are to say $N^2$ planes, or to tie the axial resolution to each view's own blur.
- **Short answer:** Axial range scales as $\lambda/NA^2$ and lateral resolution as $\lambda/NA$, so narrowing each view's aperture by $N$ deepens its focus by $N^2$ and coarsens it by $N$. Axial resolution comes from parallax: the outermost view shifts an emitter by $\Delta z\tan\theta_{max}$, which must reach $\Delta x_{LF}$, giving $N\Delta z_o$. Range over resolution is $N$: 22.4 over 3.2 µm, seven planes; 7.5 for our instrument.
- **Full answer:** Range (Eqs. 3.1 and 3.4). The geometric blur $2|z|NA$ equals the spot $\lambda/(2NA)$ at $|z|=\lambda/(4NA^2)$; both sides of focus give $\lambda/(2NA^2)$. With $NA_{view}=NA/N$, $\mathrm{Range}_{z,LF}=N^2\mathrm{Range}_{z,o}$: about 0.46 µm to 22.4 µm for the ideal fill (Section 3.3), 25.8 µm for the instrument (Table B.1).

  Lateral (Eq. 3.3). $\Delta x_{LF}=\lambda/(2NA_{view})=N\Delta x_o$.

  Axial resolution (Eq. 3.5). It comes from parallax between views, not from a view's own blur. The outermost view sees an emitter $\Delta z$ out of focus displaced by $\Delta z\tan\theta_{max}$; resolved when this reaches $\Delta x_{LF}$, so $\Delta z_{LF}=\Delta x_{LF}/\tan\theta_{max}\approx N\Delta z_o$: 3.20 µm ideal, 3.43 µm for the instrument. The baseline is the full pupil and the ruler is the coarse view, so only one factor $N$ survives (C-006).

  Planes. $\mathrm{Range}_{z,LF}/\Delta z_{LF}=N$: seven for the ideal fill, 7.5, that is $NA/NA_{view}$, for the instrument (Appendix B.2).

  Caveats. The paraxial step is conservative; without it the pupil-edge form gives 2.12 µm (Appendix B.2). Undersampling worsens the axial resolution by $2/\alpha\approx1.55$ (Appendix B.1), to about 5.3 µm (derived, C-006). The pixel term raises the range to about 46 µm (Eq. B.7). None is measured, and the results, 2D scenes, do not use the axial resolution (Section 4.1).
- **Evidence:**
  - overleaf/main/03_light_field_microscope.tex: Section 3.1 (Eq. 3.1), Section 3.3 (Eqs. 3.3 to 3.5; 22.4 µm and 3.2 µm; $N$ planes), Section 3.6.
  - overleaf/main/b_derivations.tex: Appendix B.1 (undersampling, factor $2/\alpha$), Appendix B.2 (Table B.1; ratio $NA/NA_{view}$, 7.5; 2.12 µm), Appendix B.3 (Eq. B.7, about 46 µm).
  - overleaf/main/04_image_reconstruction.tex: Section 4.1 (flat scene).
  - supporting-material/defense/concepts.md: C-006.
- **Concede or defend:** Concede that every number is a design value, not a measurement (Appendix B, opening), and that undersampling coarsens the axial resolution. Defend the derivation as the standard one, with its paraxial step stated and conservative.
- **Traps:**
  - Do not say one capture holds $N^2$ planes.
  - Do not derive the axial resolution from a view's defocus blur.
- **Follow-ups:**
  - Why not count 7.5 planes as eight? $N$ counts whole views; 7.5 is the ratio $NA/NA_{view}$ (C-010).
  - Do the results use any of this? Only the flat-scene assumption, within about $\Delta z_{LF}$ (Section 4.1).
- **Status:** answerable
- **Tasks:** none
- **Concepts:** C-006
- **Text note:** none
- **Readiness:** not yet

### Q-065: Why are some validation beads faint discs?

- **Tier:** C
- **Kind:** concept
- **Seats:** seed
- **Question:** In Figure D.2 some beads of the validation image appear as faint discs, not points. If the validation camera sees the beads without the aberrating layer, why are they blurred, and does that weaken it as a reference?
- **Variants:** none
- **Trigger:** Figure D.2 caption (e_validation_comparison.tex): "Some beads of the validation image appear as faint discs, probably because they lie outside the focus of the validation objective."
- **Why it bites:** Appendix D presents the validation image as showing the bead layout "with little aberration"; blurred beads in it invite the question whether it is a reliable reference, and the caption's "probably" shows the cause is not established.
- **Short answer:** Most likely defocus. The validation objective is focused on its own, and the full aperture of a 0.75 NA objective has a shallow focus, about $\lambda/(2NA^2)\approx0.5$ µm (Eq. 3.1), so a bead slightly off its focal plane spreads into a disc. A view of the light field has $N^2=49$ times that axial range (Section 3.3), so the same bead stays compact in $G$ and $I_{\mathrm{rect}}$. For counting and positions a defocused bead still marks its place at the disc center; the validation image is a reference for those, not for shape.
- **Full answer:** Focus. The validation capture of this field is named `_1kus_closest`, and the acquisition folder also holds `_far` and `_closer` captures of the same field (data root `16_6_26/validation/1to40/`), so its focus was set by eye among several positions; the chosen one is not recorded as best for all beads. Why some beads would sit off the plane is not established: the beads are dried on the slide, but some may lie in the gel above it or on a tilted slide (reasoning, not observed).

  Why the light field is not affected. $\mathrm{Range}_{z,o}=\lambda/(2NA^2)$ for the full aperture (Eq. 3.1), and a view's axial range is $N^2$ times larger (Section 3.3), about 22 µm at $N=7$ (derived). Defocus of a micrometre spreads a full-aperture image but barely changes a view.

  What it means for Appendix D. A defocused bead is dim and wide but centred where the bead is, so counts and positions remain readable; brightness and shape are not compared (Appendix D, second paragraph).
- **Evidence:**
  - overleaf/main/e_validation_comparison.tex: Figure D.2 caption; second paragraph ("a reference for the positions and the number of beads, not for their shape or brightness: it has its own filter, exposure and focus").
  - overleaf/main/03_light_field_microscope.tex: Eq. 3.1 (axial range of the conventional microscope), Section 3.3 ($N^2$ axial range of a view).
  - research-context/result-provenance/fig_validation_eyedrop_dense7.yaml (validation capture `beads_2um_dense7_eyedrop_1kus_closest.tiff`); data root `16_6_26/validation/1to40/` (also `_far` and `_closer` captures of the field).
- **Concede or defend:** Concede that the cause is inferred, not shown, and that the validation focus was set by eye. Defend that defocus changes the size, not the center, of a bead, so the reference still serves for counts and positions.
- **Traps:**
  - Do not say the validation image is aberration-free; its slide and focus are not characterized.
  - Do not say the discs are beads at another depth as a fact.
- **Follow-ups:**
  - Would a focus stack of the validation camera help? It would show whether the discs come into focus at another plane; the `_far` and `_closer` captures may already show it, and were not compared.
- **Status:** answerable
- **Tasks:** none
- **Concepts:** none
- **Text note:** none
- **Readiness:** not yet
