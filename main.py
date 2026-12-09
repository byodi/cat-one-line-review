#!/usr/bin/env python3
"""Write one cat's-eye review of its human's life choices.

The output is a single deterministic line: no randomness, no network,
and standard library only.
"""

import os
from pathlib import Path

LINE = (
    "You traded my warm lap, a full bowl and the sunny spot "
    "for late meetings, a promotion and a phone, "
    "and still expect purring on demand."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199 or "\n" in LINE or not LINE.strip():
        raise ValueError("cat review must be one non-blank line of 1-199 characters")
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
