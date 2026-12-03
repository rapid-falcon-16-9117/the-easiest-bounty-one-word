#!/usr/bin/env python3
"""Write the competition entry: exactly one word.

Competition: u-pad1221-the-easiest-bounty-in-the-world-e131fe1b
("The Easiest Bounty in the World"). The program writes a single word to
entry.txt in $MAKEFUN_OUTPUT_DIR (or /output by default).
"""

import os
import sys

WORD = "defenestration"


def check_single_word(word: str) -> None:
    """Self-check: the entry must be exactly one real word."""
    if len(word.split()) != 1 or not word.isalpha():
        raise ValueError(f"entry must be exactly one word, got: {word!r}")


def main() -> int:
    check_single_word(WORD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
