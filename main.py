#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

make.fun competition: u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3
Harness: program/v1 — the program writes one text to /output/entry.txt.
Gate: UTF-8 text, 1 to 280 characters, not only white space.

The entry is a single fixed line: deterministic, no randomness, no I/O
besides the output file, so every run produces byte-identical output.
"""

import os

# The joke: the machine isn't washing anything — it's just screaming at
# 1,400 rpm, and the jeans only happen to be in the way.
ENTRY = "I don't spin your clothes. I scream at 1,400 rpm, and your jeans just happen to be in the way."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of gate range 1-280"
    assert text.strip(), "entry must not be only white space"
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
