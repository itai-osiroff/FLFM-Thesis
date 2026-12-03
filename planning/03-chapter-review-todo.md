# Chapter 3 review: TODO list

> **Status:** active (review list; tick items as they are resolved)
>
> **Reviewed:** 2026-12-03 (F1 to F8 applied); 2026-12-03 (Part F rechecked after the edits: C3-24 and C3-25 replaced by F1 to F8); 2026-12-03 (C3-18 and C3-23 done: Section 3.3 repetition cut, A3 338 to 288/363); 2026-12-03 (C3-08 to C3-12 done; A2 back to 233/270, A3 338/363, B1 290/229 before the C3-14 closing, 346 with it); 2026-12-03 (C3-04 to C3-07 done; A1 274/270 and A2 278/270 now over their section caps, Part A within its total); 2026-12-03 (C3-20 done: short captions for the List of Figures); 2026-12-03 (C3-01 to C3-03 done; B1 now 266 words against 229); 2026-12-03 (strict review of titles, prose, progression, equations, figures and cross-links against the build of 2026-12-03 16:20)

Target: [03_light_field_microscope.tex](../overleaf/main/03_light_field_microscope.tex).
Line numbers refer to the file at commit `6c559d6`. Budget authority:
[revised-thesis-structure.md](revised-thesis-structure.md); section caps in
[03-light-field-model-plan.md](03-light-field-model-plan.md).

**Verdict:** needs revision. The physics argument and the A1 to A3 arc are
sound, and every design number reproduces. One number in B1 is derived from
the wrong equation, the chapter neither opens with its question nor closes, it
never links to Chapter 2 or Appendix C, and B1 is 30 words over its cap.

**Words now against caps** (inline math counted as one word, the method that
gives B1's recorded 229): S0 41/45, A1 267/270, A2 269/270, A3 272/363,
A4 447/480, B1 259/229. Rendered prose and equations about 3.5 of 4.2 pages.

## A. Scientific accuracy (do first)

- [x] **C3-01** (done 2026-12-03: field cited to Eq. (B.3) "on our full light path"; relay and sensor fill not named, author) B1 field from the wrong equation (`:144`). "Eq. (3.8) allows a
  field of about 530 µm": Eq. (3.8) assumes the views fill the sensor and gives
  about 790 µm ($N_{px}\Delta x_o/\alpha=4600\times0.343/2$). The 530 µm is
  Eq. (B.3) with the sensor fill $\eta\approx0.67$: the ×0.375 relay puts the
  22.5 mm pupil image on 8.4 mm of the 12.6 mm sensor. Fix: say the relay fills
  about two thirds of the sensor and cite Eq. (B.3) (Appendix C's table already
  does). About +15 words.
- [x] **C3-02** (done 2026-12-03: "Shorter lenslets form smaller views on the sensor, so the field spans fewer pixels") B1 causal gap (`:144`). Why do 55 mm lenslets set $\alpha$ to
  about 1.3? Add that $M_T\propto f_{MLA}$, so shorter lenslets shrink each view
  on the sensor (at the 82 mm cap $\alpha$ would be about 1.9, Appendix C.2).
  About +15 words.
- [x] **C3-03** (done 2026-12-03: "have an optical lateral resolution of 2.58 µm") "Our views therefore resolve 2.58 µm laterally" (`:146`).
  Appendix B.1 (`b_derivations.tex:38`) says the pixels limit this to about
  4 µm at $\alpha\approx1.3$ and calls 2.58 µm the optical value. Write "have an
  optical resolution of 2.58 µm". This respects the 2026-11-25 decision (no
  pixel term in the body; body numbers are optical design values).
