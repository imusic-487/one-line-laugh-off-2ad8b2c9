"""One-Line Laugh-Off entry.

Writes a single funny line to /output/entry.txt.
Python 3.13 standard library only, deterministic.
"""

import os

ENTRY = "I asked the AI to write my resignation letter. It quit first."
OUTPUT_PATH = "/output/entry.txt"


def get_entry():
    """Return the one-line entry."""
    return ENTRY


def write_entry(path=OUTPUT_PATH):
    """Write the entry to path, creating the directory if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(get_entry())


def main():
    write_entry()


if __name__ == "__main__":
    main()
