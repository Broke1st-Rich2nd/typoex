#!/usr/bin/env python3
"""make.fun entry for "One Word From Your Ex".

Writes exactly one word to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt): the word an ex would use to describe you.

Entry: typo (4 characters, no trailing newline).
Gate: UTF-8 text, 1-24 characters, not only whitespace, exactly one word.
No network access, no randomness, no reads beyond the output directory.
"""

import os

ENTRY = "typo"
MIN_LEN = 1
MAX_LEN = 24


def main():
    text = ENTRY
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise ValueError(
            "entry length %d outside gate %d-%d" % (len(text), MIN_LEN, MAX_LEN)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
