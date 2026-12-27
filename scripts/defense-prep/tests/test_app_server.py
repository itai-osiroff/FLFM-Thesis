import http.client
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import examiner as ex
import serve
from test_app_store import copy_dossier

REPO = Path(__file__).resolve().parents[3]
FAKE = [sys.executable, str(Path(__file__).resolve().parent / "fake_claude.py")]
TALK = [{"who": "examiner", "text": "Why?"}, {"who": "candidate", "text": "49 times the light."}]


class Case(unittest.TestCase):
    command = FAKE

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.root = copy_dossier(self.tmp)
        self.app = serve.App(self.root, REPO, ex.Claude(REPO, self.command))
        self.server = serve.make_server(self.app, 0)
        self.port = self.server.server_address[1]
        thread = threading.Thread(target=self.server.serve_forever, args=(0.02,), daemon=True)
        thread.start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)

    def call(self, method, path, body=None, headers=None):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=30)
        data = None if body is None else json.dumps(body)
        c.request(method, path, data, {"X-Token": self.app.token, **(headers or {})})
        r = c.getresponse()
        raw = r.read()
        c.close()
        return r.status, raw

    def get(self, path):
        status, raw = self.call("GET", path)
        self.assertEqual(status, 200, raw[:300])
        return json.loads(raw)

    def post(self, path, body, status=200):
        got, raw = self.call("POST", path, body)
        self.assertEqual(got, status, raw[:300])
        return json.loads(raw)

    def stream(self, path, body, status=200):
        got, raw = self.call("POST", path, body)
        self.assertEqual(got, status, raw[:300])
        return [json.loads(line) for line in raw.decode("utf-8").splitlines()]

    def fake(self, mode="ok", **env):
        p = patch.dict(os.environ, {"FAKE_CLAUDE": mode, **env})
        p.start()
        self.addCleanup(p.stop)


class RequestTest(Case):
    def test_only_the_own_page_may_call(self):
        for headers in ({"X-Token": "wrong"}, {"Host": "evil.example"}, {"Origin": "http://evil.example"}):
            for method, path, body in (("GET", "/api/state", None), ("POST", "/api/settings", {"defense_date": ""})):
                self.assertEqual(self.call(method, path, body, headers)[0], 403, headers)
        self.assertEqual(self.call("GET", "/", None, {"Host": "evil.example"})[0], 403)
        self.assertFalse((self.root / "practice").exists())

    def test_static_files_stay_in_their_folder(self):
        for path in ("/static/../serve.py", "/static/%2e%2e/serve.py", "/../serve.py", "/static/nope.js"):
            self.assertEqual(self.call("GET", path)[0], 404, path)

    def test_state_and_upkeep(self):
        before = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        s = self.get("/api/state")
        self.assertEqual(s["progress"]["tier_a"]["total"], sum(q["fields"]["Tier"] == "A" for q in s["questions"]))
        self.assertTrue(all(q["wordings"][0]["text"] for q in s["questions"]))
        for q in s["questions"]:
            variants = [v for v in q["fields"]["Variants"].split("\n") if v.startswith("- ")]
            self.assertEqual(len(q["wordings"]) - 1, len(variants), q["id"])
        u = self.get("/api/upkeep")
        self.assertEqual(u["problems"], [])
        self.assertIn("Q-005", u["placeholders"])
        self.assertEqual({p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}, before)

    def test_bad_bodies(self):
        self.assertEqual(self.call("POST", "/api/save", [])[0], 400)
        self.post("/api/save", {"edits": []}, 400)
        self.post("/api/log", {"question": "Q-003"}, 400)
        self.post("/api/nothing", {}, 404)
        self.post("/api/settings", {"defense_date": "soon"}, 422)

    def test_save_conflict_and_refusal(self):
        s = self.get("/api/state")
        edit = {"id": "Q-003", "field": "Traps", "value": "- new"}
        new = self.post("/api/save", {"edits": [edit], "hashes": s["hashes"]})
        self.assertNotEqual(new["hashes"]["questions.md"], s["hashes"]["questions.md"])
        self.assertTrue(self.post("/api/save", {"edits": [edit], "hashes": s["hashes"]}, 409)["conflict"])
        bad = self.post("/api/save", {"edits": [{**edit, "field": "Tier", "value": "D"}], "hashes": new["hashes"]}, 422)
        self.assertIn("Tier 'D'", bad["problems"][0])


