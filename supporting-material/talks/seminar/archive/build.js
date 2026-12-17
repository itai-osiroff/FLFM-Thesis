// Builds the seminar deck scaffold from slides.js and notes.md.
//
//   cd supporting-material/talks/seminar
//   npm install        # once: pptxgenjs into ./node_modules
//   node build.js      # writes seminar.pptx and prints the notes budget table
//
// Design: docs/superpowers/specs/2026-12-06-seminar-talk-design.md
// Every visual is still a dashed placeholder box naming what goes there and
// how it animates. Replace boxes slide by slide; each has a name in the
// Selection Pane like "14-drawing-1".

const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");
const { applyTheme } = require("./apply_theme.js");
const { slides } = require("./slides.js");

const OUT = path.join(__dirname, "seminar.pptx");

// ------------------------------------------------------------------ theme
// Dark ink for title and closing slides, white content slides. The accents
// follow the thesis figures: fluorescent green, and the orange and cyan of
// the inset boxes.
const THEME = {
  name: "FLFM Seminar",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1B1F24", // body text
    lt1: "FFFFFF",
    dk2: "0E1A24", // dark slide background
    lt2: "EEF2F5", // placeholder and backup tint
    accent1: "2BB673", // fluorescent green
    accent2: "E8862A", // orange inset
    accent3: "1FA9D6", // cyan inset
    accent4: "6B7785", // muted slate
    accent5: "C9D3DC", // light rule / borders
    accent6: "F2C14E", // highlight
    hlink: "1FA9D6",
    folHlink: "6B7785",
  },
};

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5 in
pres.title = "FLFM seminar";
pres.author = "Itai Osiroff";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const C = pres.SchemeColor;

// ------------------------------------------------------------------ motif
// A 7x7 grid of dots, the views of the FLFM. As in the real raw frame, the
// corner views are nearly dark and the edge views dimmer than the center.
function viewGrid(slide, x, y, pitch, dot) {
  for (let r = 0; r < 7; r++) {
    for (let c = 0; c < 7; c++) {
      const edge = r === 0 || r === 6 || c === 0 || c === 6;
      const corner = (r === 0 || r === 6) && (c === 0 || c === 6);
      slide.addShape(pres.shapes.OVAL, {
        x: x + c * pitch, y: y + r * pitch, w: dot, h: dot,
        fill: { color: C.accent1, transparency: corner ? 88 : edge ? 55 : 0 },
        line: { type: "none" },
        objectName: `motif-view-${r + 1}-${c + 1}`,
      });
    }
  }
}

// ------------------------------------------------------------------ layouts
const TAG = { x: 0.6, y: 6.98, w: 9, h: 0.32 };

pres.defineSlideMaster({
  title: "TITLE",
  background: { color: C.text2 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.8, y: 1.7, w: 9.0, h: 2.3, fontFace: THEME.headFontFace, fontSize: 34, bold: true, color: C.background1, valign: "bottom", align: "left", margin: 0 }, text: "Title" } },
    { placeholder: { options: { name: "subtitle", type: "body", x: 0.8, y: 4.3, w: 9.0, h: 1.6, fontSize: 16, color: C.accent5, valign: "top", align: "left", margin: 0 }, text: "Subtitle" } },
  ],
});

pres.defineSlideMaster({
  title: "DIVIDER",
  background: { color: C.text2 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 4.3, w: 12.13, h: 1.0, fontFace: THEME.headFontFace, fontSize: 36, bold: true, color: C.background1, align: "center", margin: 0 }, text: "Section" } },
  ],
});

function contentLayout(name, bg) {
  pres.defineSlideMaster({
    title: name,
    background: { color: bg },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.35, w: 12.13, h: 0.9, fontFace: THEME.headFontFace, fontSize: 28, bold: true, color: C.text1, valign: "middle", align: "left", margin: 0 }, text: "Slide title" } },
      { placeholder: { options: { name: "tag", type: "body", ...TAG, fontSize: 11, color: C.accent4, valign: "middle", margin: 0 }, text: "segment" } },
    ],
  });
}
contentLayout("CONTENT", C.background1);
contentLayout("BACKUP", C.background2);

// ------------------------------------------------------------------ regions
const X0 = 0.6, Y0 = 1.45, W = 12.133, H = 5.3, G = 0.3;
const half = (W - G) / 2, third = (W - 2 * G) / 3;
const ARRANGEMENTS = {
  one: [[X0, Y0, W, H]],
  pair: [[X0, Y0, half, H], [X0 + half + G, Y0, half, H]],
  textViz: [[X0, Y0, 4.5, H], [X0 + 4.5 + G, Y0, W - 4.5 - G, H]],
  vizEq: [[X0, Y0, W, H - 1.3], [X0, Y0 + H - 1.0, W, 1.0]],
  core: [[X0, Y0, 7.6, H - 1.3], [X0 + 7.6 + G, Y0, W - 7.6 - G, H - 1.3], [X0, Y0 + H - 1.0, W, 1.0]],
  trio: [0, 1, 2].map((i) => [X0 + i * (third + G), Y0, third, H]),
  trioChart: [...[0, 1, 2].map((i) => [X0 + i * (third + G), Y0, third, 3.0]), [X0, Y0 + 3.3, W, H - 3.3]],
  table: [[X0, Y0, W, H]],
  vizTable: [[X0, Y0, W, 1.8], [X0, Y0 + 2.1, W, H - 2.1]],
};

