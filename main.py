#!/usr/bin/env python3
"""Late-excuse entry writer.

Writes exactly one line (the excuse below) to ``/output/entry.txt`` by
default. Passing a path as the first argument redirects the output,
which keeps local testing simple without touching the judged path.
"""

import os
import sys

ENTRY = "I got locked in a staring contest with my smoke alarm; it blinked first, at 8:47."
DEFAULT_OUTPUT = "/output/entry.txt"


def write_entry(output_path: str) -> None:
    """Write ENTRY plus a trailing newline to ``output_path``."""
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


def main(argv: list[str]) -> None:
    write_entry(argv[1] if len(argv) > 1 else DEFAULT_OUTPUT)


if __name__ == "__main__":
    main(sys.argv)
