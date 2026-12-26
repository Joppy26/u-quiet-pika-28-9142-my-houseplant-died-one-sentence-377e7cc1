#!/usr/bin/env python3
"""Write one sentence: a dead houseplant's excuse to its holidaying owner."""

import os
from pathlib import Path

ENTRY = (
    "In my defense, you left me to hold the fort for two weeks with no "
    "water, no thumbs, and your cat, so surviving until Tuesday made me "
    "the responsible one here."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
