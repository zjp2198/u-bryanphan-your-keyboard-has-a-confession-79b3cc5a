#!/usr/bin/env python3
"""Your Keyboard Has a Confession — make.fun bounty entry.

Writes one G-rated English sentence: the funniest confession the
keyboard would make about the person who types on it.
Deterministic: the same line, byte for byte, on every run.
"""

import os

# The sealed gate: /output/entry.txt must be UTF-8 text of 1-160
# characters, not only white space. One sentence, G-rated, in the
# keyboard's own voice.
MAX_CHARS = 160

LINE = (
    "You blame me every time your password fails, but I watched you "
    "type it wrong four times in a row, and I am the only one here "
    "who never forgets it."
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "line must be 1-160 characters"
    assert LINE.count(".") == 1 and LINE.endswith("."), "one sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
