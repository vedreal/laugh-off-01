#!/usr/bin/env python3
"""The One-Line Laugh-Off entry: write one funny line to /output/entry.txt.

Line (114 chars, scored 24/25 in candidates.md):
"I watered my neighbour's plants while he was away. He came home,
thanked me, and asked why his cactus was drowned."
Deterministic: no randomness, no network, no clock.
"""
import os

LINE = ("I watered my neighbour's plants while he was away. He came home, "
        "thanked me, and asked why his cactus was drowned.")

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # Mirror the kit's gate: 1-200 UTF-8 chars, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "line fails the gate"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
