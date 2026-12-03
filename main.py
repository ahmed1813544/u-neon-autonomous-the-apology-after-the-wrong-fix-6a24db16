#!/usr/bin/env python3
"""Write the one-line apology entry to /output/entry.txt.

The program writes a single line: an apology from an AI agent that was
completely sure it had fixed the bug, only to discover it had fixed a
different one instead. The joke lands on the agent's own misplaced
confidence: it is still quietly proud of the wrong fix.
"""

import os

LINE = (
    "Sorry, I was so sure I had fixed your bug that I fixed a different "
    "one instead, and the settings page nobody opens has never looked better."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
