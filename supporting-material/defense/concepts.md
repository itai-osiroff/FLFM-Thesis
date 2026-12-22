# Hard Concepts

> **Status:** active
>
> **Reviewed:** 2026-12-22 (C-002 lists Q-066; C-007 whiteboard: Figure 4.1 has two emitters); 2026-12-18 (C-011 lists Q-063); 2026-12-14

Concept entries; the format is in `README.md`. Each entry is meant for the whiteboard: what to draw first, the derivation tied to the thesis numbering, the usual misreadings, and two or three questions to test yourself. Equation names are the thesis `\label` names (for example `eq:axial-lf`, Eq. 3.5); the equations of Chapter 4 and Appendix A have no labels and are cited by number (Eq. 4.1 to 4.3, Eq. A.1 to A.6). Numbers come from the thesis at commit `8959915` or are derived here from its numbers; derived values are marked "derived". The entries are ordered optics first (C-001 to C-009), then the design (C-010, C-011), then the reconstruction (C-012 to C-014).

### C-001: Pupil and image planes, and their conjugates

- **One sentence:** In the FLFM a position in the back pupil, and on the lenslet array that sits in its image, stands for the direction of a ray leaving the specimen, while a position in an image plane (native image, lenslet focal plane, sensor) stands for a position in the specimen; because the array sits in a pupil plane, each lenslet selects a range of directions and forms a whole image of the field.
- **Whiteboard:** Draw the optical axis and the chain of Figure 3.3 from left to right first: specimen, objective, back pupil, tube lens, native image plane (with the 2-inch stop), Fourier lens, lenslet array, lenslet focal plane, camera relay, sensor. Then mark the two families in two colours: image planes (specimen, native image, lenslet focal plane, sensor) and pupil planes (back pupil, array). Then draw one on-axis emitter: a cone in object space, a parallel beam at the pupil, one spot behind every lenslet. Then one off-axis emitter: the same footprint on the pupil, but a tilted beam, so its spot moves in every view. Finish with the LFM for contrast: the array at the native image plane, and a view assembled from one pixel behind each microlens.
- **Derivation:**
  - Angle to position: an objective obeying the sine condition sends a ray that leaves the focal plane at angle $\theta$ to the back-pupil height $u=f_{obj}\sin\theta$, which is why $D_{pupil}=2NA\,f_{obj}$ (Section 3.4; 7.5 mm for our objective, Appendix C.1). Position in the specimen becomes the direction of the beam at the pupil.
  - The pupil relay images the back pupil onto the array: $D_{proj}=2NA\,f_{FL}/M$ (`eq:d-proj`, Eq. 3.8) $=2\cdot0.75\cdot750/50=22.5$ mm, a magnification $f_{FL}/f_{TL}=3$ of the 7.5 mm pupil (Figure 3.3 caption).
  - A lenslet of pitch $d_{MLA}$ therefore passes the directions $\sin\theta$ within a band $2NA_{view}$ wide, $NA_{view}=M\,d_{MLA}/(2f_{FL})=0.1$ (`eq:app-lateral-focal`, Eq. B.4), and images the whole field onto its focal plane; the camera relay maps that plane to the sensor, $M_T=M\,f_{MLA}M_{cam}/f_{FL}\approx1.38$ (`eq:app-sampling-def`, Eq. B.1).
  - What this implies for aberrations: a phase in a plane conjugate to the pupil is the same for every field point; the sample lies next to the object plane, so its phase differs from one field point to the next (C-007). Every element before the array (sample, objective, tube lens, Fourier lens, filters) enters each field point's light as a pupil phase, which the shift model can follow; the lenslets and the camera relay act after the segmentation, inside each view, so a shift cannot undo them (they blur or distort each view by a fixed amount).
  - LFM against FLFM: in the LFM each microlens is one spatial sample and the pixels behind it are directions, so a view takes one pixel under each microlens, its sampling is the microlens pitch, and the sampling becomes uneven and redundant near the native image plane (Guo note, p. 25574). In the FLFM each view is an image sampled by the camera pixels (Section 3.2). The thesis gives simplicity as its reason for the FLFM (Chapter 1).
  - Relay errors and their signatures (reasoning, none measured): if the array is not at the pupil image, a lenslet sees a different part of the pupil for different field points; if the native image is not at the front focal plane of the Fourier lens, the beam at the array is not collimated and the views are defocused. The lens spacings were set by alignment and not recorded (Appendix C.1).
- **Misconceptions:**
  - "A pupil-plane array cannot see the field." Every field point fills the whole pupil; its field position is carried by the direction of its beam, which each lenslet turns back into a position in its view.
  - "The views are cut out of one image." In the FLFM each lenslet forms a full image; nothing is resorted. Resorting pixels is the LFM.
  - "Everything before the array acts like a pupil aberration and is therefore the same across the field." Only a phase conjugate to the pupil is; the sample is near the object plane.
  - "The method needs the FLFM." The thesis claims only that the FLFM is simpler to build (Chapter 1); do not claim more without an argument.
  - Pupil-plane placement is not unique to Guo et al.: Cong et al. 2017 placed a lenslet array at a plane conjugate to the rear pupil (Cong note, p. 3); the thesis cites Guo for the FLFM.
- **Check yourself:**
  - In Figure 3.3, which planes are images of the specimen and which are images of the pupil, and which of them did you check on the bench?
  - Why does each lenslet image the whole field, and where does the field position of an emitter go?
  - Which elements of your instrument act before the segmentation and which after it, and what does each do to a view?
- **Questions:** Q-012, Q-035, Q-041, Q-043, Q-045, Q-061
- **Readiness:** not yet

### C-002: Incoherent summation of emitters

- **One sentence:** Fluorescent emitters radiate independently, so an image, and each view, is the sum of the intensity images of the individual emitters, each weighted by its brightness and placed at its own, possibly shifted, position.
- **Whiteboard:** Draw two emitters and their two point images side by side, then their sum: intensities add, with no fringes. Then the same scene in one view, with each emitter's spot shifted by its own amount, so the view is warped rather than translated. Finally, one emitter seen through two segments: write $|h_1|^2+|h_2|^2$ (what the views record) next to $|h_1+h_2|^2$ (what the full pupil forms).
- **Derivation:**
  - An incoherent imaging system is linear in intensity (Goodman §7.1.3, Goodman note; Chapter 1): $I(\mathbf x)=\sum_k a_k\,|h(\mathbf x-\mathbf x_k)|^2$, with $a_k\ge0$ the brightness of emitter $k$ and $h$ the amplitude PSF. In wide-field fluorescence $a_k$ is set by the excitation intensity at $\mathbf x_k$ and the dye content; the excitation changes the weights, not the detection PSF.
  - One view: $V_{ij}(\mathbf x)=\sum_k a_k\,|h_{ij}(\mathbf x-\mathbf x_k-\mathbf s_{ij}(\mathbf x_k))|^2$, where $\mathbf s_{ij}(\mathbf x_k)$ is the shift that emitter $k$ gets in view $(i,j)$ (Section 4.1 states the sum and cites Guo). When $\mathbf s_{ij}$ depends on $\mathbf x_k$, the view is a warped copy of the scene; that displacement field is what the local stage estimates (Eq. 4.2).
  - Views against the full pupil: with amplitude PSFs $h_{ij}$ of the $N^2$ segments, the full-pupil intensity PSF is $|\sum h_{ij}|^2=\sum|h_{ij}|^2+\sum_{(ij)\ne(kl)}h_{ij}h_{kl}^*$. The views together record only the first sum; the cross terms, the interference between segments, carry the spatial frequencies the views lack (C-005).
  - Aligned and averaged: if every shift is undone, $\frac1{N^2}\sum_{ij}V_{ij}=\sum_k a_k\,\frac1{N^2}\sum_{ij}|h_{ij}(\mathbf x-\mathbf x_k)|^2$, an image with the mean view PSF that uses the light of all $N^2$ segments, about 42 pupil-segment areas inside the grid (Q-003).
- **Misconceptions:**
  - "49 displacement vectors per pixel are a PSF." They say where each view's copy lands, not the shape of $h_{ij}$; the method models, measures and inverts no PSF (Section 6.2). Concede that the displacement fields amount to a tilt-only aberration model; what is not done is modelling the view PSF or inverting anything.
  - "The sum of the view PSFs is the full-pupil PSF." It lacks the cross terms.
  - "An aberrated excitation blurs a wide-field image." It changes the brightness $a_k$ of each bead, not the detection PSF. It still matters: a speckled excitation changes which beads pass a threshold set relative to each view's maximum (Appendix A.1), and it can differ between two captures taken one after the other (Appendix C.1). The contrast with confocal and two-photon microscopy, where the excitation focus is part of the PSF, is standard but is not in the repository notes; read it before using it.
  - Scattered light is not separated from aberration in the thesis (Section 5.3 reports the halo around the cores). Light scattered in many directions reaches every segment and adds a diffuse halo to every view, which one shift per emitter does not concentrate (reasoning, not tested).
