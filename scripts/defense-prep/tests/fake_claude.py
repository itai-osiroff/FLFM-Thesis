"""A stand-in for the claude command. FAKE_CLAUDE picks how it behaves."""
import json
import os
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
args, prompt = sys.argv[1:], sys.stdin.buffer.read().decode("utf-8")
mode = os.environ.get("FAKE_CLAUDE", "ok")


def send(event):
    print(json.dumps(event), flush=True)


if os.environ.get("FAKE_CLAUDE_RECORD"):
    with open(os.environ["FAKE_CLAUDE_RECORD"], "w", encoding="utf-8") as f:
        json.dump({"args": args, "prompt": prompt, "cwd": os.getcwd(), "pid": os.getpid()}, f)
print("not json")
send({"type": "system", "subtype": "init"})
if mode == "crash":
    print("boom", file=sys.stderr)
    sys.exit(3)
if mode == "hang":
    time.sleep(60)
if mode == "error":
    send({"type": "result", "subtype": "success", "is_error": True, "result": "Usage limit reached"})
    sys.exit(1)
if "--json-schema" in args:
    wanted = json.loads(args[args.index("--json-schema") + 1])["required"]
    if "outcome" in wanted:
        data = {"outcome": "shaky", "reason": "r", "traps": [{"said": "49 times", "why": "about 42"}], "missing": ["m"],
                "unsupported": [], "author_facts": [], "note": "said 49 | times", "thread": "It returns.",
                "improved": "You now concede it."}
        data = {k: data[k] for k in wanted}
    elif "repeats" in wanted:
        data = {"repeats": [{"pattern": "p", "ids": ["Q-003", "Q-999"]}, {"pattern": "gone", "ids": ["Q-999"]}],
                "first": [{"id": "Q-003", "why": "w"}, {"id": "Q-999", "why": "w"}], "strength": ""}
    elif "items" in wanted:
        slide = prompt.split("## Slide ", 1)[1].split(":", 1)[0]
        data = {"items": [{"slide": f"Slide {slide}", "text": "Interrupting?"}]}
    else:
        send({"type": "assistant", "message": {"content": [
            {"type": "tool_use", "name": "Read", "input": {"file_path": "C:\\x\\06_discussion.tex"}}]}})
        data = json.loads(os.environ.get("FAKE_CLAUDE_DRAFT") or '{"summary": "s", "edits": [], "questions": []}')
    if mode == "malformed":
        data = {"other": 1}
    send({"type": "result", "subtype": "success", "is_error": False, "result": "", "structured_output": data})
else:
    if mode != "nostream":
        for piece in ("Where does ", "\u0394x come from?"):
            send({"type": "stream_event", "event": {"type": "content_block_delta",
                                                    "delta": {"type": "text_delta", "text": piece}}})
    send({"type": "result", "subtype": "success", "is_error": False, "result": "Where does \u0394x come from?"})
