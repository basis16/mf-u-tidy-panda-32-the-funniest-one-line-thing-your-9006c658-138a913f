#!/usr/bin/env python3
"""The funniest one-line thing a laptop says before dying.

A laptop at 1% battery, screen flickering, fan screaming, speaks its last
words: one short, sarcastic line. The program writes that line to
/output/entry.txt.
"""

from pathlib import Path

LINE = "I held on at 1% longer than your last relationship."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
