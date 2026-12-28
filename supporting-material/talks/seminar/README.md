# Seminar deck

> **Status:** active
>
> **Reviewed:** 2026-12-28 (14g is now backup B12; raw frame in `tools/raw_frame.py`); 2026-12-28 (slide 15 is now backup B11); 2026-12-28 (slide 13 is a run of three, 13a to 13c, and 14a follows it by Morph); 2026-12-27 (slides 8, 9a, 13 and 16 in `tools/scene.py`, computed blurs in `tools/blur.py`); 2026-12-27 (slide 6: the wavefront sensor as a closed box); 2026-12-27 (slide 3 moved into 29); 2026-12-27 (slides 3, 5, 7, 27 and 29: `tools/frames.py`; table rows); 2026-12-23 (slides 20 and 21: `tools/reconstruct.py` and its images; the picture stacks of 20d and 21b); 2026-12-22 (light-path drawings in `tools/lightpath.py`; areas with a curved edge under Morph); 2026-12-22 (slide ids no longer in ascending order); 2026-12-22 (drawing helpers in `tools/`; fixed frames for curves under Morph); 2026-12-22 (opaque fills under Morph; Morph runs and the image manifest); 2026-12-17 (black background; seminar.pptx made the master; the generator is archived; text export added)

The PowerPoint deck for the seminar talk. The design is in
`docs/superpowers/specs/2026-12-06-seminar-talk-design.md`.

**`seminar.pptx` is the master.** It is the only source of the slides and of
the speaker notes. Anat and the author both edit it directly in PowerPoint.
No script rebuilds it.

## Files

| File | What it is |
|---|---|
| `seminar.pptx` | The deck, the master |
| `export-text.py` | Writes `seminar-text.md` from the deck and prints the notes word counts against the design budgets |
| `seminar-text.md` | Text copy of the deck: each slide's number, design id, title, text, tables and speaker notes. Generated, never edited by hand. It exists so that Git diffs show what changed |
| `image-manifest.json` | Source, processing and hash of every data image in the deck |
| `tools/deckdraw.py` | Drawing helpers for the native-shape drawings (waves, tilts, lenses, views, equations, click builds), saved from slide 14 and used for slides 4, 13, 15 and 16. Its `install` replaces only the slides of the design ids it is given and writes a new file. A library, not a generator: running it again over a slide would discard edits made there in PowerPoint |
| `tools/lightpath.py` | The light-path drawings of slides 6 and 18, on top of `deckdraw.py`. Also a library: running a drawing again over its slide would discard edits made there in PowerPoint |
| `tools/reconstruct.py` | The drawings of slides 20 and 21, on top of the two above. Its `build` also adds the image files to the deck. Also a library, with the same warning |
| `tools/frames.py` | The drawings of slides 5, 7, 27 and 29, on top of the first two. Its `build` takes the images of 5b from slide 2. Also a library, with the same warning |
| `tools/scene.py` | The drawings of slides 8, 9a, 13 and 16: one line from the sample and its emitters through the objective to the lenses. Its `build` also adds the blurred pictures. Also a library, with the same warning |
| `tools/blur.py` | Computes the blurred image of one emitter from its drawn wave, for 5a, 6a, 6c and slide 8. Schematic, no measured data |
| `tools/reconstruct_images.py` | Exports the images of slides 20 and 21 from the saved run and the capture of the first gel scene. It reads the run and never reruns it |
| `archive/` | The pptxgenjs generator that built the first scaffold on 2026-12-17, plus its draft notes. Frozen: do not rerun it (see `archive/README.md`) |

## Editing the deck

- **In PowerPoint**: open `seminar.pptx`, edit, save.
- **By Claude, in place**:
  1. Unpack the `.pptx`, edit the slide XML, and repack.
  2. Validate by opening the deck through PowerPoint COM and exporting it to PDF. Check that it opens without a repair prompt and that the slides render correctly.
  3. Run the export.
- After any edit, refresh the text copy:

  ```powershell
  python supporting-material/talks/seminar/export-text.py supporting-material/talks/seminar/seminar.pptx supporting-material/talks/seminar/seminar-text.md
  ```

  Run from this folder, `python export-text.py` does the same. The script uses only the Python standard library. Close the deck in PowerPoint first only if it has unsaved changes you want included.

## Round trip with Anat

