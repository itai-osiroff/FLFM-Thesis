"""Read the defense dossier and change it safely.

The Markdown files are the only source. A change replaces the text of single
fields, keeps every other byte of the file, and is refused when it would break
the format that check_dossier.py enforces.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import threading
import time
from collections import Counter
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_dossier as cd  # noqa: E402

FILES = {"Q": "questions.md", "C": "concepts.md", "T": "author-tasks.md", "E": "errors-found.md"}
LOG = "prep-log.md"
TALK = "talk-notes.md"
# Marks the author sets while practising; changing one is not an edit of the text.
MARKS = ("Readiness", "Decision")
DEFAULT_SETTINGS = {
    "defense_date": "", "checked_commit": "a467753", "examiner_model": "sonnet", "drafter_model": "opus",
}
REVIEWED_RE = re.compile(r"^(> \*\*Reviewed:\*\* )(.*?)(\r?)$", re.M)
APP_REVIEW_RE = re.compile(r"^(\d{4}-\d{2}-\d{2}) \(([^()]*) edited in the practice app\)(?:; )?")


class Conflict(Exception):
    """A file changed on disk after the page read it."""


class Rejected(Exception):
    """The change is not valid; problems says why."""

    def __init__(self, problems: list[str]):
        super().__init__("; ".join(problems))
        self.problems = problems


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def from_file(value: str) -> str:
    """Drop the two-space indent that continuation lines carry in the files."""
    first, *rest = value.split("\n")
    return "\n".join([first] + [line[2:] if line.startswith("  ") else line for line in rest])


def to_file(label: str, value: str) -> str:
    """Return the field as it is written in the files, with \\n line ends."""
    lines = [line.rstrip() for line in value.replace("\r\n", "\n").replace("\r", "\n").strip().split("\n")]
    head = f"- **{label}:**"
    if lines[0].startswith(("- ", "* ")):
        lines.insert(0, "")
    body = [head + (" " + lines[0] if lines[0] else "")]
    return "\n".join(body + ["  " + line if line else "" for line in lines[1:]])


def field_spans(text: str) -> dict[str, dict[str, tuple[int, int]]]:
    """Map entry ID and label to the field's line range, by the rules of cd.parse_entries."""
    spans: dict[str, dict[str, tuple[int, int]]] = {}
    entry: dict[str, tuple[int, int]] | None = None
    label, start, last, in_fence = None, 0, 0, False

    def close() -> None:
        if entry is not None and label is not None:
            entry[label] = (start, last + 1)

    for n, raw in enumerate(text.split("\n")):
        line = raw[:-1] if raw.endswith("\r") else raw
        fence = line.lstrip().startswith("```")
        in_fence ^= fence
        if not fence and not in_fence:
            h3 = cd.H3_RE.match(line)
            if h3 or cd.SHALLOW_RE.match(line):
                close()
                entry, label = None, None
                if h3:
                    entry = spans.setdefault(h3.group(1).partition(":")[0].strip(), {})
                continue
            field = cd.FIELD_RE.match(line)
            if field and entry is not None:
                close()
                label, start, last = field.group(1).strip(), n, n
                continue
        if line.strip():
            last = n
    close()
    return spans


def clean_cell(text: str) -> str:
    return re.sub(r"\s+", " ", text.replace("|", "/")).strip()


def without_line(problem: str) -> str:
    return re.sub(r"(\.md):\d+:", r"\1:", re.sub(r"\(first at line \d+\)", "", problem))