class RoundTest(Case):
    def log(self, number, outcome, status=200, **more):
        return self.post("/api/log", {"question": "Q-003", "outcome": outcome, "round": number, "note": "n",
                                      "mode": "questioning", "transcript": TALK, **more}, status)

    def test_two_solid_rounds_finish_a_question(self):
        marks = []
        for number, outcome in ((1, "solid"), (2, "solid"), (3, "stalled")):
            s = self.log(number, outcome)
            q = next(q for q in s["questions"] if q["id"] == "Q-003")
            marks.append((q["fields"]["Readiness"], "Q-003" in s["progress"]["order"], s["progress"]["next_round"]))
        self.assertEqual(marks, [("shaky", True, 2), ("solid", False, 3), ("not yet", True, 4)])
        self.assertEqual(len(s["sessions"]), 3)
        self.assertEqual(s["sessions"][0]["transcript"], TALK)
        self.assertEqual(self.get("/api/upkeep")["problems"], [])

    def test_a_refused_outcome_leaves_no_trace(self):
        self.log(1, "great", 422)
        self.log(0, "solid", 422)
        s = self.get("/api/state")
        self.assertEqual((s["log"], s["sessions"]), ([], []))

    def test_only_the_first_try_counts(self):
        again = [{"suggested": "solid", "transcript": TALK}]
        s = self.log(1, "stalled", retries=again, session="exam")
        self.assertEqual([r["outcome"] for r in s["log"]], ["stalled"])
        self.assertEqual((s["sessions"][0]["retries"], s["sessions"][0]["session"]), (again, "exam"))
        self.log(2, "solid", 400, retries=["x"])

    def test_concept_and_talk(self):
        body = {"id": "C-001", "outcome": "solid", "whiteboard": False, "note": "", "transcript": TALK}
        done = [self.post("/api/concept", {**body, "whiteboard": w})["progress"]["concepts"]["done"] for w in (False, True)]
        self.assertEqual(done, [0, 1])
        talk = {"round": 1, "from_start": True, "reached_end": False, "last_slide": "5"}
        self.assertFalse(self.post("/api/talk", talk)["progress"]["talk"])
        self.assertTrue(self.post("/api/talk", {**talk, "reached_end": True})["progress"]["talk"])