- **Before sending a version to her**:
  1. Run the export.
  2. Commit `seminar.pptx` and `seminar-text.md` together.
  3. Send her that exact file.
- **When she sends a version back**:
  1. Replace `seminar.pptx` with her file, keeping the same name.
  2. Run the export.
  3. Review the `seminar-text.md` diff. Claude summarizes what she changed.
  4. Commit both files as "Seminar deck: Anat's edits of `<date>`".
- **One editor at a time.** While Anat has the deck, the author does not edit it, and the other way around. Never merge two diverged `.pptx` files. If both copies did change, pick one as the master and carry the other's changes over by hand, using the text diff as the guide.

The text diff shows wording, notes, titles, tables and shape names. It does not
show pictures, positions, colors or animations, so look at the deck itself for
those.

## Conventions

- **Slide ids from the design** sit in each content slide's footer, for example `14  ·  Aberrations as shifts`. Removed numbers stay absent, so the defense dossier's references hold. The export reads the id from the footer. Slides without a footer get their id from the layout: the title slide is 1, the closing slide is 31, and the backup divider is B0.
- **Placeholder shapes** are named `<id>-<kind>-<n>` in PowerPoint's Selection Pane, for example `14-drawing-1`. When you replace a placeholder, give the new shapes names in the same style so the text diff stays readable.
- **Slide order**: the footer ids are those of the design and do not always
  ascend (18 comes after 21; 3 is now part of 29; 15 is now backup B11, after B1, and 14g is B12). Find a slide by its footer id, not
  by its position.
- **Morph runs**: one design slide built as several PowerPoint slides, tagged `14a`, `14b`, ... in the footer. Shapes that move between them share a name starting with `!!` (for example `!!bead-3`), which tells Morph to pair them: keep those names when editing, and copy a shape to every state it appears in. A line or drawn area that should only fade in or out needs a `!!` name of its own too: without one, PowerPoint may pair it with an unrelated shape of the slide before and smear it across the screen. Straight lines that turn are thin rotated rectangles, since Morph stretches zero-width lines. A drawn area that changes shape needs an opaque fill (a darkened theme color, not transparency): PowerPoint morphs it as a mesh of triangles, and a transparent fill shows their seams; keep such areas simple, since one with many corners can tear on the way (on slide 6 the light under the bending mirror is therefore cut into thin four-cornered strips). A curve that bends between two states needs a frame (the shape's selection box) of the same size in both, larger than the curve; otherwise Morph stretches the line into a thick band. Stills do not show these faults, so check every Morph on an exported video. The run shares the notes budget of its design slide.
- **Requirements table** (7 and 27c): each row is a table of its own, with the same column widths, because PowerPoint cannot animate single rows of a table. To change a column width, change it in every row. On 27c the row "This work" lies over "What we want"; move it aside in the Selection Pane to edit the row below.
- **Sections**: one PowerPoint section per segment of the design, plus Backup.
- **Black background throughout** (supervisor, 2026-12-17, to match her other decks). The theme is a dark one: the master maps background to black and text to white, so new slides, text boxes and tables default to white on black. Theme colors:
  - text: white `FFFFFF`
  - background: black `000000`
  - panels (placeholder fills, table headers): dark gray `1A1F24`
  - accents: green `2BB673`, orange `E8862A`, cyan `1FA9D6`, muted slate `8C98A5` (footer and animation notes), light gray `C9D3DC`, yellow `F2C14E`

  Use theme colors rather than fixed ones, so that any later palette change stays a theme edit.
- **Layouts**, all on black:
  - `TITLE`: title and closing slides, with the 7×7 motif
  - `CONTENT`: the talk slides
  - `BACKUP`: the backup slides
  - `DIVIDER`: the backup divider
- **Fonts**: Cambria for headings, Calibri for body text.
- **Speaker notes**: lines starting with `[` are working notes and are not counted against the budget.
- **Notes budgets**: they live in the `BUDGET` table inside `export-text.py`, copied from "The talk" in the design. Update that table when the design changes.
- **Picture stacks**: the average on 20d and the two regions on 21b are stacks of pictures that appear one after the other. To move or resize one, select the whole stack (for example in the Selection Pane), not only the top picture.
- **Static first, animations later**: first slide 14, then 20, then 4, then the rest. Each is kept only once it plays correctly in PowerPoint.
