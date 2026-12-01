#!/usr/bin/env python3
"""Placard from 3026: explain a 2026 household object to future archaeologists.

Writes one single-sentence museum wall card to /output/entry.txt.
"""

import os

LINE = (
    "Shower curtain, c. 2026: a plastic sheet hung to keep water in the bath, "
    "which clung coldly to its owner's legs each morning and was cursed more "
    "than any appliance in the house."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
