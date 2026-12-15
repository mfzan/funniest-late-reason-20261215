#!/usr/bin/env python3
"""Write the funniest late excuse to /output/entry.txt.

No traffic, no alarm clock: the keys staged a ten-minute drama
in the one pocket that had already been checked four times.
"""

import os

SETUP = "Traffic was fine — my keys hid for ten minutes in the pocket "
TWIST = "I'd already checked four times, purely for the drama."


def build_entry() -> str:
    """Assemble the excuse: innocent traffic, theatrical keys."""
    return SETUP + TWIST


TEXT = build_entry()

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 200


def describe(text: str) -> str:
    """One-line summary of the excuse, for local debugging only."""
    words = text.split()
    return f"{len(words)} words, {len(text)} chars, keys still dramatic"


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    text.encode("utf-8")
    return text


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    text = validate(TEXT)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
