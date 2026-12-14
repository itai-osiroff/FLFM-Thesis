#!/usr/bin/env python3
"""Check the defense-preparation dossier against the format in its README.

Usage: python scripts/defense-prep/check_dossier.py <root> [--allow-unmerged] [--no-pending]
"""
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

SEATS = ("optics", "microscopy", "vision", "evaluation", "prior-art", "audience", "seed")
TIERS = ("A", "B", "C")
KINDS = ("weakness", "claim", "concept", "prior-art", "scope")
STATUSES = ("answerable", "needs-author-evidence")
READINESS = ("not yet", "shaky", "solid")
SEVERITIES = ("high", "medium", "low")
EFFORTS = ("small", "medium", "large")
YES_NO = ("yes", "no")
DECISIONS = ("open", "do", "skip", "done")
VERDICTS = ("kept", "misreading", "wrong", "error")
MODES = ("questioning", "interrupted-talk")
OUTCOMES = ("solid", "shaky", "stalled")

QUESTION_FIELDS = (
    "Tier", "Kind", "Seats", "Question", "Variants", "Trigger", "Why it bites", "Short answer",
    "Full answer", "Evidence", "Concede or defend", "Traps", "Follow-ups", "Status", "Tasks",
    "Concepts", "Text note", "Readiness",
)
# Answer fields that may hold "pending" until they are drafted.
PENDING_FIELDS = (
    "Why it bites", "Short answer", "Full answer", "Evidence", "Concede or defend", "Traps",
    "Follow-ups", "Status", "Tasks", "Concepts", "Text note",
)
CONCEPT_FIELDS = (
    "One sentence", "Whiteboard", "Derivation", "Misconceptions", "Check yourself", "Questions",
    "Readiness",
)
TASK_FIELDS = ("Serves", "Produce", "Why it helps", "Effort", "Answer stands without it", "Decision")
ERROR_FIELDS = ("Location", "Error", "Evidence", "Suggested correction", "Reported")
RAW_FIELDS = ("Question", "Trigger", "Kind", "Severity", "Follow-up")

MERGE_HEADER = ["Raw", "Verdict", "Entry", "Reason"]
LOG_HEADER = ["Date", "Round", "Mode", "Question", "Outcome", "Note"]
TALK_HEADERS = (["Slide", "Simplification", "Question"], ["Question", "Backup slide would show"])

REQUIRED_FILES = (
    "README.md", "questions.md", "concepts.md", "author-tasks.md", "errors-found.md",
    "prep-log.md", "talk-notes.md", "panel/merge-record.md",
)

