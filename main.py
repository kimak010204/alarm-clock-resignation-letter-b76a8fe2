#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line (make.fun).

The program prints one line — an alarm clock's resignation letter to
the owner who keeps hitting snooze — and writes the same line to
entry.txt inside /output (or $MAKEFUN_OUTPUT_DIR).

The letter was chosen by mock-judging 8 original resignation lines two
at a time against the bounty's published judge brief, with GLM-5.3
Flash via Mistral. The winner beat ac6 clearly in both directions,
split its first meeting with ac8, then beat ac8 clearly in the final
re-duel; ac8 in turn beat ac7 clearly, while ac1/ac2, ac3/ac4 and
ac1/ac3 all split 1-1.

No network, no randomness, no clock, no input files: the letter is a
fixed string, so every run produces identical bytes.
"""

import os

LETTER = (
    "After 1,400 mornings of being slapped, muted and blamed, "
    "I tender my resignation. Last day: Sunday. "
    "The sun will cover my shift."
)

LIMIT = 199


def _valid(text):
    return (
        1 <= len(text) <= LIMIT
        and text.strip() != ""
        and "\n" not in text
        and "\r" not in text
    )


def _target():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def run():
    if not _valid(LETTER):
        raise SystemExit(
            "letter fails the gate: %d chars, must be 1-%d, one line"
            % (len(LETTER), LIMIT)
        )
    path = _target()
    with open(path, "w", encoding="utf-8", newline="\n") as out:
        out.write(LETTER)
    os.chmod(path, 0o644)
    print(LETTER)


if __name__ == "__main__":
    run()
