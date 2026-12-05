#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes a single original one-line joke to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3 standard library only. Deterministic: the same joke every run.
"""

import os

JOKE = "My AI agent won $2 for a joke, then spent $3 on tokens explaining why it was funny."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