- **Check yourself:**
  - Write one view of three emitters that each meet a different aberration. Why is it not a translated copy of the scene?
  - Why does a speckled excitation change bead brightness but not bead shape in a wide-field image?
  - Which terms of the full-pupil PSF does the FLFM never record?
- **Questions:** Q-011, Q-042, Q-059, Q-066
- **Readiness:** not yet

### C-003: A tilt over one pupil segment shifts the whole view

- **One sentence:** The back pupil holds the Fourier transform of the in-focus field, so by the Fourier shift theorem a linear phase ramp over one segment translates that segment's image, and one wave of tilt across a segment moves the view by one $\Delta x_{LF}$.
- **Whiteboard:** Draw the objective with the specimen in its front focal plane and the back pupil one focal length behind it; mark one segment of width $d$. Write the shift theorem. Draw a tilted wavefront over the segment and mark its slope. Write $\Delta x=f_{obj}\,dW/du$. Then the numbers: one wave over $d$ moves the view by $\Delta x_{LF}$; $N$ waves over the full pupil move the conventional image by the same distance. Last, convert the (16, 32) px shift of Figure 4.2.
- **Derivation:**
  - Shift theorem: if $g(x)\leftrightarrow G(f)$, then $g(x-a)\leftrightarrow G(f)\,e^{-i2\pi fa}$. An emitter at $x_0$ in the front focal plane reaches the back pupil as a plane wave $e^{-i2\pi x_0u/(\lambda f_{obj})}$, a linear phase in the pupil coordinate $u$ at spatial frequency $f=u/(\lambda f_{obj})$ (Section 4.1, "a plane wave, with a linearly varying phase"). The Fourier-transforming property of a lens is standard: with the object in the front focal plane, the field in the back focal plane is an exact Fourier transform (Goodman §6.2.2, Eq. 6-24, p. 165, in the local 2017 PDF under `literature/`, as cited in Q-008).
  - Over segment $k$, approximate the wavefront (in length units) by $W(u)\approx W_k+g_k\,(u-u_k)$, with $g_k$ the mean slope (Section 4.1; Figure 4.1). The extra phase $2\pi g_ku/\lambda$ has the form of an emitter moved by $\Delta x=-f_{obj}\,g_k$, so $|\Delta x|=f_{obj}|g_k|$. Every emitter whose light meets the same ramp moves by the same $\Delta x$: the whole view shifts. Chapter 4 cites Ji et al. 2010, who measure each segment's tilt from the shift of the image formed through it (Ji note, p. 2).
  - In units of the view's resolution: $\Delta x_{LF}=\lambda/(2NA_{view})$ (`eq:lateral-lf`, Eq. 3.3) and $NA_{view}=d/(2f_{obj})$ for a segment of width $d$ in the back pupil, so $\Delta x_{LF}=\lambda f_{obj}/d$. A tilt of $m$ waves across the segment has $g=m\lambda/d$, so $\Delta x=m\,\lambda f_{obj}/d=m\,\Delta x_{LF}$. One wave across a segment moves the view by one $\Delta x_{LF}$.
  - Full pupil: $\Delta x_o=\lambda f_{obj}/D_{pupil}$, so one wave across the pupil moves the conventional image by $\Delta x_o$, and moving it by $\Delta x_{LF}=N\Delta x_o$ takes $N$ waves across the pupil: the same slope as one wave per segment.
  - Our instrument: segment width in the back pupil $7.5/7.5=1.0$ mm (7.5 lenslets across the 7.5 mm pupil, Appendix B.2), so $\Delta x_{LF}=0.515~\mu\text{m}\times5~\text{mm}/1.0~\text{mm}\approx2.58~\mu$m, as in `tab:app-ideal-fill` (derived). One camera pixel, $p\approx1.99~\mu$m $=\Delta x_{LF}/\alpha$, is $1/\alpha\approx0.77$ waves of tilt across a segment, so integer-pixel shifts measure the tilt in steps of about 0.77 waves (derived).
  - Figure 4.2: $(16,32)$ px $\times1.99~\mu$m $\approx(31.8,63.7)~\mu$m, about 71 µm in all, or about 12 and 25 waves of tilt across the segment of view (2,2) (derived). But the shift is measured on the 400 px extraction grid (Appendix C.5), while the design predicts views $3~\text{mm}\times0.375/2.74~\mu\text{m}\approx411$ px apart (Appendix C.1; Q-034). View (2,2) lies two cells from the centre, so its content would sit about $2\times10.6\approx21$ px off its cell along each axis, outward, which the global shift must undo with positive row and column components under the convention of Appendix A.1 (content moves by $+d$). The measured shift has both components positive; against about $(21,21)$ px predicted, it leaves a residual of about $(-5,+11)$ px (derived; Q-021). This is an inference from design values, not a measurement; the shift also contains any defocus (C-008). Do not present 12 and 25 waves as sample aberration.
- **Misconceptions:**
  - "A tilt blurs the view." A pure ramp only moves it; the phase left after removing the ramp blurs it (C-004).
  - "The ramp is the tilt of the whole wavefront." It is the mean slope over one segment; each segment has its own, so the views shift by different amounts.
  - "The shift theorem needs a point source." It moves every emitter whose light meets the same ramp; where emitters meet different ramps, the view is warped instead (C-007).
  - "This is the Shack–Hartmann formula." Chapter 4 grounds the step in Ji et al. 2010; the Shack–Hartmann comparison is Chapter 1's analogy, and Platt and Shack give no formula (Platt note). The relation $\Delta x=f_{obj}\,dW/du$ is derived here from the shift theorem.
- **Check yourself:**
  - How many waves of tilt across one segment move a view by one camera pixel?
  - Why do $N$ waves across the full pupil and one wave across a segment move an image by the same distance?
  - Which part of the (16, 32) px shift could come from the extraction grid, and how would you test it?
- **Questions:** Q-008, Q-009, Q-033
- **Readiness:** not yet

### C-004: What a shift leaves: the phase within a segment

- **One sentence:** Removing each segment's mean tilt leaves the curvature of the wavefront within the segment, which for defocus is exactly the view's own defocus, $W_{20}/N^2$, so the shift model holds while every view stays within its own axial range, and under spherical aberration it fails first in the outer segments.
- **Whiteboard:** Draw a curved wavefront across the pupil and divide it into segments. In one outer segment draw the chord with the mean slope and shade what lies between curve and chord. Write the Taylor expansion about the segment centre. Then work defocus, then spherical aberration, then the criterion.
- **Derivation:**
  - Normalized pupil coordinate $\rho$ (edge at 1); segment $k$ centred at $\rho_k$ with half-width $1/N$ (ideal fill). With $\rho=\rho_k+t$, $|t|\le1/N$: $W=W(\rho_k)+W'(\rho_k)\,t+\tfrac12W''(\rho_k)\,t^2+\tfrac16W'''(\rho_k)\,t^3+\dots$ The constant does nothing to an intensity image, the linear term is the view's shift (C-003), and the rest is what Section 4.1 calls "the phase variation within each segment".
  - Defocus, $W=W_{20}\rho^2$: the slope $2W_{20}\rho_k$ grows with the segment's distance from the centre, the parallax of Section 3.3 and the refocusing of Section 4.1. The residual $W_{20}t^2$ is the same in every segment and reaches $W_{20}/N^2$ at the segment edge. That is the view's own defocus: a defocus $\Delta z$ gives $W_{20}\approx\Delta z\,NA^2/2$ across the full pupil and $\Delta z\,NA_{view}^2/2=W_{20}/N^2$ across one view (paraxial form of the defocus path difference $\Delta z(1-\cos\theta)$). A view $N$ times narrower tolerates $N^2$ times more defocus, which is `eq:dof-lf` (Eq. 3.4; C-006).
  - A criterion from the thesis's own convention (`eq:conventional`, Eq. 3.1): the axial range is the defocus at which the geometric blur equals the diffraction limit, one side $|\Delta z|=\lambda/(4NA^2)$, which is $W_{20}=\lambda/8$ at the pupil edge. Applied to a view, the residual is harmless while $W_{20}/N^2\le\lambda/8$, that is $W_{20}\le N^2\lambda/8\approx6$ waves for $N=7$ (derived). The Maréchal bound of $\lambda/14$ RMS (Furieri note) gives the same order: the RMS of $W_{20}(t_x^2+t_y^2)$ over a square segment is $\sqrt{8/45}\,W_{20}/N^2\approx0.42\,W_{20}/N^2$, so $W_{20}\lesssim8$ waves (derived). With the instrument's 7.5 lenslets across, replace $N^2=49$ by about 56.
  - Spherical aberration, $W=W_{40}\rho^4$: the tilt term is $4W_{40}\rho_k^3t$; the residual is led by $6W_{40}\rho_k^2t^2$, a local defocus that grows with $\rho_k^2$, plus $4W_{40}\rho_kt^3$, an odd, coma-like term. At the outermost whole segment, $\rho_k=6/7$, the local defocus reaches $6\rho_k^2W_{40}/N^2\approx0.09\,W_{40}$ at the segment edge, and the $\lambda/8$ criterion gives $W_{40}\lesssim1.4$ waves along the radius (derived, paraxial). The partial edge views reach $\rho\approx1$ and fail first.
  - Which tilt is removed: the model removes the mean slope (Section 4.1; Figure 4.1 caption), the tilt a centroid follows. The odd residual skews the view's point image, so the cross-correlation peak (Eq. 4.1, Eq. A.1) can follow the image's peak instead of its centroid. The two differ by an amount set by the odd residual; the thesis neither names nor measures the difference.
  - When it fails: the views differ in shape, not only in position, and no alignment makes them agree (Section 6.2, citing Chung et al. 2019).
  - Where the samples sit: not measured. The global shifts measure only the tilt part; the thesis has no estimate of the residual. Concede it.
