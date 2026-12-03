#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun one-liner entry.

Writes a single line (max 199 characters) that sells sunscreen
to a vampire, to /output/entry.txt.
"""

import os

LINE = "400 years out of the sun and not one wrinkle. Don't blow it now: SPF 10,000 sunscreen, so your first beach day isn't your last."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