class ClaudeTest(Case):
    BODY = {"id": "Q-003", "seat": "optics", "transcript": TALK}

    def test_follow_up_streams_and_has_no_tools(self):
        record = self.tmp / "record.json"
        self.fake(FAKE_CLAUDE_RECORD=str(record))
        events = self.stream("/api/examine", self.BODY)
        self.assertEqual("".join(e.get("text", "") for e in events), "Where does Δx come from?")
        self.assertEqual(events[-1], {"type": "done"})
        seen = json.loads(record.read_text(encoding="utf-8"))
        self.assertEqual(seen["args"][seen["args"].index("--tools") + 1], "")
        self.assertIn("--safe-mode", seen["args"])
        self.assertNotIn("FLFM-Thesis", seen["cwd"])
        self.assertIn("49 times the light.", seen["prompt"])
        self.fake("nostream")
        self.assertEqual(self.stream("/api/examine", self.BODY)[0]["text"], "Where does Δx come from?")

    def test_at_most_two_presses(self):
        self.stream("/api/examine", {**self.BODY, "transcript": TALK * 3}, 400)

    def test_verdicts(self):
        self.assertNotIn("thread", self.stream("/api/judge", self.BODY)[0]["verdict"])
        back = TALK + [{"who": "return", "text": "So, as I said"}]
        self.assertIn("thread", self.stream("/api/judge", {**self.BODY, "transcript": back})[0]["verdict"])
        self.assertEqual(self.stream("/api/judge", {**self.BODY, "id": "C-001"})[0]["verdict"]["outcome"], "shaky")

    def test_another_try_is_judged_against_the_earlier_one(self):
        record = self.tmp / "record.json"
        self.fake(FAKE_CLAUDE_RECORD=str(record))
        for ident in ("Q-003", "C-001"):
            earlier = {"transcript": TALK, "missing": ["gap number one"]}
            again = [TALK[0], {"who": "candidate", "text": "A better answer."}]
            body = {**self.BODY, "id": ident, "transcript": again, "earlier": earlier}
            self.assertEqual(self.stream("/api/judge", body)[0]["verdict"]["improved"], "You now concede it.")
            prompt = json.loads(record.read_text(encoding="utf-8"))["prompt"]
            order = [prompt.index(x) for x in ("49 times the light.", "gap number one", "A better answer.")]
            self.assertEqual(order, sorted(order))
        self.stream("/api/judge", {**self.BODY, "earlier": {"transcript": TALK, "missing": [1]}}, 400)
        self.stream("/api/judge", {**self.BODY, "earlier": "x"}, 400)

    def test_report_keeps_only_questions_that_were_asked(self):
        result = {"id": "Q-003", "outcome": "shaky", "reason": "r", "traps": [{"said": "a", "why": "b"}],
                  "missing": ["m"], "unsupported": []}
        report = self.stream("/api/report", {"results": [result]})[0]
        self.assertEqual(report["repeats"], [{"pattern": "p", "ids": ["Q-003"]}])
        self.assertEqual([f["id"] for f in report["first"]], ["Q-003"])
        self.stream("/api/report", {"results": []}, 400)
        self.stream("/api/report", {"results": [{**result, "traps": ["x"]}]}, 400)

    def test_failures_are_reported(self):
        for mode, text in (("crash", "boom"), ("error", "Usage limit"), ("malformed", "expected form")):
            self.fake(mode)
            error = self.stream("/api/judge", self.BODY, 502)[0]
            self.assertTrue(error["claude"])
            self.assertIn(text, error["error"])

    def test_timeout_ends_the_process(self):
        record = self.tmp / "record.json"
        self.fake("hang", FAKE_CLAUDE_RECORD=str(record))
        with patch.object(ex, "TURN_SECONDS", 2):
            start = time.monotonic()
            self.assertIn("within 2 seconds", self.stream("/api/examine", self.BODY, 502)[0]["error"])
        self.assertLess(time.monotonic() - start, 10)
        pid = json.loads(record.read_text(encoding="utf-8"))["pid"]
        if os.name == "nt":
            out = subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/NH"], capture_output=True, text=True).stdout
            self.assertNotIn(str(pid), out)

    def test_interruptions(self):
        s = self.get("/api/state")
        ids = [x["id"] for x in s["slides"]]
        for plain in (True, False):
            items = self.stream("/api/interruptions", {"start": "1", "count": 6, "plain": plain})[0]["items"]
            self.assertEqual(len(items), 6)
            self.assertEqual(len({i["question"] for i in items}), 6)
            order = [ids.index(i["slide"]) for i in items]
            self.assertEqual(order, sorted(order))
            self.assertTrue(all(i["text"] for i in items))
        self.assertEqual(items[0]["text"], "Interrupting?")
        late = self.stream("/api/interruptions", {"start": "27a", "count": 6, "plain": True})[0]["items"]
        self.assertTrue(late and all(i["slide"] in ("27a", "27b", "27c", "29a", "29b", "29c", "31") for i in late))
        self.stream("/api/interruptions", {"start": "99", "count": 6}, 400)

    def test_draft_is_checked_and_not_saved(self):
        before = (self.root / "questions.md").read_bytes()
        edits = [{"id": "Q-005", "field": "Short answer", "value": "By eye.", "reason": "r", "source": "author"},
                 {"id": "Q-005", "field": "Readiness", "value": "solid", "reason": "r", "source": ""},
                 {"id": "Q-005", "field": "Nope", "value": "x", "reason": "r", "source": ""}]
        self.fake(FAKE_CLAUDE_DRAFT=json.dumps({"summary": "s", "edits": edits, "questions": ["Which?"]}))
        body = {"id": "Q-005", "complaint": "wrong", "transcript": []}
        reading, done = self.stream("/api/draft", body)
        self.assertEqual(reading["name"], "06_discussion.tex")
        self.assertEqual([(e["field"], e["fills_placeholder"]) for e in done["edits"]], [("Short answer", True)])
        self.assertEqual((len(done["dropped"]), done["problems"]), (2, []))
        self.assertEqual((self.root / "questions.md").read_bytes(), before)
        edits[0].update(field="Tasks", value="T-001")
        self.fake(FAKE_CLAUDE_DRAFT=json.dumps({"summary": "s", "edits": edits, "questions": []}))
        self.assertTrue(self.stream("/api/draft", body)[-1]["problems"])
        self.stream("/api/draft", {**body, "complaint": " "}, 400)


class NoClaudeTest(Case):
    command = []

    def test_the_page_is_told(self):
        self.assertFalse(self.get("/api/state")["claude"])
        self.assertIn("not found", self.stream("/api/examine", ClaudeTest.BODY, 502)[0]["error"])
        self.assertTrue(self.stream("/api/interruptions", {"start": "1", "count": 3, "plain": True})[0]["items"])


if __name__ == "__main__":
    unittest.main()