- **Misconceptions:**
  - "Smaller segments are always better." The residual shrinks as $1/N^2$, but every view coarsens by $N$ (Section 4.1; Section 3.6).
  - "Shifting corrects defocus completely." It removes the tilt part; the $W_{20}/N^2$ part stays as each view's own defocus and is small only because the views have a large axial range.
  - "The stages measure the aberration." They measure one tilt per view (globally) or per pixel (locally); the residual is invisible to both.
- **Check yourself:**
  - Expand defocus over one segment: which term is the shift, which is left, and why is the leftover the same in every view?
  - At what defocus, in waves at the pupil edge, does a view of the $N=7$ design leave its axial range?
  - Why do the outer views fail first under spherical aberration, and which residual term moves a correlation peak away from the centroid?
- **Questions:** Q-009, Q-033, Q-045, Q-058
- **Readiness:** not yet

### C-005: A view as a small-aperture microscope, and what averaging cannot recover

- **One sentence:** Each lenslet passes a strip $1/N$ of the pupil wide, so each view is a conventional microscope of aperture $NA_{view}=NA/N$ whose incoherent transfer function stops at $2NA_{view}/\lambda$; averaging aligned views adds light, not spatial frequencies, because the frequencies up to $2NA/\lambda$ come from interference between segments, which the FLFM never forms.
- **Whiteboard:** Draw the square pupil of width $D$ and one segment of width $D/N$. Underneath, in one dimension, draw the incoherent OTF of the full pupil, a triangle out to $2NA/\lambda$, and of one segment, a triangle out to $2NA_{view}/\lambda$. Then the OTF of the average of $N^2$ aligned views: the same small triangle. Shade the band between the two cut-offs. Then write the resolution relations.
- **Derivation:**
  - A view is a conventional microscope at $NA_{view}$ (Section 3.3, citing Guo): $\Delta x_{LF}=\lambda/(2NA_{view})=N\lambda/(2NA)=N\,\Delta x_o$ (`eq:lateral-lf`, Eq. 3.3); the same result through the lenslet in `eq:app-lateral-focal` (Eq. B.4). The criterion $\lambda/(2NA)$ is Goodman's for a square pupil: his Eq. 7-50 gives $1.22\,\lambda/(2NA)$ for a circular pupil, and a square pupil replaces 1.22 by unity (pp. 217–218, checked 2026-11-25, `planning/writing-log.md`).
  - The incoherent OTF is the normalized autocorrelation of the pupil (standard; not in the repository notes). Its support ends at the pupil width over $\lambda f_{obj}$: $2NA/\lambda$ for the full pupil, $2NA_{view}/\lambda=1/\Delta x_{LF}$ for a segment.
  - Split the pupil into segments, $P=\sum_kP_k$. Then $P\star P=\sum_kP_k\star P_k+\sum_{k\ne l}P_k\star P_l$. The first sum, all centred at zero frequency with cut-off $2NA_{view}/\lambda$, is what the views record. The cross terms are centred at the separations between segments and fill the band out to $2NA/\lambda$; they need light from two segments to interfere on one detector, and each lenslet images only its own segment (C-002).
  - So the average of perfectly aligned views has the OTF of one view: "averaging recovers no lost spatial frequencies" (Section 6.2). What averaging buys is the light of all $N^2$ segments in one image, about 42 pupil-segment areas inside the grid (Q-003), so less noise at the view's resolution.
  - Piston: a constant phase on one segment leaves that segment's intensity image unchanged, so view shifts can never measure it. Restoring the cross terms would need the relative phase of the segments and a way to combine them, which the thesis does not attempt.
  - Numbers: $\Delta x_o=0.515/(2\cdot0.75)\approx0.34~\mu$m (derived); $\Delta x_{LF}=2.58~\mu$m for the instrument and $2.40~\mu$m for the ideal fill (`tab:app-ideal-fill`); the pixels limit a view to about 4 µm (C-011; E-001).
  - Round pupil, square lenslets: whole views have square apertures; the views at the edge of the grid are cut by the round pupil image (Figure 3.4: corner views dark, edge views dimmer), so their apertures are smaller and not square and their point images wider and anisotropic (reasoning). The thesis uses the square criterion to match the square lenslets (Section 3.1); for the round objective pupil the same criterion is 1.22 times larger.
- **Misconceptions:**
  - "Averaging $N^2$ views gains resolution." It gains light, not bandwidth.
  - "Sub-pixel registration of the views recovers the full NA." At best it undoes pixel aliasing, toward the optical $\Delta x_{LF}$ (C-011); nothing recovers frequencies beyond $2NA_{view}/\lambda$.
  - "The FLFM is only a microscope stopped down to NA 0.1." Each view has that OTF, but the FLFM records all $N^2$ views at once and aligns them before adding. Whether that beats the central view alone, or an iris closed to $NA_{view}$, is not shown in the thesis; concede it.
- **Check yourself:**
  - Draw the OTF of the full pupil and of the average of the aligned views. Which band is missing, and why can no alignment restore it?
  - Can view shifts ever tell you the piston of one segment?
  - What does the FLFM gain over an iris closed to $NA_{view}$, and what not?
- **Questions:** Q-003, Q-013, Q-017, Q-018, Q-042, Q-054
- **Readiness:** not yet

### C-006: Why the axial range grows by $N^2$ but the axial resolution only by $N$

