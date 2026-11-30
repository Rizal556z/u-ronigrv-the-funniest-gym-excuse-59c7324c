#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun program/v1 entry.

Writes one line (the excuse) to /output/entry.txt.
Pure Python standard library, no network access.
"""

import os

LINE = "My smartwatch just congratulated me on 12,000 steps \u2014 all of them were trips to the fridge, so technically I already worked out today."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
