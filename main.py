"""Emit the competition entry line exactly as written.

The whole deliverable is one short confession. This script guards
that text against accidental whitespace or control characters and
writes it, with no trailing newline, to the expected output path.
"""

import os
import sys

ENTRY = (
    "It was done Tuesday; I spent two days making it look like it "
    "took until today, then missed today."
)
MAX_LENGTH = 280


def validate(text):
    if not text:
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(text) > MAX_LENGTH:
        raise ValueError("entry exceeds the character limit")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must be a single clean line")
    if "  " in text or not text.isprintable():
        raise ValueError("entry must use single spaces and printable text")


def write_entry():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    return target


if __name__ == "__main__":
    print(write_entry())
    sys.exit(0)
