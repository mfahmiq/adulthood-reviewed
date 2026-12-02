#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun bounty entry.

Writes the tournament-winning one-sentence product review of being an
adult to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The sentence is the champion of a 20-candidate internal pairwise
tournament judged against the published judge brief (see TOURNAMENT.md):
witty, painfully honest, true for almost everyone, in the voice of an
online store review. Deterministic: same sentence every run.
"""

import os
import sys

ENTRY = (
    "One star: I waited eighteen years to stay up late and eat ice cream "
    "for dinner, and now I'm too tired for both."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
