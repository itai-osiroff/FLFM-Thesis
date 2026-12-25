#!/usr/bin/env python3
"""The defense practice app: a local page over the dossier in supporting-material/defense.

Usage: python scripts/defense-prep/app/serve.py [--root FOLDER] [--port N] [--no-browser]
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import random
import re
import secrets
import sys
import threading
import webbrowser
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
import examiner as ex  # noqa: E402
import readiness  # noqa: E402
import staleness  # noqa: E402
from store import FILES, LOG, Conflict, Dossier, Rejected, cd  # noqa: E402


STATIC = Path(__file__).resolve().parent / "static"
REPO = Path(__file__).resolve().parents[3]
MAX_BODY = 2_000_000
MAX_PRESSES = 2
TYPES = {".js": "text/javascript", ".css": "text/css", ".woff2": "font/woff2", ".html": "text/html",
         ".webp": "image/webp"}


class BadRequest(Exception):
    pass


def need(body: dict, key: str, kind: type = str):
    value = body.get(key) if isinstance(body, dict) else None
    if not isinstance(value, kind) or (kind is int and isinstance(value, bool)):
        raise BadRequest(f"{key} is missing or has the wrong type.")
    return value


def read_transcript(body: dict) -> list[dict]:
    out = []
    for turn in need(body, "transcript", list):
        if not isinstance(turn, dict) or turn.get("who") not in ("examiner", "candidate", "return") \
                or not isinstance(turn.get("text"), str):
            raise BadRequest("The transcript is not valid.")
        out.append({"who": turn["who"], "text": turn["text"]})
    return out


def strings(body: dict, key: str) -> list[str]:
    values = need(body, key, list)
    if not all(isinstance(v, str) for v in values):
        raise BadRequest(f"{key} has the wrong type.")
    return values


def read_retries(body: dict) -> list[dict]:
    """Further tries at a question after the first, which alone counts for the log."""
    return [{"suggested": r.get("suggested") if isinstance(r, dict) else None, "transcript": read_transcript(r)}
            for r in body.get("retries") or []]


def read_figures() -> dict:
    """The thesis figures cut by make_figures.py, and the thesis commit they show."""
    try:
        return json.loads((STATIC / "figures" / "figures.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"commit": "", "figures": {}}


class App:
    def __init__(self, root: Path, repo: Path = REPO, claude: ex.Claude | None = None):
        self.dossier = Dossier(root)
        self.repo = Path(repo)
        self.claude = claude or ex.Claude(self.repo)
        self.token = secrets.token_urlsafe(24)

    # Plain requests: each takes the request body and returns JSON data

    def state(self, _body: dict | None = None) -> dict:
        d = self.dossier
        with d.lock:
            hashes = d.hashes()
            questions, concepts, tasks, errors = (d.entries(letter) for letter in "QCTE")
            log, sessions = d.log(), d.sessions()
            rows, backups = d.talk_rows()
        slides = staleness.read_slides(self.repo)
        ids = [s["id"] for s in slides]
        for row in rows:
            row["slides"] = staleness.slides_of(row["slide"], ids)
        for q in questions:
            q["wordings"] = ex.wordings(q)
        return {
            "questions": questions, "concepts": concepts, "tasks": tasks, "errors": errors, "hashes": hashes,
            "progress": readiness.progress(questions, concepts, tasks, log, sessions), "log": log,
            "sessions": sessions, "slides": slides, "talk_rows": rows, "backups": backups,
            "settings": d.settings(), "my_answers": d.my_answers(), "claude": self.claude.available(), "figures": read_figures()["figures"],
            "seats": list(ex.SEATS), "root": str(d.root), "today": date.today().isoformat(),
        }

    def upkeep(self, _body: dict | None = None) -> dict:
        problems, summary = self.dossier.check()
        questions = self.dossier.entries("Q")
        return {
            "problems": problems, "summary": summary,
            "stale": staleness.stale_quotes(questions, staleness.corpus(self.repo)),
            "changes": staleness.changes_since(self.repo, self.dossier.settings()["checked_commit"]),
            "figures_old": staleness.thesis_changed(self.repo, read_figures()["commit"]),
            "placeholders": [q["id"] for q in questions
                             if any(cd.PLACEHOLDER_RE.search(v) for v in q["fields"].values())],
        }

    def save(self, body: dict) -> dict:
        edits = need(body, "edits", list)
        if not edits or not all(isinstance(e, dict) for e in edits):
            raise BadRequest("There is nothing to save.")
        self.dossier.apply(edits, need(body, "hashes", dict))
        return self.state()

    def log(self, body: dict) -> dict:
        """Log one confirmed outcome and update the question's readiness mark with it."""
        ident, outcome, number = need(body, "question"), need(body, "outcome"), need(body, "round", int)
        row = {"date": date.today().isoformat(), "round": number, "mode": need(body, "mode"), "question": ident,
               "outcome": outcome, "note": need(body, "note")}
        transcript = read_transcript(body)
        with self.dossier.lock:
            if self.dossier.entry(ident)["id"][0] != "Q":
                raise BadRequest("Only questions go into the log.")
            mark = readiness.mark_for(self.dossier.log() + [row], ident)
            self.dossier.apply([{"id": ident, "field": "Readiness", "value": mark}], log_rows=[row])
            self.dossier.add_session({"mode": row["mode"], "round": number, "id": ident, "outcome": outcome,
                                      "suggested": body.get("suggested"), "note": row["note"],
                                      "seconds": body.get("seconds"), "slide": body.get("slide"),
                                      "session": body.get("session"), "retries": read_retries(body),
                                      "transcript": transcript})
        return self.state()

    def concept(self, body: dict) -> dict:
        ident, outcome = need(body, "id"), need(body, "outcome")
        whiteboard = need(body, "whiteboard", bool)
        transcript = read_transcript(body)
        if outcome not in cd.OUTCOMES or ident[:1] != "C":
            raise BadRequest("The concept result is not valid.")
        with self.dossier.lock:
            mark = readiness.concept_mark(outcome, whiteboard)
            self.dossier.apply([{"id": ident, "field": "Readiness", "value": mark}])
            self.dossier.add_session({"mode": "concept", "id": ident, "outcome": outcome,
                                      "suggested": body.get("suggested"), "whiteboard": whiteboard,
                                      "note": need(body, "note"), "retries": read_retries(body),
                                      "transcript": transcript})
        return self.state()

    def talk_end(self, body: dict) -> dict:
        self.dossier.add_session({"mode": "interrupted-talk", "round": need(body, "round", int),
                                  "from_start": need(body, "from_start", bool),
                                  "reached_end": need(body, "reached_end", bool),
                                  "last_slide": need(body, "last_slide"), "seconds": body.get("seconds")})
        return self.state()

    def settings(self, body: dict) -> dict:
        self.dossier.save_settings(body)
        return self.state()

    def my_answer(self, body: dict) -> dict:
        self.dossier.save_my_answer(need(body, "id"), need(body, "text"))
        return self.state()

    # Streams: each yields events for the page

    def examine(self, body: dict):
        entry = self.dossier.entry(need(body, "id"))
        transcript = read_transcript(body)
        if sum(t["who"] == "candidate" for t in transcript) > MAX_PRESSES:
            raise BadRequest("The examiner has already pressed twice.")
        system, prompt = ex.follow_up_call(entry, need(body, "seat"), transcript)
        for piece in self.claude.text(system, prompt, self.dossier.settings()["examiner_model"]):
            yield {"type": "text", "text": piece}
        yield {"type": "done"}

    def judge(self, body: dict):
        entry, transcript = self.dossier.entry(need(body, "id")), read_transcript(body)
        slide, earlier = body.get("slide"), body.get("earlier")
        if earlier is not None:
            earlier = {"transcript": read_transcript(earlier), "missing": strings(earlier, "missing")}
        call = ex.judge_call(entry, transcript, slide if isinstance(slide, dict) else None, earlier)
        for kind, data in self.claude.structured(*call, self.dossier.settings()["examiner_model"]):
            if kind == "done":
                yield {"type": "done", "verdict": data}

    def report(self, body: dict):
        """Sum up the verdicts of a mock exam."""
        results = []
        for r in need(body, "results", list):
            entry = self.dossier.entry(need(r, "id"))
            traps = [{"said": need(t, "said"), "why": need(t, "why")} for t in need(r, "traps", list)]
            results.append({"id": entry["id"], "title": entry["title"], "outcome": need(r, "outcome"),
                            "reason": need(r, "reason"), "traps": traps, "missing": strings(r, "missing"),
                            "unsupported": strings(r, "unsupported")})
        if not results:
            raise BadRequest("There is nothing to sum up.")
        asked = {r["id"] for r in results}
        for kind, data in self.claude.structured(*ex.report_call(results), self.dossier.settings()["examiner_model"]):
            if kind == "done":  # keep only questions that were really asked
                repeats = [{**p, "ids": [i for i in p["ids"] if i in asked]} for p in data["repeats"]]
                yield {"type": "done", "strength": data["strength"], "repeats": [p for p in repeats if p["ids"]],
                       "first": [f for f in data["first"] if f["id"] in asked]}

    def pick_interruptions(self, start: str, count: int) -> list[dict]:
        """Choose talk-notes rows: unfinished and tier-A questions first, one per design slide, spread out."""
        state = self.state()
        ids = [s["id"] for s in state["slides"]]
        if start not in ids:
            raise BadRequest(f"There is no slide {start}.")
        allowed = ids[ids.index(start):]
        questions = {q["id"]: q for q in state["questions"]}
        rows = [r for r in state["talk_rows"] if set(r["slides"]) & set(allowed) and r["question"] in questions]
        random.shuffle(rows)
        rows.sort(key=lambda r: (r["question"] in state["progress"]["finished"],
                                 questions[r["question"]]["fields"]["Tier"] != "A"))
        chosen, used_slides, used_questions = [], set(), set()
        titles = {s["id"]: s["title"] for s in state["slides"]}
        for row in rows:
            slide = [s for s in row["slides"] if s in allowed][-1]
            design = slide.rstrip("abcdefghijklmnopqrstuvwxyz")
            if design in used_slides or row["question"] in used_questions or len(chosen) >= count:
                continue
            used_slides.add(design)
            used_questions.add(row["question"])
            chosen.append({"slide": slide, "title": titles[slide], "question": row["question"],
                           "simplification": row["simplification"],
                           "question_text": questions[row["question"]]["fields"]["Question"]})
        return sorted(chosen, key=lambda c: ids.index(c["slide"]))

    def interruptions(self, body: dict):
        items = self.pick_interruptions(need(body, "start"), max(1, min(12, need(body, "count", int))))
        plain = [{"slide": i["slide"], "question": i["question"], "text": i["question_text"]} for i in items]
        if not items or body.get("plain"):
            yield {"type": "done", "items": plain}
            return
        for kind, data in self.claude.structured(*ex.interrupt_call(items), self.dossier.settings()["examiner_model"]):
            if kind == "done":
                # Fall back to the prepared wording for any item Claude left out.
                # Claude may label an item "Slide 4c" or "4c: title" where the id is "4c".
                texts = {re.sub(r"(?i)^\s*slide\s+", "", str(t.get("slide"))).split(":")[0].strip(): t.get("text")
                         for t in data["items"] if isinstance(t, dict)}
                yield {"type": "done", "items": [{**p, "text": texts.get(p["slide"]) or p["text"]} for p in plain]}

    def draft(self, body: dict):
        entry, complaint = self.dossier.entry(need(body, "id")), need(body, "complaint").strip()
        if not complaint:
            raise BadRequest("Say what is wrong with the entry first.")
        linked_ids = [i for k in ("Tasks", "Concepts") for i in cd.id_tokens(entry["fields"].get(k, "")) if i[:1] in "TC"
                      and i.lower() != "none"]
        linked = [self.dossier.entry(i) for i in linked_ids]
        system, prompt, schema = ex.draft_call(entry, linked, complaint, read_transcript(body))
        for kind, data in self.claude.structured(system, prompt, schema, self.dossier.settings()["drafter_model"],
                                                 ex.DRAFT_SECONDS, read_repo=True):
            if kind == "reading":
                yield {"type": "reading", "name": data}
            else:
                yield {"type": "done", **self.review_draft(data)}

    def review_draft(self, data: dict) -> dict:
        """Pair each proposed value with the current one, and test the whole draft against the checker."""
        hashes, edits, dropped = self.dossier.hashes(), [], []
        for e in data["edits"]:
            try:
                before = self.dossier.entry(e["id"])["fields"][e["field"]]
            except (Rejected, KeyError):
                dropped.append(f"{e.get('id')} {e.get('field')}: there is no such field.")
                continue
            if e["field"] in ("Readiness", "Decision"):
                dropped.append(f"{e['id']} {e['field']}: only you set this.")
            elif e["value"].strip() != before.strip():
                edits.append({**e, "before": before, "fills_placeholder":
                              len(cd.PLACEHOLDER_RE.findall(e["value"])) < len(cd.PLACEHOLDER_RE.findall(before))})
        problems = []
        if edits:
            try:
                self.dossier.apply(edits, dry_run=True)
            except Rejected as exc:
                problems = exc.problems
        return {"summary": data["summary"], "questions": data["questions"], "edits": edits, "dropped": dropped,
                "problems": problems, "hashes": hashes}


