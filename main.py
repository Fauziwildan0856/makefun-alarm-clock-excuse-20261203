"""The Alarm Clock's Funniest Excuse.

Writes the entry — a one-line excuse spoken by the alarm clock itself —
to MAKEFUN_OUTPUT_DIR/entry.txt, then reads it back and verifies it
against the kit gate: UTF-8, 1-100 characters, a single line, not only
whitespace. Standard library only.
"""

import os
import sys

ENTRY = (
    "I didn't fail \u2014 I held a staff meeting with your snooze button "
    "and we voted to let you sleep in."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if not 1 <= len(text) <= 100:
        print(f"entry is {len(text)} characters, must be 1-100", file=sys.stderr)
        return 1
    if text.strip() == "":
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
