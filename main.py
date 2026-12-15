#!/usr/bin/env python3
"""One-line entry: the Friday deploy that invited trouble home.

Everyone warns against shipping at the end of the week, because a
fault found on Saturday has nobody around to greet it except the
person who let it out. This entry leans into that dread and gives
the bug a weekend plan of its own: a family visit. The twist is
whose doorstep it turns up on.

The program writes exactly that sentence, as UTF-8 bytes with no
trailing newline, to the first destination that applies:

  * $OUTPUT_PATH, when a caller names the file outright
  * $MAKEFUN_OUTPUT_DIR/entry.txt, when the harness gives a folder
  * /output/entry.txt otherwise

Nothing beyond the standard library is needed.
"""

import os

# Picture the bug like a relative travelling back for the weekend:
# bags packed, expecting a warm welcome and a spare bed. The humour
# is that the deployer tried to be kind and still ended up hosting.
# Revision note: I trimmed an earlier draft that also mentioned the
# pager going off, since the family reveal lands harder on its own
# and the shorter line leaves comfortable room under the limit.
LINE = (
    "Deployed on Friday so the bug could spend the weekend "
    "with family too — unfortunately, it chose mine."
)


def output_path() -> str:
    direct = os.environ.get("OUTPUT_PATH")
    if direct:
        return direct
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if directory:
        return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def main() -> None:
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # Bytes, not text, so nothing sneaks in a newline at the end.
    with open(path, "wb") as entry_file:
        entry_file.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
