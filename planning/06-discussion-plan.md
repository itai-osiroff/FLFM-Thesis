# Chapter 6 plan: Discussion and Conclusions

> **Status:** active — section plan revised by the author (2026-11-29); 6.3 optional, for the supervisor to decide
>
> **Reviewed:** 2026-11-29 (6.1 reframed on both stages, 6.2 retitled and led by advantages, 6.3 cut to one optional paragraph, 6.4 reframed as extensions); 2026-11-26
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
| 6.1 Why both stages are needed | The central claim: in both sample types, each stage brings a visible improvement, so the method needs both. **Global stage:** under the gel it turns arcs and streaks into spots across the whole field; in tissue it brings out a bead core where the regular camera shows a blur without a center, and separates the dense cluster. **Local stage:** under the gel it separates what $G$ leaves merged (dense6, orange: one elongated patch becomes three spots) and tightens neighbors (dense7); in tissue it turns diffuse beads into compact cores (dense, orange and cyan) and splits an elongated patch into two cores (sparse, cyan). The global stage is also a precondition for the local one: the local search is bounded, so the large common shift of each view must be removed first (Ch. 4). The balance between the stages follows how much the aberration varies across the field: gradually under the gel, from bead to bead in tissue, as the piecewise-linear account of Ch. 4 predicts (fig:aberration-segments). Close with the resolution: the result is at $\Delta x_{LF}=N\Delta x_o$; the method removes aberration blur much larger than that. | Ch. 5 sections 5.2–5.3 and summary; Ch. 4 aberrations as shifts and the assumptions sentence; Ch. 3 eq. lateral-lf | 450 |
| 6.2 Advantages of single-capture correction | Lead with what the method does better, against the five requirements of Ch. 2. No PSF to model, measure or estimate (vs. 2.1). No wavefront sensor, guide star or corrector (vs. 2.2). A correction that varies across the field, from one capture: the local stage does in post-processing what tiled AO corrections do with repeated hardware correction (vs. 2.2, isoplanatic patch). One exposure of incoherent fluorescence, with no added captures, patterns or coherent light (vs. 2.3). Against the nearest light-field work (Wu 2021: scanning, 3D, iterative), no scanning. The correction is applied after capture, so the same data can be reprocessed. **Last paragraph only:** what is given up, lateral resolution by a factor of $N$ and a correction made of shifts, for 2D scenes. | Ch. 2 sources only (no new citations unless Ch. 2 adds them) | 450 |
| 6.3 Scope (optional) | One short paragraph, kept only if the supervisor wants it: the conditions the results rest on, as scope rather than failures (a flat scene; aberrations to first order as shifts; scattering not inverted; bead samples). It leads into 6.4, where each condition becomes an extension. If it is dropped, the last paragraph of 6.2 carries the trade-offs alone. | Ch. 4 assumptions sentence | 150 |
| 6.4 Future work | Extensions, not repairs. **Experimental:** compare reconstructions with different numbers of views from the same capture (centered subsets of the extracted $7\times7$ grid, e.g. $3\times3$ and $5\times5$ against $7\times7$; the pupil spans about $N=7$ lenslets, so larger grids are not available from our captures), trading lateral resolution against angular sampling and correction; biological samples beyond beads, and fast dynamic scenes that single-capture acquisition suits; scenes with depth, combining the correction with FLFM refocusing. **Theoretical:** a per-view model beyond pure shifts for strong aberrations (blur shape as well as position); relating the local shift field to the wavefront error it samples; a design rule for choosing $N$ for a given aberration strength. | Ch. 3 (N trade-offs); Ch. 4; App. C view grid | 400 |
| 6.5 Conclusions | What the thesis established, one claim per sentence, each traceable to a chapter: the FLFM design account in factors of $N$ (Ch. 3); aberrations as view shifts and their two-stage removal (Ch. 4); recovery of bead scenes under gel and in tissue from a single capture, with both stages contributing in both samples and the local stage adding most where the aberration varies fastest (Ch. 5). | Claim tracker rows marked supported | 260 |
| **Total** | | | **about 1,780** |

If 6.3 is dropped, about 150 words leave the chapter (about 3.6 pages); the
author then decides whether to use them in 6.1, 6.2 or 6.4, or leave them to
the slack. No page target changes without a departure row.

Headings: the template's two sections (Discussion, Conclusions) become the
sections above; 6.1–6.4 are the discussion and 6.5 the conclusions. If the
supervisor prefers two sections, 6.1–6.4 become subsections of Discussion with
no change of content.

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

- Every claim in 6.1 and 6.5 must match a claim-tracker row marked supported.
  Both stages' improvements are "supported visually for these four scenes";
  write them as such, not as a general result.
- No separability claim (the tracker marks it not safe until line profiles exist).
- No speed or runtime claim: no thesis experiment measured runtime
  (`research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md`,
  line 1246). "Single capture" is the supported statement.
- No failure examples (author, 2026-11-26). Trade-offs appear once, at the end
  of 6.2 (and in 6.3 if kept), tied to the model, not to cases shown or withheld.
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
5. **Order of writing** (author, 2026-11-26). 6.1 and 6.5 first, then 6.2
   once Chapter 2 is complete, then 6.4 (and 6.3 if kept).
6. **Reframing** (author, 2026-11-29). 6.1 argues that both stages are needed
   in both samples; 6.2 is retitled and leads with advantages, with trade-offs
   at its end; the assumptions section shrinks to one optional paragraph, for
   the supervisor to keep or drop; future work is framed as experimental and
   theoretical extensions, including a comparison of different numbers of
   views, and without quantitative evaluation.
