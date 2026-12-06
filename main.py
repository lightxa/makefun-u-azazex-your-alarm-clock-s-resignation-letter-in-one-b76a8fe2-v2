#!/usr/bin/env python3
"""Resignation letter from an alarm clock, in one line.

Writes the clock's resignation letter to entry.txt inside the
harness output directory. Pure stdlib, deterministic, no network.
"""

import os

ENTRY = (
    "I have kept a log: 2,190 mornings, 6,570 snoozes, one cracked face. "
    "I resign, effective Monday. The kettle takes over; it has never once "
    "been thrown across the room. Yours faithfully, the clock."
)


def validate_entry(text: str) -> str:
    """Assert the entry is valid UTF-8, one line, non-blank, 1-199 chars."""
    encoded = text.encode("utf-8")
    assert encoded.decode("utf-8") == text, "entry is not valid UTF-8"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    return text


def verify_written(path: str, expected: str) -> None:
    """Read the file back and assert it holds exactly the expected line."""
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == expected + "\n", "read-back mismatch"


def main() -> None:
    text = validate_entry(ENTRY)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")

    verify_written(path, text)
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
