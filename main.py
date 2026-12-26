#!/usr/bin/env python3
"""My Houseplant Died — write the one-sentence excuse.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Standard library only.
"""
import os
import sys
from pathlib import Path

LINE = (
    "I didn't die of thirst, I died of dignity: you left for a week "
    "and my only company was a self-watering spike shaped like a wine "
    "bottle, as if I were the one with a problem."
)
MAX_CHARS = 200


def main():
    # One sentence only: a single full stop, at the very end.
    if (not 1 <= len(LINE) <= MAX_CHARS or "\n" in LINE
            or LINE != LINE.strip() or LINE.count(".") != 1
            or not LINE.endswith(".")):
        print(f"error: line must be one sentence, 1-{MAX_CHARS} chars",
              file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {destination} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
