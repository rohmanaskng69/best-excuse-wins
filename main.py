#!/usr/bin/env python3
"""Best Excuse Wins — make.fun entry.

Competition: Best Excuse Wins (u-cukimbekk-best-excuse-wins-ff0b70e9)
A program that writes one killer line — the funniest excuse for missing
a deadline — to /output/entry.txt, the file the gate reads (1-140 UTF-8
characters, one sentence).

The line is a fixed string, so the entry is deterministic by design:
both grading runs produce byte-identical output. No network, no
randomness, no input, no reads outside this repository.

Champion line (local-judge duel winner, see JUDGE_LOG.md): the rule of
three over an ordinary morning — alarm, coffee, laptop update — where
the third, involuntary beat (the update nobody asked for) quietly eats
the deadline itself. It beat the circular-email line in both tie-break
orders and the reminder line lost to the email line 2-0. Deciding
factor in every duel: criterion 2 of the official rubric — a concrete,
sayable morning routine beats an abstract paradox. Specific, said out
loud, punch word ("deadline") last.
"""

import os

EXCUSE = (
    "My alarm went off, my coffee brewed, my laptop updated, "
    "and by the time it finished, so had the deadline."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Gate: 1-140 UTF-8 characters. Assert before writing so a too-long
    # or empty line fails loudly here instead of silently producing a
    # rejected entry.
    assert 1 <= len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} chars, gate is 1-140"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE)
    # The grader reads the output as another user, so the file must be
    # world-readable. Never chmod the /output folder itself: the grader
    # provides it as a root-owned mount and the program runs as a
    # non-root user, so chmod on it fails with EPERM.
    os.chmod(OUTPUT_PATH, 0o644)
    print(EXCUSE)


if __name__ == "__main__":
    main()