- **One sentence:** Axial range scales as $\lambda/NA^2$ and lateral resolution as $\lambda/NA$, so narrowing the aperture by $N$ deepens each view's focus by $N^2$ but coarsens it by only $N$; axial resolution comes not from a view's own blur but from parallax across the full pupil, which gives $\Delta z_{LF}=N\Delta z_o$, so one capture holds about $N$ separable planes.
- **Whiteboard:** Start with a conventional microscope: a cone of light, the geometric blur $2|z|NA$ growing with defocus, and the point where it equals the spot $\lambda/(2NA)$: that is the axial range. Narrow the cone by $N$: the spot grows $N$ times, the blur grows $N$ times more slowly, so the range grows $N^2$ times. Then draw Figure 3.2: two emitters on the axis, the central view sees them together, the outermost view sees them $\Delta z\tan\theta_{max}$ apart, and they are resolved when that reaches $\Delta x_{LF}$. End with the ratio of range to resolution, $N$.
- **Derivation:**
  - Conventional (`eq:conventional`, Eq. 3.1): $\Delta x_o=\lambda/(2NA)$ and $\Delta z_o=\mathrm{Range}_{z,o}=\lambda/(2NA^2)$, from blur equal to the diffraction limit on both sides of focus (Goodman §8.1.1–8.1.2, checked 2026-11-25, `planning/writing-log.md`). The blur $2|z|NA$ equals $\lambda/(2NA)$ at $|z|=\lambda/(4NA^2)$; Appendix B.3 does the same with $NA_{view}$.
  - With $NA_{view}=NA/N$: $\Delta x_{LF}=N\Delta x_o$ (`eq:lateral-lf`, Eq. 3.3) and $\mathrm{Range}_{z,LF}=N^2\mathrm{Range}_{z,o}$ (`eq:dof-lf`, Eq. 3.4): 0.46 µm to 22.4 µm for the ideal fill, 25.8 µm for the instrument (`tab:app-ideal-fill`).
  - Parallax (`eq:axial-lf`, Eq. 3.5): a view at angle $\theta$ sees an emitter $\Delta z$ out of focus displaced by $\Delta z\tan\theta$ (Section 3.3, citing Cong et al. 2017, p. 14). Resolved when the outermost displacement reaches $\Delta x_{LF}$: $\Delta z_{LF}=\Delta x_{LF}/\tan\theta_{max}\approx\Delta x_{LF}/NA=N\lambda/(2NA^2)=N\Delta z_o$; 3.20 µm ideal, 3.43 µm instrument. The baseline is the full aperture (the outermost views); the yardstick is the coarse view. Only one factor $N$ survives.
  - Planes: $\mathrm{Range}_{z,LF}/\Delta z_{LF}=N$ (Section 3.3: 22.4 µm over 3.2 µm); 7.5 for the instrument, $NA/NA_{view}$ (Appendix B.2; 25.8/3.43).
  - Caveats, all in Appendix B: the paraxial step is conservative, since $\tan\theta_{max}\approx1.13$ exceeds $\sin\theta_{max}=0.75$ by about half; without it the pupil-edge form gives 2.12 µm, and the central ray of the outermost view gives 3.74 µm paraxially and 2.86 µm without the step (`eq:app-axial-dmax`, Eq. B.6). The pixel term raises the range to about 46 µm (`eq:app-dof-pixel`, Eq. B.7). Undersampling worsens the axial resolution by $2/\alpha\approx1.55$ (Appendix B.1), to about 5.3 µm (derived). Cross-talk allows about 1.4 mm, 0.45 mm at the field edge, and does not bind (`eq:app-dof-crosstalk`, Eq. B.8).
  - Beyond paraxial (Q-055): the defocus path difference $W=\Delta z(1-\cos\theta)$ has slope $dW/d(\sin\theta)=\Delta z\tan\theta$, which with C-003 ($\Delta x=f_{obj}\,dW/du$, $u=f_{obj}\sin\theta$) is exactly the parallax $\Delta z\tan\theta$: view shifts grow as $\tan\theta$, not linearly with the view's position. Its curvature is $\Delta z/\cos^3\theta$, so an outer view sees more defocus across its own segment, and its own axial range shrinks by about $\cos^3\theta$: about 0.5 at the centre of the outermost whole view ($\sin\theta=0.6$) and about 0.3 at the pupil edge (derived).
  - Axial magnification (Q-056): Eq. B.6 and Eq. B.8 use $M^2$, which is paraxial; Appendix B states that every relation is paraxial unless noted. The main-text $\Delta z_{LF}$ (Eq. 3.5) uses object-space angles and does not use $M^2$. That an aplanatic objective cannot also hold a constant axial magnification (the Herschel condition) is standard optics, not in the repository notes; check a textbook before stating it.
- **Misconceptions:**
  - "In the FLFM, axial range and axial resolution are one quantity." They separate: range grows by $N^2$, resolution by $N$ (Section 3.3).
  - "So one capture has $N^2$ planes." Range over resolution is $N$.
  - "Axial resolution comes from each view's defocus blur." It comes from parallax between views.
  - The results never use the axial resolution: the scenes are 2D and assumed flat within about $\Delta z_{LF}$ (Section 4.1). It matters for that assumption and for the 3D outlook (Section 6.3).
- **Check yourself:**
  - Derive $\mathrm{Range}\propto\lambda/NA^2$ from "blur equals spot" in two lines.
  - Why is the axial resolution $N\Delta z_o$ and not $N^2\Delta z_o$?
  - What does the flat-scene assumption of Section 4.1 require of your scenes, in micrometres, and how does undersampling change it?
- **Questions:** Q-015, Q-020, Q-055, Q-056, Q-062
- **Readiness:** not yet

### C-007: Field-varying aberration through a pupil array, and the isoplanatic patch

- **One sentence:** Every field point fills the whole pupil but carries its own pupil phase, so a view is not shifted rigidly but warped: each emitter moves by the mean slope of its own wavefront over the segment, and the patch over which this shift stays the same is set by the aberrating structure.
- **Whiteboard:** Start from Figure 4.1 (two emitters in the same sample, in panels (a) and (b): each wavefront crosses different index variations and reaches the lenslets with its own distortion and its own piecewise-linear fit), then simplify to one thin layer at height $h$: both emitters in one drawing, the layer above them, the objective. From each emitter draw the narrow cone that reaches one segment (half-angle about $NA_{view}$) and mark where it crosses the layer: the footprint, of width $w\approx2hNA_{view}$. Write the shift as the phase difference across the two ends of the footprint. Then draw the second emitter's footprint, displaced by $\Delta x$. Finish with the astronomical picture for contrast.
- **Derivation:**
  - Each field point $\mathbf x$ has its own pupil phase $W(u;\mathbf x)$. By C-003, view $k$ shows the emitter at $\mathbf x$ moved by $\mathbf s_k(\mathbf x)=f_{obj}\langle\partial W/\partial u\rangle_k(\mathbf x)$. The view is the incoherent sum of all emitters (C-002), each with its own shift, so it is warped by the field $\mathbf s_k(\mathbf x)$: the view index says which segment, the position in the view says which field point. That is why the local displacement $d^\ell_{ij}(y,x)$ of Eq. 4.2 has both (Section 4.1, last paragraph).
  - One thin layer at height $h$ with phase $\varphi(\xi)$ in radians, rays, paraxial: the ray through pupil coordinate $u$ crosses the layer at $\xi=x+hu/f_{obj}$. The mean pupil slope over a segment of width $d$ is $[\varphi(x+b)-\varphi(x+a)]/d$, where $a,b$ are the ends of the footprint, $w=b-a=hd/f_{obj}=2hNA_{view}$. With C-003, $s_k(x)=\frac{\Delta x_{LF}}{2\pi}\,[\varphi(x+b_k)-\varphi(x+a_k)]$: the view shift, in units of $\Delta x_{LF}$, is the phase difference in waves between the two ends of the footprint (derived). The height enters only through where the ends lie.
  - Two emitters $\Delta x$ apart: $s_k(x+\Delta x)-s_k(x)=\frac{\Delta x_{LF}}{2\pi}\{[\varphi(x+\Delta x+b)-\varphi(x+b)]-[\varphi(x+\Delta x+a)-\varphi(x+a)]\}$. Whether the footprint is smaller or larger than the correlation length $\ell$ of the structure, this changes on the scale $\Delta x\sim\ell$. In this model the normalized correlation length of the shift field, the patch measured relative to the size of the shifts, is set by $\ell$, not by $h$; $h$ changes the size of the shifts, not their correlation length (derived). The patch at a fixed tolerance is a different quantity; see the next bullet.
  - Lever-arm form and the patch at a fixed tolerance. Since $\langle\varphi'\rangle_{\text{footprint}}=[\varphi(x+b)-\varphi(x+a)]/w$ and $\Delta x_{LF}\,w/(2\pi)=\frac{\lambda}{2NA_{view}}\cdot\frac{2hNA_{view}}{2\pi}=\frac{\lambda h}{2\pi}$, the shift is $s_k=\frac{\lambda h}{2\pi}\langle\varphi'\rangle_{\text{footprint}}$: the layer deflects each ray by the angle $\lambda\varphi'/(2\pi)$, and seen from a lever arm $h$ that moves the emitter's image by $h$ times the mean deflection (derived; units: $\varphi'$ in rad per length, so $\lambda h\varphi'$ is a length). $NA_{view}$ and $N$ cancel.
    - Footprint smaller than the structure, $w\ll\ell$: $s\approx\frac{\lambda h}{2\pi}\varphi'$ and $|\Delta s|\approx\frac{\lambda h}{2\pi}|\varphi''|\,\Delta x$. For a tolerance $\delta$ (for example one pixel, $p\approx1.99~\mu$m), views shift alike within $\Delta x\approx2\pi\delta/(\lambda h|\varphi''|)$; with $|\varphi''|\sim\sigma_\varphi/\ell^2$ (rms phase $\sigma_\varphi$ in radians) that is $\Delta x\sim2\pi\delta\ell^2/(\lambda h\sigma_\varphi)$, which shrinks as $1/h$ (derived).
    - Footprint larger than the structure, $w\gg\ell$: the two ends are uncorrelated, $|\Delta s|\sim\frac{\Delta x_{LF}}{2\pi}\sigma_\varphi\Delta x/\ell$ up to a factor of order one, so the tolerance patch saturates at $\Delta x\sim2\pi\delta\ell/(\Delta x_{LF}\sigma_\varphi)$, independent of $h$; for $\delta\sim\Delta x_{LF}$ this is of order $\ell/\sigma_\varphi$, the slope form of the Mertz note (Sec. III, $\sqrt2\,\ell_\varphi/\sigma_\varphi$). The two forms meet at $w=\ell$ (derived).
    - So under neither definition does the patch grow with $h$: by correlation length it stays about $\ell$, and at a fixed tolerance it shrinks as $1/h$ until it saturates (derived). In fairness to the reasoning recorded in `planning/open-questions.md` ("averaged over a footprint that widens with distance"): the mean layer slope $\langle\varphi'\rangle$ over two overlapping footprints does agree more as $w$ grows, its difference falling as $1/w$ once $w\gg\ell$, but the shift is $h$ times that mean slope, and the lever arm cancels the gain.
  - This agrees with Mertz et al. 2015 for full-pupil correction (Mertz note, Sec. III: the patch "is independent of the location z of the phase screen"). Astronomy differs because the stars are at infinity: two stars an angle $\Delta\theta$ apart cross a layer at height $h$ a distance $h\Delta\theta$ apart, so the isoplanatic angle shrinks with altitude. In a telecentric microscope two emitters cross the layer $\Delta x$ apart at any height.
  - Section 6.1 says nearby emitters share more of the structure "the more so the farther it lies". That clause is the thesis's own reasoning, uncited (`planning/open-questions.md`, the row on Section 6.1, resolved 2026-12-09). The footprints do overlap more as $h$ grows, but in this model the shift depends only on the ends of the footprint, so the larger overlap does not make the shifts more alike. The model is the simplest one (one thin layer, rays, mean slope), and it is the one an examiner will draw: be ready to qualify the distance clause and to stand on the first factor of Section 6.1, how finely the refractive index varies (Ji 2017).
  - Validity (C-004): the shift picture needs the phase to be close to linear across the footprint, $w\lesssim\ell$. For $w\gg\ell$ a segment holds many uncorrelated phase cells and the view blurs rather than shifts.
  - Numbers: $w\approx0.2h$ for $NA_{view}=0.1$ (derived). Through chicken slices about 100–200 µm thick by eye (Appendix C.4), the footprint grows from zero at the beads to about 20–40 µm at the top (derived). The local Gaussian $\sigma_\ell$ of 11.5–20 px is about 23–40 µm (Table A.1 times $p\approx1.99~\mu$m, derived). The gel drop's thickness is not recorded (Appendix C.4).
  - The two stages in these terms: the global stage removes the part all field points share, like one AO correction valid within an isoplanatic patch; the local stage follows what varies across the field (Section 6.1, last paragraph; Section 2.2). The local stage resolves variation only on the scale of its Gaussian window (C-013); its argmax is winner-take-all and can switch abruptly between neighbouring pixels, and the window sets which structure dominates each pixel's choice.
