#!/usr/bin/env python3
"""Write the one-line sick-day excuse entry to entry.txt.

Standard library only, no network. The output directory comes from
MAKEFUN_OUTPUT_DIR and defaults to /output, where the grader looks.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I can't come in: my immune system called in sick first "
    "and listed me as its emergency contact, so I'm covering both "
    "shifts from bed."
)


def validate(text: str) -> str:
    """Enforce the competition gate before anything is written.

    The entry must be a single line of 1 to 160 characters, not only
    whitespace, with no leading or trailing whitespace and no control
    characters, so the file the judge reads is exactly this line.
    """
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have edge whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    text.encode("utf-8")  # raises if the line is not encodable as UTF-8
    return text


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
