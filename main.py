"""Dinner table argument line entry.

Writes exactly one line of text to /output/entry.txt.
Standard library only; no network access.
"""

import os

LINE = "Mashed potatoes should have lumps, because perfectly smooth mash is just potato-flavored wallpaper paste."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MIN_LENGTH = 1
MAX_LENGTH = 180


def build_entry():
    return LINE


def validate_entry(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError("entry length out of range: %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not any(ch not in " \t" for ch in text):
        raise ValueError("entry must contain a non-space character")
    return text


def write_entry(text):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    text = validate_entry(build_entry())
    write_entry(text)


if __name__ == "__main__":
    main()
