#!/usr/bin/env python3
"""Write the dying phone's one last line to /output/entry.txt.

The phone forgives a lifetime of drops and late-night searches, then
draws the line at its owner raising the brightness at 1 percent.
"""

import os

LINE = (
    "At 1%, I forgive every drop, cracked corner, and 3 a.m. search "
    "— but raising my brightness now? That felt personal."
)


def main() -> None:
    if not 1 <= len(LINE) <= 159:
        raise ValueError(f"entry line is {len(LINE)} characters; limit is 159")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