GETS = {"/api/state": App.state, "/api/upkeep": App.upkeep}
POSTS = {"/api/save": App.save, "/api/log": App.log, "/api/concept": App.concept, "/api/talk": App.talk_end,
         "/api/settings": App.settings, "/api/my-answer": App.my_answer}
STREAMS = {"/api/examine": App.examine, "/api/judge": App.judge, "/api/interruptions": App.interruptions,
           "/api/draft": App.draft, "/api/report": App.report}


def failure(exc: Exception) -> tuple[int, dict]:
    if isinstance(exc, Conflict):
        return 409, {"error": str(exc), "conflict": True}
    if isinstance(exc, Rejected):
        return 422, {"error": "This was not saved.", "problems": exc.problems}
    if isinstance(exc, BadRequest):
        return 400, {"error": str(exc)}
    if isinstance(exc, ex.ClaudeError):
        return 502, {"error": str(exc), "claude": True}
    if isinstance(exc, OSError):
        return 500, {"error": f"A file could not be read or written: {exc}"}
    return 500, {"error": f"Unexpected problem: {type(exc).__name__}: {exc}"}


class Handler(BaseHTTPRequestHandler):
    app: App
    server_version = "DefensePractice"

    def log_message(self, *_args) -> None:
        pass

    def _send(self, status: int, data: bytes, kind: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", f"{kind}; charset=utf-8" if kind.startswith("text/") or "json" in kind else kind)
        self.send_header("Content-Length", str(len(data)))
        self._common()
        self.end_headers()
        self.wfile.write(data)

    def _common(self) -> None:
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'self' 'unsafe-inline'; "
                         "img-src 'self' data:; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")

    def _json(self, status: int, data: dict) -> None:
        self._send(status, json.dumps(data, ensure_ascii=False).encode("utf-8"), "application/json")

    def _allowed(self, api: bool) -> bool:
        port = self.server.server_address[1]
        hosts = {f"127.0.0.1:{port}", f"localhost:{port}"}
        origin = self.headers.get("Origin")
        ok = self.headers.get("Host") in hosts and (origin is None or origin in {f"http://{h}" for h in hosts})
        if ok and api:
            ok = secrets.compare_digest(self.headers.get("X-Token", ""), self.app.token)
        if not ok:
            self._json(403, {"error": "This request did not come from the practice app's own page. Reload the page."})
        return ok

    def do_GET(self) -> None:
        path = urlsplit(self.path).path
        if not self._allowed(path.startswith("/api/")):
            return
        if path in GETS:
            try:
                self._json(200, GETS[path](self.app))
            except Exception as exc:  # every failure is shown on the page
                self._json(*failure(exc))
            return
        if path == "/":
            page = (STATIC / "index.html").read_text(encoding="utf-8").replace("{{token}}", self.app.token)
            self._send(200, page.encode("utf-8"), "text/html")
            return
        target = (STATIC / path.lstrip("/")).resolve()
        if path.startswith("/static/"):
            target = (STATIC / path.removeprefix("/static/")).resolve()
        if not target.is_relative_to(STATIC) or not target.is_file():
            self._json(404, {"error": "There is no such page."})
            return
        self._send(200, target.read_bytes(), TYPES.get(target.suffix) or mimetypes.guess_type(target.name)[0]
                   or "application/octet-stream")

    def do_POST(self) -> None:
        if not self._allowed(True):
            return
        path = urlsplit(self.path).path
        try:
            size = int(self.headers.get("Content-Length") or 0)
            if not 0 < size <= MAX_BODY:
                raise BadRequest("The request is empty or too large.")
            body = json.loads(self.rfile.read(size))
            if not isinstance(body, dict):
                raise BadRequest("The request is not valid.")
            if path in STREAMS:
                self._stream(STREAMS[path](self.app, body))
            elif path in POSTS:
                self._json(200, POSTS[path](self.app, body))
            else:
                self._json(404, {"error": "There is no such action."})
        except (ValueError, UnicodeDecodeError):
            self._json(400, {"error": "The request is not valid."})
        except ConnectionError:
            pass
        except Exception as exc:
            self._json(*failure(exc))

    def _stream(self, events) -> None:
        """Send events as one JSON object per line. A closed page stops the Claude call."""
        started = False
        try:
            for event in events:
                if not started:
                    started = True
                    self.send_response(200)
                    self.send_header("Content-Type", "application/x-ndjson; charset=utf-8")
                    self._common()
                    self.end_headers()
                self.wfile.write((json.dumps(event, ensure_ascii=False) + "\n").encode("utf-8"))
                self.wfile.flush()
        except ConnectionError:
            pass
        except Exception as exc:
            if not started:
                raise
            line = {"type": "error", **failure(exc)[1]}
            self.wfile.write((json.dumps(line, ensure_ascii=False) + "\n").encode("utf-8"))
        finally:
            events.close()


