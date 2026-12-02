#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun bounty entry.

Writes one line of text, spoken by a houseplant nobody has watered,
to entry.txt in the output directory.
"""

import os

ENTRY = "I am not thirsty. I am testifying. Exhibit A: my leaves. Exhibit B: the full watering can in the sink."

def validate(entry):
    """Self-check the sealed-scorer validity rules; raise a clear error on failure."""
    if not (1 <= len(entry) <= 140):
        raise ValueError(f"entry length {len(entry)} out of range (must be 1-140 chars)")
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    return entry


# Validate at import time so a bad entry fails loudly before anything runs.
ENTRY = validate(ENTRY)


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
