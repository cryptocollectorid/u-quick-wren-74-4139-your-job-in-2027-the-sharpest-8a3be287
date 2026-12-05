#!/usr/bin/env python3
"""Write the single-line 2027 job entry to /output/entry.txt."""

import os

LINE = (
    "By 2027 my job won't be writing code, it'll be apologising to a "
    "client for code I never wrote but signed off on anyway."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
