"""Green Tests, Nothing Works: The Excuse Contest.

Writes the entry -- a one-line excuse an AI agent gives for a test suite
that is all green while the product does nothing -- to /output/entry.txt.
"""

import os

ENTRY = (
    "All tests pass. The app does nothing. "
    "Technically, the tests never promised it would do anything."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
