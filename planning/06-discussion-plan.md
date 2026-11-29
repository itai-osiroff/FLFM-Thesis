# Chapter 6 plan: Discussion and Conclusions

> **Status:** active — structure approved by the supervisor (2026-11-29); 6.3 and 6.5 struck by the author the same day
>
> **Reviewed:** 2026-11-29 (after the supervisor meeting: 6.1 reframed on where each aberration arises, 6.3 and 6.5 struck, their words moved to 6.1, 6.2 and 6.4, future work led by 3D and structured illumination); 2026-11-29 (6.1 reframed on both stages, 6.2 retitled and led by advantages, 6.3 cut to one optional paragraph, 6.4 reframed as extensions); 2026-11-26
>
> **Target:** [06_discussion_and_conclusions.tex](../overleaf/main/06_discussion_and_conclusions.tex) (still the template placeholder)
>
> **Budget:** about 4 pages of prose (approved 2026-11-12; [authoritative structure](revised-thesis-structure.md)). No departure recorded.

## Job

Chapter 5 reports what the images show. This chapter says what those
observations mean, what the method offers over the approaches of Chapter 2,
where it can be taken next, and what the thesis has established. It introduces
no new evidence: no new figures, runs or numbers beyond those in Chapters 3–5
([structure](revised-thesis-structure.md), ownership rules). The method's
boundary stays explicit: one global-then-local alignment of 2D views and their
average, not deconvolution, learned reconstruction or scattering inversion.

## Section plan (revised 2026-11-29)

Yardstick: about 450 words a page, so the 4-page budget is about 1,800 words.

| Section | Content | Sources it draws on | Cap (words) |
| --- | --- | --- | --- |
| Opening | What the four scenes show about correcting aberrations from the views of one FLFM capture; one sentence on the order of the chapter. | — | 70 |
| 6.1 Why both stages are needed | The central claim, in the supervisor's framing (2026-11-29): the two stages correct aberrations that arise in different places. **Global stage:** one shift per view corrects what every point of the field shares, aberrations far from the source (in the optics, or a layer far from the emitters) and defocus, so it generalizes refocusing. **Local stage:** light from each point inside tissue meets different cells, so the aberration differs from point to point; the local stage corrects what happens within the sample. Tie this to the four scenes without contradicting Chapter 5: under the gel, one smooth surface above the beads varies gradually across the field, so most of it is shared and the global stage does most of the work, with local gains where it varies faster (dense6 orange; slight in dense7); in tissue the aberration varies from bead to bead and the local stage brings the clearest changes (both fields). The global stage is also a precondition for the local one: the local search is bounded, so the large common shift of each view must go first (Ch. 4). This closes the loop with the piecewise-linear account of Ch. 4 (fig:aberration-segments). "Demonstrated" for these four scenes, never "proved". Close with the resolution: the result is at $\Delta x_{LF}=N\Delta x_o$; the method removes aberration blur much larger than that. | Ch. 5 sections and summary; Ch. 4 aberrations as shifts and the assumptions sentence; Ch. 3 eq. lateral-lf | 550 (450 + 100 from 6.3 and 6.5, 2026-11-29) |
| 6.2 Advantages of single-capture correction | Lead with what the method does better, against the requirements of Ch. 2. No PSF to model, measure or estimate (vs. 2.1). No wavefront sensor, guide star or corrector (vs. 2.2). A correction that varies across the field, from one capture: the local stage does in post-processing what tiled AO corrections do with repeated hardware correction (vs. 2.2, isoplanatic patch). One exposure of incoherent fluorescence, with no scanning. Against the nearest light-field work (Wu 2021: scanning, 3D, iterative; wording after reading it), no scanning. The correction is applied after capture, so the same data can be reprocessed. **Last paragraph only:** what is given up, lateral resolution by a factor of $N$ and a correction made of shifts, for 2D scenes. With 6.5 gone, 6.1 and 6.2 carry the thesis's conclusions in the flow of the discussion. | Ch. 2 sources only (no new citations unless Ch. 2 adds them) | 560 (450 + 110, 2026-11-29) |
| ~~6.3 Scope~~ | Struck (author, 2026-11-29). The trade-offs close 6.2; the scope conditions reappear only as extensions in 6.4. | — | 0 (was 150) |
| 6.4 Future work | Extensions, not repairs, in this order. **3D scenes first** (supervisor, 2026-11-29): light fields are mostly used to image 3D scenes, and nothing shown here is 3D; examiners will ask. Correcting sources that are not all at one depth is the most immediate extension and the main advantage of light-field imaging that this thesis has not yet used. **Structured illumination:** illuminating with a pattern (e.g. sinusoids) means not everything is lit at once, so view-to-view matching becomes easier beyond sparse beads; it also gives depth sectioning, since the measured PSF becomes the illumination PSF times the detection PSF (falling as $1/z^4$ rather than $1/z^2$), rejecting other depths like a confocal microscope but with a few patterns (about 9–25) instead of point scanning. **Then:** reconstructions with different numbers of views from the same capture (centered $3\times3$ and $5\times5$ subsets of the $7\times7$ grid), trading lateral resolution against angular sampling and correction; biological samples beyond beads and fast dynamic scenes; a per-view model beyond pure shifts for strong aberrations; a design rule for choosing $N$ for a given aberration strength. | Ch. 3 (N trade-offs); Ch. 4; App. C view grid; supervisor meeting 2026-11-29 (structured illumination; cite Ch. 2 or Ch. 1 sources only if added there) | 600 (400 + 200, 2026-11-29) |
| ~~6.5 Conclusions~~ | Struck (author, 2026-11-29): a separate summary would repeat 6.1 and 6.2 in shorter form. The chapter title stays "Discussion and Conclusions"; the conclusions are stated within the discussion. | — | 0 (was 260) |
| **Total** | | | **about 1,780** |

