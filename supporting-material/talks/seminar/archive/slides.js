// Slide outline of the seminar deck, one entry per slide of
// docs/superpowers/specs/2026-12-06-seminar-talk-design.md ("The talk" and
// "Backup slides"). Slide ids keep the design's numbers, so the defense
// dossier's references hold; removed numbers (10, 11, 12, 17, 19, 22, 24, 28,
// 30) are simply absent.
//
// Fields:
//   id        slide number in the design ("7a" and "B1" are ids too)
//   section   PowerPoint section (one per segment of the design)
//   layout    TITLE | CONTENT | BACKUP | DIVIDER   (see build.js)
//   title     working title (each states the slide's message; edit freely)
//   arrange   how the content area is split (see ARRANGEMENTS in build.js)
//   boxes     what fills each region, in order: { kind, what, anim }
//             kind: IMAGE | DRAWING | CHART | EQUATION | TEXT | TABLE
//   words     speaker-notes budget from the design
//   anim      animation or build time in seconds from the design
//   optional  true for slides the author decides on at rehearsal
//
// Notes live in notes.md, under "## <id>".

const S = {
  problem: "1. The problem",
  today: "2. How it is corrected today",
  lf: "3. Light fields",
  shifts: "4. Aberrations as shifts",
  instrument: "5. Our instrument",
  recon: "6. Reconstruction",
  results: "7. Results",
  next: "8. Discussion and what's next",
  backup: "Backup",
};

const REQUIREMENTS = ["One capture", "No PSF", "No extra hardware", "Correction varies across the image"];

