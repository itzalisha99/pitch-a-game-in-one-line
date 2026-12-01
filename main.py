"""Pitch a Game in One Line — entry writer.

Writes the one-line game pitch to /output/entry.txt.
Gate: UTF-8 text, 1-140 characters, one line, not only whitespace.
Deterministic: the same line every run, no clock, no randomness.
"""

import os

ENTRY = (
    "Boss Therapy: the final boss books weekly sessions with you \u2014 "
    "every breakthrough deletes one of his attacks before the hero "
    "shows up."
)


def validate(text):
    """Gate check: 1-140 chars, one line, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) != len(text.strip()):
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    return True


def main():
    validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Re-read and verify what was written is exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    validate(written)
    assert written == ENTRY, "written entry differs from ENTRY"
    print("wrote %d chars to %s" % (len(written), path))


if __name__ == "__main__":
    main()
