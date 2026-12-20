#!/usr/bin/env python3
"""Toddler's One-Line Negotiation.

One bedtime loophole, in a toddler's own logic: picking the story
is not the story, so the one-more-story clock has not started yet.
Writes that single line (at most 120 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "You said ONE more story, but I haven't picked it yet "
    "\u2014 this is just the choosing part, so it doesn't count."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must stay on one line"
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
