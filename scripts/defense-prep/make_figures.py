#!/usr/bin/env python3
"""Cut every numbered figure, with its caption, out of the built thesis for the practice app.

Usage: python scripts/defense-prep/make_figures.py [--pdf FILE] [--out FOLDER]

Build the thesis first (cd overleaf && latexmk thesis), then look at the pictures once:
the cut is found from the layout of the page. Needs pdftotext and pdftoppm (they come
with MiKTeX) and Pillow. The app itself needs none of these.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
CAPTION = re.compile(r"Figure ((?:\d|[A-Z])\.\d+):")
DPI = 190


def tool(name: str) -> str:
    """Take both tools from one folder: Git for Windows has an older pdftotext, without boxes, first on the path."""
    renderer = shutil.which("pdftoppm")
    if not renderer:
        raise SystemExit("pdftoppm was not found. It comes with MiKTeX.")
    return shutil.which(name, path=str(Path(renderer).parent)) or name


def pages_of(pdf: Path) -> list[dict]:
    """Every page as text lines with their boxes, in points from the top left."""
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "layout.html"
        subprocess.run([tool("pdftotext"), "-enc", "UTF-8", "-bbox-layout", str(pdf), str(out)], check=True,
                       stderr=subprocess.DEVNULL)
        text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", out.read_text(encoding="utf-8", errors="replace"))
    pages = []
    for page in ET.fromstring(text).iter("{http://www.w3.org/1999/xhtml}page"):
        blocks = []
        for block in page.iter("{http://www.w3.org/1999/xhtml}block"):
            blocks.append([{**{k: float(line.get(k)) for k in ("xMin", "yMin", "xMax", "yMax")},
                            "text": " ".join(w.text or "" for w in line)} for line in block])
        pages.append({"width": float(page.get("width")), "height": float(page.get("height")), "blocks": blocks})
    return pages


def cuts_of(page: dict) -> list[dict]:
    """The figures of one page: number, caption text, and top and bottom of the cut."""
    lines = sorted((line for block in page["blocks"] for line in block), key=lambda x: x["yMin"])
    captions = []
    for i, line in enumerate(lines):
        m = CAPTION.match(line["text"])
        if not m:
            continue
        own = [line]
        for other in lines[i + 1:]:  # a caption goes on while lines follow each other closely
            if other["yMin"] - own[-1]["yMax"] > 0.55 * (line["yMax"] - line["yMin"]):
                break
            own.append(other)
        captions.append({"number": m.group(1), "text": " ".join(x["text"] for x in own),
                         "top": line["yMin"], "bottom": max(x["yMax"] for x in own)})
    found = []
    for n, cap in enumerate(captions):
        floor = captions[n - 1]["bottom"] if n else 0.0
        running = False
        for line in lines:
            if line["yMax"] >= cap["top"]:
                break
            # Body text runs across the page; the labels inside a figure do not.
            body = line["xMax"] - line["xMin"] > 0.55 * page["width"] and len(line["text"].split()) >= 8
            if body or (running and line["yMin"] - floor < 8):
                floor, running = max(floor, line["yMax"]), True
            else:
                running = False
        found.append({**cap, "from": floor})
    return found


def title_of(caption: str) -> str:
    """The first sentence of a caption."""
    return re.split(r"\. (?=[A-Z(])", CAPTION.sub("", caption, count=1).strip())[0].rstrip(".")


def cut(pdf: Path, number: int, page: dict, fig: dict, out: Path):
    from PIL import Image, ImageChops
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([tool("pdftoppm"), "-r", str(DPI), "-f", str(number), "-l", str(number), "-png", str(pdf),
                        str(Path(tmp) / "p")], check=True, stderr=subprocess.DEVNULL)
        image = Image.open(next(Path(tmp).glob("*.png"))).convert("RGB")
    k = DPI / 72
    image = image.crop((0, round((fig["from"] + 3) * k), image.width, round((fig["bottom"] + 3) * k)))
    ink = ImageChops.difference(image, Image.new("RGB", image.size, "white")).convert("L").point(lambda v: 255 * (v > 12))
    x0, y0, x1, y1 = ink.getbbox()
    pad = 16
    image = image.crop((max(0, x0 - pad), max(0, y0 - pad), min(image.width, x1 + pad), min(image.height, y1 + pad)))
    image.save(out, "WEBP", quality=92, method=6)
    return image.size


def newest_source(pdf: Path) -> str | None:
    """A thesis source file changed after the PDF was built, if any."""
    folder = pdf.parent
    late = [p for sub in ("main", "front", "back", "figures") for p in (folder / sub).rglob("*")
            if p.is_file() and p.suffix in (".tex", ".bib", ".pdf", ".png") and p.stat().st_mtime > pdf.stat().st_mtime]
    return late[0].name if late else None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Cut the thesis figures for the practice app.")
    parser.add_argument("--pdf", type=Path, default=REPO / "overleaf" / "thesis.pdf")
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent / "app" / "static" / "figures")
    args = parser.parse_args(argv)
    late = newest_source(args.pdf)
    if late:
        print(f"Warning: {late} is newer than {args.pdf.name}. Rebuild the thesis, or the pictures will be out of date.")
    args.out.mkdir(parents=True, exist_ok=True)
    found = [(number, page, fig) for number, page in enumerate(pages_of(args.pdf), 1) for fig in cuts_of(page)]
    numbers = [fig["number"] for _, _, fig in found]
    if len(set(numbers)) < len(numbers):
        raise SystemExit(f"A figure was found twice: {', '.join(numbers)}.")
    names = [f"{n.replace('.', '-')}.webp" for n in numbers]
    with ThreadPoolExecutor(4) as pool:
        sizes = list(pool.map(lambda job: cut(args.pdf, *job[0], args.out / job[1]), zip(found, names)))
    figures = {}
    for (page, _, fig), name, (width, height) in zip(found, names, sizes):
        title = title_of(fig["text"])
        figures[fig["number"]] = {"file": name, "title": title, "width": width, "height": height}
        print(f"Figure {fig['number']}  page {page}  {width}x{height}  {title}")
    commit = subprocess.run(["git", "log", "-1", "--format=%h", "--", "overleaf"], cwd=REPO, capture_output=True,
                            text=True).stdout.strip()
    (args.out / "figures.json").write_text(json.dumps({"commit": commit, "figures": figures}, indent=1,
                                                      ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(figures)} figures")
    return 0


if __name__ == "__main__":
    sys.exit(main())