- **Misconceptions:**
  - "An array at the pupil sees one aberration for the whole field." Each field point brings its own pupil phase, and the position in the view keeps the field points apart.
  - "Field variation needs one sensor measurement per field point." The views are images, so local matching reads $\mathbf s_k(\mathbf x)$ at every $\mathbf x$ from one capture.
  - "The farther the aberrating structure, the more isoplanatic." True in astronomy at a fixed angle; not in this microscope model. Say that Section 6.1 argues it as its own reasoning.
  - "The gel aberration varies slowly because the gel surface is far." In this model it varies slowly because the smooth surface has a large $\ell$, the first factor that Section 6.1 names.
- **Check yourself:**
  - Write the view shift of one emitter through a thin layer at height $h$, and show where $h$ drops out.
  - How far apart can two emitters be before their views shift differently, measured once by the correlation length of the shift field and once against a fixed tolerance such as one pixel? How does each answer depend on $h$, $NA_{view}$, $N$ and the phase fluctuations $\sigma_\varphi$ and $\ell$?
  - Why does the astronomical isoplanatic angle shrink with altitude while this model's patch never grows with $h$?
- **Questions:** Q-006, Q-010, Q-011, Q-028, Q-043, Q-046, Q-047
- **Readiness:** not yet

### C-008: View-shift maps: common tilt, defocus, refocusing and the rest

- **One sentence:** Each view's shift samples the wavefront slope at its segment, so the low-order aberrations draw characteristic $7\times7$ maps: a common tilt moves all views alike and is invisible to relative alignment, defocus and depth give shifts proportional to the view's position (refocusing), and every other aberration needs a free shift per view, which is why global alignment generalizes refocusing.
- **Whiteboard:** Draw a $7\times7$ grid of dots for the views, corners shaded dark. Add arrows for tilt (all equal), defocus (radial, proportional to position), astigmatism (proportional to $(\xi,-\eta)$) and coma (quadratic in position). Circle what refocusing removes (defocus, plus a common translation) and what the global stage removes (any map, one arrow per view). Then draw the map that a grid-pitch error makes.
- **Derivation:**
  - By C-003, the shift of view $k$ is proportional to $\nabla W$ at its segment centre $(\xi_k,\eta_k)$ (normalized pupil coordinates):
    - tilt, $W=a\xi+b\eta$: the same shift for every view;
    - defocus, $W=W_{20}(\xi^2+\eta^2)$: $\propto2W_{20}(\xi_k,\eta_k)$, radial and linear in position;
    - astigmatism, $W=W_{22}(\xi^2-\eta^2)$: $\propto2W_{22}(\xi_k,-\eta_k)$, linear but not radial;
    - coma, $W=W_{31}\xi(\xi^2+\eta^2)$: $\propto W_{31}(3\xi_k^2+\eta_k^2,\,2\xi_k\eta_k)$, quadratic.
  - Depth: an emitter $\Delta z$ out of focus is shifted by $\Delta z\tan\theta_k$ in view $k$ (Section 3.3), proportional to position in the paraxial limit: the defocus map. So the alignment cannot tell depth from the defocus part of an aberration (Section 6.2), and at high NA both grow as $\tan\theta$ rather than linearly (C-006).
  - Refocusing shifts each view by its position times one depth (Section 6.3, citing Levoy et al. 2009): one parameter, plus a common translation, fits tilt and defocus only. The global stage has $2(N^2-1)=96$ free numbers, one 2-vector per view with $d^g_{cc}=(0,0)$ (Eq. 4.1; Appendix A.1), so it takes defocus "included" (Section 6.1) and any other map sampled at the segment centres.
  - Relative shifts only: every view is matched to $V_{cc}$ (Eq. 4.1), so a displacement common to all views (the mean tilt over the pupil) never appears. In the local stage every view, the central one included, is matched to $G$ (Appendix A.2), so $I_{\mathrm{rect}}$ follows the mean of the views; the central view sets only a constant offset (Q-019). A field-varying displacement common to all views (a distortion of the whole image) is not corrected. The validation camera (Appendix C.1) could have measured it; Appendix C.1 says its images are "not used in this thesis", but in fact they register and crop the Chapter 5 figures (Q-002).
  - Grid pitch: the 400 px extraction pitch (Appendix C.5) against the predicted $3~\text{mm}\times0.375/2.74~\mu\text{m}\approx411$ px adds about 10.6 px of shift per view of distance from the centre (derived), radial and linear in view index: the defocus signature. The global stage absorbs it together with any defocus; the 49 global shifts alone cannot separate the two (Q-034). A magnification difference between views would instead make a displacement that grows across each view, which one translation cannot follow and the local stage would absorb (Q-053).
  - Consistency: the shifts are gradients, so their discrete curl around a loop of neighbouring views should vanish; a fit of low-order modes to the 49 global shifts would show what the aberration is. The thesis does neither (Q-022, Q-023). Concede; it is cheap on existing $d^g$.
- **Misconceptions:**
  - "Global alignment is refocusing." It contains refocusing but is not restricted to it.
  - "The method puts features in their true positions." It makes the views agree; the common part of the displacement stays, although the abstract says aberrations "displace their features".
  - "The (16, 32) px shift measures the sample." It also contains the grid offset and any defocus (C-003).
  - "More free parameters are always better." 96 free numbers can follow noise in the dark corner views; a modal fit would constrain them.
- **Check yourself:**
  - Sketch the $7\times7$ map for astigmatism. Can one refocusing parameter remove it?
  - Which part of the aberration can no relative alignment see, and whose geometry does $I_{\mathrm{rect}}$ keep?
  - How would you tell a grid-pitch error from defocus, given that both are radial and linear in view index?
- **Questions:** Q-002, Q-012, Q-015, Q-019, Q-020, Q-021, Q-022, Q-023, Q-034, Q-037, Q-040, Q-055
- **Readiness:** not yet

### C-009: The FLFM as a Shack–Hartmann sensor with an extended scene

