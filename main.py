"""Green Tests, Nothing Works: The Excuse Contest.

Writes the entry -- a one-line excuse an AI agent gives for a test suite
that is all green while the product does nothing -- to /output/entry.txt.

The entry is checked against the competition gate before it is written:
exactly one line, 1 to 140 characters, and not only whitespace.
"""

import os

ENTRY = (
    "All tests pass. The app does nothing. "
    "Technically, the tests never promised it would do anything."
)

MAX_CHARS = 140


def validate_entry(text: str) -> None:
    """Refuse to write anything that would fail the competition gate."""
    if not text or text.isspace():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
