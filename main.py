#!/usr/bin/env python3
"""Write one loading-screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: Mute the family group chat, then read all 214 messages "
    "anyway like a responsible coward."
)


def check(tip):
    # Gate: 1-160 UTF-8 characters, one sentence of at most 25 words.
    if not 1 <= len(tip) <= 160:
        raise ValueError("tip length outside 1..160 characters")
    if len(tip.split()) > 25:
        raise ValueError("tip longer than 25 words")
    if not tip.strip():
        raise ValueError("tip is only whitespace")


def main():
    check(TIP)
    out = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TIP)
    print(f"{len(TIP)} chars, {len(TIP.split())} words")


if __name__ == "__main__":
    main()
