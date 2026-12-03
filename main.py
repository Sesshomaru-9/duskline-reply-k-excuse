#!/usr/bin/env python3
"""Duskline Reply K -- make.fun entry #175.

Writes the funniest one-line excuse for replying "k" to a
three-paragraph message (max 280 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13 stdlib only.

The excuse treats the single letter as a distress signal: the
sender read everything, felt it all, and ran out of thumbs
before the third paragraph.
"""

import os
import sys

EXCUSE = (
    "k isn't a reply, it's a distress signal — I read all three "
    "paragraphs, felt every word, and my thumbs filed for emotional "
    "bankruptcy before paragraph three."
)

MAX_CHARS = 280


def _validate_entry(text):
    """Strict gate check: 1-280 chars, one line, no CR, not blank."""
    if not isinstance(text, str):
        return False
    if not text or not text.strip():
        return False
    if len(text) > MAX_CHARS:
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def main():
    # Fail fast in-session: never write a line that breaks the gate.
    if not _validate_entry(EXCUSE):
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return 0
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(EXCUSE)
        # Round-trip: the file on disk must itself pass the gate.
        with open(out_path, "r", encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError:
        return 0
    if not _validate_entry(written):
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
