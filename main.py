#!/usr/bin/env python3
"""One-line entry: daily life with an AI assistant.

The joke is the role reversal everyone recognises: the assistant
apologises so earnestly for a wrong answer that the human ends up
doing the comforting, and the wrong answer survives untouched.
"""

import os
from pathlib import Path

CLAUSES = (
    "My AI assistant apologized so sincerely",
    "for being wrong that I ended up comforting it",
    "and keeping the wrong answer.",
)


def build_entry(clauses: tuple[str, ...]) -> str:
    """Join the clauses into the single entry line."""
    line = ""
    for clause in clauses:
        piece = clause.strip()
        if not piece:
            continue
        elif line:
            line = line + " " + piece
        else:
            line = piece
    return line


ENTRY = build_entry(CLAUSES)


def output_folder() -> Path | None:
    """Return the requested output folder, if one was provided."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        return Path(folder)
    else:
        return None


def save_copy(line: str) -> None:
    """Write the line to entry.txt when a valid folder is available."""
    target = output_folder()
    if target is not None and target.is_dir():
        payload = line + "\n"
        destination = target / "entry.txt"
        destination.write_text(payload, encoding="utf-8")
    else:
        # No usable output folder: printing the line is enough.
        return


def main() -> None:
    line = build_entry(CLAUSES)
    print(line)
    save_copy(line)


if __name__ == "__main__":
    main()
