#!/usr/bin/env python3
"""Placard from 3026: a one-sentence museum wall card for the 2026 air fryer.

Writes the placard verbatim to /output/entry.txt with no trailing newline.
Standard library only; deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "Air Fryer, 2026: a countertop box that roasted a whole chicken "
    "in about twenty minutes, promised to replace the oven, and was "
    "cleaned by no living person."
)

OUTPUT_PATH = "/output/entry.txt"
CHAR_LIMIT = 280


def _is_single_sentence(text):
    """One sentence: exactly one sentence terminator, at the very end."""
    stripped = text.strip()
    if not stripped:
        return False
    terminators = sum(1 for ch in stripped if ch in ".!?")
    return terminators == 1 and stripped[-1] in ".!?"


def main():
    text = ENTRY
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise SystemExit("entry must be 1 to 280 characters")
    if not _is_single_sentence(text):
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
