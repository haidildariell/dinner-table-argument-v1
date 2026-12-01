#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes exactly one unpopular food opinion to /output/entry.txt.
Standard library only. No network access.
"""

import os

LINE = "Mashed potatoes should have lumps, because perfectly smooth mash is just potato-flavored wallpaper paste."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
