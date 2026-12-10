# Chapter 6 plan: Discussion and Conclusions

> **Status:** active — structure approved by the supervisor (2026-11-29); paragraph plan revised by the author 2026-12-02; opening and 6.1 drafted 2026-12-02
>
> **Reviewed:** 2026-12-10 (budget recorded after the 2026-12-09 rewrite: chapter about 2.8 pages, section caps opening 75, 6.1 325, 6.2 395, 6.3 455, author-approved departure; texcount 72, 324, 391, 454, total 1,241); 2026-12-09 (author cuts, TODO 6E.7: 6.1 first paragraph tightened; 6.2 opening no longer re-describes the algorithm; 6.3 without the agar-sample, visualization and open-implementation sentences, without Wu et al., sectioning compared with confocal only, registration paragraph made explicit. Words: opening 72, 6.1 382, 6.2 410, 6.3 454, total about 1,320); 2026-12-09 (6.3 rewritten, TODO 6D: two directions in the supervisor's order, 3D scenes as an all-in-focus image then a true 3D focal stack, and structured illumination for sectioning then registration; parallax-fitting, number-of-views and per-view-shape paragraphs cut; "In summary" closing replaced; about 510 words of 600. Current words: opening 72, 6.1 416, 6.2 423, 6.3 510); 2026-12-09 (6.2 rewritten, TODO 6C: overview sentence added, PSF and AO-hardware paragraphs merged, competitors in one sentence with Wu et al. moved out, assumptions paragraph ends on the local stage as the step toward 3D; five paragraphs to four, about 390 words of 560); 2026-12-09 (opening and 6.1 rewritten after the supervisor's annotated PDF and the 2026-12-08 meeting, TODO 6A-6B: 6.1 four paragraphs to three, about 415 words of 550; Mertz dropped, distance dependence added with a citation still needed; 6.2 and 6.3 not yet revised); 2026-12-03 (review items 11, 16, 18-20, item 22); 2026-12-03 (review items 6, 9, 10, item 21); 2026-12-03 (6.1 and 6.2 wording, item 20); 2026-12-03 (6.3 cut to its cap, item 19); 2026-12-03 (scientific review fixes, item 18; Decision 8 gel wording changed); 2026-12-03 (6.3 revised after the author's review); 2026-12-02 (paragraph plan for the opening and 6.1–6.3 after the finished Chapter 2, Wu 2021 and the line profiles; author edits: gel wording, the flat scene as a shared assumption, visual evaluation not a trade-off; structured illumination cited; closing paragraph after Hadar's thesis); 2026-11-29 (after the supervisor meeting: 6.1 reframed on where each aberration arises, 6.3 and 6.5 struck, their words moved to 6.1, 6.2 and 6.4, future work led by 3D and structured illumination); 2026-11-29 (6.1 reframed on both stages, 6.2 retitled and led by advantages, 6.3 cut to one optional paragraph, 6.4 reframed as extensions); 2026-11-26
>
> **Target:** [06_discussion_and_conclusions.tex](../overleaf/main/06_discussion_and_conclusions.tex) (drafted; rewritten 2026-12-09)
>
> **Budget:** about 2.8 pages of prose (approved 2026-12-10, down from about 4 approved 2026-11-12; [authoritative structure](revised-thesis-structure.md)). Section caps as recorded on 2026-12-10.

## Job

Chapter 5 reports what the images show. This chapter says what those
observations mean, what the method offers over the approaches of Chapter 2,
where it can be taken next, and what the thesis has established. It introduces
no new evidence: no new figures, runs or numbers beyond those in Chapters 3–5
([structure](revised-thesis-structure.md), ownership rules). The method's
boundary stays explicit: one global-then-local alignment of 2D views and their
average, not deconvolution, learned reconstruction or scattering inversion.

## Section plan (revised 2026-12-02)

Yardstick: about 450 words a page, so the 2.8-page budget is about 1,250 words.
The struck 6.3 (Scope) and 6.5 (Conclusions) leave three numbered sections; the
former 6.4 Future work is 6.3 in the .tex.