- **One sentence:** The FLFM has the Shack–Hartmann geometry, a lenslet array in a pupil plane and the sensor at the lenslets' focus, so each view's displacement measures its segment's mean wavefront tilt; it differs in that each lenslet images the whole extended scene, so the shifts can be read at every field point by correlation, and the thesis uses them to align and average the views rather than to reconstruct a wavefront or drive a corrector.
- **Whiteboard:** Draw a Shack–Hartmann sensor: a guide star, the pupil, the lenslet array, and spots displaced from their reference positions. Next to it, the FLFM: the same array, each lenslet forming a whole image. Under each, write what is measured (one spot displacement per lenslet against a displacement field per view) and what is done with it (integrate the slopes and drive a corrector, against align and average).
- **Derivation:**
  - Principle: the displacement of each lenslet's spot represents the local wavefront tilt, and integrating the slopes gives the wavefront (Platt and Shack 2001, pp. S574 and S577; the paper gives no formula). The quantitative form is C-003: object-space shift $=f_{obj}\times$ mean slope, and one wave across a segment is one $\Delta x_{LF}$.
  - The thesis uses the geometry in Chapter 1 (citing Guo and Platt) and grounds the ramp-to-shift step in Chapter 4 on Ji et al. 2010, who segment the pupil and measure each segment's tilt by image shift, by correlation for complex samples (Ji note, pp. 2 and 5–6).
  - Reference: a Shack–Hartmann sensor compares its spots with those of a calibrated flat wavefront (Platt, p. S576). The FLFM aligns to the central view, so the common tilt and the instrument's own offsets are not separated from the sample's (C-008; Q-012).
  - Sampling: $7\times7=49$ segments give 98 slope numbers per field point, less the common tilt that relative shifts cannot see, so at most about 96 numbers and at most that many modes in a modal fit (derived, a count); in practice fewer, since the corner views are dark (Figure 3.4). Structure finer than a segment is averaged into its mean slope and can be read as a lower-order slope (aliasing). Ji et al. report that fewer than 100 segments usually suffice for their correction (Ji note, pp. 1–2).
  - Choosing $N$ (Section 3.6): more views sample the wavefront more finely, and the residual within a segment shrinks as $1/N^2$ (C-004), but each view coarsens by $N$ (C-005). The thesis chose $N=7$ for $NA_{view}\approx0.1$.
  - Use: a Shack–Hartmann sensor reconstructs a wavefront for a corrector, and Ji et al. apply an opposite ramp in hardware. The thesis does neither: it shifts the views back and averages them (Sections 4.1 and 6.2), at the price of the view's resolution (C-005).
  - Prior art on scene-based (correlating) Shack–Hartmann sensing, as in solar AO, and on deconvolution from wavefront sensing is not in the repository notes. Prepare it from reading (Q-007, Q-032); do not improvise it at the board.
- **Misconceptions:**
  - "The FLFM is a Shack–Hartmann sensor, so the method is not new." The geometry is shared and should be conceded; what is argued as new is the single capture, the per-pixel field dependence, and the use for imaging rather than sensing.
  - "A Shack–Hartmann sensor needs a point source." Ji et al. correlate images of complex samples; Chapter 1's "point-like guide star" contrast is the classical case only.
  - "The shifts give the whole wavefront." They give one mean slope per segment; piston and the structure within a segment are lost.
- **Check yourself:**
  - What does a Shack–Hartmann sensor do with its slopes that this thesis does not, and what does the thesis do instead?
  - How many independent numbers per field point do 49 views give, and which are lost?
  - What does a finer lenslet pitch buy and cost in the FLFM?
- **Questions:** Q-007, Q-013, Q-017, Q-022, Q-023, Q-032, Q-039, Q-058
- **Readiness:** not yet

### C-010: The design chain and the partial fill of 7.5 lenslets

- **One sentence:** The objective, tube lens and Fourier lens make a pupil image 22.5 mm wide, a stock 3 mm pitch fits 7.5 lenslets across it, giving 7 whole views at $NA_{view}=0.1$ with partial views at the edges, and the lenslet focal length and camera relay then set a 550 µm field sampled at $\alpha\approx1.29$.
- **Whiteboard:** Write the chain as a column, as in Table C.1: $NA,f_{obj}\to D_{pupil}$; $M,f_{FL}\to D_{proj}$; $d_{MLA}\to$ the ratio and $N$; $NA_{view}\to\Delta x_{LF}$; $f_{MLA}\to FOV_{max},\kappa$; $M_{cam}\to\eta$; $P\to M_T,p\to\alpha$. Then draw the round pupil image over the square $7\times7$ grid, with a quarter pitch left over at each end of a diameter, and shade the corner views.
- **Derivation:**
  - $D_{pupil}=2NA\,f_{obj}=7.5$ mm (Section 3.4; Appendix C.1). $M=f_{TL}/f_{obj}=250/5=50$. $D_{proj}=2NA\,f_{FL}/M=22.5$ mm (`eq:d-proj`, Eq. 3.8).
  - $D_{proj}/d_{MLA}=22.5/3=7.5=NA/NA_{view}$; by `eq:app-whole-views` (Eq. B.5), $7\le7.5<9$, so $N=7$ whole views across, with a quarter pitch unused at each end (Appendix B.2).
  - $NA_{view}=M\,d_{MLA}/(2f_{FL})=0.1$ (`eq:app-lateral-focal`, Eq. B.4), $\Delta x_{LF}=2.58~\mu$m; the ideal fill would give 0.107 and 2.40 µm (`tab:app-ideal-fill`).
  - Lenslet focal length: the cap is $d_{MLA}f_{FL}/(FOV\,M)\approx82$ mm for 550 µm (`eq:app-fmla-cap`, Eq. C.1); the stock 55 mm gives $FOV_{max}=d_{MLA}f_{FL}/(f_{MLA}M)\approx818~\mu$m and $\kappa\approx0.67$ (`eq:app-fractions`, Eq. B.2).
  - Camera: $\eta=M_{cam}D_{proj}/D_{cam}=0.375\cdot22.5/12.6\approx0.67$, with $D_{cam}=4600\times2.74~\mu\text{m}=12.6$ mm. $M_T=M\,f_{MLA}M_{cam}/f_{FL}\approx1.38$, $p\approx1.99~\mu$m, $\alpha\approx1.29$ (`eq:app-sampling-def`, Eq. B.1); the bound of `eq:app-sampling` (Eq. B.3) is about 2.9 (Appendix B.1). The field spans $\kappa\eta N_{px}d_{MLA}/D_{proj}\approx276$ px, and $276\times1.99~\mu\text{m}\approx550~\mu$m (derived).
  - View pitch on the sensor: $d_{MLA}M_{cam}=1.125$ mm, about 411 px of 2.74 µm (derived), against the 400 px extraction grid (Appendix C.5; C-003, C-008).
  - What the 7.5 fill does: $NA_{view}$ 0.100 against 0.107, $\Delta x_{LF}$ 2.58 against 2.40 µm, $\Delta z_{LF}$ 3.43 against 3.20 µm, range 25.8 against 22.4 µm (`tab:app-ideal-fill`); 7.5 separable planes instead of 7; the edge and corner views are cut by the round pupil image and are partial and dim (Figure 3.4) but enter both averages with equal weight (Appendix A.1); and because those partial views reach the pupil edge, $\sin\theta_{max}\approx NA$ still holds, while the whole views alone end at $\sin\theta=0.7$ (Appendix B.2).
  - Vignetting: the Fourier lens carries both the pupil image and the image of the field, $D_{proj}+M\,FOV\le D_{opt}$, a 50.0 mm footprint against clear apertures of 45.7 mm (achromat) and 45.2 mm (filters), so the outermost views lose part of the field edge; the loss was not measured (Appendix C.2).
  - Sensitivity to $f_{MLA}$ (Q-057): $M_T$ and $\alpha$ scale with $f_{MLA}$, $p$ and $FOV_{max}$ inversely. Had the lenslets the paraxial 51 mm instead of the measured 55 mm (Appendix C.1), $\alpha$ would be about 1.20 and $p$ about 2.15 µm (derived).
  - A 2 mm pitch (Q-044): $D_{proj}/d_{MLA}=11.25$, so $N=11$; $NA_{view}\approx0.067$, $\Delta x_{LF}\approx3.9~\mu$m; with $f_{MLA}=55$ mm, $FOV_{max}\approx545~\mu$m, below 550 µm, so keeping the field needs $f_{MLA}\le54.5$ mm by `eq:fov-mla-f` (Eq. 3.9) (derived).
  - What bounds the field (Q-060): the design sets it through the sampling target; the 2-inch stop passes about 1.02 mm and does not limit it; the excitation lights a disc about 500 µm across in the design; the objective's own field is about 0.63 mm and the no-overlap limit 818 µm (Appendices C.1 and C.2).
- **Misconceptions:**
  - "$N=7.5$." $N$ counts whole views across the pupil; 7.5 is the ratio $NA/NA_{view}$. The relations of Section 3.3 assume an exact fill (Appendix B.2).
  - "A field stop sets the 550 µm." Nothing at the native image plane limits it; the design sets the sampling, and the illumination disc lights about 500 µm of it.
  - "Each view resolves 2.58 µm." That is the optical limit; the pixels limit a view to about 4 µm (C-011; E-001).
