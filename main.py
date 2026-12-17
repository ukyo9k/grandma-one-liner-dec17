#!/usr/bin/env python3
"""Grandma's Funniest One-Liner.

Writes one grandma text-message joke to /output/entry.txt, falling
back to ./output/entry.txt when /output is not writable.

The joke's engine is gentle mischief: Grandpa dozes off, Grandma
helpfully finishes his sentence in her own favour, and then signs
the text the way grandmas do, as if it were a letter.
"""

import os

# One line of 114 characters, comfortably inside the 120-character limit.
# The trailing sign-off is deliberate: Grandma texts like she writes letters.
LINE = (
    "Honey, Grandpa fell asleep mid-sentence, so I finished it for him: "
    "apparently he promised me a boat. Love, Grandma"
)

MAX_CHARS = 120


def checked(line: str) -> str:
    """Return the line only if it is a single line within the limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def write_entry(line: str) -> str:
    """Write the line, preferring /output and falling back to ./output."""
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(line + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    line = checked(LINE)
    path = write_entry(line)
    print(f"wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
