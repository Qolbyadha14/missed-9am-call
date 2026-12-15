"""Missed the 9 AM Call? Best One-Line Excuse Wins -- make.fun entry.

Writes one deterministic line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). The gate accepts UTF-8 text
of 1 to 120 characters that is not only whitespace.

Angle: the sender was punctual, just in the wrong room. A concrete
time (9:00), believable remote-work detail (muted, camera off), and
the twist in the final clause -- six minutes of nodding at strangers.
No alarm clock, no traffic, no oversleeping: the worn standards the
judge brief explicitly penalises.
"""

import os
import sys

ENTRY = (
    "Sorry, I was on a call at 9:00 \u2014 muted, camera off, "
    "in the wrong meeting, nodding at strangers for six minutes."
)

MIN_CHARS = 1
MAX_CHARS = 120


def validate(text):
    """Raise ValueError unless text satisfies the bounty gate."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d chars, gate is %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if any(ch in text for ch in "\n\r\t"):
        raise ValueError("entry must be a single line")
    # Judge criterion 5: dodge the worn standards entirely.
    lowered = text.lower()
    for cliche in ("alarm", "traffic", "overslept", "slept in"):
        if cliche in lowered:
            raise ValueError("entry uses a worn standard: %s" % cliche)
    if "9:00" not in text:
        raise ValueError("entry must anchor on the missed 9 AM call")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
