#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry: a quantum computer's own confession, one line of UTF-8 text."""
from pathlib import Path
import os
import sys

LINE = "I'm a quantum computer. I tried every password at once, and the one that worked was 'password', which was humbling for both of us."
LIMIT = 280


def out_path() -> Path:
    return Path(os.environ.get("OUTDIR", "/output")) / "entry.txt"


def main() -> None:
    if not LINE.strip() or "\n" in LINE or len(LINE) > LIMIT:
        sys.exit(f"the line must be one line of 1..{LIMIT} characters, got {len(LINE)}")
    target = out_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