class Dossier:
    def __init__(self, root: Path):
        self.root = Path(root).resolve()
        self.practice = self.root / "practice"
        self.lock = threading.RLock()

    # Reading

    def _bytes(self, rel: str) -> bytes:
        return (self.root / rel).read_bytes()

    def hashes(self) -> dict[str, str]:
        return {rel: digest(self._bytes(rel)) for rel in (*FILES.values(), LOG)}

    def entries(self, letter: str) -> list[dict]:
        text = self._bytes(FILES[letter]).decode("utf-8-sig")
        return [{"id": e.id, "title": e.title, "fields": {k: from_file(v) for k, v in e.fields}}
                for e in cd.parse_entries(text)[0]]

    def entry(self, ident: str) -> dict:
        for e in self.entries(ident[:1]) if ident[:1] in FILES else []:
            if e["id"] == ident:
                return e
        raise Rejected([f"There is no entry {ident}."])

    def log(self) -> list[dict]:
        tables = cd.parse_tables(self._bytes(LOG).decode("utf-8-sig"))
        rows = tables[0][1] if tables else []
        out = []
        for _, cells in rows:
            if len(cells) == 6 and cells[1].isdigit():
                out.append(dict(zip(("date", "round", "mode", "question", "outcome", "note"), cells)))
                out[-1]["round"] = int(cells[1])
        return out

    def talk_rows(self) -> tuple[list[dict], list[dict]]:
        tables = cd.parse_tables(self._bytes(TALK).decode("utf-8-sig"))
        keys = (("slide", "simplification", "question"), ("question", "backup"))
        return tuple([dict(zip(k, cells)) for _, cells in table[1]] for k, table in zip(keys, tables))

    def check(self) -> tuple[list[str], str]:
        return cd.check_dossier(self.root)

    # Changing

    def apply(self, edits: list[dict], hashes: dict[str, str] | None = None,
              log_rows: list[dict] | None = None, dry_run: bool = False) -> dict[str, str]:
        """Apply field edits and new log rows together, or nothing at all."""
        with self.lock:
            wanted: dict[str, list[dict]] = {}
            for edit in edits:
                rel = FILES.get(str(edit.get("id", ""))[:1])
                if rel is None:
                    raise Rejected([f"There is no entry {edit.get('id')}."])
                wanted.setdefault(rel, []).append(edit)
            if log_rows:
                wanted.setdefault(LOG, [])
            before = {rel: self._bytes(rel) for rel in wanted}
            for rel, data in before.items():
                if hashes and rel in hashes and hashes[rel] != digest(data):
                    raise Conflict(f"{rel} changed on disk after this page loaded it.")
            after = {rel: self._edit(rel, data, wanted[rel]) for rel, data in before.items()}
            if log_rows:
                after[LOG] = self._append_rows(after[LOG], log_rows)
            self._validate(after)
            if not dry_run:
                self._write(before, after)
            return {rel: digest(data) for rel, data in after.items()}

    def _edit(self, rel: str, data: bytes, edits: list[dict]) -> bytes:
        text = data.decode("utf-8")
        if not edits:
            return data
        eol = "\r\n" if "\r\n" in text else "\n"
        spans = field_spans(text)
        lines = text.split("\n")
        before = {e.id: dict(e.fields) for e in cd.parse_entries(text)[0]}
        expected = {ident: dict(fields) for ident, fields in before.items()}
        jobs, content_ids = [], []
        for edit in edits:
            ident, label, value = edit["id"], edit.get("field"), edit.get("value")
            if ident not in spans:
                raise Rejected([f"There is no entry {ident}."])
            if label not in spans[ident]:
                raise Rejected([f"{ident} has no field {label}."])
            if not isinstance(value, str) or not value.strip():
                raise Rejected([f'{ident}: {label} is empty; write "none".'])
            if value.count("```") % 2:
                raise Rejected([f"{ident}: {label} has a code fence that is not closed."])
            jobs.append((spans[ident][label], to_file(label, value)))
            expected[ident][label] = cd.parse_entries(f"### {ident}: x\n\n{to_file(label, value)}\n")[0][0].fields[0][1]
            if label not in MARKS:
                content_ids.append(ident)
        for (start, end), new in sorted(jobs, reverse=True):
            block = new.split("\n")
            if eol == "\r\n":
                # The last line keeps the \r it had, which is none at the end of a file.
                tail = "\r" if lines[end - 1].endswith("\r") else ""
                block = [line + "\r" for line in block[:-1]] + [block[-1] + tail]
            lines[start:end] = block
        text = "\n".join(lines)
        found = {e.id: dict(e.fields) for e in cd.parse_entries(text)[0]}
        if found != expected:
            raise Rejected(["The new text would change other fields or entries, so it was not saved."])
        if content_ids:
            text = stamp_reviewed(text, content_ids)
        return text.encode("utf-8")

    @staticmethod
    def _append_rows(data: bytes, rows: list[dict]) -> bytes:
        text = data.decode("utf-8")
        eol = "\r\n" if "\r\n" in text else "\n"
        lines = text.split("\n")
        at = max((n for n, line in enumerate(lines) if line.startswith("|")), default=None)
        if at is None:
            raise Rejected([f"{LOG} has no table."])
        new = []
        for r in rows:
            cells = [r["date"], str(r["round"]), r["mode"], r["question"], r["outcome"], clean_cell(r.get("note") or "")]
            new.append("| " + " | ".join(cells) + " |")
        if at == len(lines) - 1:  # the table ends the file without a line break
            lines[at] += eol[:-1]
            lines += [line + eol[:-1] for line in new] + [""]
        else:
            lines[at + 1:at + 1] = [line + eol[:-1] for line in new]
        return "\n".join(lines).encode("utf-8")

    def _validate(self, after: dict[str, bytes]) -> None:
        """Refuse the change if the checker finds a problem that was not there before."""
        old = Counter(map(without_line, self.check()[0]))
        with tempfile.TemporaryDirectory(prefix="dossier-check-") as tmp:
            copy = Path(tmp)
            for path in self.root.rglob("*.md"):
                target = copy / path.relative_to(self.root)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, target)
            for rel, data in after.items():
                (copy / rel).write_bytes(data)
            problems = cd.check_dossier(copy)[0]
        new = Counter(map(without_line, problems)) - old
        if new:
            raise Rejected(sorted(new))

    def _write(self, before: dict[str, bytes], after: dict[str, bytes]) -> None:
        done = []
        try:
            for rel, data in after.items():
                if self._bytes(rel) != before[rel]:
                    raise Conflict(f"{rel} changed on disk while saving.")
                if data != before[rel]:
                    write_atomic(self.root / rel, data)
                    done.append(rel)
        except (OSError, Conflict):
            for rel in done:
                write_atomic(self.root / rel, before[rel])
            raise

    # The practice folder: transcripts, own-words answers, settings

    def _json(self, name: str, default: dict) -> dict:
        try:
            return {**default, **json.loads((self.practice / name).read_text(encoding="utf-8"))}
        except FileNotFoundError:
            return dict(default)

    def _save_json(self, name: str, data: dict) -> None:
        self.practice.mkdir(exist_ok=True)
        write_atomic(self.practice / name, (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))

    def settings(self) -> dict:
        return self._json("settings.json", DEFAULT_SETTINGS)

    def save_settings(self, changes: dict) -> dict:
        problems = []
        for key, value in changes.items():
            if key not in DEFAULT_SETTINGS or not isinstance(value, str):
                problems.append(f"Unknown setting {key}.")
            elif key == "defense_date" and value and not cd.is_date(value):
                problems.append("The defense date must be YYYY-MM-DD.")
            elif key == "checked_commit" and not re.fullmatch(r"[0-9a-f]{7,40}", value):
                problems.append("The checked commit must be a Git commit ID.")
            elif key.endswith("_model") and not re.fullmatch(r"[A-Za-z0-9][\w.\-\[\]]{0,80}", value):
                problems.append(f"{value!r} is not a model name.")
        if problems:
            raise Rejected(problems)
        with self.lock:
            data = {**self.settings(), **changes}
            self._save_json("settings.json", data)
            return data

    def my_answers(self) -> dict:
        return self._json("my-answers.json", {})

    def save_my_answer(self, ident: str, text: str) -> dict:
        self.entry(ident)
        with self.lock:
            data = self.my_answers()
            if text.strip():
                data[ident] = {"text": text.strip(), "updated": date.today().isoformat()}
            else:
                data.pop(ident, None)
            self._save_json("my-answers.json", data)
            return data

    def sessions(self) -> list[dict]:
        try:
            lines = (self.practice / "sessions.jsonl").read_text(encoding="utf-8").split("\n")
        except FileNotFoundError:
            return []
        out = []
        for line in lines:
            try:
                out.append(json.loads(line))
            except ValueError:
                continue  # an empty or half-written line
        return [s for s in out if isinstance(s, dict)]

    def add_session(self, record: dict) -> None:
        with self.lock:
            self.practice.mkdir(exist_ok=True)
            line = json.dumps({"time": datetime.now().isoformat(timespec="seconds"), **record}, ensure_ascii=False)
            with open(self.practice / "sessions.jsonl", "a", encoding="utf-8", newline="\n") as f:
                f.write(line + "\n")


def stamp_reviewed(text: str, idents: list[str]) -> str:
    """Record today's edit in the file's Reviewed line, one mention per day."""
    today = date.today().isoformat()

    def new(m: re.Match) -> str:
        rest, names = m.group(2), []
        mine = APP_REVIEW_RE.match(rest)
        if mine and mine.group(1) == today:
            names, rest = mine.group(2).split(", "), rest[mine.end():]
        names += [i for i in dict.fromkeys(idents) if i not in names]
        entry = f"{today} ({', '.join(names)} edited in the practice app)"
        return m.group(1) + entry + (f"; {rest}" if rest else "") + m.group(3)

    return REVIEWED_RE.sub(new, text, count=1)


def write_atomic(path: Path, data: bytes) -> None:
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        for attempt in range(6):
            try:
                os.replace(tmp, path)
                return
            except PermissionError:  # an editor or a scanner holds the file for a moment
                if attempt == 5:
                    raise
                time.sleep(0.1)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
