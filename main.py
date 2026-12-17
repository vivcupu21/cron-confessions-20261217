"""Cron Job Confessions entry.

The joke is stored verbatim in confession.txt beside this file so the
output is deterministic. This program validates the one-line gate,
then copies that stored file to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output). Standard library only; no network access,
no randomness, no clock reads -- every run is byte-identical.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "confession.txt"
    # Gate guard: exactly one non-empty line of at most 140 characters.
    text = source.read_text(encoding="utf-8")
    line = text.strip()
    if not line or "\n" in line or len(line) > 140:
        raise ValueError("confession must be one line of 1-140 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.txt")


if __name__ == "__main__":
    main()
