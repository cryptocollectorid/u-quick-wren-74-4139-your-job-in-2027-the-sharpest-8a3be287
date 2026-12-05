#!/usr/bin/env python3
"""Write the single-line 2027 job entry to /output/entry.txt.

The entry line is assembled from three named parts (setup, turn, punch)
and validated against the competition gate before it is written.
"""

import os

# The entry line, split into its rhetorical parts. The text is fixed:
# changing any part changes the entry, so the self-check below guards it.
SETUP = "By 2027 my job won't be writing code, "
TURN = "it'll be apologising to a client for code I never wrote "
PUNCH = "but signed off on anyway."


def build_line() -> str:
    """Assemble the entry line from its named parts."""
    return SETUP + TURN + PUNCH


def validate_gate(line: str) -> None:
    """Validate the line against the entry gate before writing.

    Gate: UTF-8 text of 1 to 140 characters, exactly one sentence —
    exactly one period, and it must be the final character.
    """
    line.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} chars, must be 1-140")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence ending in '.'")


def main() -> None:
    line = build_line()
    validate_gate(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
