#!/usr/bin/env python3
"""The Fridge Texts at 3AM — make.fun entry.

Writes the one line a fridge would text its owner at 3am to
/output/entry.txt. Deterministic, standard library only.
"""

import os

LINE = "3am. Fourth time tonight you've opened me and taken nothing. The leftovers haven't moved. I checked."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read back and verify exactly what was written.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "entry.txt round-trip mismatch"


if __name__ == "__main__":
    main()