Caps since 2026-12-10 (author-approved departure, after the supervisor asked on
2026-12-08 for a much shorter Discussion). Each cap is the rewritten section's
texcount on 2026-12-10, rounded up to 5. The 2026-11-29 caps are kept for the
record. The paragraph tables below are the 2026-12-02 plan. The 2026-12-09
rewrite replaced them (6.1 in three paragraphs, 6.2 in four, 6.3 as a lead-in,
two paragraphs on 3D scenes, two on structured illumination and the closing), so
their word counts are history, not guides.

| Section | Cap (words), 2026-12-10 | Measured 2026-12-10 | Cap, 2026-11-29 |
| --- | --- | --- | --- |
| Opening | 75 | 72 | 70 |
| 6.1 The roles of the two stages | 325 | 324 | 550 |
| 6.2 Advantages over existing methods | 395 | 391 | 560 |
| 6.3 Future work (including the closing paragraph) | 455 | 454 | 600 |
| **Total** | **1,250** | **1,241** | **about 1,780** |

### Opening (75; 70 until 2026-12-10)

What the four scenes show: aberrations corrected from the views of one FLFM
capture, with no PSF, corrector or scanning. One sentence on the order of the
chapter: why both stages, what this offers over prior methods, where it goes
next.

### 6.1 The roles of the two stages (325; 550 until 2026-12-10)

