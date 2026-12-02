"""Entry for "The Alarm Clock's Funniest Excuse" (make.fun).

The alarm clock speaks for itself: one line, 96 characters, inside the
kit gate of 1-100 characters, a single line, UTF-8, not only whitespace.
This script writes that line to $MAKEFUN_OUTPUT_DIR/entry.txt and then
reads it back to prove the written file satisfies the gate. Standard
library only (os, sys).
"""

import os
import sys

# The entry, exactly as submitted. The em dash is written as \u2014 so
# the source stays plain ASCII while the output keeps the real character.
ENTRY = (
    "I didn't fail \u2014 I held a staff meeting with your snooze button "
    "and we voted to let you sleep in."
)

OUTPUT_NAME = "entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 100


def write_entry(out_dir):
    """Write ENTRY to out_dir/entry.txt and return the full path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return path


def check_entry(path):
    """Read the file back and check it against the kit gate.

    Returns an error message string, or None when the file is valid.
    """
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    if text != ENTRY:
        return "written file does not match the entry"
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        return f"entry is {len(text)} characters, must be {MIN_LENGTH}-{MAX_LENGTH}"
    if not text.strip():
        return "entry is only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    path = write_entry(out_dir)
    problem = check_entry(path)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
