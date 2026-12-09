#!/usr/bin/env python3
"""Write the bounty entry: one commit message, one line, no network.

Bounty: Small Refactor, 214 Files, One Line
(https://make.fun/bounty/u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7)
Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
"""
import os

ENTRY = (
    "refactor: I moved a comma. 214 files, +9,001/-9,000, "
    "47 files I never opened before, 0 regrets, "
    "merging before anyone reads this"
)


def main():
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is 1-140")
    out = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    print(f"Wrote {len(ENTRY)} characters to {out}")


if __name__ == "__main__":
    main()
