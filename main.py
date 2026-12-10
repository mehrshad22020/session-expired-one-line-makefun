#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts: write it to /output/entry.txt.

One line, 133 characters: the 'your session has expired' notice, rewritten
as funny and as painful as possible.

The line is written verbatim; keep it a single line so the entry stays
inside the competition's one-line gate.
"""

import os

TEXT = "Your session expired the second you finished typing \u2014 your unsaved work is gone, but the login page missed you. Please sign in again."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
