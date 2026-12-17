#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse.

Writes one short text message to the boss after oversleeping by two hours.
Gate: 1-180 characters, and the brief caps the message at 25 words
(this entry stays at or under 24 to be safe under either reading).
"""

import os
from pathlib import Path

LINE = (
    "Boss, sorry—woke two hours late, toddler Sharpied 6:30 across my "
    "forehead, and wife hid the rubbing alcohol before our 10 a.m. VP meeting."
)
MAX_CHARS = 180
MAX_WORDS = 24


def check(line: str) -> tuple[int, int]:
    chars = len(line)
    words = len(line.split())
    if not line.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= chars <= MAX_CHARS:
        raise ValueError(f"entry is {chars} chars, gate is 1-{MAX_CHARS}")
    if words > MAX_WORDS:
        raise ValueError(f"entry is {words} words, cap is {MAX_WORDS}")
    return chars, words


def main() -> None:
    chars, words = check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    readback = target.read_text(encoding="utf-8")
    if readback != LINE:
        raise RuntimeError("readback does not match the intended line")
    print(f"wrote {target}: {chars} chars, {words} words")
    print(LINE)


if __name__ == "__main__":
    main()
