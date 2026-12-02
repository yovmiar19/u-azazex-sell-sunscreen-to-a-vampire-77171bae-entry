#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun one-liner entry.

Writes a single line (max 199 characters) that sells sunscreen
to a vampire, to /output/entry.txt.
"""

import os

LINE = "Dear vampire: the sun's been trying to kill you for 400 years and it's still winning. One dab of sunscreen and the beach is finally yours."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