| ¶ | Content | Words |
| --- | --- | --- |
| 1 | **Where the aberrations arise** (supervisor's framing, 2026-11-29, used as a useful partial view, not an exclusive one). What decides which stage corrects an aberration is how much of it the points of the field share. An aberration far from the emitters, in the optics or in a layer far from the sample, is crossed by the light of every point at nearly the same place, so it is shared; defocus is shared too. Inside tissue, the light of each point meets different cells. Tie to the piecewise-linear account of Ch. 4 (`fig:aberration-segments` a vs b). | ~130 |
| 2 | **Global stage.** One shift per view corrects the shared part, among other things defocus, so it generalizes refocusing (Ch. 4). Do not claim it corrects only aberrations far from the source. Under the gel, the observations show that most of the aberration was shared: in both fields, global alignment alone collapsed most coma-like structures into compact spots (Ch. 5). No claim about the scale or smoothness of the drop: the fields lie near the drop's edge, where its shape changes (Ch. 5), so the wording rests on what $G$ shows, not on the geometry. | ~140 |
| 3 | **Local stage.** What one shift per view leaves is the part that differs across the field. Under the gel it remains in a few places (dense6 orange: a patch becomes three spots; slight in dense7). In tissue, where the aberration changes from bead to bead, the local stage brings the clearest changes (both fields). The two line profiles: the dip between two beads deepens from 0.60 in $G$ to 0.45 in $I_{\mathrm{rect}}$ under the gel, and from 0.74 to 0.58 in tissue, even where $G$ already separates them. Conclusion, worded "demonstrated for these four scenes": both stages improve both samples, in different proportions. | ~150 |
| 4 | **Order of the stages; link to AO.** The global stage is also a precondition: the local search is bounded, so the large common shift of each view must go first (Ch. 4; an argument from the method, since no run skipped the global stage). Close with the AO parallel: the global stage is one correction for the whole field, like a single AO correction within an isoplanatic patch; the local stage corrects pixel by pixel, from the same capture. | ~130 |

### 6.2 Advantages over existing methods (395; 560 until 2026-12-10)

Organized by the three requirements of the Chapter 2 opening: a known or
estimated PSF, added hardware or extra captures, and one correction across the
field.

| ¶ | Content | Words |
| --- | --- | --- |
| 1 | **No PSF (vs. 2.1).** The views are matched against each other; nothing is modeled, measured or estimated, and there is no inversion, so no division by a near-zero response and no regularization. Honest counterpart: the average recovers nothing beyond each view's band. | ~120 |
| 2 | **No corrector, wavefront sensor or guide star (vs. 2.2).** The lenslets sit where a Shack–Hartmann sensor would (2.3), so the capture records its own aberration. Correction happens after capture, so the same data can be reprocessed. | ~120 |
| 3 | **A correction that varies across the field, from one exposure (vs. 2.2 and 2.3).** AO needs one measurement and correction per isoplanatic patch or tile; Kam et al. a PSF per region; Ji et al. image one pupil segment at a time; Wu et al. scan, with several exposures per volume, and correct inside an iterative 3D reconstruction that relies on a PSF model. Here all segments arrive in one exposure, so nothing moves between measurements. No runtime claim. | ~150 |
| 4 | **Trade-offs, then assumptions.** Trade-offs of the method itself: lateral resolution coarser by a factor of $N$ ($\Delta x_{LF}=N\Delta x_o$), and a correction made of shifts, which leaves the phase variation inside each segment (severe aberration also changes a view's shape, Chung et al.). Assumptions, stated as such and not as weaknesses: a scene within about one depth of field $\Delta z_{LF}$, which the method shares with other 2D corrections (wording and sources to be checked when drafting: 2D deconvolution with one PSF, AO correction for one focal plane); structure visible in enough views; shifts within the search bounds; a suitable central reference (Ch. 4). The 3D extension is taken up in 6.3. No mention of visual evaluation here (author, 2026-12-02). | ~170 |

### 6.3 Future work (455; 600 until 2026-12-10)

Extensions, not repairs, in this order.

| ¶ | Content | Words |
| --- | --- | --- |
| 1 | **3D scenes first.** Light fields exist mainly to image 3D scenes, and nothing shown here is 3D; examiners will ask. Relaxing the flat-scene assumption means separating parallax from aberration in the view shifts, per depth: the direct extension of the global stage's link to refocusing. | ~160 |
| 2 | **Structured illumination.** A patterned illumination lights only part of the scene at a time, so views could be matched beyond sparse beads (the supervisor's proposal, 2026-11-29; stated as a proposal, no source). It also gives optical sectioning in a wide-field microscope from a few images (three grid positions) instead of point scanning, comparable to confocal sectioning, because only the in-focus part of the pattern is imaged efficiently (Neil et al. 1997, `neil1997structuredLightSectioning`; Wilson 2011 for wide-field giving no sectioning and confocal needing scanning, to add to `thesis.bib`). The $1/z^4$ fall-off and the 9–25 pattern count are dropped: no inspected source states them. | ~180 |
| 3 | **Number of views.** Centered $3\times3$ and $5\times5$ subsets of the $7\times7$ grid from the same capture trade lateral resolution against angular sampling and correction. | ~100 |
| 4 | **Further extensions.** A per-view model beyond pure shifts for strong aberration (Chung et al.); reprocessing the same capture after acquisition, for example with other search bounds (moved from 6.2, author, 2026-12-02); biological samples beyond beads, and dynamic scenes; a design rule for choosing $N$ for a given aberration strength. | ~100 |
| 5 | **Closing paragraph** ("In summary", after Hadar's thesis, whose last chapter ends with a short summary paragraph that restates the main results and points to the most promising direction). Two or three sentences: what was demonstrated (aberrations in 2D fluorescent scenes corrected from one FLFM capture by aligning and averaging its views, globally and then locally, for four scenes under gel and tissue) and that 3D scenes are the next step. No new claims and no repetition of 6.1–6.2 beyond one sentence. | ~60 |

## Rules for drafting

- Every claim in 6.1 and 6.2 must match a claim-tracker row marked supported.
  Both stages' improvements are "supported visually for these four scenes";
  write them as such, not as a general result. "Demonstrated", never "proved".
- Close-bead separation: only the two line-profile values approved on
  2026-12-01 (claim tracker), as stated values for two segments, not a
  field-wide claim.
- No claim that the method removes blur "much larger than" $\Delta x_{LF}$:
  no blur size was measured (author, 2026-12-02). Keep only the resolution
  cost.
- No speed or runtime claim: no thesis experiment measured runtime
  (`research-context/method-notes/rectification-pipeline/end-to-end-pipeline-explanation.md`,
  line 1246). "Single capture" is the supported statement.
- No failure examples (author, 2026-11-26). Trade-offs appear once, at the end
  of 6.2, tied to the model, not to cases shown or withheld.
- Visual evaluation is how the parameters were chosen and the results judged
  (Ch. 5), not a trade-off of the method; Chapter 6 does not list it as a
  limitation (author, 2026-12-02).
- Future work is written as extensions of the method, not as fixes for it.
- No parameter sweeps or sweep scores (author, 2026-11-26).
- Apply the [writing standard](writing-standard.md) and the
  [prose and figure standard](prose-and-figure-standard.md).

## Evidence check for 6.1 (2026-11-29)

The four selected trio figures (`overleaf/figures/ch05/trio-*.pdf`, previews in
`candidate-outputs/figures-source/*/selected/preview.pdf`) were inspected
against the claim that both stages improve both sample types:

| Scene | Global stage (regular camera → $G$) | Local stage ($G$ → $I_{\mathrm{rect}}$) |
| --- | --- | --- |
| Eyedrop dense6 | Large: arcs and streaks become spots across the field | Clear in the orange inset (patch → three spots); slight in the cyan inset (line profile: dip 0.60 → 0.45) |
| Eyedrop dense7 | Large: merged streaks become separate spots | Slight: the bright bead and its neighbors tighten |
| Chicken sparse | Moderate: cores emerge inside wide halos | Clear: the orange bead gains a center; the cyan patch splits into two cores (line profile: dip 0.74 → 0.58) |
| Chicken dense | Moderate: the cluster separates; isolated beads stay diffuse | Clear: compact cores in both insets |

The claim holds for both sample types, with two limits on wording. First, the
local gain under the gel is local to a few regions and slight in dense7, so 6.1
says "each stage improves both samples, in different proportions", not that the
local stage changes the whole gel field. Second, no run skipped the global
stage, so the necessity of the global stage rests on the bounded local search
(Ch. 4), not on an image; "needed" for the local stage rests on the
improvements it shows over $G$ from the same run. Both statements stay "for
these four scenes" (claim tracker).

## Decisions

1. **Limitations under the no-failure-cases rule** (author, 2026-11-26).
   Accepted; since 2026-11-29 the trade-offs close 6.2.
2. **"High-Speed" in the title** (author, 2026-11-26). Kept unless decided
   otherwise later. The speed the thesis supports is acquisition (one exposure,
   no scanning); no runtime claim.
3. **Line profiles.** Accepted by the supervisor; in Chapter 5 since
   2026-11-30, text approved 2026-12-01. 6.1 cites their values. Quantitative
   evaluation is not listed as future work (author, 2026-11-29).
4. **Sections.** Accepted by the author; confirmed by the supervisor
   (2026-11-29).
5. **Order of writing** (author, 2026-11-26). 6.1 first, then 6.2
   once Chapter 2 is complete (done 2026-12-02), then 6.3.
6. **Reframing** (author, 2026-11-29). 6.1 argues that both stages are needed
   in both samples; 6.2 is retitled and leads with advantages, with trade-offs
   at its end; future work is framed as experimental and theoretical
   extensions, including a comparison of different numbers of views, and
   without quantitative evaluation.
7. **After the supervisor meeting** (2026-11-29). Structure approved by the
   supervisor. 6.1 takes her framing: the global stage corrects aberrations far
   from the source (optics; defocus), the local stage what happens inside the
   sample, where each point meets different cells. Future work leads with 3D
   scenes, then structured illumination (matching and depth sectioning). The
   author struck 6.3 (Scope) and 6.5 (Conclusions); their 410 words go to 6.1
   (+100), 6.2 (+110) and the future-work section (+200), chapter total
   unchanged. The chapter title stays.
8. **Paragraph plan revised** (author, 2026-12-02; not yet drafted).
   - *Gel wording.* Superseded 2026-12-03 (item 18): the drop is
     homogeneous and its surface smooth to some extent, so 6.1 says its
     aberration changes gradually, as Chapter 5 does. (Original: the fields lie
     near the edge of the drop, so 6.1 does not call the drop smooth on the
     scale of the field; it rests on what $G$ shows, that most of the
     aberration was shared.)
   - *Flat scene.* An assumption, stated with the other assumptions of Ch. 4
     and as one the method shares with other 2D corrections, not as a harsh
     limitation.
   - *Visual evaluation.* Not a trade-off; dropped from 6.2.
   - *Global-stage framing.* "Far from the source" is a useful partial
     framing; the text does not claim the global stage corrects only such
     aberrations.
   - *Resolution claim.* "Much larger than $\Delta x_{LF}$" dropped; only the
     cost stays.
   - *Structured illumination.* Cited to Neil et al. 1997 (in `thesis.bib`)
     and Wilson 2011 (note read; bib entry to add); the $1/z^4$ and
     pattern-count statements are dropped for lack of a source.
   - *Ending.* Following Hadar's thesis, whose final chapter closes with a
     short "In summary" paragraph, the chapter ends with a closing paragraph of
     about 60 words, taken from inside the 6.3 cap (paragraphs 2 and 4
     shortened); no new section and no cap change.
9. **Review of the 6.1 draft** (author, 2026-12-02). Opening: no claim that
   blurs become compact spots, and no "needs both stages". 6.1 is presented as
   an interpretation, a useful framework rather than a tested claim, with
   overlapping roles; retitled "The roles of the two stages". The shared
   aberration is argued with the footprint of each emitter's light on a thin
   layer (a second emitter's pupil phase is shifted by about
   $\Delta/(2z\tan\theta_{max})$ of the pupil). Results are referenced by
   figure, without inset details or line-profile numbers (improved contrast,
   more compact spots). The gel inference softened ("suggests ... much of");
   "proportions that follow how much of the aberration the field shares"
   kept. The AO paragraph reworded. 6.1 approved after these edits.
10. **Second review of 6.1** (author, 2026-12-02). No statements of what the
    thesis does not claim; precise claims instead ("This is a framework…, not
    a claim that the thesis tests" and "the two roles overlap" removed). The
    shared-aberration argument is relied on, but the thesis body carries it in
    three sentences; the full version is kept below. "Not limited to
    aberrations far from the sample" folded into "wherever it arises". The AO
    paragraph explains the isoplanatic patch and the mapping to the two stages
    (about 40 words more), ending on what the method does differently.

11. **Audit of the shared-aberration argument and the AO mapping** (author's
    request, 2026-12-02). The argument was corrected (item 5 of the section
    above): sharing depends on the emitter spacing against the scale of the
    structure, not on footprint overlap. The 6.1 sentences were fixed to match.
    The AO paragraph now maps the global stage to one corrector's
    field-wide correction, and the local stage to the per-patch corrections it
    replaces.

12. **Segue and citations for the shared-aberration paragraph** (author's
    request, 2026-12-02). The paragraph now opens from the section's question
    (what each stage contributes depends on how much of the aberration is
    common to the field) and reaches the physics through adaptive optics' own
    question of how far one correction extends. The sharing claim is cited to
    Mertz et al. 2015 (one correction holds over a region set by the lateral
    scale of the layer's structure, independent of its depth; laterally
    invariant aberrations are common to the whole field), which is the
    microscopy form of the astronomy result (Fried 1982) and matches item 5
    below. The shift claim is cited to Ji 2010 and Chapter 4. The patch-width
    formula and "near the emitters" were dropped from the thesis text; the
    depth regimes (item 6) stay here, uncited. Note:
    `literature/notes/mertz-2015-conjugate-ao-field-of-view.md`.

13. **6.2 drafted** (2026-12-02, about 440 words of 560). Follows the paragraph
    plan, with two changes. The resolution cost moved to ¶1 as the
    counterpart of needing no PSF, so ¶4 opens with the shift-only model. The
    flat-scene assumption is called "shared by any correction that treats the
    scene as a single plane", uncited: no inspected source states it for a
    named method. The section ends by pointing to relaxing it, without a
    reference to 6.3 (not drafted yet). Added claim: the same capture can be
    reprocessed with other search bounds (true of the method; no experiment
    cited).

14. **6.2 revised after the author's review** (2026-12-02). Retitled
    "Advantages over existing methods" (the old title stressed single capture,
    but the section opens with the PSF). Reworded the regularization and
    Shack--Hartmann phrases. Dropped the claim that nothing is remeasured when
    the specimen moves (no video or real-time claim in this thesis). Moved the
    reprocessing point to 6.3 ¶4 as an extension. The flat-scene assumption
    is now explained from Chapter 3: the scene must be flat on the scale of
    the axial resolution $\Delta z_{LF}$ (3.4 µm), not the depth of field
    (25.8 µm), because a depth difference of $\Delta z_{LF}$ already displaces
    two emitters by $\Delta x_{LF}$ in the outermost views. The trade-off and
    the assumptions are now separate paragraphs.

15. **6.3 drafted with the closing paragraph** (2026-12-02, about 460 words of
    600). Five paragraphs: 3D scenes (parallax vs aberration; aligning to each
    of the $N$ separable depth planes as a starting point); structured
    illumination (easier matching, the supervisor's proposal, stated with
    "could"; sectioning cited to Wilson 2011 and Neil 1997, new bib entry
    `wilson2011opticalSectioningFluorescence`; tied back to the flat-scene
    assumption); number of views (central subsets of the same capture, plus
    arrays of other pitch for a rule for $N$); smaller extensions (richer
    per-view model, refinement after capture, biological structures); "In
    summary" closing. Note: a subset of views does not change each view's
    resolution, so the plan's "trade lateral resolution against angular
    sampling" was not used for subsets; the resolution side needs arrays of
    other pitch.
16. **6.3 revised after the author's review** (2026-12-03, about 590 words of
    600). A two-sentence lead-in. 3D paragraph no longer says light fields are
    "mainly" for volumes: it credits both abilities (volume imaging; recording
    the aberration, as Wu et al. use it), states the flatness requirement
    ($\Delta z_{LF}\approx3.4~\mu$m) next to the 26 µm depth of field of each
    view, and proposes the extension. Realistic samples promoted to its own
    paragraph, second (thin labeled samples under tissue layers of increasing
    thickness). Structured illumination widened to optical sectioning: light
    sheet (Liu et al. 2018, a 0.7 µm lattice sheet through a second
    objective) and structured illumination (Neil 1997), with the matching
    benefit kept for the pattern. Number of views: subsets of one capture,
    then simulation for the per-view resolution; arrays of other pitch
    dropped (replacing MLAs is costly and gives little). Closing names 3D and
    biological samples as next steps.
17. **6.3 second revision** (2026-12-03, 600 words of 600). Lead-in names
    three directions instead of implying unused light-field information. The
    3D paragraph uses the factor-$N$ relation between $\Delta z_{LF}$ and the
    depth of field (Ch. 3) instead of numeric values. The sectioning paragraph
    opens on sectioning as a way to image volumes with the same method, one
    flat layer at a time.
18. **Scientific review fixes** (author, 2026-12-03, Section A of the chapter
    review). 6.1: Mertz sentence no longer circular (a uniform index mismatch
    gives an aberration one correction removes across the field; "distance
    from the focal plane", not "depth"); gel reconciled with Chapter 5 (the
    sample was built to vary the aberration, the drop is homogeneous with a
    smooth surface, so the change is gradual and one shift per view absorbed
    most of it; Decision 8 gel wording changed by the author); line-profile
    claim limited to the two bead pairs, with figure references. 6.2: "the two
    difficulties that come from the PSF and its inversion"; the resolution
    cost attributed to the light field, not to working without a PSF; the
    shift-only trade-off states that under severe aberration a point's image
    takes a different shape in each view, which no alignment reconciles
    (Chung). 6.3: depth and aberration told apart by their shift patterns
    (parallax linear in view position, set by one depth; aberration not),
    except the defocus-like part; sectioning states its costs (one capture
    per layer, three with the grid) and that the aberration degrades the
    illumination (Liu 2018, Débarre 2008, `debarre2008adaptiveOpticsSim`);
    the 0.7 µm sheet thickness dropped; the number-of-views paragraph divides
    the whole pupil into $3\times3$, $5\times5$ or $7\times7$ views (only the
    segment size changes), by simulation, replacing central subsets, which
    use only part of the pupil. Section 6.3 with the closing is now about 665
    words against its 600 cap (6.1 about 510 of 550, 6.2 about 473 of 560,
    chapter about 1,719 of 1,780): an overrun to resolve by cutting or an
    approved departure.
19. **6.3 cut back to its cap** (author, 2026-12-03: "Cut within 6.3"; about
    598 words with the closing, chapter about 1,652). Lead-in names the four
    directions (3D scenes, realistic samples, number of views, processing);
    "Equally important" became "A second direction"; beads described as
    bright, point-like and on a dark background, and the "scenes it is meant
    for" clause dropped; the "refined afterwards with other search bounds"
    sentence dropped (already true of the method, not an extension);
    "thick samples" became "3D scenes"; closing scoped to the bead scenes,
    without the repeated "no PSF, corrector or scanning", with the grammar of
    the last sentence fixed. No cap change.
20. **6.1 and 6.2 wording after the author's review** (2026-12-03). 6.1 ¶1:
    no rebuttal of an unstated claim ("not with its distance from the focal
    plane" dropped); the view-shift link stated as general reasoning (each
    view shifts by the mean tilt over its segment; emitters close together
    compared with the structure's scale shift alike), with no claim about the
    structure of our layers; gel and tissue scales as an expectation ("We
    expect"). ¶2: "mitigates" instead of "undoes any aberration"; the gel
    point made once. ¶3: tissue described as changing much more between
    neighboring beads than the gel (expected), not as changing bead to bead.
    6.2 ¶1: resolution is the only price, stated as N times coarser, with
    the frequency point as its explanation and no $\Delta x_{LF}$ formula.
    ¶2: two sentences, one message (pupil-conjugate lenslets record each
    capture's own aberration, the scene in place of the guide star). ¶4:
    shift-only correction called the main limitation, not a trade-off.
    6.1 about 496 of 550, 6.2 about 451 of 560, chapter about 1,616.

21. **Review items 6, 9 and 10** (author, 2026-12-03). 6.2 ¶1: "avoids both
    the artifacts of an inaccurate PSF and the noise that the inversion
    amplifies", without naming deconvolution and the PSF twice. 6.1 ¶4: the
    local stage matches every aligned view to $G$ (Ch. 4); "This order
    resembles" replaces "thus mirror"; "a single corrector in the pupil"; the
    isoplanatic patch no longer redefined (Ch. 2); the "no corrector, no
    repeated measurement" clause left to 6.2. 6.2 ¶5 ends by pointing to the
    future work instead of a second "natural next step". Headings and the
    placement of the closing paragraph stay as they are (author, review
    item 12).

22. **Review items 11, 16, 18-20** (author, 2026-12-03). 6.3: the
    sectioning paragraph moved directly after the 3D paragraph, as the second
    route to 3D scenes, so the order follows the lead-in and puts structured
    illumination second (supervisor, 2026-11-29); its last sentence (less
    contrast than beads) now leads into realistic samples. Opening: "over the
    methods of Chapter 2". 6.1 ¶1: the gel described once (¶2). 6.1 ¶2-¶3:
    the stages "act on" the shared and varying parts, the global stage "only
    by shifting the views", so the text does not claim full correction.
    Sectioning: "one capture per layer, or three per layer with the grid".
    Review item 17 declined (author).

## Shared-aberration argument (kept outside the thesis body; audited 2026-12-02)

The full version of the argument that 6.1 condenses into three sentences.
Idea-level, not a derivation. **Assumptions:** a thin phase layer $\varphi(x)$
at distance $z$ from in-focus emitters; ray (geometric) mapping between the
layer and the pupil, paraxial; phase small enough that layers add; no multiple
scattering. Write $u=\tan\theta$ for the pupil coordinate,
$W=2z\tan\theta_{max}$ for the footprint of one emitter's light on the layer,
$w=W/N$ for the patch one view's segment covers, and $\ell$ for the scale of
the layer's structure.

1. **Mapping.** A ray leaving emitter $e$ at $u$ crosses the layer at
   $x_e+zu$, so the emitter's pupil phase is $\Phi_e(u)=\varphi(x_e+zu)$.
2. **View shift.** A view's shift is proportional to the mean slope of
   $\Phi_e$ over its segment (Ch. 4). Since $d\Phi_e/du=z\,\varphi'$, this is $z$
   times the mean of $\varphi'$ over the view's patch of width $w$, centered at
   $x_e+zu_{ij}$.
3. **Three regimes, by $\ell$ against $W$ and $w$.**
   - $\ell\gg W$: the phase is nearly linear across the whole pupil, so all
     views shift alike. That only displaces the emitter's image (a distortion
     of the scene), with no blur, and neither stage has anything to undo.
   - $w\lesssim\ell\lesssim W$: the phase is nearly linear within each
     segment but not across the pupil, so the views shift by different
     amounts. The conventional image is blurred, and view shifts correct it.
     This is the regime the method addresses.
   - $\ell\lesssim w$: the phase varies within a segment, so each view is
     blurred. The mean slope then depends only on the phase at the patch
     edges, and its shift is small, about the phase amplitude in waves times
     one resolution element $\Delta x_{LF}$. This is the residual of Ch. 4 ("up
     to the phase variation within each segment"; Chung et al. 2019), and
     neither stage removes it.
4. **Sharing between emitters (the audited step).** A second emitter, a
   distance $\Delta$ away, samples the same layer at positions offset by
   $\Delta$, at every $z$. Its view shifts equal the first emitter's when
   $\varphi'$, smoothed over $w$, changes little over $\Delta$. In the regime
   that produces shifts ($\ell\gtrsim w$), that means $\Delta\ll\ell$. The
   differential shift is about $\Delta/\ell$ of the shift itself.
5. **Correction of the first version.** The first version said emitters share
   their shifts when their footprints overlap almost entirely ($\Delta\ll W$),
   or when they are closer than the patch ($\Delta\ll w$). Both are wrong. In
   pupil coordinates the offset is $\Delta/W$ of the pupil, but the layer's
   features shrink by the same factor, to $\ell/W$. So the comparison is always
   $\Delta$ against $\ell$, and $z$ cancels from it. Overlapping footprints do
   not imply sharing: two emitters whose patches overlap but whose patch edges
   fall on different features of a fine layer get uncorrelated shifts.
6. **Where $z$ does matter.** It sets which regime a given structure falls in.
   For a structure of scale $\ell$, the regime that produces shifts spans
   $\ell/(2\tan\theta_{max})\lesssim z\lesssim N\ell/(2\tan\theta_{max})$.
   Closer than that, the structure only distorts. Farther, it blurs each view.
7. **Pupil-fixed aberrations.** An aberration in the optics near a pupil
   plane, and defocus, give $\Phi(u)$ independent of $x_e$. They are shared
   exactly (in object space, $\ell\to\infty$).
8. **Conclusion, as stated in 6.1.**
   - The global stage corrects shifts with $\ell$ much larger than the field:
     the optics, smooth layers, and defocus.
   - The local stage corrects shifts with $\ell$ comparable to the emitter
     spacing. In tissue these come from cell-sized structures at depths in the
     range of item 6, which for cell-sized $\ell$ lie near the emitters.
   - Illustration only, with assumed $\tan\theta_{max}\approx0.4$, $N=7$ and
     $\ell\approx10~\mu$m: that range is about 12–90 µm above the beads, inside
     a 100–200 µm slice.
   - Cell-sized structures farther away blur the views rather than shift them.
     This is the precise sense of the "far from the source" framing: distance
     alone does not make an aberration shared, smoothness does.
9. **Limits of the argument.**
   - It ignores diffraction between the layer and the emitter (it needs
     features much larger than the wavelength), multiple scattering, and
     changes in intensity.
   - The local stage also needs $\ell$ larger than its matching window.
   - Gel: since 2026-12-03 the thesis says the homogeneous, smooth drop changes the aberration gradually (item 18).