FIELD_RE = re.compile(r"^- \*\*([^*:]+):\*\*[ \t]*(.*)$")
H3_RE = re.compile(r"^###(?!#)[ \t]+(.*?)\s*$")
SHALLOW_RE = re.compile(r"^#{1,3}(?!#)(\s|$)")
DEEP_RE = re.compile(r"^#{4,}(\s|$)")
SEPARATOR_CELL_RE = re.compile(r"^:?-{3,}:?$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


@dataclass
class Entry:
    id: str
    title: str
    fields: list[tuple[str, str]]
    line: int


@dataclass(frozen=True)
class Spec:
    id_re: re.Pattern
    id_shape: str
    fields: tuple[str, ...]
    enums: dict
    refs: dict  # label -> (ID letter, "none" allowed)
    pending_ok: tuple[str, ...] = ()
    title_required: bool = True


SPECS = {
    "questions.md": Spec(
        re.compile(r"Q-\d{3}$"), "Q-NNN", QUESTION_FIELDS,
        {"Tier": TIERS, "Kind": KINDS, "Status": STATUSES, "Readiness": READINESS},
        {"Tasks": ("T", True), "Concepts": ("C", True)}, PENDING_FIELDS),
    "concepts.md": Spec(
        re.compile(r"C-\d{3}$"), "C-NNN", CONCEPT_FIELDS,
        {"Readiness": READINESS}, {"Questions": ("Q", True)}),
    "author-tasks.md": Spec(
        re.compile(r"T-\d{3}$"), "T-NNN", TASK_FIELDS,
        {"Effort": EFFORTS, "Answer stands without it": YES_NO, "Decision": DECISIONS},
        {"Serves": ("Q", False)}),
    "errors-found.md": Spec(re.compile(r"E-\d{3}$"), "E-NNN", ERROR_FIELDS, {}, {}),
}


def raw_spec(seat: str) -> Spec:
    return Spec(re.compile(rf"R-{re.escape(seat)}-\d{{2}}$"), f"R-{seat}-NN", RAW_FIELDS,
                {"Kind": KINDS, "Severity": SEVERITIES}, {}, title_required=False)


def normalize(text: str) -> str:
    return text.lstrip("﻿").replace("\r\n", "\n").replace("\r", "\n")


def parse_entries(text: str) -> tuple[list[Entry], list[str]]:
    """Return the entries of a file and its structural problems ("<line>: message")."""
    entries: list[Entry] = []
    problems: list[str] = []
    current: Entry | None = None
    values: list[list[str]] = []
    in_fence = False

    def close() -> None:
        if current is not None:
            current.fields = [(label, "\n".join(v).strip()) for (label, _), v in zip(current.fields, values)]

    for n, line in enumerate(normalize(text).split("\n"), 1):
        fence = line.lstrip().startswith("```")
        if fence:
            in_fence = not in_fence
        if not fence and not in_fence:
            h3 = H3_RE.match(line)
            if h3 or SHALLOW_RE.match(line):
                close()
                current = None
                if h3:
                    ident, _, title = h3.group(1).partition(":")
                    current = Entry(ident.strip(), title.strip(), [], n)
                    values = []
                    entries.append(current)
                continue
            if DEEP_RE.match(line) and current is not None:
                problems.append(f"{n}: heading inside entry {current.id}; use a bold label instead")
                continue
            field = FIELD_RE.match(line)
            if field and current is not None:
                current.fields.append((field.group(1).strip(), ""))
                values.append([field.group(2)])
                continue
            if current is not None and line.startswith(("- ", "* ")):
                problems.append(f"{n}: list item in a field value of {current.id} must be indented")
        if current is not None and line.strip():
            if values:
                values[-1].append(line)
            else:
                problems.append(f"{n}: text before the first field of {current.id}")
        elif current is not None and values:
            values[-1].append(line)
    close()
    return entries, problems


def split_row(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def parse_tables(text: str) -> list[tuple[list[str], list[tuple[int, list[str]]]]]:
    """Return (header, [(line, cells)]) for each table; a table needs a separator row."""
    tables = []
    block: list[tuple[int, str]] = []
    lines = normalize(text).split("\n")
    for n, line in enumerate(lines + [""], 1):
        if line.startswith("|"):
            block.append((n, line))
            continue
        if len(block) >= 2:
            header = split_row(block[0][1])
            separator = split_row(block[1][1])
            if all(SEPARATOR_CELL_RE.match(c) for c in separator):
                tables.append((header, [(ln, split_row(row)) for ln, row in block[2:]]))
        block = []
    return tables


def check_shape(name: str, spec: Spec, e: Entry, no_pending: bool) -> list[str]:
    where = f"{name}:{e.line}: {e.id}"
    problems = []
    labels = [label for label, _ in e.fields]
    missing = [label for label in spec.fields if label not in labels]
    unexpected = [label for label in dict.fromkeys(labels) if label not in spec.fields]
    repeated = sorted({label for label in labels if labels.count(label) > 1})
    for label in missing:
        problems.append(f"{where}: missing field {label}")
    for label in unexpected:
        problems.append(f"{where}: unexpected field {label}")
    for label in repeated:
        problems.append(f"{where}: field {label} appears more than once")
    if not (missing or unexpected or repeated) and labels != list(spec.fields):
        problems.append(f"{where}: fields out of order; expected {', '.join(spec.fields)}")
    for label, value in e.fields:
        if not value:
            problems.append(f'{where}: field {label} is empty; write "none"')
        elif value.lower() == "pending":
            if label not in spec.pending_ok:
                problems.append(f"{where}: field {label} may not be pending")
            elif no_pending:
                problems.append(f"{where}: field {label} is still pending")
    return problems


def check_values(name: str, spec: Spec, e: Entry) -> list[str]:
    where = f"{name}:{e.line}: {e.id}"
    problems = []
    for label, value in e.fields:
        if not value or (value.lower() == "pending" and label in spec.pending_ok):
            continue
        if label in spec.enums and value not in spec.enums[label]:
            problems.append(f"{where}: {label} {value!r} is not one of {', '.join(spec.enums[label])}")
        if label == "Seats":
            for seat in re.split(r"\s*,\s*", value):
                if seat not in SEATS:
                    problems.append(f"{where}: unknown seat {seat!r}; use {', '.join(SEATS)}")
        if label == "Reported":
            if not is_date(value):
                problems.append(f"{where}: Reported {value!r} is not a date YYYY-MM-DD")
    return problems


def is_date(value: str) -> bool:
    try:
        return bool(DATE_RE.match(value)) and bool(date.fromisoformat(value))
    except ValueError:
        return False


def id_tokens(value: str) -> list[str]:
    return [t for t in re.split(r"[,\s]+", value) if t]


def check_refs(name: str, spec: Spec, e: Entry, known: dict[str, set[str]]) -> list[str]:
    where = f"{name}:{e.line}: {e.id}"
    values = dict(e.fields)
    problems = []
    for label, (letter, none_ok) in spec.refs.items():
        value = values.get(label, "")
        low = value.lower()
        if not value or (low == "pending" and label in spec.pending_ok):
            continue
        if low == "none":
            if not none_ok:
                problems.append(f"{where}: {label} needs at least one {letter}-ID")
            continue
        for token in id_tokens(value):
            if not re.fullmatch(rf"{letter}-\d{{3}}", token):
                problems.append(f"{where}: {label} entry {token!r} is not a {letter}-ID")
            elif token not in known[letter]:
                problems.append(f"{where}: {label} refers to unknown {token}")
    if name == "questions.md" and values.get("Status") == "needs-author-evidence":
        if not any(re.fullmatch(r"T-\d{3}", t) for t in id_tokens(values.get("Tasks", ""))):
            problems.append(f"{where}: Status needs-author-evidence requires at least one task in Tasks")
    return problems


PLACEHOLDER_RE = re.compile(r"\[author:[^\]]*\]")


def check_links(parsed: dict) -> list[str]:
    """Check the rules that join questions, tasks and concepts.

    A task whose answer does not stand without it makes every question it serves
    needs-author-evidence; so does an [author: ...] placeholder in a question.
    Tasks and Serves, and Concepts and Questions, must name each other.
    """
    def entries(rel: str) -> list[Entry]:
        return parsed[rel][1] if rel in parsed else []

    def ids(value: str, letter: str) -> list[str]:
        return [t for t in id_tokens(value) if re.fullmatch(rf"{letter}-\d{{3}}", t)]

    questions = {e.id: (e, dict(e.fields)) for e in entries("questions.md")}
    tasks = {e.id: (e, dict(e.fields)) for e in entries("author-tasks.md")}
    concepts = {e.id: (e, dict(e.fields)) for e in entries("concepts.md")}
    problems = []

    def where(rel: str, e: Entry) -> str:
        return f"{rel}:{e.line}: {e.id}"

    for tid, (t, tv) in tasks.items():
        if tv.get("Answer stands without it") != "no":
            continue
        for qid in ids(tv.get("Serves", ""), "Q"):
            if qid in questions and questions[qid][1].get("Status") != "needs-author-evidence":
                q = questions[qid][0]
                problems.append(f"{where('questions.md', q)}: is served by {tid}, without which its answer "
                                f"does not stand; Status must be needs-author-evidence")
    for qid, (q, qv) in questions.items():
        placeholder = next((m.group(0) for _, v in q.fields for m in [PLACEHOLDER_RE.search(v)] if m), None)
        if placeholder and qv.get("Status") != "needs-author-evidence":
            problems.append(f"{where('questions.md', q)}: placeholder {placeholder} needs "
                            f"Status needs-author-evidence")
    for qid, (q, qv) in questions.items():
        for tid in ids(qv.get("Tasks", ""), "T"):
            if tid in tasks and qid not in ids(tasks[tid][1].get("Serves", ""), "Q"):
                problems.append(f"{where('questions.md', q)}: lists {tid} in Tasks, but {tid} does not serve it")
        for cid in ids(qv.get("Concepts", ""), "C"):
            if cid in concepts and qid not in ids(concepts[cid][1].get("Questions", ""), "Q"):
                problems.append(f"{where('questions.md', q)}: lists {cid} in Concepts, but {cid} does not list it")
    for tid, (t, tv) in tasks.items():
        for qid in ids(tv.get("Serves", ""), "Q"):
            if qid in questions and tid not in ids(questions[qid][1].get("Tasks", ""), "T"):
                problems.append(f"{where('author-tasks.md', t)}: serves {qid}, but {qid} does not list it in Tasks")
    for cid, (c, cv) in concepts.items():
        for qid in ids(cv.get("Questions", ""), "Q"):
            if qid in questions and cid not in ids(questions[qid][1].get("Concepts", ""), "C"):
                problems.append(f"{where('concepts.md', c)}: lists {qid}, but {qid} does not list it in Concepts")
    return problems


def check_dossier(root: Path, allow_unmerged: bool = False, no_pending: bool = False) -> tuple[list[str], str]:
    problems: list[str] = []
    texts: dict[str, str] = {}

    def load(rel: str) -> str | None:
        path = root / rel
        if not path.is_file():
            problems.append(f"{rel}:1: file is missing")
            return None
        try:
            return normalize(path.read_text(encoding="utf-8-sig"))
        except UnicodeDecodeError as exc:
            problems.append(f"{rel}:1: not valid UTF-8 ({exc.reason})")
            return None

    for rel in REQUIRED_FILES:
        text = load(rel)
        if text is not None:
            texts[rel] = text
    panel_dir = root / "panel"
    panel_files = sorted(p.name for p in panel_dir.glob("*.md") if p.name != "merge-record.md") if panel_dir.is_dir() else []
    for fname in panel_files:
        text = load(f"panel/{fname}")
        if text is not None:
            texts[f"panel/{fname}"] = text
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root).as_posix()
        if rel not in texts and rel not in REQUIRED_FILES:
            text = load(rel)
            if text is not None:
                texts[rel] = text

    for rel, text in texts.items():
        for marker in ("**Status:**", "**Reviewed:**"):
            if marker not in text:
                problems.append(f"{rel}:1: missing header line {marker}")

    # Entries, with their shapes and values.
    parsed: dict[str, tuple[Spec, list[Entry]]] = {}

    def parse(rel: str, spec: Spec) -> None:
        entries, structural = parse_entries(texts[rel])
        problems.extend(f"{rel}:{p}" for p in structural)
        parsed[rel] = (spec, entries)

    for rel, spec in SPECS.items():
        if rel in texts:
            parse(rel, spec)
    for fname in panel_files:
        rel = f"panel/{fname}"
        seat = fname[:-3]
        if rel not in texts:
            continue
        if seat not in SEATS:
            problems.append(f"{rel}:1: file name is not a seat key ({', '.join(SEATS)})")
            continue
        parse(rel, raw_spec(seat))

    known: dict[str, set[str]] = {"Q": set(), "C": set(), "T": set(), "E": set()}
    raw_ids: dict[str, str] = {}
    tier_counts = {t: 0 for t in TIERS}
    pending_counts = {t: 0 for t in TIERS}
    for rel, (spec, entries) in parsed.items():
        seen: dict[str, int] = {}
        for e in entries:
            if not spec.id_re.match(e.id):
                problems.append(f"{rel}:{e.line}: malformed ID {e.id!r}; expected {spec.id_shape}")
            elif e.id in seen:
                problems.append(f"{rel}:{e.line}: duplicate ID {e.id} (first at line {seen[e.id]})")
            else:
                seen[e.id] = e.line
                if rel in SPECS:
                    known[e.id[0]].add(e.id)
                else:
                    raw_ids[e.id] = rel
            if spec.title_required and not e.title:
                problems.append(f"{rel}:{e.line}: {e.id} has no title")
            problems += check_shape(rel, spec, e, no_pending)
            problems += check_values(rel, spec, e)
            if rel == "questions.md":
                values = dict(e.fields)
                if values.get("Tier") in TIERS:
                    tier_counts[values["Tier"]] += 1
                    pending_counts[values["Tier"]] += sum(
                        1 for label, v in e.fields if label in PENDING_FIELDS and v.lower() == "pending")
    for rel, (spec, entries) in parsed.items():
        for e in entries:
            problems += check_refs(rel, spec, e, known)
    problems += check_links(parsed)

    # Tables.
    def tables_of(rel: str, headers: list[list[str]]) -> list[list[tuple[int, list[str]]]]:
        if rel not in texts:
            return [[] for _ in headers]
        tables = parse_tables(texts[rel])
        if len(tables) != len(headers):
            problems.append(f"{rel}:1: expected {len(headers)} table(s), found {len(tables)}")
            return [[] for _ in headers]
        rows = []
        for (header, body), expected in zip(tables, headers):
            if header != expected:
                problems.append(f"{rel}:1: table header must be | {' | '.join(expected)} |")
                rows.append([])
                continue
            for line, cells in body:
                if len(cells) != len(header):
                    problems.append(f"{rel}:{line}: row has {len(cells)} cells, expected {len(header)}")
            rows.append([(ln, c) for ln, c in body if len(c) == len(header)])
        return rows

    rel = "panel/merge-record.md"
    (merge_rows,) = tables_of(rel, [MERGE_HEADER])
    merged: dict[str, int] = {}
    for line, (raw, verdict, entry, reason) in merge_rows:
        where = f"{rel}:{line}: {raw}"
        if raw not in raw_ids:
            problems.append(f"{where}: no such raw question in panel/")
        elif raw in merged:
            problems.append(f"{where}: appears more than once (first at line {merged[raw]})")
        merged[raw] = merged.get(raw, line)
        if verdict not in VERDICTS:
            problems.append(f"{where}: Verdict {verdict!r} is not one of {', '.join(VERDICTS)}")
            continue
        letter, pool = {"kept": ("Q", known["Q"]), "misreading": ("Q", known["Q"]), "error": ("E", known["E"])}.get(
            verdict, (None, None))
        if letter is None:
            if entry.lower() != "none":
                problems.append(f'{where}: Entry must be "none" for verdict wrong')
        elif entry not in pool:
            problems.append(f"{where}: Entry {entry!r} is not an existing {letter}-ID")
        if verdict != "kept" and not reason:
            problems.append(f"{where}: Reason is required unless the verdict is kept")
    if not allow_unmerged:
        for raw, src in raw_ids.items():
            if raw not in merged:
                problems.append(f"{src}:1: {raw} has no row in panel/merge-record.md")

    (log_rows,) = tables_of("prep-log.md", [LOG_HEADER])
    for line, (day, rnd, mode, question, outcome, _note) in log_rows:
        where = f"prep-log.md:{line}"
        if not is_date(day):
            problems.append(f"{where}: Date {day!r} is not YYYY-MM-DD")
        if not (rnd.isdigit() and int(rnd) > 0):
            problems.append(f"{where}: Round {rnd!r} is not a positive integer")
        if mode not in MODES:
            problems.append(f"{where}: Mode {mode!r} is not one of {', '.join(MODES)}")
        if question not in known["Q"]:
            problems.append(f"{where}: Question {question!r} is not an existing Q-ID")
        if outcome not in OUTCOMES:
            problems.append(f"{where}: Outcome {outcome!r} is not one of {', '.join(OUTCOMES)}")

    simp_rows, backup_rows = tables_of("talk-notes.md", list(TALK_HEADERS))
    for line, cells in simp_rows:
        if cells[2] not in known["Q"]:
            problems.append(f"talk-notes.md:{line}: Question {cells[2]!r} is not an existing Q-ID")
    for line, cells in backup_rows:
        if cells[0] not in known["Q"]:
            problems.append(f"talk-notes.md:{line}: Question {cells[0]!r} is not an existing Q-ID")

    counts = (
        f"{sum(tier_counts.values())} questions (A {tier_counts['A']}, B {tier_counts['B']}, C {tier_counts['C']}), "
        f"{len(known['C'])} concepts, {len(known['T'])} tasks, {len(known['E'])} E-entries, {len(raw_ids)} raw, "
        f"{len(log_rows)} log rows; pending fields: A {pending_counts['A']}, B {pending_counts['B']}, "
        f"C {pending_counts['C']}"
    )
    prefix = "OK" if not problems else f"PROBLEMS ({len(problems)})"
    return problems, f"{prefix}: {counts}"


def emit(text: str) -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError, OSError):
        encoding = getattr(sys.stdout, "encoding", None) or "ascii"
        text = text.encode(encoding, errors="replace").decode(encoding)
    sys.stdout.write(text)
    sys.stdout.flush()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check the defense-preparation dossier.")
    parser.add_argument("root", type=Path, help="the dossier folder, supporting-material/defense")
    parser.add_argument("--allow-unmerged", action="store_true",
                        help="do not require every raw question to have a merge-record row")
    parser.add_argument("--no-pending", action="store_true", help="treat any pending field as a problem")
    args = parser.parse_args(argv)
    problems, summary = check_dossier(args.root, args.allow_unmerged, args.no_pending)
    emit("\n".join(problems if problems else [summary]) + "\n")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
