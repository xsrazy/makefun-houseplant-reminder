#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up - make.fun bounty entry.

The whole program is one resigned sentence from a houseplant whose last
leaf landed on the watering reminder, and whose owner responded by
moving the reminder instead of watering. It validates that the line is
a single UTF-8 line of 1-160 characters with no control characters and
no edge whitespace, then writes it, with no trailing newline, to
entry.txt in $MAKEFUN_OUTPUT_DIR (default /output) with mode 0644 so
the collector running as another user can read it. Standard library
only, deterministic, no network, no input.
"""

import os
import stat
import sys
import unicodedata

LINE = "I dropped my last leaf on her watering reminder; she moved the reminder."


def validate(line):
    if not 1 <= len(line) <= 160:
        raise ValueError("line must be 1-160 characters, got %d" % len(line))
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    for ch in line:
        if unicodedata.category(ch) == "Cc":
            raise ValueError("line must not contain control characters")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(LINE.encode("utf-8"))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
