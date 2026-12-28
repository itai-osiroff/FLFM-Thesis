# Talk Notes

> **Status:** active
>
> **Reviewed:** 2026-12-28 (quoted wording of rows 13b, 18c, 23d and 26d after the speech pass; new row for 23b); 2026-12-28 (row of 7 and 27c: new column); 2026-12-28 (15b rows: now backup B11b); 2026-12-28 (13b rows: new title after the reordering of slide 13); 2026-12-27 (rows of 8c and 9a after the redrawing of slides 8 and 9a); 2026-12-27 (9a row: the wavefront sensor is now a closed box); 2026-12-27 (slide 29 split into 29a to 29c); 2026-12-27 (rows of slides 5, 7, 27 and 29 rechecked against the built slides; a row for the gel surface added); 2026-12-22 (re-keyed to the built deck); 2026-12-18 (validation camera rows updated for Appendix D); 2026-12-14

Simplifications in the talk that may draw fire, and backup-slide candidates, by question ID.

Slide numbers are the design ids in the footers of `supporting-material/talks/seminar/seminar.pptx` (for example 14b), not PowerPoint's slide positions; the rows follow the order of the talk, in which 18 comes after 21. Checked against `seminar-text.md` at commit `a467753`; the rows of slides 5, 7, 27 and 29 were rechecked on 2026-12-27, when those slides were built (slide 3 is now part of 29). Slides 20 and 21 were built on 2026-12-23 and are still to be checked for rows of their own.

