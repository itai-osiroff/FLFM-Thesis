"""Find dossier entries whose quoted thesis or talk text no longer exists, and read the slide list."""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

THESIS = ("overleaf/main", "overleaf/front", "overleaf/misc")
SEMINAR = "supporting-material/talks/seminar/seminar-text.md"
MIN_QUOTE = 12  # shorter quotes are single words and match anywhere
CITE_RE = re.compile(r"\s*\\cite[a-z]*(?:\[[^\]]*\])*\{[^}]*\}")
SLIDE_RE = re.compile(r"^### Slide (\d+) · id (\S+) · (.*)$")


def normalize(text: str) -> str:
    text = CITE_RE.sub("", text.replace("\r", "").replace("~", " ")).replace("\\,", " ")
    text = re.sub(r"^> ?", "", text, flags=re.M)
    return re.sub(r"\s+", " ", text)


def quotes(trigger: str) -> list[str]:
    """The quoted passages of a Trigger value, split where the quote leaves text out."""
    out = []
    for quote in re.findall(r'"([^"]*)"', normalize(trigger)):
        for part in re.split(r"…|\.\.\.", quote):
            part = part.strip(" .,;:")
            if len(part) >= MIN_QUOTE:
                out.append(part)
    return out


def corpus(repo: Path) -> str:
    files = [p for folder in THESIS for p in sorted((repo / folder).glob("*.tex"))]
    return " \n ".join(normalize(p.read_text(encoding="utf-8")) for p in [*files, repo / SEMINAR] if p.is_file())


def stale_quotes(questions: list[dict], text: str) -> list[dict]:
    out = []
    for q in questions:
        missing = [quote for quote in quotes(q["fields"]["Trigger"]) if quote not in text]
        if missing:
            out.append({"id": q["id"], "title": q["title"], "missing": missing})
    return out


def git(repo: Path, *args: str) -> str | None:
    try:
        done = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, encoding="utf-8",
                              errors="replace", timeout=20)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return done.stdout if done.returncode == 0 else None


def changes_since(repo: Path, commit: str) -> dict:
    """Commits and unsaved work that touched the thesis or the talk since the last recheck."""
    paths = ["--", *THESIS, SEMINAR]
    if not re.fullmatch(r"[0-9a-f]{7,40}", commit):
        return {"known": False, "commits": [], "uncommitted": [], "head": ""}
    log = git(repo, "log", "--date=short", "--format=%h%x09%ad%x09%s", f"{commit}..HEAD", *paths)
    status = git(repo, "status", "--porcelain", *paths) or ""
    return {
        "known": log is not None,
        "commits": [dict(zip(("id", "date", "subject"), line.split("\t", 2))) for line in (log or "").splitlines()],
        "uncommitted": [line[3:] for line in status.splitlines()],
        "head": (git(repo, "rev-parse", "--short", "HEAD") or "").strip(),
    }


def read_slides(repo: Path) -> list[dict]:
    """The slides of the talk in order, without the backup section."""
    path, slides, section, skip = repo / SEMINAR, [], "", False
    if not path.is_file():
        return slides
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:].removeprefix("Section:").strip()
            skip = not line.startswith("## Section:") or section == "Backup"
        elif not skip and (m := SLIDE_RE.match(line)):
            slides.append({"number": int(m.group(1)), "id": m.group(2), "title": m.group(3), "section": section})
    return slides


def slides_of(cell: str, ids: list[str]) -> list[str]:
    """Slide IDs named by the Slide cell of a talk-notes row, for example "7 (What we want) and 27 (table)"."""
    out = []
    for token in re.split(r"\s*(?:,|\band\b)\s*", re.sub(r"\([^)]*\)", "", cell)):
        token = token.strip()
        if m := re.fullmatch(r"(\d+)([a-z])-(\d+)?([a-z])", token):
            if m.group(3) in (None, m.group(1)):
                out += [i for i in ids if (n := re.fullmatch(r"(\d+)([a-z])", i)) and n.group(1) == m.group(1)
                        and m.group(2) <= n.group(2) <= m.group(4)]
        elif token in ids:
            out.append(token)
        elif re.fullmatch(r"\d+", token):
            out += [i for i in ids if re.fullmatch(token + "[a-z]", i)]
    return out


def thesis_changed(repo: Path, commit: str) -> bool:
    """Whether the thesis changed after the commit that the figure pictures were cut from."""
    if not re.fullmatch(r"[0-9a-f]{7,40}", commit):
        return True
    log = git(repo, "log", "--format=%h", f"{commit}..HEAD", "--", "overleaf")
    return log is None or bool(log.strip() or git(repo, "status", "--porcelain", "--", "overleaf"))
