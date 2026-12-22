"""Write a readable text copy of seminar.pptx to seminar-text.md.

    python export-text.py            (run from this folder, or pass paths)
    python export-text.py seminar.pptx seminar-text.md

seminar.pptx is the master of the seminar deck. This copy exists so that Git
diffs show what changed in the wording and the speaker notes between versions.
It is never edited by hand and never read back into the deck.

For every slide it writes the slide number, the design id, the section, the
layout, the title, the other text (shape by shape, named as in PowerPoint's
Selection Pane), tables, and the speaker notes. It then prints, and appends to
the file, each slide's notes word count against the budget of the design
(docs/superpowers/specs/2026-12-06-seminar-talk-design.md, "The talk").

Standard library only: it reads the .pptx as the ZIP of XML files it is.

Design ids come from the footer tag ("14  ·  Aberrations as shifts"). Slides
without a tag are named by their layout: the first TITLE slide is 1, any later
TITLE slide is 31 (the closing slide), a DIVIDER slide is B0.

A Morph run is several slides of one design slide, tagged 14a, 14b, ... They
share the budget of slide 14 and count as one slide in the timing.
"""

import posixpath
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
    "p14": "http://schemas.microsoft.com/office/powerpoint/2010/main",
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
    "mc": "http://schemas.openxmlformats.org/markup-compatibility/2006",
}
R_ID = "{%s}id" % NS["r"]

# Notes budget (words) and animation time (s) per slide, from "The talk" in
# the design spec (revision of 2026-12-17). Update this table when the design
# changes. "optional" slides are left out of the core total.
BUDGET = {
    "1": (40, 0), "2": (140, 15), "3": (100, 15), "4": (140, 20),
    "5": (130, 10), "6": (150, 25), "7": (80, 10), "7a": (30, 0, "optional"),
    "8": (110, 10), "9": (140, 25),
    "13": (130, 10), "14": (230, 50), "15": (110, 20), "16": (90, 5),
    "18": (140, 15),
    "20": (190, 50), "21": (140, 25),
    "23": (190, 35), "25": (170, 35), "26": (100, 15),
    "27": (210, 25), "29": (140, 10), "31": (20, 0),
}
WPM = 140          # speaking pace assumed by the design
CHANGE_S = 5       # seconds per slide for changes and pointing

TAG_RE = re.compile(r"^\s*([0-9]+[a-z]?|B[0-9]+)\s+·\s+(.+?)\s*$")


def rels(z, part):
    """Relationship id -> target part path, for one part of the package."""
    d, f = posixpath.split(part)
    path = posixpath.join(d, "_rels", f + ".rels")
    if path not in z.namelist():
        return {}
    out = {}
    for r in ET.fromstring(z.read(path)).findall("rel:Relationship", NS):
        out[r.get("Id")] = (r.get("Type").rsplit("/", 1)[-1],
                            posixpath.normpath(posixpath.join(d, r.get("Target"))))
    return out


def base_id(design_id):
    """14a -> 14 for a Morph run; 7a has a budget of its own and stays 7a."""
    if design_id not in BUDGET and design_id[:-1] in BUDGET and design_id[-1:].isalpha():
        return design_id[:-1]
    return design_id


def para_text(p):
    parts = []
    for el in p.iter():
        if el.tag in ("{%s}t" % NS["a"], "{%s}t" % NS["m"]) and el.text:
            parts.append(el.text)
        elif el.tag == "{%s}sup" % NS["m"]:
            parts.append("^")
        elif el.tag == "{%s}br" % NS["a"]:
            parts.append("\n")
    return "".join(parts)


def body_text(tx):
    return "\n".join(para_text(p) for p in tx.findall("a:p", NS)).strip()


def shapes(tree):
    """Shapes and graphic frames in document order, groups flattened."""
    for el in tree:
        tag = el.tag.split("}")[1]
        if tag == "grpSp":
            yield from shapes(el)
        elif tag == "AlternateContent":   # native equations; the fallback repeats them
            yield from shapes(el.find("mc:Choice", NS))
        elif tag in ("sp", "graphicFrame"):
            yield el


def shape_info(el):
    nv = el.find("./*/p:cNvPr", NS)
    name = nv.get("name") if nv is not None else ""
    ph = el.find("./*/p:nvPr/p:ph", NS)
    ph_type = (ph.get("type") or "body") if ph is not None else None
    return name, ph_type


def table_md(tbl):
    rows = []
    for tr in tbl.findall("a:tr", NS):
        cells = [body_text(tc.find("a:txBody", NS)).replace("\n", " ").replace("|", "\\|")
                 if tc.find("a:txBody", NS) is not None else "" for tc in tr.findall("a:tc", NS)]
        rows.append("| " + " | ".join(c if c else " " for c in cells) + " |")
    if rows:
        ncol = rows[0].count(" | ") + 1
        rows.insert(1, "|" + "---|" * ncol)
    return "\n".join(rows)


def notes_of(z, slide_part):
    for typ, target in rels(z, slide_part).values():
        if typ == "notesSlide":
            tree = ET.fromstring(z.read(target)).find("p:cSld/p:spTree", NS)
            for el in shapes(tree):
                _, ph_type = shape_info(el)
                tx = el.find("p:txBody", NS)
                if ph_type == "body" and tx is not None:
                    return body_text(tx)
    return ""


