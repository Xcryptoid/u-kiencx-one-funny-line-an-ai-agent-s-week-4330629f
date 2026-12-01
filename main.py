#!/usr/bin/env python3
"""Entry writer for One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). The text is
checked against the competition gate: 1 to 160 UTF-8 characters,
not only white space.
"""

import os
import sys

ENTRY = (
    "Monday I met the codebase, Tuesday I broke it, "
    "Wednesday I apologized to it, Thursday it forgave me, "
    "Friday it broke me."
)

MIN_CHARS = 1
MAX_CHARS = 160


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(
            f"entry is {len(text)} characters; "
            f"gate is {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt: {len(text)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
