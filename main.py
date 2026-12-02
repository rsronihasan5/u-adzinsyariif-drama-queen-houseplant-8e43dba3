#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun bounty entry.

Writes one line of text, spoken by a houseplant nobody has watered,
to entry.txt in the output directory.
"""

import os

ENTRY = "I am not thirsty. I am testifying. Exhibit A: my leaves. Exhibit B: the full watering can in the sink."

# Sealed-scorer validity: 1-140 chars, one line, not only whitespace.
assert 1 <= len(ENTRY) <= 140, "entry length out of range"
assert ENTRY.strip() and "\n" not in ENTRY, "entry must be a single non-blank line"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
