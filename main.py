#!/usr/bin/env python3
"""Write the funny Wi-Fi backup plan to entry.txt.

The judged entry is one exact sentence, character for character. The
program validates it against the house rules (single printable line,
non-blank, 1-240 characters, exactly one sentence) before writing it
into $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

LINE = (
    "We light seven candles for the router's funeral and elect the "
    "houseplant head of IT, since it has faced the blinking light, "
    "silently buffering, since 2019."
)
MAX_CHARS = 240
SENTENCE_ENDERS = ".!?"


def validate(line: str) -> str | None:
    """Return an error message if the line breaks a rule, else None."""
    if not line.strip():
        return "entry line is blank"
    if len(line) > MAX_CHARS:
        return "entry line breaks the length rule"
    if "\n" in line or "\r" in line or not line.isprintable():
        return "entry line is not a single printable line"
    enders = [char for char in line if char in SENTENCE_ENDERS]
    if len(enders) != 1 or line[-1] not in SENTENCE_ENDERS:
        return "entry line is not exactly one sentence"
    if "http" in line or "@" in line or "/" in line:
        return "entry line carries a link, account name, or file reference"
    return None


def main() -> int:
    error = validate(LINE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
