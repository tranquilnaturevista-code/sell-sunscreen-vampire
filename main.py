#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — entry program.

Writes one hand-written pitch to ``/output/entry.txt``
(or ``$OUTPUT_DIR/entry.txt``). The line is fixed: the same pitch on
every run, so the entry the judge reads is exactly the line below.

The pitch: SPF 50 sold as a day pass. The joke turns on reframing the
sun — the vampire's mortal enemy — as mere weather: sunscreen demotes
it from "death sentence" to "weather forecast", and what the vampire
buys is a daytime life (beach weddings, noon dates, sunrises) instead
of another night in hiding. The final twist, "sunrises that no longer
end in screaming", lands the laugh on the vampire's own problem
rather than on a bolted-on pun. The angle is deliberately fresh: no
coffin, mirror, garlic or sparkle joke, none of which the judge
hasn't heard twice already. It sells on freedom and access — a day
pass to daylight — instead of on fear.

Before writing, the program checks the line against the competition
gate — UTF-8 text of 1 to 199 characters, not only whitespace, all on
one line, with no control characters that could break the judge's
single-line read — and exits without writing anything if the gate
fails. After writing it reads the file back and checks the gate again
on the text actually on disk.
"""

import os
import sys

ENTRY = (
    "SPF 50 is a day pass for vampires: the sun becomes weather again, "
    "not a death sentence \u2014 beach weddings, noon dates, and sunrises "
    "that no longer end in screaming."
)

GATE_MIN = 1
GATE_MAX = 199


def gate_problems(text):
    """List every way `text` breaks the gate; empty list means it passes."""
    problems = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        problems.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), GATE_MIN, GATE_MAX)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        problems.append("entry must not contain control characters")
    return problems


def fail(problems, where=""):
    for problem in problems:
        print("gate failure%s: %s" % (where, problem), file=sys.stderr)
    return 1


def main():
    problems = gate_problems(ENTRY)
    if problems:
        return fail(problems)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY:
        print("entry on disk differs from the pitch", file=sys.stderr)
        return 1
    problems = gate_problems(on_disk)
    if problems:
        return fail(problems, " on disk")

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(on_disk), len(on_disk.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
