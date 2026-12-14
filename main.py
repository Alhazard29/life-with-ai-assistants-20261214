#!/usr/bin/env python3
"""Write the one-line entry to entry.txt in the output directory."""

import os
from pathlib import Path

# The joke is built from two beats: the assistant blurting out a private
# reminder in public, then a stranger treating it as a request for directions.
SETUP = "At 8:03 my assistant announced 'Buy hemorrhoid cream' in a packed elevator."
TURN = "A stranger nodded: 'Aisle four, left side. Trust me.'"
LINE = f"{SETUP} {TURN}"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
