#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner.

Writes one text message, at most 120 characters, to /output/entry.txt.
Standard library only, fully deterministic.
"""

import os

LINE = (
    'HI EVERYONE ITS MOM!!! I learned to text. '
    'Why am I saved as "Mom (do not tell her)" in here? LOVE MOM'
)
MAX_CHARS = 120


def validate(line: str) -> str:
    # The gate accepts 1..120 UTF-8 characters, not only whitespace.
    # Fail loudly on a careless edit instead of shipping an invalid entry:
    # exactly one line, no stray padding, inside the character limit.
    if not line.strip():
        raise ValueError("entry must not be blank")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    line.encode("utf-8")  # raises if not encodable
    return line


def output_path() -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write-probe"
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        return os.path.join(os.getcwd(), "entry.txt")


def main() -> None:
    line = validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
