#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one line, at most 20 words, to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt): next week's horoscope for a crypto wallet,
judged on humour first, then on how painfully true it feels.

Stdlib only, no network, deterministic: both grader runs produce the
same line.
"""

import os
import sys

# The horoscope. Drafted for the tired-degen judge: real horoscope form
# (Mercury retrograde, next week), a punchline with a twist, and a
# confession every wallet holder recognises — buy the top, sell the
# bottom, then rebrand the mistake as research.
HOROSCOPE = (
    "Next week, Mercury retrogrades your portfolio: you'll buy the top, "
    "sell the bottom, and call the loss research."
)

MAX_WORDS = 20
MAX_CHARS = 140


def validate(line: str) -> None:
    """Enforce the gate: 1-140 chars, one line, at most 20 words."""
    if not line or not line.strip():
        raise ValueError("horoscope is empty")
    if "\n" in line.strip():
        raise ValueError("horoscope must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"horoscope is {len(line)} chars, over {MAX_CHARS}")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"horoscope is {len(words)} words, over {MAX_WORDS}")


def main() -> int:
    validate(HOROSCOPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)
    # Round-trip check: the file the grader gates must be exactly the
    # line we validated, byte for byte.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != HOROSCOPE:
        raise ValueError("entry.txt does not match the validated horoscope")
    validate(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