const slides = [
  // ---------------------------------------------------------------- 1. The problem
  {
    id: "1", section: S.problem, layout: "TITLE", words: 40, anim: 0,
    title: "Light Field Microscopy for High-Speed High-Fidelity Recovery of Aberrated Fluorescent Scenes",
    subtitle: "Itai Osiroff  ·  M.Sc. seminar\nSupervisor: Prof. Anat Levin  ·  Faculty of Electrical and Computer Engineering, Technion\n[date]",
  },
  {
    id: "2", section: S.problem, layout: "CONTENT", words: 140, anim: 15,
    title: "The sample blurs the beads, and differently in each place",
    arrange: "pair",
    boxes: [
      { kind: "IMAGE", what: "Conventional camera, through the gel: conventional panel of fig:trio-eyedrop-dense6 (arcs near the top, short streaks near the bottom)", anim: "Zoom to the top arcs, then to the bottom streaks, in both panels at once" },
      { kind: "IMAGE", what: "Validation camera, from below, without the gel: same field, candidate-outputs/figures-source/validation_17_6_dense6_eyedrop/selected/assets/", anim: "Zooms in step with the left panel" },
    ],
  },
  {
    id: "3", section: S.problem, layout: "CONTENT", words: 100, anim: 15,
    title: "Imaging a 3D sample plane by plane is slow",
    arrange: "textViz",
    boxes: [
      { kind: "TEXT", what: "Two short lines: fluorescence (excite at one color, image the glow at another); biology is 3D, and plane-by-plane imaging is slow and exposes the sample to more light" },
      { kind: "DRAWING", what: "A simple stack of planes, native shapes", anim: "Planes build one at a time (fade), to show the scanning" },
    ],
  },
  {
    id: "4", section: S.problem, layout: "CONTENT", words: 140, anim: 20,
    title: "The sample dents the wave, differently in each place",
    arrange: "one",
    boxes: [
      { kind: "DRAWING", what: "fig:aberration-segments without lenslets or fit, redrawn (overleaf/figures/ch04/aberration-segments.tex)", anim: "Morph: the wavefront grows from the emitter and dents as it crosses the sample. Build 2: a second emitter with its own dents (animation priority 3)" },
    ],
  },

  // ---------------------------------------------------------------- 2. How it is corrected today
  {
    id: "5", section: S.today, layout: "CONTENT", words: 130, anim: 10,
    title: "Deconvolution needs a PSF for every region",
    arrange: "pair",
    boxes: [
      { kind: "DRAWING", what: "A sharp spot blurring into the point spread function (PSF), using the beads of slide 2", anim: "Fade: point, then blur" },
      { kind: "DRAWING", what: "The image cut into a grid of regions, a \"?\" over each", anim: "Fade builds, region by region" },
    ],
  },
  {
    id: "6", section: S.today, layout: "CONTENT", words: 150, anim: 25,
    title: "Adaptive optics: extra hardware, one region at a time",
    arrange: "one",
    boxes: [
      { kind: "DRAWING", what: "fig:flfm-path relabeled as a Shack–Hartmann sensor (overleaf/figures/ch03/flfm-simple-path.tex), with a deformable mirror", anim: "Morph: a dented wave hits the mirror, the mirror bends, the wave leaves flat. Build 2: the corrected region lights up, the rest of the field stays dim" },
    ],
  },
  {
    id: "7", section: S.today, layout: "CONTENT", words: 80, anim: 10,
    title: "What we want",
    arrange: "table",
    table: { columns: REQUIREMENTS, rows: ["Deconvolution", "Adaptive optics", "What we want"] },
    boxes: [
      { kind: "TABLE", what: "Requirements table (Chapter 2 opening), built row by row; the \"What we want\" row stays empty until slide 27", anim: "Row-by-row fade" },
    ],
  },
  {
    id: "7a", section: S.today, layout: "CONTENT", words: 30, anim: 0, optional: true,
    title: "Still to come",
    arrange: "one",
    boxes: [
      { kind: "TEXT", what: "Optional agenda (decide at rehearsal): Light fields · Aberrations as shifts · Our instrument · Reconstruction · Results · Discussion and what's next" },
    ],
  },

  // ---------------------------------------------------------------- 3. Light fields
  {
    id: "8", section: S.lf, layout: "CONTENT", words: 110, anim: 10,
    title: "A light field keeps the parts of the aperture apart",
    arrange: "pair",
    boxes: [
      { kind: "DRAWING", what: "Normal camera: the pupil in colored parts, all merging into one blur", anim: "Morph: the colors merge" },
      { kind: "DRAWING", what: "Light-field microscope (LFM): the same colored parts land apart", anim: "Morph: the colors land apart" },
    ],
  },
  {
    id: "9", section: S.lf, layout: "CONTENT", words: 140, anim: 25,
    title: "The FLFM: one view per piece of the aperture",
    arrange: "pair",
    boxes: [
      { kind: "DRAWING", what: "fig:flfm-path, idealized, no relays, redrawn (overleaf/figures/ch03/flfm-simple-path.tex); reveal it is the sensor drawing of slide 6", anim: "Morph: the lens array slides into the aperture, the rays split, the views appear one by one" },
      { kind: "IMAGE", what: "fig:raw-capture (a): the raw frame of our microscope (overleaf/figures/ch03/raw-capture.pdf)", anim: "Fade in after the drawing" },
    ],
  },

  // ---------------------------------------------------------------- 4. Aberrations as shifts
  {
    id: "13", section: S.shifts, layout: "CONTENT", words: 130, anim: 10,
    title: "Over one small lens, the dent is nearly a tilt",
    arrange: "one",
    boxes: [
      { kind: "DRAWING", what: "fig:aberration-segments (a), redrawn (overleaf/figures/ch04/aberration-segments.tex)", anim: "Wipe: the straight green fit is drawn lens by lens over the dented wave" },
    ],
  },
  {
    id: "14", section: S.shifts, layout: "CONTENT", words: 230, anim: 50,
    title: "A tilt slides the view: align the views, then average",
    arrange: "core",
    boxes: [
      { kind: "DRAWING", what: "The core animation (animation priority 1)", anim: "Morph 1: a tilted segment slides its view. Morph 2: seven copies of a bead slide together and sum into an arc. Morph 3: the same copies, kept apart, slide back and stack into a dot" },
      { kind: "IMAGE", what: "fig:raw-capture (b, c): the same window in the center and top views", anim: "Build 5: the two crops flicker in place against a fixed crosshair" },
      { kind: "EQUATION", what: "f(x − a)  ⟷  e^(−i2πua) F(u)   (Fourier shift theorem; native PowerPoint equation)", anim: "Build 4: the phase term highlighted" },
    ],
  },
  {
    id: "15", section: S.shifts, layout: "CONTENT", words: 110, anim: 20,
    title: "Defocus slides each view in proportion to its position",
    arrange: "vizEq",
    boxes: [
      { kind: "DRAWING", what: "A bowl-shaped wave, its tilts growing outward, and the views sliding in proportion", anim: "Morph: the views slide in proportion to their position. Depth slide of its own still open (TODO 6.4)" },
      { kind: "EQUATION", what: "phase ∝ r²   ⇒   slope ∝ r   (native PowerPoint equation)", anim: "Fade in after the Morph" },
    ],
  },
  {
    id: "16", section: S.shifts, layout: "CONTENT", words: 90, anim: 5,
    title: "Different emitters, different shifts",
    arrange: "one",
    boxes: [
      { kind: "DRAWING", what: "fig:aberration-segments (b), redrawn", anim: "Build: the second emitter appears with its own fit and arrows" },
    ],
  },

  // ---------------------------------------------------------------- 5. Our instrument
  {
    id: "18", section: S.instrument, layout: "CONTENT", words: 140, anim: 15,
    title: "Our microscope: 7×7 views over about 550 µm",
    arrange: "one",
    boxes: [
      { kind: "DRAWING", what: "fig:flfm-full-path simplified to the idealized path with no relays, redrawn (overleaf/figures/ch03/flfm-full-path.tex); numbers: N = 7, 2.58 µm per view, about 550 µm of field", anim: "Build: the path draws left to right. Morph: the flip mirror turns, light goes to the normal camera. Build: the validation camera appears below the slide" },
    ],
  },

  // ---------------------------------------------------------------- 6. Reconstruction
  {
    id: "20", section: S.recon, layout: "CONTENT", words: 190, anim: 50,
    title: "Global, then local",
    arrange: "core",
    boxes: [
      { kind: "DRAWING", what: "fig:raw-capture (a) cut into its 49 views (animation priority 2)", anim: "Morph: the grid lifts the views off the frame into a stack; the views slide into register; their average fades in; small per-pixel arrows appear for the local stage" },
      { kind: "DRAWING", what: "Simplified fig:reconstruction-sequence (overleaf/figures/ch04/reconstruction-sequence.tex)", anim: "Last build" },
      { kind: "EQUATION", what: "d^g_ij = argmax_s Σ V_cc(y,x) V_ij(y − s_y, x − s_x)        I_rect = (1/N²) Σ_ij V^ℓ_ij   (native PowerPoint equations)", anim: "Each appears with its stage" },
    ],
  },
  {
    id: "21", section: S.recon, layout: "CONTENT", words: 140, anim: 25,
    title: "One shift per view is not enough",
    arrange: "one",
    boxes: [
      { kind: "DRAWING", what: "fig:single-view-alignment panels, redrawn as a sequence (overleaf/figures/ch04/single-view-alignment.pdf)", anim: "Motion: global alignment moves both regions by the same amount. Build: what is left points in opposite directions. Morph: the local stage brings each region into place" },
    ],
  },

  // ---------------------------------------------------------------- 7. Results
  {
    id: "23", section: S.results, layout: "CONTENT", words: 190, anim: 35,
    title: "Gel drop: global alignment does most of the work",
    arrange: "trioChart",
    boxes: [
      { kind: "IMAGE", what: "Conventional (fig:trio-eyedrop-dense6)", anim: "Fade in place: conventional, then after global alignment, then final; then the panels slide apart into the trio" },
      { kind: "IMAGE", what: "After global alignment (G)" },
      { kind: "IMAGE", what: "Final (I_rect); orange inset zooms" },
      { kind: "CHART", what: "Native line chart from overleaf/figures/ch05/profile-eyedrop-dense6.csv (dip about 0.72 → 0.60 → 0.45)", anim: "Wipe: the three curves one at a time" },
    ],
  },
  {
    id: "25", section: S.results, layout: "CONTENT", words: 170, anim: 35,
    title: "First tissue slice: local refinement matters more",
    arrange: "trioChart",
    boxes: [
      { kind: "IMAGE", what: "Conventional (fig:trio-chicken-sparse)", anim: "Same fade sequence as slide 23" },
      { kind: "IMAGE", what: "After global alignment (G)" },
      { kind: "IMAGE", what: "Final (I_rect)" },
      { kind: "CHART", what: "Native line chart from overleaf/figures/ch05/profile-chicken-sparse.csv (one hump → two peaks; dip about 0.74 → 0.58)", anim: "Wipe, one curve at a time" },
    ],
  },
  {
    id: "26", section: S.results, layout: "CONTENT", words: 100, anim: 15,
    title: "Second tissue slice: a different division of labor",
    arrange: "trio",
    boxes: [
      { kind: "IMAGE", what: "Conventional (fig:trio-chicken-dense)", anim: "Same fade sequence as slide 23; no profile" },
      { kind: "IMAGE", what: "After global alignment (G)" },
      { kind: "IMAGE", what: "Final (I_rect)" },
    ],
  },

  // ---------------------------------------------------------------- 8. Discussion and what's next
  {
    id: "27", section: S.next, layout: "CONTENT", words: 210, anim: 25,
    title: "Discussion",
    arrange: "vizTable",
    table: { columns: REQUIREMENTS, rows: ["Deconvolution", "Adaptive optics", "This work"] },
    boxes: [
      { kind: "DRAWING", what: "Two light cones widening from two emitters toward a dented layer", anim: "Morph: with the layer far away the footprints overlap; with it close they separate" },
      { kind: "TABLE", what: "The requirements table of slide 7 returns; the \"This work\" row fills in", anim: "Build 2: check by check" },
    ],
  },
  {
    id: "29", section: S.next, layout: "CONTENT", words: 140, anim: 10,
    title: "What's next",
    arrange: "textViz",
    boxes: [
      { kind: "TEXT", what: "Two directions: 3D scenes (an all-in-focus image, then a true 3D reconstruction from a corrected focal stack); structured illumination (thin sections, easier alignment of realistic samples, about nine captures instead of one)", anim: "Fade builds, one per direction" },
      { kind: "IMAGE", what: "fig:axial-parallax, small (overleaf/figures/ch03/axial-parallax.tex)" },
    ],
  },
  {
    id: "31", section: S.next, layout: "TITLE", words: 20, anim: 0,
    title: "Questions",
    subtitle: "Light Field Microscopy for High-Speed High-Fidelity Recovery of Aberrated Fluorescent Scenes\nItai Osiroff  ·  Supervisor: Prof. Anat Levin",
  },

  // ---------------------------------------------------------------- Backup
  { id: "B0", section: S.backup, layout: "DIVIDER", title: "Backup" },
  {
    id: "B1", section: S.backup, layout: "BACKUP", title: "Splitting the aperture, and depth from parallax", arrange: "one",
    boxes: [{ kind: "DRAWING", what: "NA as the cone of angles; each view gets 1/N of it: N times blurrier, focus N² times deeper (Δx = λ/2NA, Range_z = λ/2NA², eq:factors-of-n); cone Morph of the former slide 10; fig:axial-parallax; axial resolution N times coarser; ideal 7×7 numbers (axial range about 22.4 µm, planes about 3.2 µm apart, about N depth planes per capture)" }],
  },
  {
    id: "B2", section: S.backup, layout: "BACKUP", title: "Field of view and sampling", arrange: "one",
    boxes: [{ kind: "DRAWING", what: "α, and the pixel count alone bounds the field (eq:fov-pixels), with the idealized-path limits that the relays remove" }],
  },
  {
    id: "B3", section: S.backup, layout: "BACKUP", title: "Design table", arrange: "one",
    boxes: [{ kind: "TABLE", what: "Design table from Appendix C, including the as-built axial numbers" }],
  },
  {
    id: "B4", section: S.backup, layout: "BACKUP", title: "Global cross-correlation, local score, settings", arrange: "one",
    boxes: [{ kind: "EQUATION", what: "Chapter 4 and Appendix A: global cross-correlation, local score, settings" }],
  },
  {
    id: "B5", section: S.backup, layout: "BACKUP", title: "The second gel field", arrange: "one",
    boxes: [{ kind: "IMAGE", what: "fig:trio-eyedrop-dense7, full size (overleaf/figures/ch05/trio-eyedrop-dense7.pdf)" }],
  },
  {
    id: "B6", section: S.backup, layout: "BACKUP", title: "Assumptions of the method", arrange: "one",
    boxes: [{ kind: "TEXT", what: "Corresponding structure visible in enough views; shifts within the search bounds; a suitable central reference" }],
  },
  {
    id: "B7", section: S.backup, layout: "BACKUP", title: "The full optical path", arrange: "one",
    boxes: [{ kind: "DRAWING", what: "Full path with both cameras and the relays (Appendix C; overleaf/figures/ch03/flfm-full-path.tex)" }],
  },
  {
    id: "B8", section: S.backup, layout: "BACKUP", title: "Earlier work on splitting the pupil", arrange: "one",
    boxes: [{ kind: "TEXT", what: "Ji et al. 2010; Scrimgeour and Curtis 2012; digital correction in a scanning light-field microscope (Wu et al. 2021), against the single exposure of the FLFM" }],
  },
  {
    id: "B9", section: S.backup, layout: "BACKUP", title: "Where this could lead", arrange: "one",
    boxes: [{ kind: "TEXT", what: "Vision, not result: neuronal activity in vivo and in real time from fast single-exposure light fields; more ambitiously, non-invasive high-resolution imaging. Say first that structured illumination gives up the single exposure" }],
  },
  {
    id: "B10", section: S.backup, layout: "BACKUP", title: "Validation camera, first tissue slice", arrange: "one",
    boxes: [{ kind: "IMAGE", what: "validation_2_7_sparse_chicken (candidate-outputs/figures-source/), only if \"how do you know the beads are real?\" comes up and the supervisor approves showing it" }],
  },
];

module.exports = { slides, SECTIONS: S };
