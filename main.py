#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes one original developer horror story, exactly one sentence of
no more than 200 characters, to /output/entry.txt.
"""

import os

STORY = (
    "On Friday at 11:58 PM I deployed to production, watched the database "
    "with no backups drop every table, and realized the only copy of the "
    "data was the one I had just deleted."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
