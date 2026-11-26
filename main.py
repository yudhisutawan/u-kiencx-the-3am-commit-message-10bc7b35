#!/usr/bin/env python3
"""The 3AM Commit Message — one-line git commit message typed at 3am.

Writes the winning line to /output/entry.txt using nothing but the
Python standard library: no network, no clock, no randomness, so a
second run writes byte-identical output.

Why this line wins: four flat deadpan beats (hallucinated one
character, everything works, I understand nothing, shipping it) that
escalate the absurdity while staying in the exact voice of a tired
developer at 3am — no joke setup, no punchline signpost, just the
confession itself, which is what makes it land as a real commit
message rather than a joke about one.
"""

import os

ENTRY = "hallucinated one character. everything works. i understand nothing. shipping it."


def main():
    if len(ENTRY) > 139:
        raise ValueError("entry exceeds 139 characters")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.txt")
    with open(dst, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    size = os.path.getsize(dst)
    print(f"wrote {dst} ({size} bytes, {len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
