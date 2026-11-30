#!/usr/bin/env python3
"""The Friday Afternoon Alibi: one line, one laugh.

Writes a single original excuse to /output/entry.txt.
"""
import os

LINE = "I deleted the Friday report at 4:52pm, so I logged it as 'weekend' and scheduled the fix for Monday, like everyone else in the office."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