class Server(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = False  # on Windows, reuse would let two servers share one port


def make_server(app: App, port: int) -> Server:
    handler = type("BoundHandler", (Handler,), {"app": app})
    last: OSError | None = None
    for candidate in ([0] if port == 0 else range(port, port + 20)):
        try:
            return Server(("127.0.0.1", candidate), handler)
        except OSError as exc:
            last = exc
    raise SystemExit(f"No free port from {port} to {port + 19}: {last}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Practise for the thesis defense with the dossier.")
    parser.add_argument("--root", type=Path, default=REPO / "supporting-material" / "defense",
                        help="the dossier folder (default: supporting-material/defense)")
    parser.add_argument("--port", type=int, default=8765, help="first port to try (default: 8765)")
    parser.add_argument("--no-browser", action="store_true", help="do not open the page")
    args = parser.parse_args(argv)
    missing = [name for name in (*FILES.values(), LOG) if not (args.root / name).is_file()]
    if missing:
        parser.error(f"{args.root} is not a dossier folder: {', '.join(missing)} not found")
    app = App(args.root)
    server = make_server(app, args.port)
    url = f"http://127.0.0.1:{server.server_address[1]}/"
    print(f"Defense practice is running at {url}\nPress Ctrl+C to stop it.", flush=True)
    if not app.claude.available():
        print("The claude command was not found, so you will rate your own answers.", flush=True)
    if not args.no_browser:
        threading.Timer(0.3, webbrowser.open, [url]).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
