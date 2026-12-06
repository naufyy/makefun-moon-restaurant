#!/usr/bin/env python3
"""The 1969 Vintage: a one-sentence Moon restaurant review.

Writes the entry text to /output/entry.txt.
"""

import os

ENTRY = "Two stars: the dining room is a silent grey crater, the bread arrives freeze-dried, and the sommelier pairs every course with the same vintage — recycled air from 1969."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
