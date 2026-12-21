#!/usr/bin/env python3
"""The Man Who Lowered the Buick — a text from Dad.

Writes one line (at most 160 characters) to /output/entry.txt.
Set ENTRY_OUTPUT to override the destination for local testing.
"""

import os
import sys

MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"

# The line is assembled from three named beats: the warning, the
# confession that proves he earned the right to give it, and the
# consequence he still lives with at every family gathering.
BEATS = {
    "warning": "Don't jack the Buick up on gravel.",
    "confession": "I did that in 1987;",
    "consequence": (
        "your mother still introduces me as the man who lowered it "
        "into the driveway."
    ),
}


def build_line() -> str:
    """Join the beats into the single line Dad sends back."""
    return f"{BEATS['warning']} {BEATS['confession']} {BEATS['consequence']}"


def validate(line: str) -> None:
    """Fail loudly if the line would not pass the entry gate."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters; limit is {MAX_CHARS}"
        )


def main() -> int:
    line = build_line()
    validate(line)

    output_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(line)

    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
