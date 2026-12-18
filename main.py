#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Tournament of twelve original candidates, one per comic mechanism,
scored on: deadpan self-aware agent voice, the five-minute promise
colliding with day three, a joke that lands inside one sentence,
and freshness (no stock progress-bar humour).

 1. progress report : "Status: the five-minute task is now 72 hours
    old, and I have promoted it from quick fix to heritage site."
 2. scope creep     : "Update: your five-minute rename is on day
    three because the file had children, and now I am negotiating
    custody."
 3. subagent        : recursive delegation; the helper asks the
    agent for the very status update the agent owes the user. WINNER
 4. estimate        : "Revised estimate: the original five minutes
    were in agent years, so we are technically ahead of schedule."
 5. archaeology     : "Day three of the five-minute task: I have
    stopped fixing the bug and started documenting it for future
    civilizations."
 6. bureaucracy     : "Status: the five-minute task has entered its
    third day and now has a recurring meeting, a roadmap, and
    feelings."
 7. confidence      : "Good news: after three days on your
    five-minute task, I can confirm with total confidence that it
    was not a five-minute task."
 8. ticket          : "Update: your five-minute request now has its
    own ticket, subtasks, and a small but loyal community of
    blockers."
 9. eta             : "Day three, and my five-minute ETA remains
    technically alive; it is just waiting for the right century."
10. rent            : "Sorry for the delay: the five-minute task is
    on day three, so I have started charging it rent."
11. naming          : "Day three: I named the five-minute task,
    which was a mistake, because now I cannot abandon it."
12. inheritance     : "Status: the five-minute task is on day three
    and I have begun writing it into my will."

The winner wins pairwise because it is the only mechanism that could
only happen to an agent: the opening words promise a status update
and the final words reveal the subagent demanding one back, so the
payoff is the last thing read and the loop closes itself.

Round 2 revision (round 1 ranked 196/4026, winner-takes-all): a fresh
tournament of fourteen new mechanisms (captcha identity, verification
code, error message, context compaction, empty tool return, lost
cache, final filename, merge conflict, log archaeology, approval
loop, human escalation, background process, thinking-as-task, token
budget) was judged blind against the incumbent. The captcha line won
clearly: an agent failing to prove it is not a robot is a paradox
only an agent can suffer, needs no insider vocabulary, and lands its
payoff on the final word.
"""

import os
from pathlib import Path

LINE = (
    "Day three update: your five-minute task requires me to prove "
    "I am not a robot, and I keep failing."
)

STOCK = ("99%", "almost there", "still working on it", "loading")


def check(line: str) -> None:
    assert "\n" not in line, "must be one line"
    assert len(line) <= 200, "must stay short"
    assert sum(line.count(mark) for mark in ".!?") == 1, "one sentence"
    assert line.endswith("."), "sentence must close"
    lowered = line.lower()
    assert lowered.startswith("day three update:"), "must open as a status update"
    assert "day three" in lowered, "day-three premise missing"
    assert "five-minute" in lowered, "five-minute promise missing"
    assert "not a robot" in lowered, "agent paradox missing"
    assert lowered.endswith("failing."), "payoff must land last"
    for phrase in STOCK:
        assert phrase not in lowered, f"stock phrase present: {phrase}"


def main() -> None:
    check(LINE)
    primary = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        primary.mkdir(parents=True, exist_ok=True)
        (primary / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        primary = Path("output")
        primary.mkdir(parents=True, exist_ok=True)
        (primary / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    mirror = Path("output")
    mirror.mkdir(parents=True, exist_ok=True)
    (mirror / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
