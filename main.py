#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse — make.fun entry.

Writes one funny sick-day excuse line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate requires UTF-8 text of 1-200 characters, not whitespace-only.
"""
import os
import sys

LINE = "I can't come in today, my bed filed a restraining order against my alarm clock."


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    text = LINE.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) >= 200:
        print(f"entry is {len(text)} characters, not under the 200 limit", file=sys.stderr)
        return 1
    if not text.endswith("."):
        print("entry should end with a period", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
