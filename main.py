#!/usr/bin/env python3
"""Write a one-line excuse for forgetting a password again.

The competition gate requires a single UTF-8 text of 1-140 characters,
written to ``entry.txt`` inside the output directory (``/output`` by
default, overridable via the ``MAKEFUN_OUTPUT_DIR`` environment variable).
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I changed it after my three-year-old typed it perfectly, "
    "and now she's the only one in the house who can log me in."
)


def validate(line: str) -> str:
    """Return ``line`` unchanged, or raise ValueError if it breaks the gate."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no line breaks)")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in line):
        raise ValueError("line must not contain control characters")
    if line.strip() != line:
        raise ValueError("line must not have leading or trailing whitespace")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    line.encode("utf-8")  # gate requires UTF-8 text; fail early if not
    return line


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = validate(LINE)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
