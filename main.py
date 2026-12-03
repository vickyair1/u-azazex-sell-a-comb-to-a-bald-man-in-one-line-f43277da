#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line.

Writes exactly one 139-character sales line to /output/entry.txt.
The pitch sells a retirement plan to a mayfly: a real monthly price and
benefit, played dead straight, with the laugh in the final strategy.
"""

import os

ENTRY = (
    "Mayfly, for only $20 a month, this retirement plan secures your golden "
    "afternoon—because even a one-day life deserves a long-term strategy."
)
MAX_CHARS = 199


def validate_entry(entry: str) -> None:
    """Fail loudly if the pitch would miss this bounty's sealed gate."""
    # Gate guard: UTF-8 text, 1-199 characters, not only whitespace, one
    # clean line. The em dash counts as one character, so the line is
    # 139 characters / 141 UTF-8 bytes.
    assert 1 <= len(entry) <= MAX_CHARS, "entry must be 1-199 characters"
    assert entry.strip() == entry and entry.strip(), "entry must be clean text"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    entry.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
