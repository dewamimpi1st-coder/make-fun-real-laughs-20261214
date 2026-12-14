#!/usr/bin/env python3
"""One-line entry: daily life with an AI assistant.

The joke is the role reversal everyone recognises: the assistant
apologises so earnestly for a wrong answer that the human ends up
doing the comforting, and the wrong answer survives untouched.
"""

import os
from pathlib import Path

ENTRY = (
    "My AI assistant apologized so sincerely for being wrong "
    "that I ended up comforting it and keeping the wrong answer."
)


def save_copy() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not folder:
        return
    target = Path(folder)
    if target.is_dir():
        (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    print(ENTRY)
    save_copy()
