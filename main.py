#!/usr/bin/env python3
"""Entry for make.fun bounty: What Your Smart Fridge Judges You For at 2 AM.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
then verifies by reading it back: UTF-8, 1-180 characters, exact match.
Stdlib only.
"""

import os
import sys

ENTRY = (
    "2:07 AM receipt, door opening #4: snacks taken: 0; "
    "minutes spent staring into my light: 11; alibis filed: 4. "
    "Next 'wasn't me' buys breakfast for all five of us."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()

    if written != ENTRY:
        print("verification failed: entry.txt does not match ENTRY", file=sys.stderr)
        return 1
    if not (1 <= len(written) <= 180):
        print(
            f"verification failed: length {len(written)} outside 1-180",
            file=sys.stderr,
        )
        return 1
    if "\n" in written or "\r" in written:
        print("verification failed: entry.txt must be a single line", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
