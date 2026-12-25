"""Readiness against the finish line of the dossier README, and what to practise next.

Finish line: every tier-A question solid in two rounds in a row, one full
interrupted talk that reaches the end, and every concept explained at the board.
"""
from __future__ import annotations

WORST = {"stalled": 0, "shaky": 1, "solid": 2}


def rounds_of(log: list[dict], ident: str) -> list[dict]:
    """One result per round, oldest first; a question asked twice in a round counts by its worst outcome."""
    rounds: dict[int, dict] = {}
    for row in log:
        if row["question"] != ident or row["outcome"] not in WORST:
            continue
        old = rounds.get(row["round"])
        if old is None or WORST[row["outcome"]] < WORST[old["outcome"]]:
            rounds[row["round"]] = row
    return [rounds[n] for n in sorted(rounds)]


def finished(log: list[dict], ident: str) -> bool:
    last = rounds_of(log, ident)[-2:]
    return len(last) == 2 and all(r["outcome"] == "solid" for r in last)


def mark_for(log: list[dict], ident: str) -> str:
    """The Readiness mark that the log supports."""
    rounds = rounds_of(log, ident)
    if not rounds or rounds[-1]["outcome"] == "stalled":
        return "not yet"
    return "solid" if finished(log, ident) else "shaky"


def concept_mark(outcome: str, whiteboard: bool) -> str:
    if outcome == "stalled":
        return "not yet"
    return "solid" if outcome == "solid" and whiteboard else "shaky"


def next_round(log: list[dict], sessions: list[dict]) -> int:
    used = [r["round"] for r in log] + [s["round"] for s in sessions if isinstance(s.get("round"), int)]
    return max(used, default=0) + 1


def order(questions: list[dict], log: list[dict]) -> list[str]:
    """Question IDs in the order to practise them, without the finished ones."""
    def key(q: dict):
        rounds = rounds_of(log, q["id"])
        last = rounds[-1]["outcome"] if rounds else None
        if last is None and q["fields"]["Readiness"] == "shaky":
            last = "shaky"  # marked by hand before any round
        rank = {"stalled": 0, "shaky": 1, None: 2, "solid": 3}[last]
        return q["fields"]["Tier"], rank, rounds[-1]["round"] if rounds else 0, q["id"]

    return [q["id"] for q in sorted(questions, key=key) if not finished(log, q["id"])]


def talk_done(sessions: list[dict]) -> bool:
    return any(s.get("mode") == "interrupted-talk" and s.get("reached_end") and s.get("from_start") for s in sessions)


def progress(questions: list[dict], concepts: list[dict], tasks: list[dict], log: list[dict],
             sessions: list[dict]) -> dict:
    tier_a = [q["id"] for q in questions if q["fields"]["Tier"] == "A"]
    waiting = [q["id"] for q in questions if q["fields"]["Status"] == "needs-author-evidence"]

    def task_key(t: dict):
        f = t["fields"]
        return f["Answer stands without it"] == "yes", -len(f["Serves"].split(",")), t["id"]

    return {
        "tier_a": {"done": sum(finished(log, i) for i in tier_a), "total": len(tier_a)},
        "concepts": {"done": sum(c["fields"]["Readiness"] == "solid" for c in concepts), "total": len(concepts)},
        "talk": talk_done(sessions),
        "waiting": waiting,
        "finished": [q["id"] for q in questions if finished(log, q["id"])],
        "history": {q["id"]: [{"round": r["round"], "outcome": r["outcome"], "date": r["date"], "note": r["note"]}
                              for r in rounds_of(log, q["id"])] for q in questions},
        "order": order(questions, log),
        "tasks": [t["id"] for t in sorted(tasks, key=task_key)],
        "next_round": next_round(log, sessions),
    }