// Border color of a placeholder box, by what it will become.
const KIND_COLOR = {
  IMAGE: C.accent3, DRAWING: C.accent1, CHART: C.accent2,
  EQUATION: C.accent6, TEXT: C.accent4, TABLE: C.accent4,
};
const KIND_LABEL = {
  IMAGE: "IMAGE", DRAWING: "DRAWING  (native shapes)", CHART: "CHART  (native)",
  EQUATION: "EQUATION  (native)", TEXT: "TEXT", TABLE: "TABLE  (native)",
};

function placeholderBox(slide, s, box, i, [x, y, w, h]) {
  const runs = [
    { text: KIND_LABEL[box.kind], options: { bold: true, fontSize: 12, color: C.text1, breakLine: true } },
    { text: box.what, options: { fontSize: 12, color: C.text1, breakLine: !!box.anim } },
  ];
  if (box.anim) runs.push({ text: "Animation: " + box.anim, options: { fontSize: 11, italic: true, color: C.accent4 } });
  slide.addText(runs, {
    shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: 0.06,
    x, y, w, h,
    fill: { color: s.layout === "BACKUP" ? C.background1 : C.background2 },
    line: { color: KIND_COLOR[box.kind], width: 1.25, dashType: "dash" },
    margin: 10, valign: "middle", align: "left",
    objectName: `${s.id}-${box.kind.toLowerCase()}-${i + 1}`,
  });
}

function requirementsTable(slide, s, box, [x, y, w, h]) {
  const head = [{ text: "", options: {} }, ...s.table.columns.map((c) => ({ text: c, options: { bold: true, color: C.background1, fill: { color: C.text2 } } }))];
  const body = s.table.rows.map((r) => [
    { text: r, options: { bold: true } },
    ...s.table.columns.map(() => ({ text: "", options: {} })),
  ]);
  const rowH = 0.55;
  slide.addTable([head, ...body], {
    x, y, w, colW: [2.6, ...s.table.columns.map(() => (w - 2.6) / s.table.columns.length)],
    rowH, fontSize: 14, color: C.text1, valign: "middle", align: "left",
    border: { type: "solid", pt: 1, color: THEME.colors.accent5 },
    objectName: `${s.id}-table`,
  });
  const used = rowH * (s.table.rows.length + 1) + 0.25;
  const capH = Math.min(1.0, h - used);
  if (capH > 0.3) placeholderBox(slide, s, { ...box, what: box.what }, 0, [x, y + used, w, capH]);
}

// ------------------------------------------------------------------ notes
function readNotes(file) {
  const text = fs.readFileSync(file, "utf8");
  const notes = {};
  const parts = text.split(/^## +(\S+)\s*$/m);
  for (let i = 1; i < parts.length; i += 2) notes[parts[i]] = parts[i + 1].trim();
  return notes;
}
const countWords = (t) => t.split("\n").filter((l) => !l.trim().startsWith("[")).join(" ").split(/\s+/).filter(Boolean).length;

// ------------------------------------------------------------------ build
const notes = readNotes(path.join(__dirname, "notes.md"));
let section = null;
const report = [];

for (const s of slides) {
  if (s.section !== section) {
    pres.addSection({ title: s.section });
    section = s.section;
  }
  const slide = pres.addSlide({ masterName: s.layout, sectionTitle: s.section });
  slide.addText(s.title, { placeholder: "title" });

  if (s.layout === "TITLE") {
    slide.addText(s.subtitle || "", { placeholder: "subtitle" });
    viewGrid(slide, 10.35, 2.0, 0.36, 0.22);
  } else if (s.layout === "DIVIDER") {
    viewGrid(slide, 5.6, 1.4, 0.36, 0.22);
  } else if (s.layout === "CONTENT" || s.layout === "BACKUP") {
    const seg = s.section.replace(/^\d+\.\s*/, "");
    slide.addText(`${s.id}  ·  ${seg}${s.optional ? "  ·  optional" : ""}`, { placeholder: "tag" });
    const regions = ARRANGEMENTS[s.arrange];
    if (!regions) throw new Error(`slide ${s.id}: unknown arrangement "${s.arrange}"`);
    if (regions.length !== s.boxes.length) throw new Error(`slide ${s.id}: ${s.boxes.length} boxes for ${regions.length} regions`);
    s.boxes.forEach((box, i) => {
      if (box.kind === "TABLE" && s.table) requirementsTable(slide, s, box, regions[i]);
      else placeholderBox(slide, s, box, i, regions[i]);
    });
  }

  const n = notes[s.id];
  if (n === undefined) console.warn(`warning: no notes block "## ${s.id}" in notes.md`);
  slide.addNotes(n || "");
  if (s.words) report.push({ id: s.id, words: countWords(n || ""), budget: s.words, anim: s.anim, optional: !!s.optional });
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);

  // Notes against the design's budgets, and live time at 140 wpm + anim + 5 s.
  let w = 0, b = 0, live = 0;
  console.log("slide  words / budget   anim(s)");
  for (const r of report) {
    console.log(`${r.id.padEnd(5)}  ${String(r.words).padStart(5)} / ${String(r.budget).padEnd(6)}  ${String(r.anim).padStart(4)}${r.optional ? "   (optional)" : ""}`);
    if (!r.optional) {
      w += r.words; b += r.budget;
      live += (r.words / 140) * 60 + r.anim + 5;
    }
  }
  console.log(`core   ${String(w).padStart(5)} / ${b}   live about ${(live / 60).toFixed(1)} min at the current notes`);
  console.log(`wrote ${OUT}`);
})();