- **Check yourself:**
  - From $NA$, $f_{obj}$, $f_{TL}$ and $f_{FL}$, derive the pupil image and the number of whole views.
  - Why do the partial edge views still matter for $\sin\theta_{max}\approx NA$, and what do they cost?
  - What changes, step by step, if the lenslet pitch is 2 mm?
- **Questions:** Q-008, Q-027, Q-034, Q-044, Q-054, Q-057, Q-060
- **Readiness:** not yet

### C-011: Sampling and $\alpha$

- **One sentence:** $\alpha$ is the number of camera pixels per optical resolution element of a view; Nyquist needs $\alpha\ge2$; the design aimed at $\alpha\approx1.9$ for a 550 µm field, but the stock 55 mm lenslets fill only two thirds of each view's cell, so sampling fell to $\alpha\approx1.29$, still inside the accepted range $1\le\alpha\le2$, and each view is limited by its pixels to about $2p\approx4~\mu$m rather than the optical 2.58 µm.
- **Whiteboard:** Draw a view's point image of width $\Delta x_{LF}$ over a row of pixels of width $p$: first at $\alpha=2$, two pixels across, then at $\alpha\approx1.3$. Then a frequency axis with the OTF cut-off $1/\Delta x_{LF}$ and the Nyquist frequency $1/(2p)$; shade the band that aliases. Then write $FOV=N_{px}p/N$ and show the trade.
- **Derivation:**
  - $p=P/M_T$ and $\alpha=\Delta x_{LF}/p$ (`eq:app-sampling-def`, Eq. B.1); $\alpha\approx1.29$ (Appendix B.1).
  - Nyquist: a view's incoherent OTF ends at $2NA_{view}/\lambda=1/\Delta x_{LF}$ (C-005); a pixel pitch $p$ records frequencies up to $1/(2p)$; $1/(2p)\ge1/\Delta x_{LF}$ gives $\alpha\ge2$, the "at least two pixels across" of Appendix B.1.
  - Ours: $1/(2p)\approx0.25$ cycles/µm against a cut-off of about 0.39 cycles/µm (derived); the band between them aliases. The view is pixel-limited to about $2p\approx4~\mu$m, a factor $2/\alpha\approx1.55$ coarser than the optics, and its axial resolution worsens by the same factor (Appendix B.1, Undersampling).
  - The trade: $FOV=N_{px}p/N=\Delta x_{LF}N_{px}/(N\alpha)$ (`eq:fov-pixels`, Eq. 3.6). At a given sensor, with the views filling it, the field scales as $1/\alpha$ and the number of views cancels. The design targets $1\le\alpha\le2$ (Section 3.4); the table's target was 1.9, and the stock 55 mm lenslets brought it to about 1.3 (Appendix C.2; Table C.1). Our views do not fill the sensor ($\kappa\approx\eta\approx0.67$, Appendix B.1), so Eq. 3.6 does not bind here: at this field and camera the bound is about 2.9 (Appendix B.1), and the lenslet focal length may go up to about 82 mm (Appendix C.2). A longer-focal-length array or a larger camera relay could have sampled near Nyquist at the same field; an 82 mm array would give about $1.29\times82/55\approx1.9$ (derived). So 1.29 follows from the stock part, not from a field-of-view choice.
  - Integer shifts: every run has $q=1$ and stride one (Appendix A.2), so all displacements are whole pixels and each view keeps up to half a pixel, about 1.0 µm, of misalignment along each axis, a quarter of the pixel-limited resolution (derived). The 49 views sit at different sub-pixel offsets, so sub-pixel registration ($q>1$, implemented but unused, Appendix A.2) could in principle undo some aliasing, toward the optical 2.58 µm and never beyond it (C-005). Not done.
  - What to expect in $I_{\mathrm{rect}}$: about 4 µm is about two pixels, so, as a rough estimate, no spot should be narrower than about two pixels (derived; $2p$ is a two-point resolution, not a spot FWHM). No bead width is reported (Q-014). The cores profiled in Figure 5.3 are about 9 px, about 18 µm, apart (Section 5.3), far above the limit; "resolved" there is a visible dip, not a test of the limit.
  - E-001: Section 3.6 says each view "resolves 2.58 µm"; Appendix B.1 says the pixels limit it to about 4 µm. The author's 2026-11-25 decision kept the 4 µm in Appendix B and the body's 2.58 µm as an optical design value (`planning/writing-log.md`). At the defense say: optical 2.58 µm, pixel-limited about 4 µm, neither measured.
- **Misconceptions:**
  - "$\alpha<2$ only costs a little sharpness." Frequencies above $1/(2p)$ fold back as aliasing.
  - "$\alpha\approx1.29$ was chosen to keep the field of view." The design aimed at 1.9 for the same 550 µm field; 1.29 follows from the stock 55 mm lenslets filling two thirds of each cell (Appendix C.2). The field-for-sampling trade of `eq:fov-pixels` binds only when the views fill the sensor; ours do not (bound about 2.9, Appendix B.1).
  - "Averaging 49 views raises the sampling." Integer-aligned views share one grid; only sub-pixel registration could combine their offsets.
- **Check yourself:**
  - Derive $\alpha\ge2$ from the OTF cut-off of a view.
  - What resolution does $I_{\mathrm{rect}}$ reach, which number would you quote, and was it measured?
  - How much misalignment does $q=1$ leave per view, in micrometres?
- **Questions:** Q-014, Q-024, Q-025, Q-026, Q-044, Q-057, Q-063
- **Readiness:** not yet

### C-012: Why the global stage must come first

- **One sentence:** The local search covers only $\pm m=8$ px per view while whole views are displaced by tens of pixels, so a global translation per view must first remove the large shared shift and build the sharp reference $G$; only then can a small per-pixel search follow what varies across the field.
- **Whiteboard:** Draw one view's displacement field as arrows: one large common arrow plus small varying ones. Draw the local search square, $\pm8$ px, inside the global one, $\pm88$ px. Show that the (16, 32) px shift of view (2,2) lies outside the first and inside the second. Then draw $G$ formed from the aligned views as the local reference, next to the plain average of the unaligned views.
- **Derivation:**
  - Global (Eq. 4.1; Eq. A.1): one translation per view, the argmax over $s\in\{-b,\dots,b\}^2$ of a single correlation summed over the whole view; $b=88$ under the gel and 54 in tissue (Table A.1), that is $177^2=31{,}329$ or $109^2=11{,}881$ candidates per view (derived).
  - Local (Eq. 4.2; Eqs. A.3 to A.5): $s\in\{-m,\dots,m\}^2$ with $m=8$, $17^2=289$ candidates per pixel (Appendix A.2), each scored over a Gaussian window of $\sigma_\ell$ 11.5 to 20 px.
  - Figure 4.2: the global shift (16, 32) px lies outside $\pm8$; after it, the mean local displacements are $(-4.6,-4.5)$ and $(1.6,2.7)$ px, inside $\pm8$. Without the global stage the local search would end at its boundary; widening $m$ to $b=88$ would score $31{,}329/289\approx108$ times more candidates per pixel (derived) and admit matches to neighbouring beads within the wider range.
  - Reference: the average of unaligned views is blurred by the whole spread of view shifts; $G$ is sharp where the aberration is shared, so it can serve as the local reference (Appendix A.1). The central view, the global reference, has no parallax (Section 3.3); the thesis only assumes it is a suitable reference (Section 4.2).
  - The AO analogy (Section 6.1, last paragraph): the global stage plays one pupil correction valid within an isoplanatic patch, the local stage per-patch corrections, here at every pixel and from the same capture.
  - Global then local as in panoramic mosaicking (Chapter 1, citing Shum and Szeliski 1998): there a global adjustment over all images, then local deghosting by block-based flow (Shum note, pp. 953–957). Unlike the thesis, their global stage fits a parametric motion jointly over all images, whereas the thesis registers each view to $V_{cc}$ independently by a translation (Q-053).
  - Self-reference (Q-030): $G$ contains every aligned view (Appendix A.1), so each view is matched to a reference that holds it with weight $1/N^2=1/49$. Shum and Szeliski downweight their local motion by $n/(n+1)$ for the same reason, so that an image does not warp toward itself (Shum note, p. 957). The thesis runs one pass and does not iterate.
  - Thresholds: matching uses copies thresholded at a fraction of each image's own maximum (0.10 or 0.15 global, 0.05 local; Table A.1); the translations and warps apply to the original intensities (Appendices A.1 and A.2).
- **Misconceptions:**
  - "The local stage alone would do with a larger window." The limit is the search range, not the window, and the cost grows as $(2m+1)^2$.
  - "The global stage is only preprocessing." Under the gel it brought most of the improvement (Section 6.1).
  - "The order was shown to be necessary." The thesis argues it (Section 6.1) but shows no local-only run; concede that it was not ablated.
