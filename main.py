#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun bounty entry.

Writes the phone's final farewell at 1% battery to /output/entry.txt.
Deterministic: the entry line is a fixed string.

Why this line lands: it turns the phone's death into a petty little
confession. The last percent is not spent on a goodbye to its owner but
on one final screenshot of the battery usage page — and the reveal,
Spotify at 94%, quietly accuses the owner of draining it on music all
day. The punchline is the shared guilt in "We both know why": the phone
knows, the owner knows, and neither of them is innocent.
"""

import os

ENTRY = "1%. My last percent goes to one final screenshot: your battery usage page. Spotify, 94%. We both know why."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
