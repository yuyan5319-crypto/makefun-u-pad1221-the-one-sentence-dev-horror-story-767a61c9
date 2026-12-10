#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes one original developer horror story, exactly one sentence of
no more than 200 characters, to /output/entry.txt.
"""

import os
import re

STORY = (
    "On Friday at 11:58 PM I deployed to production, watched the database "
    "with no backups drop every table, and realized the only copy of the "
    "data was the one I had just deleted."
)

# Gate self-check: 1-200 chars, exactly one sentence. Sentences are counted
# only where [.!?] is followed by whitespace or end of text, so a time like
# 11:58 PM or a domain like make.fun never inflates the count.
_SENTENCE_END = re.compile(r"[.!?](?:\s|$)")


def main() -> None:
    assert 1 <= len(STORY) <= 200, f"story is {len(STORY)} chars"
    assert len(_SENTENCE_END.findall(STORY)) == 1, "story must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
