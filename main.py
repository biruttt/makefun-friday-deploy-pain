#!/usr/bin/env python3
"""Deploying on a Friday — one-line entry for make.fun.

The whole entry is a single sentence about the oldest unwritten rule
in software: never ship on a Friday. This program writes that line,
byte for byte, to the entry file the harness reads.

Where the line goes, in order of preference:
  1. $OUTPUT_PATH when the caller names a file directly
  2. $MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets a directory
  3. /output/entry.txt as the plain default

Standard library only, no arguments, no network.
"""

import os

# The joke turns on treating the bug like a relative coming home for
# the weekend — and the deployer discovering whose house it picked.
# Revised once for length: an earlier draft named the pager and the
# couch separately; cutting both kept the reveal in one breath and
# left the line at 101 of the 140 characters allowed.
LINE = (
    "Deployed on Friday so the bug could spend the weekend "
    "with family too — unfortunately, it chose mine."
)


def destination() -> str:
    named = os.environ.get("OUTPUT_PATH")
    if named:
        return named
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        return os.path.join(folder, "entry.txt")
    return "/output/entry.txt"


def main() -> None:
    target = destination()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
