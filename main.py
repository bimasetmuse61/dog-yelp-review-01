#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single Yelp-style review, in the dog's voice, to /output/entry.txt.
Deterministic, standard library only: the line is fixed text, no randomness,
no network, no input. The gate requires 1-199 characters of UTF-8 text.
"""

import os

MAX_CHARS = 199  # the gate: /output/entry.txt must be 1-199 characters

REVIEW = (
    "4/5 stars - docked one because the man screams 'DROP IT' when I season "
    "his left slipper, the house's only decent chew. He warms my side of the "
    "sofa nightly, so I renew. Would drool again."
)


def main() -> None:
    text = REVIEW.strip()
    assert "\n" not in text, "review must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"review is {len(text)} chars, must be 1-199"
    assert text == text.encode("utf-8").decode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
