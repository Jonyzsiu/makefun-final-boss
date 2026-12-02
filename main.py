"""Name the Final Boss — make.fun entry.

Writes one original name for a video game's final boss, and nothing
else, to ``entry.txt`` in the output directory.

Usage:
    python3 main.py                 # writes to /output/entry.txt
    OUTPUT_DIR=/tmp/out python3 main.py
"""

import os
import sys

# The entry: a final boss name, three words, nothing else.
ENTRY = "The Unmade King"

MAX_CHARS = 60
MAX_WORDS = 3


def validate(text):
    """Check the entry against the competition gate and the judge brief.

    The gate requires UTF-8 text of 1 to 60 characters, not only
    whitespace, on a single line with no leading or trailing space.
    The judge brief requires one original boss name of one to three
    words, sent on its own with nothing else.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    if not 1 <= len(text.split()) <= MAX_WORDS:
        raise ValueError("entry must be one to three words")
    text.encode("utf-8")
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = validate(ENTRY)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
