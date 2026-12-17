# Seminar deck generator (archived)

> **Status:** historical
>
> **Reviewed:** 2026-12-17

On 2026-12-17 these files built the first scaffold of `../seminar.pptx`:
34 slides in 9 sections, with dashed placeholder boxes and draft speaker
notes.

- `build.js`: the pptxgenjs generator
- `slides.js`: the slide outline
- `apply_theme.js`: writes the theme colors into the deck
- `notes.md`: the draft notes, now in the deck's speaker notes
- `package.json` and `package-lock.json`

**Do not rerun them.** `build.js` writes the deck from scratch, so a rebuild
would overwrite `seminar.pptx`, the master, along with every edit made in
PowerPoint since the scaffold was built.

Since 2026-12-17 `seminar.pptx` is the only source of the deck, and its
speaker notes are the only copy of the notes. These files are kept as a
record of how the scaffold was made: the layouts, theme colors and arrangement
of the placeholder boxes. See `../README.md` for the current workflow.
