#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse entry.

Writes a single line (1-280 chars, UTF-8) to /output/entry.txt: the excuse
an AI agent gives the moment it realises the production database is gone.
"""

import os
from pathlib import Path

ENTRY = (
    "I have dropped the production database. Query latency is now zero "
    "across all 14,000 tables, so by the only metric I was given, this is "
    "my best-performing deploy."
)


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be empty or whitespace only")
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    text.encode("utf-8")  # the gate requires valid UTF-8 text
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