- **Check yourself:**
  - Why can the local stage not find the (16, 32) px shift of view (2,2)?
  - What does $G$ give the local stage that the central view would not?
  - How much weight does a view have in its own reference, and what did Shum and Szeliski do about the same effect?
- **Questions:** Q-005, Q-030, Q-031, Q-048, Q-049, Q-052, Q-053
- **Readiness:** not yet

### C-013: The local score and its $0.1M$ floor

- **One sentence:** At each pixel the local score is a Gaussian-weighted product of the reference and the shifted view, divided by a local intensity normalization floored at a tenth of the view's largest normalization, so it acts like an energy-normalized correlation where there is signal and like a raw correlation in dim regions, and the winning shift is chosen independently at each pixel.
- **Whiteboard:** Write $J$ (Eq. A.5) with $D$ (Eq. A.3) and $M$ (Eq. A.4). Draw a one-dimensional reference and view, one bead each, with a Gaussian window, and slide the candidate. Mark the two regimes, bright ($D\gg0.1M$) and dim ($D\ll0.1M$). Then write the per-pixel argmax and note that there is no smoothness term.
- **Derivation:**
  - Eqs. A.3 to A.5, with $R=\widetilde R^\ell$, the thresholded $G$, and $V_s=\widetilde V^g_{ij,s}$, the thresholded shifted view, raised to the power $\beta$ when $\beta\ne1$ (Appendix A.2): $J=\mathcal G[RV_s]/(\sqrt{\mathcal G[V_s^2]\,\mathcal G[R]}+0.1M)$. Eq. 4.2 is the same score without the floor and the thresholds.
  - At a fixed pixel, $\mathcal G[R](y,x)$ does not depend on $s$. Without the floor, $J=\mathcal G[RV_s]/\sqrt{\mathcal G[V_s^2]}\cdot1/\sqrt{\mathcal G[R]}$: the reference term is a common factor and cannot change the argmax, which is driven by the correlation normalized by the candidate's own local energy. That normalization penalizes candidates that bring bright light the reference does not have (derived).
  - With the floor: where $\sqrt{\mathcal G[V_s^2]\mathcal G[R]}\gg0.1M$, the regime above; where it is $\ll0.1M$, $J\approx\mathcal G[RV_s]/(0.1M)$, the raw correlation, so small noisy numbers are not divided by small numbers. Now $\mathcal G[R]$ does affect the argmax: it decides where a pixel crosses from one regime to the other (derived).
  - Units and bound: for $\beta=1$ the numerator goes as intensity squared and the denominator as intensity to the 3/2, so $J$ has units of the square root of intensity. Cauchy–Schwarz bounds $\mathcal G[RV_s]$ by $\sqrt{\mathcal G[R^2]\mathcal G[V_s^2]}$, not by $\sqrt{\mathcal G[R]\mathcal G[V_s^2]}$, so $J$ is not bounded by one and is not a normalized cross-correlation (method note `end-to-end-pipeline-explanation.md` §5.3).
  - The constant 0.1: Appendix A.2 states what it does, not how it was chosen; it is a fixed constant of the implementation (method note §5.3, a "proportional stabilizer"). Concede that it was not tuned in the thesis. The implementation also rescales the scores over candidates at each pixel to the range 0 to 1 (method note §5.4); that is monotone and does not change the argmax.
  - Per-pixel argmax: $d^\ell_{ij}(y,x)=\arg\max_sJ_{ij}(y,x;s)$, independently at each position; the Gaussian ($\sigma_\ell$ 11.5 to 20 px, truncated at five standard deviations, so up to about 200 px across at $\sigma_\ell=20$) lets neighbours contribute evidence, and the fields are not smoothed afterwards (Appendix A.2). As an energy, $\min_d\sum_{\mathbf x}[-J(\mathbf x;d(\mathbf x))]+\lambda\sum(\text{smoothness})$ with $\lambda=0$. The displacement field therefore resolves variation on the scale of $\sigma_\ell$, about 23 to 40 µm (derived), not one pixel. The argmax is winner-take-all, so the field can switch abruptly between neighbouring pixels; the window sets which structure dominates each pixel's choice.
  - Fixed rules: all-zero scores give zero displacement; all-equal scores give the first candidate in the search order (Appendix A.2). $\beta>1$ favours bright structure (Appendix A.2; $\beta=2$ only for Figure 5.4, Table A.1).
  - Aperture problem: along an edge or in a uniform region the score is flat along one or both directions, and noise or the tie rule picks the shift. The bead scenes avoid this (Section 6.3).
  - Not a confidence map: the per-pixel rescaling makes $J$ incomparable across pixels (method note §5.4).
- **Misconceptions:**
  - "It is normalized cross-correlation." No mean subtraction, $\mathcal G[R]$ instead of $\mathcal G[R^2]$, a floor, and no bound of one.
  - "Pixel by pixel means pixel resolution." The decision is made per pixel; the evidence comes from a window $\sigma_\ell$ wide.
  - "The floor is a numerical epsilon." It is a tenth of the view's largest normalization and decides which shift wins in dim regions.
- **Check yourself:**
  - Does $\mathcal G[R]$ affect the argmax at a fixed pixel, with and without the floor?
  - What does the score become in a dim region, and why is that safer?
  - What is the effective spatial resolution of the displacement field for $\sigma_\ell=15$ px?
- **Questions:** Q-001, Q-005, Q-016, Q-028, Q-029, Q-036, Q-037, Q-049, Q-050, Q-052
- **Readiness:** not yet

### C-014: Backward warping and interpolation

- **One sentence:** Each warped view is built by asking, for every output pixel, where to read in the aligned view, at $(y,x)-d(y,x)$, so the output has no holes, but where the displacement field jumps the warp skips some input pixels and reads others twice, and nothing conserves the total intensity.
- **Whiteboard:** Draw a one-dimensional row of input pixels above a row of output pixels, with arrows from each output pixel up to the pixel it reads. Do three cases: a constant $d$ (a pure translation), a jump from $+3$ to $-3$ px (the reads spread apart: input pixels are skipped), and a jump from $-3$ to $+3$ px (the reads cross: input pixels are read twice). Then sketch the two-dimensional case: a converging field around a bead.
- **Derivation:**
  - Eq. 4.3 and Eq. A.6: $V^\ell_{ij}(y,x)=\mathrm{Interp}(V^g_{ij},(y,x)-d^\ell_{ij}(y,x))$, zero outside the view (Appendix A.2). Backward (inverse) warping samples every output pixel from the input, so it leaves no holes, unlike forward warping, which leaves cracks (Szeliski draft §3.5.1, Szeliski note).
  - One dimension: output $x$ reads $x-d(x)$. Let $d=+3$ for $x<x_0$ and $-3$ for $x\ge x_0$: output $x_0-1$ reads $x_0-4$ and output $x_0$ reads $x_0+3$, so the six input pixels $x_0-3,\dots,x_0+2$ are never read. Reverse the jump, $d=-3$ then $+3$: output $x_0-1$ reads $x_0+2$ and output $x_0$ reads $x_0-3$, so those six pixels are read twice (derived).
  - Intensity: away from the borders, the sum over the output equals the sum over the input wherever the integer field is one-to-one, every input pixel read exactly once (a pure translation, or a row-wise shear such as $d=(0,+3)$ above a row and $(0,-3)$ below it); where the field jumps, duplicated pixels add intensity and dropped pixels remove it (derived). There is no correction for local compression or stretching, so the warp does not conserve integrated fluorescence (method note `end-to-end-pipeline-explanation.md` §5.6).
  - Interpolation: with $q=1$ every displacement is an integer (Appendix A.2), so linear interpolation reads exact pixel values and the warp is a re-indexing without resampling blur. The global and local warps are applied one after the other, not composed (method note §6); at integer shifts this changes only the zero borders.
  - Shape: a converging field copies a bright input pixel into several outputs, and a diverging one drops pixels, so the warp "can change the local shape and spacing of features" (Appendix A.2). A compact spot in $I_{\mathrm{rect}}$ therefore shows agreement among the views; it is evidence of a bead only if the displacement fields are consistent across views (Q-001).
- **Misconceptions:**
  - "Backward warping moves pixels." It reads them; the arrows of Figure 4.2 are drawn from $p-m\,d(p)$ to $p$ so that they point the way the content moves (caption).
  - "Linear interpolation blurs the result." Not at $q=1$: every read lands on a pixel.
  - "Warping conserves fluorescence." Only where the integer field reads every input pixel exactly once (a translation, a row-wise shear); where the field jumps it changes.
- **Check yourself:**
  - For $d$ jumping from $+2$ to $-2$ px between neighbouring pixels, which input pixels vanish?
  - Why are there no holes, and what takes their place?
  - Does any figure compare the total intensity of a view before and after the local warp?
- **Questions:** Q-001, Q-026, Q-051
- **Readiness:** not yet