- [x] **C3-04** (done 2026-12-03: "for a square pupil, to match the square lenslets of Section 3.2"; "For simplicity, we assume that the $N$ lenslets exactly fill the pupil, so that $NA_{view}=NA/N$ ... (Appendix B.2 treats a partial fill)"; = used after it, the Eq. 3.3 prefix and the "N views fill the pupil" clause dropped; B1 "with 7.5 in place of $N$") Name the two simplifications up front.
  (a) Square pupil (`:24`): Goodman's square-pupil criteria are used without
  saying why; the objective's pupil is round. "For simplicity, and to match the
  square sub-apertures of the views, we use...".
  (b) Exact fill (`:41`, `:56`-`:75`, `:146`): Section 3.3 assumes
  $D_{pupil}=N\,d_{MLA}$, stated only in a source comment and Appendix B.2.
  The body mixes ≈ and = (Eq. 3.3; "$NA=N\,NA_{view}$" at `:75`), and B1 then
  applies Eq. (3.2) with 7.5 although $N$ was defined as an odd integer. Add one
  sentence ("we assume the $N$ lenslets exactly fill the pupil; Appendix B.2
  treats a non-integer fill"), use = consistently after it, and in B1 say that
  $NA/NA_{view}=7.5$ takes the place of $N$. About +35 words.
- [x] **C3-05** (done 2026-12-03: "In the paraxial approximation ... At $NA=0.75$, $\tan\theta_{max}$ exceeds $\sin\theta_{max}$ by half, so this estimate is conservative (Appendix B.2)") Paraxial step at NA 0.75 (`:75`). "Taking
  $\tan\theta_{max}\approx\sin\theta_{max}$ paraxially": at
  $\theta_{max}\approx48.6^\circ$, tan is 1.13 against sin 0.75. Appendix B.2
  quantifies it (3.20 µm paraxial against 2.12 µm). Call the result a
  conservative estimate and point to Appendix B.2. About +10 words.
- [x] **C3-06** (done 2026-12-03, checked in the local PDFs: Guo p. 25585 lateral, p. 25586 axial, p. 25588 no overlap, p. 25592 pupil image, p. 25582 sampling rate; Cong p. 14 displacement $\Delta z\tan\theta$; no citation on the depth of field, whose convention differs from Guo's) Uncited design relations. Sections 3.3 and 3.4 cite nothing.
  The claim tracker (rows 23 to 25) names the inspected sources: Guo 2019
  (App. B, C, D, H) for per-view resolution, depth of field, no overlap and
  sampling; Cong 2017 (PDF p. 14) for $d_z\approx d_{xy}/\tan\theta_{max}$.
  Both keys are in `thesis.bib`. Do not cite Galdón 2022 (not read in full).
- [x] **C3-07** (done 2026-12-03: no source found for lenslet manufacturability; replaced by the design freedom Guo App. H uses: "Since $f_{FL}$ can be chosen, the relay also lets the pitch match an available lenslet array; in the pupil of our objective itself, the lenslets would be about 1 mm across.") Unsupported claim (`:109`): "This magnification also makes the
  lenslets practical to build, since in the pupil of our objective they would be
  about 1 mm across." Arrays of 1 mm pitch are common; the stated first reason
  (the pupil lies inside the objective) already carries the point. Reword (for
  example, the magnification brings the pitch and $f_{MLA}$ into the range of
  stock arrays) or cut.

## B. Cross-linkage

- [x] **C3-08** (done 2026-12-03: (a) 3.2 opens "A light-field microscope records the direction of the rays with a microlens array, at the cost of spatial resolution (Section 2.3)", the microlens-LFM and trade-off sentences cut; (b) B1 "Appendix C gives the parts, the limits behind each choice and the design table (Table C.1)"; (c) covered by the Appendix B.2 pointers added for C3-04 and C3-05, and no pointer to B.3, which holds the pixel term the body leaves out (2026-11-25 decision); (d) Appendix C.1: the spot is "sized to light the 550 µm field of view: about 500 µm across at the focal plane in the design, or about 550 µm when the design includes a 0.15 mm coverslip", from the illumination ray trace in `research-context/physical-system-composition.md`) Missing links out of the chapter.
  (a) Chapter 2: never referenced. The first two sentences of 3.2 (`:39`,
  microlens-based LFM and its spatial-angular trade-off) repeat Section 2.3 and
  Chapter 1. Replace them with "As described in Section 2.3, ..." (about -30
  words).
  (b) Appendix C: B1 never points to it, though Appendix C opens by pointing to
  Section 3.5. Add one pointer (parts, the limits behind each choice, the design
  table).
  (c) Appendix B.2/B.3: point from 3.3 to B.2 for the $\theta_{max}$ convention
  and the whole-view fill (covers C3-04b and C3-05).
  (d) Side check: Appendix C.1 says the 500 µm illumination spot "covers the
  field of view", but B1 images about 550 µm. Reconcile the wording there.
- [x] **C3-09** (done 2026-12-03: a view sees the emitters along rays at $\theta$, with $\sin\theta$ proportional to the distance of its sub-aperture from the pupil center, displaced by $\Delta z\tan\theta$; the parallax is zero in the central view, grows with that distance, in proportion to it paraxially, and is largest in the outermost view; Chapters 4 and 6 unchanged, now consistent) Parallax in proportion to the view's position. Chapter 4
  (`04_image_reconstruction.tex:19`, "the parallax of Section 3.3") and
  Chapter 6 (`06_discussion_and_conclusions.tex:38`) cite Section 3.3 for shifts
  that grow with the view's position, but 3.3 treats only the outermost view.
  Add one clause at `:75`: a view at angle $\theta$ sees the displacement
  $\Delta z\tan\theta$, largest in the outermost view. About +15 words.
- [x] **C3-10** (done 2026-12-03, author: "$N\times N$ views": the definition adds "so that the array forms $N\times N$ views"; "the number of views across the pupil"; "For $7\times7$ views"; "We chose $N=7$, that is, $7\times7$ views"; "Seven views across the 22.5 mm pupil image"; "Across the projected pupil, the $N$ views together span ...") "$N$ views" is ambiguous. $N$ counts views across the pupil
  (49 views in total; Chapter 4 uses $K\times K$ and $K^2$), but the text says
  "the number of views the FLFM produces" (`:56`), "For $N=7$ views" (`:98`),
  "We chose $N=7$ views" and "Seven views over the 22.5 mm pupil image"
  (`:142`). Write "views across the pupil" or "$7\times7$ views" at each.
- [x] **C3-11** (done 2026-12-03, author: "conventional" is the name: six uses in Chapter 3 and one in Appendix B.2; kept the defining "conventional wide-field fluorescence microscope" in 3.1, and "wide-field" in Chapters 2 and 6, where it names the imaging modality against scanning or confocal) One name for the comparison microscope. "Conventional" (3.1,
  Chapter 5) against "wide-field microscope" (`:56`, `:66`, `:75`, `:92`, `:98`)
  and "traditional microscope" (`:142`). The FLFM is itself wide-field, so use
  "conventional microscope" throughout.
- [x] **C3-12** (done 2026-12-03: sentence cut; nothing moved, since Chapter 4 and Appendix A work in pixel coordinates $(y,x)$ and use neither) Unused notation (`:41`). $(x_o,y_o)$, the sign of $z$ and
  $(u,v)$ are defined and never used anywhere in the thesis. Cut the sentence
  (about -35 words).

## C. Progression and titles

- [x] **C3-13** Done 2026-12-03: two-sentence opening (44 words), the pupil divided among lenslets, then what the views gain and cost and how that sets our design; stated, not as a rhetorical question. The opening (`:18`) is a roadmap, not the question the chapter
  answers (writing standard). Rewrite within the 45-word cap as the question:
  what an FLFM records, and what dividing the pupil among $N$ views gains in
  depth and costs in resolution and field.
- [x] **C3-14** Done 2026-12-03: closing paragraph after B1 (56 words): each view a small-aperture microscope ($N$ coarser, $N^2$ deeper), parallax between views, hand-off to Chapter 4. Counts against B1; see C3-26. The chapter has no ending; it stops on B1's numbers (`:146`).
  Add one or two sentences on what is established and what Chapter 4 uses from
  it: each view is a small-aperture microscope with resolution $\Delta x_{LF}$
  and depth of field $\mathrm{Range}_{z,LF}$; parallax shifts the views
  (Fig. 3.2); our values. About +40 words, funded by C3-08a and C3-12; needs
  C3-26.
- [x] **C3-15** Done 2026-12-03 (author approved): 3.4 now follows Fig. 3.3 component by component, after a two-sentence bridge; Eq. (3.7) is written on the full path, and the "carried to the full path" phrases in Appendices B.1 and C.2 were dropped. Original proposal: order 3.4 by component along Fig. 3.3, one paragraph each: pupil relay sets $D_{proj}$ and the pitch; lenslets set $f_{MLA}$ (Eq. 3.7 written in $f_{FL}/M$); camera relay and sensor set $p$ and the field. The idealized path stays in 3.2 only. Section 3.4 alternates between the two paths: paragraph 1 moves
  to the full path (Eq. 3.6, "$f_{obj}$ becomes $f_{FL}/M$ in the relations
  below"), paragraphs 2 and 3 return to the idealized path (Eq. 3.7 in
  $f_{obj}$, the Fig. 3.1 inset), and paragraph 4 returns to the full path.
  Author's call, since the relays were split on 2026-11-24: either keep
  paragraphs 1 to 3 idealized and move Eq. (3.6) into one closing full-path
  paragraph with both relays (the supervisor's recorded order), or keep the
  pupil relay first and write Eq. (3.7) in $f_{FL}/M$.
- [x] **C3-16** Done 2026-12-03 with C3-15: Eq. (3.8) ends in $N_{px}\Delta x_o/\alpha$, and the text says $N$ cancels. Show the key result of 3.4 (`:122`, `:125`). Extend Eq. (3.8)
  with $=N_{px}\Delta x_o/\alpha$ (the supervisor's form in the plan) and say
  that $N$ cancels: at fixed sampling the field does not depend on the number of
  views. The current "for a given $N$" hides this; Appendix B.1 already makes the
  point. About +10 words.
- [x] **C3-17** Section titles. 3.1 "Reminders: the conventional microscope":
  drop "Reminders". 3.3 "Resolution and depth of field in factors of $N$": the
  idiom is unusual and the math triggers two hyperref warnings in `thesis.log`
  (use, for example, "Resolution and depth of field of the views", or
  `\texorpdfstring`). 3.4 "Field of view and sensor specifications": the section
  specifies no sensor; the plan calls it "Field of view and sampling". 3.5 is
  fine. The chapter title is fixed by the structure file.
  Done 2026-12-03: "The conventional microscope", "Resolution and depth of
  field of the views", "Field of view and sampling"; labels unchanged; the
  hyperref warnings are gone.

## D. Equations and notation

- [x] **C3-18** Done 2026-12-03 (author: "lower the amount of repetition"): (a) already done with C3-04; (b) Eqs. (3.2) to (3.5) punctuated, and the blank lines before the displays in 3.3 dropped; (c) Eq. (3.2) is one line; (d) each statement now appears once: the lead-in names the trade-off without listing the factors; "$N$ times coarser" and "grows by $N^2$" after Eqs. (3.4) and (3.5) cut (the supervisor's rule, plan row A3); "Eq. (3.1) with $NA_{view}$ in place of $NA$" said once, the depth of field "in the same way"; the doubled distance-from-center clause in the parallax paragraph merged; $N$ separable planes said once, after Eq. (3.5), as the answer to 3.1's "the light field separates these two quantities", with the $7\times7$ numbers (22.4 µm depth of field against 3.2 µm axial resolution) in place of "seven depth planes". Section 3.3 338 to 288 words. Equation hygiene.
  (a) Eq. (3.3) repeats "$NA_{view}\approx NA/N\Rightarrow$", stated in the
  sentence before it; drop it.
  (b) Eqs. (3.2) to (3.5) end without punctuation; Eqs. (3.1) and (3.6) to
  (3.8) are punctuated. Make them consistent.
  (c) Eq. (3.2): the unnumbered line with the words "separable depth planes"
  inside the display; move the words to the prose or set the line properly.
  (d) "$N$ separable planes" is said three times in 3.3 (`:56`, Eq. 3.2,
  `:98`); keep one.
- [ ] **C3-19** Symbol typography (thesis-wide, mechanical; low priority).
  Multi-letter names in math italic read as products: $NA$ extracts from the PDF
  as "N A"; also $FOV$ and the subscripts view, MLA, pupil, obj, LF, proj, px,
  cam, max. $\mathrm{Range}$ is already upright, so the chapter is
  inconsistent with itself. Use `\mathrm{NA}`, `\mathrm{FOV}`,
  `_{\mathrm{view}}` and so on, ideally through macros, in Chapters 3, 4, 6 and
  Appendices B and C; also upright µm for `$\mu$m`. One pass with a build check.

## E. Figures

- [x] **C3-20** List of Figures. The three figures have no short caption, so the
  List of Figures prints each full 70 to 110-word caption; Chapters 4 and 5 use
  `\caption[short]{...}`. Add short titles ("The idealized light path of an
  FLFM.", "Axial resolution from parallax.", "The full light path of an FLFM.").
- [ ] **C3-21** Field image against the pitch. Figs. 3.1 and 3.3 draw the image
  of the field at 80% of the pitch (`\sfr=0.8`), and the 3.1 inset leaves a
  guard band, but 3.4 says $f_{MLA}$ is taken at the bound "so that the image of
  the field fills its pitch on the sensor and no pixel is left between the
  views". Draw it filling the pitch in Fig. 3.1, or add "drawn with a gap for
  clarity" to the caption.
- [x] **C3-22** Fig. 3.3 legibility (`figures/ch03/flfm-full-path.tex`). The
  $f_{obj}$ and $f_{MLA}$ labels are wider than their dimension segments, so the
  arrowheads run into the text; the top arrowhead of $D_{proj}$ touches the
  $d_{MLA}$ label. Check at print size (the drawing is scaled to text width).
  Done 2026-12-03: focal lengths marked with ticks at the planes and labels
  between them; $D_{proj}$ moved left of the $d_{MLA}$ label; smaller heads on
  the $d_{MLA}$ arrow. Checked at 300 dpi in the built page.

## F. Prose

- [x] **C3-23** Done 2026-12-03 with C3-18: the lead-in is two sentences into Eq. (3.2); "As discussed", "tradeoff", "the more views produced", "DOF" and "FLFM system" are gone. Rewrite the 3.3 lead-in (`:56`). It reads in another register:
  "As discussed in Section 3.2" (3.2 does not discuss it), "In Eq. (3.2) the
  tradeoff is apparent", "the more views produced", "depth of field (DOF), or
  range that is imaged well" (defined in 3.1; DOF is never used again), "FLFM
  system"; "tradeoff" against "trade-off" at `:39`.
- [x] **C3-24** Superseded 2026-12-03 by the Part F recheck below: of the four
  long sentences, only the closing (F1) is left; the other lint hits run across
  a displayed equation.
- [x] **C3-25** Superseded 2026-12-03 by F2 to F7 below ("the sensor's short
  side" is done; "traditional" became "conventional").

### Part F recheck (2026-12-03, after the C3-01 to C3-23 edits)

All done 2026-12-03 (author: F7 cuts the clause). B1 now 344 words (346 before); build clean.

Lint now: mean 23.4 words (was 23.9), one real sentence over 40 words.
Line numbers refer to the working copy of 2026-12-03.

- [x] **F1** Closing (`:144`, 54 words). Split after "depth of field" and
  start a new sentence for the parallax. In the last sentence "undoes it" can
  read as undoing Chapter 4; write "undoes the aberration".
- [x] **F2** `:41` "an odd integer when the array is centered on the optical
  axis, so that the array forms $N\times N$ views". An array centered on a
  lenslet boundary gives an even $N$, and oddness does not cause the
  $N\times N$ grid. Write "odd when a lenslet sits on the optical axis" and
  make the $N\times N$ views a separate clause.
- [x] **F3** `:43` "Designing an FLFM therefore starts from two choices":
  "therefore" does not follow from the fill assumption before it; and in
  "$N$ sets its performance", "its" has no clear owner. Drop "therefore";
  write "$N$ sets the performance of the views".
- [x] **F4** `:98` "the pupil relay sets the lenslet pitch, the lenslets their
  focal length, and the camera the field of view". The focal length is set by
  the no-overlap condition, not by the lenslets, and the camera relay of
  `:123` is missing from the list. Make the list match the section's four
  steps: pupil relay sets the pitch, the field sets $f_{MLA}$, the camera relay
  sets the pixel size, the sensor bounds the field.
- [x] **F5** `:92` "This is the diffraction limit of each view." Reads as the
  lateral limit. Write "This is the depth of field set by diffraction alone"
  (no pixel term, per the 2026-11-25 decision).
- [x] **F6** B1 opening (`:136`). The Appendix C pointer sits between "We start
  from the objective" and the tube lens, breaking the chain of given parts;
  move it to the end of the paragraph. "sized for our table" and "The views
  divide this image; the field divides the camera's pixels" stay cryptic;
  say what each choice fixes, in plain words.
- [x] **F7** `:138` "each stays fine enough to compare the reconstruction with
  a conventional microscope imaging the same scene" does not say what the
  comparison needs. Name the criterion (for example, a view resolution of the
  order of the 2 µm beads, which `:142` already gives), or cut the clause.
- [x] **F8** Optional, parallax paragraph (`:70`, six sentences). "A view sees
  them ... it sees them displaced" repeats "sees", and "the paraxial
  approximation" is introduced twice. Tighten without losing the
  $\Delta z\tan\theta$ relation or the citations.

## G. Budget and bookkeeping

- [ ] **C3-26** B1 is 30 words over its cap: 259 against 229 (paragraph 4 is 69
  against 35, after the 2026-12-03 edit; the writing log flagged it). The
  chapter is under its 4.2-page target, and A3 has about 90 spare words.
  Author decision: move cap within the chapter (departure-table row, as for
  Chapter 2 on 2026-12-03) or trim. C3-08a and C3-12 free about 65 words; C3-01,
  -02, -04, -05, -09, -14 and -16 add about 140.
- [ ] **C3-27** The Notation and Abbreviations page is empty (no glossary
  entries), although Chapter 3 introduces most of the thesis's symbols.
  Thesis-wide and low priority: fill it, or drop it with the template's
  `noabbrevs` option.

Applying every item mechanically would add about 75 words net to a chapter
whose B1 is already over its cap, and C3-15 would undo the author's 2026-11-24
relay split; C3-19 is a thesis-wide pass, not a Chapter 3 edit.
