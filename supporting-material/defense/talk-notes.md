# Talk Notes

> **Status:** active
>
> **Reviewed:** 2026-12-18 (validation camera rows updated for Appendix D); 2026-12-14

Simplifications in the talk that may draw fire, and backup-slide candidates, by question ID.

| Slide | Simplification | Question |
| --- | --- | --- |
| 1 (Title) | The title promises speed and fidelity, while the talk shows neither a runtime nor a fidelity measure | Q-004 |
| 2 (These 2 µm beads should look like dots) | An unaberrated 2 µm bead is not a dot at NA 0.75; the conventional baseline is downsampled and registered, and the central view alone is not shown | Q-003 |
| 4 (The sample bends the light, differently in each place) | Fig. 4.1 draws the distortion carried unchanged to the pupil, with no scale for how far a patch extends | Q-010 |
| 7 (What we want: no PSF, no corrector) | "No PSF" is stated while the local stage returns 49 shifts at every pixel | Q-042 |
| 8 (A light-field microscope records where light lands) | The FLFM is called simpler to build, not necessary for the method | Q-041 |
| 11 (Each view is a small microscope) | The loss is stated as N times coarser resolution, with no optical transfer function comparison against the full pupil | Q-018 |
| 13 (Follow one emitter to the lenslets) | The mean slope of a segment is used, while the correlation estimator follows the brightest part of the view's PSF | Q-033 |
| 14 (A tilt is a shift) | The shift theorem is shown with no numbers (waves of tilt per resolution element) | Q-008 |
| 14 (A tilt is a shift) | Aligning the views makes them agree; the true bead positions are not claimed | Q-019 |
| 15 (Defocus is the special case) | A segment is treated as a tilt with no condition for when its remainder can be ignored | Q-009 |
| 17 (The idea is known; what the single exposure adds) | The contribution is separated from scene-based Shack-Hartmann sensing and solar adaptive optics in one line | Q-007 |
| 18 (Our microscope: 7×7 views) | A lateral resolution of 2.58 µm is quoted, while Appendix B.1 bounds the sampled view at about 4 µm | Q-025 |
| 19 (A conventional camera on the same path) | The setup is shown with no coverslip and the dry objective's own aberration left out | Q-012 |
| 19 (A conventional camera on the same path) | The validation camera is not mentioned on this slide, though Section 5.1 names it and Appendix D shows its images beside every Chapter 5 figure (since 2026-12-17) | Q-002 |
| 20 (Global, then local) | The 49 global shifts are shown as one number per view, with no check that they form one wavefront | Q-022 |
| 20 (Global, then local) | All 49 views are averaged at equal weight, dark and clipped ones included | Q-027 |
| 21-22 (One shift per view is not enough) | The local warp is shown as registering both regions, with no null test that it cannot invent spots | Q-001 |
| 23 (Under gel, global alignment does most of the work) | The arcs are attributed to the drop, with no capture of the same beads without gel | Q-012 |
| 23 (Under gel, global alignment does most of the work) | Reconstruction parameters are set per scene by eye | Q-005 |
| 24 (Local refinement deepens the gap) | One chosen, self-normalized line profile stands for the quantitative evidence | Q-014 |
| 25 (In tissue, local refinement matters more) | The halo around each bead is not separated from scattering | Q-011 |
| 26 (Four scenes, one pattern) | The gel-against-tissue difference rests on one drop and two slices with different settings | Q-006 |
| 27 (How much of the aberration the field shares) | "Pixel by pixel" is said while each pixel's shift is chosen from evidence pooled over a Gaussian window σ_ℓ ≈ 23–40 µm | Q-028 |
| 28 (Back to the table) | The requirements table leaves out resolution, the price being N times coarser | Q-013 |
| 28 (Back to the table) | "Flat scenes only" is stated with no sign for the user that a scene was not flat | Q-020 |

| Question | Backup slide would show |
| --- | --- |
| Q-001 | The orange inset of `fig:trio-eyedrop-dense6` and the cyan inset of `fig:trio-chicken-sparse` cropped at full size, the conventional image, G and I_rect side by side: crops of Figures 5.1 and 5.3 (B5 shows other figures, `fig:trio-eyedrop-dense7` and `fig:trio-chicken-dense`, so it does not cover these insets). A null test would need T-004. |
| Q-002 | The full optical path with both cameras (existing B7), marking where the validation camera sits, then one Appendix D figure (D.1: the three orange-inset beads). |
| Q-003 | The central view and the unaligned mean next to the conventional image, G and I_rect. This needs new runs, T-001. |
| Q-004 | No thesis figure supports speed. A runtime and frame-rate line would need T-002. |
| Q-005 | The settings table of Appendix A (existing B4), one row per scene, beside the four final images. A sensitivity sweep would need T-004. |
| Q-006 | The four trio thumbnails of slide 26 with their settings in one table; displacement-field statistics would need T-007. |
| Q-008 | `fig:aberration-segments` (a) annotated with the waves of tilt per resolution element from the full answer (a derivative of the figure). |
| Q-010 | `fig:aberration-segments` (a, b) with the footprint on the aberrating layer drawn at two heights above the emitters (a derivative of the figure). |
| Q-011 | The line profile and the cyan inset of `fig:trio-chicken-sparse`, cropped to one bead to show the halo after the global stage; core and halo fractions would need T-006. |
| Q-012 | The full optical path (existing B7) with the tube lens, relays and the no-coverslip drop marked; the no-sample control would need T-008. |
| Q-014 | The line profiles of Fig. 5.1 and Fig. 5.3 side by side (the only two figures with profiles; derivatives of the figures); per-bead statistics would need T-006. |
| Q-016 | A capture where the local stage did not help: T-012 produces it. |
| Q-020 | `fig:axial-parallax` (the slide 12 figure), showing that depth shifts the views by an amount proportional to the view's position. |
| Q-021 | `fig:reconstruction-sequence` (Appendix A) beside a map of the 7×7 global shifts of one scene, a new plot from run data (T-013), not a derivative of the figure; the mode fit would also need T-013. |
| Q-022 | The same map of 49 global shifts, a new plot from run data (T-013), to see whether they form one smooth field; the curl check would also need T-013. |
| Q-025 | The design table (existing B3) with the as-built numbers, and the field-and-sampling slide (existing B2), which shows alpha but would need the 4 µm bound added; a measured resolution would need T-006. |
| Q-027 | `fig:raw-capture` (a), showing the dark corner views and dimmer edge views (a derivative of the figure). |
| Q-028 | The local score and settings (existing B4) with the Gaussian window drawn to scale on the inset of `fig:trio-eyedrop-dense6`. |
| Q-034 | The design table (existing B3) with the view pitch of 400 pixels against the 411 computed from the design; the check would need T-008. |
| Q-036 | `fig:trio-chicken-dense` full size (existing B5), the densest scene shown. |

The other 28 tier-A and tier-B questions need no backup slide.