**Budget (2026-11-29).** The 410 words of 6.3 and 6.5 stay in the chapter
(author approved): 100 to 6.1, 110 to 6.2, 200 to 6.4. The chapter total is
unchanged at about 1,780 words (about 4 pages); no page target changes.

Headings: the template's two sections (Discussion, Conclusions) are replaced by
the opening and sections 6.1, 6.2 and 6.4 (renumbered 6.1–6.3 in the .tex).

## Evidence check for 6.1 (2026-11-29)

The four selected trio figures (`overleaf/figures/ch05/trio-*.pdf`, previews in
`candidate-outputs/figures-source/*/selected/preview.pdf`) were inspected
against the claim that both stages improve both sample types:

| Scene | Global stage (regular camera → $G$) | Local stage ($G$ → $I_{\mathrm{rect}}$) |
| --- | --- | --- |
| Eyedrop dense6 | Large: arcs and streaks become spots across the field | Clear in the orange inset (patch → three spots); slight in the cyan inset |
| Eyedrop dense7 | Large: merged streaks become separate spots | Slight: the bright bead and its neighbors tighten |
| Chicken sparse | Moderate: cores emerge inside wide halos | Clear: the orange bead gains a center; the cyan patch splits into two cores |
| Chicken dense | Moderate: the cluster separates; isolated beads stay diffuse | Clear: compact cores in both insets |

The claim holds for both sample types, with two limits on wording. First, the
local gain under the gel is local to a few regions and slight in dense7, so 6.1
says "each stage improves both samples, in different proportions", not that the
local stage changes the whole gel field. Second, no run skipped the global
stage, so the necessity of the global stage rests on the bounded local search
(Ch. 4), not on an image; "needed" for the local stage rests on the
improvements it shows over $G$ from the same run. Both statements stay "for
these four scenes" (claim tracker).

## Rules for drafting

- Every claim in 6.1 and 6.2 must match a claim-tracker row marked supported.
  Both stages' improvements are "supported visually for these four scenes";
  write them as such, not as a general result.
- No separability claim (the tracker marks it not safe until line profiles exist).
- No speed or runtime claim: no thesis experiment measured runtime
  (`research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md`,
  line 1246). "Single capture" is the supported statement.
- No failure examples (author, 2026-11-26). Trade-offs appear once, at the end
  of 6.2, tied to the model, not to cases shown or withheld.
- Future work is written as extensions of the method, not as fixes for it.
- No parameter sweeps or sweep scores (author, 2026-11-26).
- Apply the [writing standard](writing-standard.md) and the
  [prose and figure standard](prose-and-figure-standard.md).

## Decisions

1. **Limitations under the no-failure-cases rule** (author, 2026-11-26).
   Accepted; since 2026-11-29 the trade-offs close 6.2 and the optional 6.3.
2. **"High-Speed" in the title** (author, 2026-11-26). Kept unless decided
   otherwise later. The speed the thesis supports is acquisition (one exposure,
   no scanning); no runtime claim.
3. **Line profiles.** For review with the supervisor on 2026-11-29. If
   accepted, they go in Chapter 5 and 6.1 can cite them. Quantitative
   evaluation is not listed as future work (author, 2026-11-29).
4. **Sections.** Accepted by the author; the supervisor confirms.
5. **Order of writing** (author, 2026-11-26). 6.1 first, then 6.2
   once Chapter 2 is complete, then 6.4 (6.5 struck 2026-11-29).
6. **Reframing** (author, 2026-11-29). 6.1 argues that both stages are needed
   in both samples; 6.2 is retitled and leads with advantages, with trade-offs
   at its end; the assumptions section shrinks to one optional paragraph, for
   the supervisor to keep or drop; future work is framed as experimental and
   theoretical extensions, including a comparison of different numbers of
   views, and without quantitative evaluation.
7. **After the supervisor meeting** (2026-11-29). Structure approved by the
   supervisor. 6.1 takes her framing: the global stage corrects aberrations far
   from the source (optics; defocus), the local stage what happens inside the
   sample, where each point meets different cells. Future work leads with 3D
   scenes, then structured illumination (matching and depth sectioning). The
   author struck 6.3 (Scope) and 6.5 (Conclusions); their 410 words go to 6.1
   (+100), 6.2 (+110) and 6.4 (+200), chapter total unchanged. The chapter title
   stays: the discussion states the conclusions, and a separate summary would
   only repeat them.
