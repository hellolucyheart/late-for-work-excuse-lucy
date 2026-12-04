#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single original excuse line to /output/entry.txt.

The sealed gate requires /output/entry.txt to hold UTF-8 text of
1 to 120 characters, not only whitespace. This program validates
the line against that cap before writing, so a bad line fails
loudly here instead of silently failing the gate.

Standard library only; fully deterministic: the same line is
written on every run.
"""

import os
import sys

# The entry: one line, spoken straight-faced at the office door.
# A parrot that learned the alarm sound is a fresh angle (no traffic,
# no dead battery, no oversleeping routine), with one concrete detail
# that sells it: the snooze button, pressed since 6 a.m.
EXCUSE = (
    "Sorry I'm late \u2014 my neighbour's parrot learned my alarm "
    "sound and has been hitting snooze since 6 a.m."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120

# Angles the judge brief calls dead: traffic, dead battery, flat tyre,
# and the plain oversleeping routine. The entry must stay clear of them.
DEAD_ANGLES = ("traffic jam", "dead battery", "flat tyre", "overslept")


def validate(line):
    """Check one line against the contest gate; return the clean line."""
    text = line.strip()
    if not text:
        raise ValueError("excuse must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "excuse is %d characters, over the %d cap" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if "late" not in text.lower():
        raise ValueError("excuse must name the lateness")
    lowered = text.lower()
    for angle in DEAD_ANGLES:
        if angle in lowered:
            raise ValueError("excuse leans on a dead angle: %s" % angle)
    text.encode("utf-8")  # raises if the line is not valid UTF-8
    return text


def main():
    text = validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print("wrote %d characters to %s" % (len(text), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
