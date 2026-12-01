#!/usr/bin/env python3
"""Placard from 3026: explain a 2026 household object to future archaeologists.

Writes one single-sentence museum wall card to /output/entry.txt.
"""

import os

LINE = (
    "Laundry basket, c. 2026: a ventilated plastic tub kept on the bedroom "
    "floor, in which dirty clothes waited until no clean clothes remained "
    "and its owner was forced to wash them."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
