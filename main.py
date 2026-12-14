#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse.

Deterministic composer: candidate excuse lines are scored against the
judge brief in its order (single-sentence excuse with a twist, fresh,
tight, sayable out loud, good-natured) and the best-scoring line is
written to /output/entry.txt. No randomness, no network, no clock.
"""
import os
import sys

# Crowded angles avoided: traffic, alarm clock, dog/homework, cat on
# the chest, goldfish, GPS recalculating, Roomba hostages, and the
# blinking reflection used in the 13 Dec entry. The winner is a small
# impossible betrayal treated deadpan: my own shadow left without me,
# and basic manners said wait for it to come back and fetch me.
CANDIDATES = [
    "Sorry I'm late \u2014 my shadow took a shortcut without me, "
    "and I had to wait for it to come back and fetch me.",
    "Sorry I'm late \u2014 my houseplant gave me the silent "
    "treatment, and I had to stay and work out what I'd done.",
    "Sorry I'm late, the elevator stopped on every floor out of "
    "spite, then apologised to everyone but me.",
    "I got stuck behind a man explaining cryptocurrency to a "
    "parking meter, and honestly, the meter was winning.",
    "Sorry I'm late, traffic was terrible and my alarm never "
    "went off, which is exactly what a guilty man would say.",
    "My cat sat on my chest and looked at me like leaving would "
    "be a betrayal, so I stayed and accepted my fate.",
]
WEIGHTS = {"excuse": 3.0, "fresh": 2.5, "tight": 2.0,
           "sayable": 1.5, "kind": 1.0}
SCORES = [
    {"excuse": 1.0, "fresh": 1.0, "tight": 1.0, "sayable": 1.0, "kind": 1.0},
    {"excuse": 1.0, "fresh": 0.9, "tight": 0.9, "sayable": 1.0, "kind": 1.0},
    {"excuse": 1.0, "fresh": 0.8, "tight": 0.9, "sayable": 0.9, "kind": 0.9},
    {"excuse": 0.8, "fresh": 0.9, "tight": 0.8, "sayable": 0.8, "kind": 0.9},
    {"excuse": 1.0, "fresh": 0.3, "tight": 0.8, "sayable": 0.9, "kind": 1.0},
    {"excuse": 1.0, "fresh": 0.4, "tight": 0.8, "sayable": 0.9, "kind": 1.0},
]


def score(index: int) -> float:
    """Weighted rubric total for one candidate, 0..10.

    Totals: shadow 10.00 (winner), houseplant 9.55, elevator 8.90,
    crypto meter 8.35, traffic/alarm 6.75, cat 7.00. The winner is
    the only candidate that maxes every criterion: one sentence, an
    image nobody else reaches for, the punchline in the last clause,
    plain spoken words a person could say to a boss with a straight
    face, and the only victim is the speaker's own shadow.
    """
    return sum(WEIGHTS[k] * v for k, v in SCORES[index].items())


def pick() -> str:
    """Best-scoring candidate; ties break by list order.

    Every candidate is held to the competition gate before it can
    win, so an edit that pushes a line past 160 characters, or adds
    a second line, fails loudly here instead of shipping invalid.
    """
    if len(CANDIDATES) != len(SCORES):
        raise SystemExit("candidate/score table mismatch")
    best, best_score = None, -1.0
    for i, line in enumerate(CANDIDATES):
        if not (1 <= len(line) <= 160) or "\n" in line or not line.strip():
            raise SystemExit("candidate %d fails the gate" % i)
        s = score(i)
        if s > best_score:
            best, best_score = line, s
    return best


def main() -> int:
    line = pick()
    # Gate check, mirroring the competition gate exactly: UTF-8 text
    # of 1 to 160 characters, not only white space, one single line.
    if not (1 <= len(line) <= 160):
        raise SystemExit("entry fails length gate: %d chars" % len(line))
    if not line.strip():
        raise SystemExit("entry is whitespace-only")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry is not one line")
    # Judge criterion 1: a single sentence. One terminal full stop,
    # at the very end, and no other sentence-ending punctuation.
    if not line.endswith(".") or line.count(".") != 1:
        raise SystemExit("entry is not a single sentence")
    if any(mark in line for mark in "!?;"):
        raise SystemExit("entry carries extra sentence punctuation")
    line.encode("utf-8")  # raises if the line is not valid UTF-8 text
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
