#!/usr/bin/env python3
"""Assemble the entry line from its narrative beats and write it out.

The text is built from named beats rather than stored as one opaque
string, so each part of the joke stays legible: a warning, a confession
with a year attached, and the social consequence that never expired.
"""

import os
from pathlib import Path

# Beat 1 -- the warning itself, specific enough to sound lived-in.
WARNING = "Don't jack the Buick up on gravel."

# Beat 2 -- the confession: he is not guessing, he has a date for it.
CONFESSION = "I did that in 1987;"

# Beat 3 -- the consequence: the driveway incident became his introduction.
CONSEQUENCE = (
    "your mother still introduces me as the man who lowered it "
    "into the driveway."
)

MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"


def assemble_entry() -> str:
    """Join the three beats into the single entry line."""
    return " ".join((WARNING, CONFESSION, CONSEQUENCE))


def validate_entry(line: str) -> str:
    """Return ``line`` unchanged if it satisfies the entry gate.

    The gate is a single line of at most 160 characters, with no
    leading or trailing whitespace that could alter the text on read.
    Interior spacing is checked too: because the line is assembled by
    joining beats with single spaces, a tab or double space would mean
    a beat constant was edited carelessly and the printed text would
    no longer match the intended entry character for character.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "\t" in line or "  " in line:
        raise ValueError("entry must use single spaces between words")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not line:
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {MAX_CHARS}"
        )
    return line


def output_path() -> Path:
    """Resolve where the entry is written, honoring ENTRY_OUTPUT."""
    return Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))


def main() -> None:
    line = validate_entry(assemble_entry())
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