| Slide | Simplification | Question |
| --- | --- | --- |
| 1 (Title) | The title promises speed and fidelity, while the talk shows neither a runtime nor a fidelity measure | Q-004 |
| 1 (Title) | The title says "fluorescent scenes" with no limit, while every scene shown is flat, sparse beads | Q-036 |
| 2 (The sample blurs the beads) | An unaberrated 2 µm bead is not a dot at NA 0.75, though the notes say it "should be a small dot"; the central view alone is not shown | Q-003 |
| 2 (The sample blurs the beads) | The validation image opens the talk as the clean truth ("match them one by one"), though it has its own objective, filter and focus | Q-002 |
| 2 (The sample blurs the beads) | "The difference is what the gel did to the light" leaves out the instrument's own aberrations and the other optical path of the validation camera | Q-012 |
| 4c (The sample dents the wave, differently in each place) | Two emitters get different dents, with no scale for how far apart they must be | Q-010 |
| 5b (Deconvolution needs a PSF for every region) | Space-variant deconvolution is dismissed because it needs a PSF for every region, with no method named; the grid is schematic, and the true size of a region is not known | Q-038 |
| 7 (What we want) and 27c (table) | "Aberration found from the capture itself" replaces "No PSF" (2026-12-28); the local stage still returns 49 shifts at every pixel, and slide 21c says "no deconvolution, nothing to invert" | Q-042 |
| 7 (What we want) and 27c (table) | "No active hardware" is a requirement, while the FLFM itself has a lenslet array, relays and its own camera, all of them passive | Q-007 |
| 8c (A light-field camera: many small lenses, many images) | If asked, the notes say the FLFM is used because it is simpler to build, not because the method needs it | Q-041 |
| 9a (The FLFM: N lenses across, each view at 1/N of the resolution) | Small lenses in the aperture invite "so this is Shack–Hartmann sensing", and the talk no longer makes the link itself (the sensor on slide 6 is a closed box; how it works is in an "if asked" note on 6a); the core talk has no slide on earlier work (it is backup B8) | Q-007 |
| 9a (The FLFM: N lenses across, each view at 1/N of the resolution) | "1/N of the resolution" is the optical factor for an ideal fill, against the full aperture without a sample; in the instrument the pixels set the limit (about 4 µm), and the averaged image gains no resolution over a view | Q-018, Q-025 |
| 13b (Each small lens sees nearly a straight tilt) | A piece is treated as a tilt with no condition for when its remainder can be ignored | Q-009 |
| 13b (Each small lens sees nearly a straight tilt) | The straight line drawn is a best fit, while the correlation estimator follows the brightest part of the view's PSF | Q-033 |
| 13b (Each small lens sees nearly a straight tilt) | "Look at a small enough piece of a curve, and it is nearly a straight line" gives no reason to stop at seven | Q-058 |
| 14b (Tilt the wave, and its image shifts) | The shift theorem is shown with no numbers (waves of tilt per resolution element) | Q-008 |
| 14f (Averaging the aligned views gives a dot) | Aligning the views makes them agree; the true bead positions are claimed only in an "if asked" note | Q-019 |
| B11b (backup, former 15b: Defocus shifts each view in proportion to its position) | The phase is said to grow with the square of the distance, which is paraxial; the objective has NA 0.75 | Q-055 |
| B11b (backup, former 15b: Defocus shifts each view in proportion to its position) | "The sample's dents follow no such rule", though part of any aberration is defocus and does follow it | Q-021 |
| 16 (Different emitters, different shifts) | Two emitters meet the same lenses, with no word on how an array at the pupil can see a change across the field | Q-043 |
| 20 (First, one shift per view) | The 49 global shifts are shown as one number per view, with no check that they form one wavefront | Q-022 |
| 20 (First, one shift per view) | All 49 views are averaged at equal weight, dark and clipped ones included | Q-027 |
| 21 (One shift per view is not enough) | The local warp is shown as registering both regions, with no null test that it cannot invent spots | Q-001 |
| 21 (One shift per view is not enough) | "Every pixel of every view shifts on its own", while each pixel's shift is chosen from evidence pooled over a Gaussian window σ_ℓ ≈ 23–40 µm | Q-028 |
| 18a (Our microscope: 7×7 views) | No resolution is quoted; if asked, the answer is about 4 µm as sampled, not the 2.58 µm of Section 3.6 | Q-025 |
| 18a (Our microscope: 7×7 views) | The relays are left out of the drawing, so nothing says how the array was placed at the pupil image | Q-035 |
| 18c (Three cameras see the same beads) | "Nothing in the way" (label) and "no gel or tissue is in the way and the wave stays round", with the camera called an "answer sheet": the validation camera looks through the slide with a dry objective, and its own aberration is not characterized | Q-002 |
| 23a-23c (Gel drop) | The arcs are attributed to the drop, with no capture of the same beads without gel | Q-012 |
| 23a-23c (Gel drop) | Reconstruction parameters are set per scene, and the talk does not say so | Q-005 |
| 23b (Gel drop: global alignment does most of the work) | "The same 49 shifts remove most of the blur in both", although slides 4c and 16 say that no single correction is exactly right for the whole image | Q-006 |
| 23d (One blurred patch becomes three beads) | The validation camera, the "answer sheet", shows three beads, but it was registered to the reconstruction, in this figure with an extra scale fitted to the final image | Q-064 |
| 23d (One blurred patch becomes three beads) | The title says three beads; the prepared wording is "the validation image shows three beads there" | Q-001 |
| 23e (Local refinement deepens the gap) | One chosen, self-normalized line profile stands for the quantitative evidence | Q-014 |
| 25a (First tissue slice) | The blur is put down to uneven tissue, with no word on scattering, and 25b shows a halo that stays | Q-011 |
| 25c (Local refinement matters more) | The gel-against-tissue difference rests on one drop and two slices with different settings | Q-006 |
| 25d (One blurred patch becomes two beads) | The patch is said to split into two cores after the local stage, while 25b already shows two and the dip in $G$ is 0.74 | Q-001 |
| 25d (One blurred patch becomes two beads) | The conventional curve has a small second bump, so "one hump" depends on the criterion for resolved | Q-024 |
| 26d (The two stages divide the work) | The thesis figure's cyan inset is left out: the validation image shows two beads there that the final image merges | Q-063 |
| 26d (The two stages divide the work) | "Global alignment removes what the whole field shares" is read off the images; the displacement fields are not shown | Q-006 |
| 27a, 27b (Discussion) | The drawing shows two emitters sharing a distant surface and not a near layer; in a thin-layer model the shared patch does not grow with distance. The notes rest the point on smooth against uneven instead | Q-010 |
| 27c (Discussion) | The price is given as "coarser resolution, that of a single view", without the factor or the full-aperture alternative | Q-013 |
| 27c (Discussion) | "The scenes so far are flat" is stated with no sign for the user that a scene was not flat | Q-020 |
| 29c (What's next) | Structured illumination is priced at "about nine captures"; sectioning needs three, and it already exists in an FLFM | Q-066 |
| 29b (What's next) | A 3D reconstruction corrected plane by plane is announced, while the alignment cannot tell depth from aberration | Q-020 |

| Question | Backup slide would show |
| --- | --- |
| Q-001 | Core slides 23d and 25d already show both insets at every stage beside the validation camera; B10 adds the whole field of the first tissue slice. A null test would need T-004. |
| Q-002 | The full optical path with all three cameras (existing B7, Figure C.1), marking the slide between the beads and the validation objective. |
| Q-003 | The central view and the unaligned mean next to the conventional image, G and I_rect. This needs new runs, T-001. |
| Q-004 | No thesis figure supports speed. A runtime and frame-rate line would need T-002. |
| Q-005 | The settings table of Appendix A (existing B4), one row per scene, beside the four final images. A sensitivity sweep would need T-004. |
| Q-006 | The four trio thumbnails with their settings in one table (the four-scene summary slide was dropped); displacement-field statistics would need T-007. |
| Q-007 | Earlier work on splitting the pupil (existing B8), with a line added on what a Shack–Hartmann sensor records against what a view records. |
| Q-008 | `fig:aberration-segments` (a) annotated with the waves of tilt per resolution element from the full answer (a derivative of the figure). |
| Q-010 | `fig:aberration-segments` (a, b) with the footprint on the aberrating layer drawn at two heights above the emitters (a derivative of the figure). |
| Q-011 | The line profile and the cyan inset of `fig:trio-chicken-sparse`, cropped to one bead to show the halo after the global stage; core and halo fractions would need T-006. |
| Q-012 | The full optical path (existing B7) with the tube lens, relays and the no-coverslip drop marked; the no-sample control would need T-008. |
| Q-014 | The line profiles of Fig. 5.1 and Fig. 5.3 side by side (the only two figures with profiles; core slides 23e and 25d show them one at a time); per-bead statistics would need T-006. |
| Q-016 | A capture where the local stage did not help: T-012 produces it. |
| Q-018 | The aperture split and its factors of N (existing B1), with the frequency support of one view inside that of the full pupil added. |
| Q-020 | `fig:axial-parallax` (existing B1), showing that depth shifts the views by an amount proportional to the view's position. |
| Q-021 | `fig:reconstruction-sequence` (Appendix A) beside a map of the 7×7 global shifts of one scene, a new plot from run data (T-013), not a derivative of the figure; the mode fit would also need T-013. |
| Q-022 | The same map of 49 global shifts, a new plot from run data (T-013), to see whether they form one smooth field; the curl check would also need T-013. |
| Q-025 | The design table (existing B3) with the as-built numbers, and the field-and-sampling slide (existing B2), which shows alpha but would need the 4 µm bound added; a measured resolution would need T-006. |
| Q-027 | `fig:raw-capture` (a), showing the dark corner views and dimmer edge views (a derivative of the figure; core slide 9b shows a raw frame of the gel). |
| Q-028 | The local score and settings (existing B4) with the Gaussian window drawn to scale on the inset of `fig:trio-eyedrop-dense6`. |
| Q-034 | The design table (existing B3) with the view pitch of 400 pixels against the 411 computed from the design; the check would need T-008. |
| Q-036 | `fig:trio-chicken-dense` full size, the scene with the bright cluster. The deck has no such backup (B5 is now the second gel field only). |
| Q-063 | Figure D.4 (`fig:validation-chicken-dense`) with its cyan inset enlarged. The deck has no such backup. |
| Q-064 | Figure D.1 (`fig:validation-eyedrop-dense6`) with the registration written beside it: one scale, one rotation, one shift for the whole field. |
| Q-066 | A three-row table, new: Zhai et al. 2022, Hinsdale et al. 2015 and this proposal, with captures per section, what is sectioned, and whether a sample aberration is corrected. |

The other 26 tier-A and tier-B questions need no backup slide.
