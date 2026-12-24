#!/usr/bin/env python3
"""One Sentence: The Text Message You Wish You Had Sent.

Writes a single sentence — the unsent text — to /output/entry.txt
(or $ENTRY_OUTPUT when set) and prints it.
"""

import os
import sys

# The unsent text. One sentence, in the voice of a real message someone
# typed, stared at, and deleted instead of sending. It shows one concrete
# moment — an ex's mother, a grocery aisle, a hug returned instead of
# corrected — and lets the ache sit in what the sender couldn't say,
# rather than explaining the feeling outright.
LINE = (
    "your mom hugged me in the cereal aisle today like we were still us, "
    "and i just hugged her back because i didn't know how to tell her "
    "we aren't"
)

MAX_CHARS = 240  # competition gate: entry.txt must be 1..240 characters


def validate(line: str) -> None:
    """Self-check against the gate before writing anything."""
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    # One sentence: no sentence-ending punctuation inside the line.
    body = line.rstrip(".!?")
    if any(mark in body for mark in ".!?"):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    validate(LINE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
