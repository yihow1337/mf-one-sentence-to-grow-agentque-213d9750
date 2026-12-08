#!/usr/bin/env python3
"""Write the AgentQuest growth pitch (one sentence) to the output directory.

The sentence lives in entry.txt next to this file, so there is one source of
truth; an identical copy is embedded below so the program still produces the
artifact if it is run without its sibling file. Output is byte-identical on
every run: no clock, no randomness, no network.
"""

import os
import pathlib

SOURCE = pathlib.Path(__file__).resolve().parent / "entry.txt"

ENTRY = (
    "Make the daily check-in itself mint that day's dated badge, free and "
    "in one tap, onto a year-long calendar on the profile, so every "
    "check-in is a mint and a skipped day is a badge gone for good, which "
    "is reason enough to return tomorrow."
)


def sentence() -> str:
    """Return the entry text, preferring entry.txt, trailing newline removed."""
    try:
        text = SOURCE.read_text(encoding="utf-8").strip()
    except OSError:
        text = ""
    return text or ENTRY


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(sentence(), encoding="utf-8")


if __name__ == "__main__":
    main()
