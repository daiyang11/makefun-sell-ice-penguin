#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun bounty entry.

Writes one line that sells ice to a penguin
to /output/entry.txt (the path the bounty requires).

Also writes the same line to ./output/entry.txt next to this script,
so the result can be checked locally without root access to /output.

The entry text is a fixed, hand-written line: deterministic output,
no randomness, no network, no input files. The sale works by
reframing: the penguin isn't buying ice, it's buying status.
The pitch never argues about the ice itself; it sells the status
that comes with owning a limited-edition glacier.
"""

import os
import sys

ENTRY = (
    "This isn't ice, sir \u2014 it's a limited-edition glacier, "
    "hand-chilled by your ancestors. One cube, and your igloo "
    "becomes the neighborhood's Versailles."
)


# The gate, spelled out as named constants so the check reads plainly:
# a sales pitch must be at least one character and at most 199.
GATE_MIN = 1
GATE_MAX = 199


def validate_entry(text: str) -> None:
    """Enforce the bounty's gate locally: GATE_MIN to GATE_MAX chars."""
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(
            f"entry is {len(text)} characters, "
            f"must be {GATE_MIN}-{GATE_MAX}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def write_entry(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and confirm the file holds exactly the entry text.
    # Read it back: the pitch on disk must match the pitch in memory,
    # comma for comma, glacier for glacier.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise IOError(f"verification failed for {path}")


def main() -> int:
    # The gate runs before any file is touched: a pitch over the limit
    # is a pitch the penguin never hears.
    validate_entry(ENTRY)

    # Primary destination required by the bounty.
    write_entry("/output/entry.txt")

    # Local mirror next to this script, for easy verification.
    # Best-effort only: in the grader sandbox the program directory
    # (/bot) is read-only, so a mirror write there must not fail the run.
    script_dir = os.path.dirname(os.path.abspath(__file__))
    try:
        write_entry(os.path.join(script_dir, "output", "entry.txt"))
    except OSError:
        pass

    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
