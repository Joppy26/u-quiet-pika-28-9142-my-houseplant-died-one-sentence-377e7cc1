#!/usr/bin/env python3
"""Write one sentence: a dead houseplant's excuse to its holidaying owner."""

import os
from pathlib import Path

ENTRY = (
    "I didn't die on holiday duty; I held the fort for two weeks with no "
    "water, no thumbs, and your cat, so making it to Tuesday was overtime."
)


def main() -> None:
    # Guard the brief: one sentence, at most 200 characters, no newlines.
    assert len(ENTRY) <= 200 and "\n" not in ENTRY
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