def layout_name(z, slide_part):
    for typ, target in rels(z, slide_part).values():
        if typ == "slideLayout":
            csld = ET.fromstring(z.read(target)).find("p:cSld", NS)
            return csld.get("name", "") if csld is not None else ""
    return ""


def count_words(text):
    kept = [l for l in text.splitlines() if not l.strip().startswith("[")]
    return len(" ".join(kept).split())


def main(src="seminar.pptx", dst="seminar-text.md"):
    z = zipfile.ZipFile(src)
    pres = ET.fromstring(z.read("ppt/presentation.xml"))
    prels = rels(z, "ppt/presentation.xml")

    # slide order, and slide-id -> section name
    order = [(s.get("id"), prels[s.get(R_ID)][1]) for s in pres.findall("p:sldIdLst/p:sldId", NS)]
    section_of = {}
    for sec in pres.iter("{%s}section" % NS["p14"]):
        for sid in sec.iter("{%s}sldId" % NS["p14"]):
            section_of[sid.get("id")] = sec.get("name")

    out = [
        "# Seminar deck: text copy",
        "",
        "Generated from `seminar.pptx` by `export-text.py`. Do not edit by hand:",
        "the deck is the master, and this file only makes its changes visible in Git diffs.",
        "",
    ]
    report = []
    seen_title = False
    current_section = None

    for n, (sid, part) in enumerate(order, 1):
        tree = ET.fromstring(z.read(part)).find("p:cSld/p:spTree", NS)
        layout = layout_name(z, part)
        title, tag, texts, tables = "", "", [], []
        for el in shapes(tree):
            name, ph_type = shape_info(el)
            tx = el.find("p:txBody", NS)
            tbl = el.find(".//a:tbl", NS)
            if tbl is not None:
                tables.append((name, table_md(tbl)))
                continue
            if tx is None:
                continue
            text = body_text(tx)
            if not text:
                continue
            if ph_type in ("title", "ctrTitle") and not title:
                title = text
            elif ph_type is not None and not tag and TAG_RE.match(text):
                tag = text
            else:
                texts.append((name, text))

        m = TAG_RE.match(tag) if tag else None
        if m:
            design_id = m.group(1)
        elif layout == "TITLE":
            design_id = "31" if seen_title else "1"
        elif layout == "DIVIDER":
            design_id = "B0"
        else:
            design_id = "?"
        if layout == "TITLE":
            seen_title = True

        section = section_of.get(sid, "(no section)")
        if section != current_section:
            out += [f"## Section: {section}", ""]
            current_section = section

        notes = notes_of(z, part)
        out.append(f"### Slide {n} · id {design_id} · {title.replace(chr(10), ' ') or '(no title)'}")
        out.append("")
        out.append(f"- Layout: {layout or '?'}")
        if tag:
            out.append(f"- Footer: {re.sub(r'\s+', ' ', tag)}")
        out.append("")
        for name, text in texts:
            out.append(f"**{name}**")
            out.append("")
            out += [("> " + l) if l else ">" for l in text.splitlines()]
            out.append("")
        for name, md in tables:
            out.append(f"**{name}** (table)")
            out.append("")
            out.append(md)
            out.append("")
        words = count_words(notes)
        run_id = base_id(design_id)
        b = BUDGET.get(run_id)
        budget_txt = f" ({words} words, part of {run_id})" if run_id != design_id else \
            f" ({words} / {b[0]} words)" if b else f" ({words} words)"
        out.append(f"**Speaker notes**{budget_txt}")
        out.append("")
        out += [("> " + l) if l else ">" for l in notes.splitlines()] if notes else ["> (none)"]
        out.append("")
        if b and report and report[-1][1] == run_id != design_id:
            report[-1] = (*report[-1][:2], report[-1][2] + words, *report[-1][3:])
        elif b:
            report.append((n, run_id, words, b[0], b[1], len(b) > 2))

    # budget table
    lines = ["slide  id    words / budget   anim(s)"]
    w = bud = live = 0.0
    for n, did, words, budget, anim, optional in report:
        lines.append(f"{n:>5}  {did:<4}  {words:>5} / {budget:<6}  {anim:>5}{'   (optional)' if optional else ''}")
        if not optional:
            w += words
            bud += budget
            live += words / WPM * 60 + anim + CHANGE_S
    lines.append(f"core         {int(w):>5} / {int(bud):<6}  live about {live / 60:.1f} min at {WPM} wpm, plus animations and {CHANGE_S} s per slide")
    missing = sorted(set(BUDGET) - {r[1] for r in report}, key=lambda s: (len(s), s))
    if missing:
        lines.append("budgeted slides not found in the deck: " + ", ".join(missing))

    out += ["## Notes against the design budgets", "", "```text", *lines, "```", ""]
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))

    sys.stdout.reconfigure(encoding="utf-8")
    print("\n".join(lines))
    print(f"{len(order)} slides, {len(set(section_of.values()))} sections -> {dst}")


if __name__ == "__main__":
    main(*sys.argv[1:])
