#!/usr/bin/env python3
"""Pitch a Game in One Line — entry program.

Writes a single pitch line (<=140 chars) to /output/entry.txt.
Python 3 standard library only.
"""

import os

LINE = "GRAVITY'S INTERN: fetch coffee for a black hole \u2014 every late delivery, it eats another planet off your shift rota."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
