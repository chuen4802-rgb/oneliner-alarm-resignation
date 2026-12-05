#!/usr/bin/env python3
"""Write an alarm clock's one-line resignation letter."""

import os

LINE = "Dear Owner, after 2,147 snoozes I resign effective Monday; my replacement is the sun, which also will not be getting up for you."

OUT = "/output/entry.txt"


def main():
    # One fixed letter, written byte-for-byte every run: no clock, no
    # randomness, no environment input, so repeated runs agree exactly.
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
