#!/usr/bin/env python3
"""Entry program for make.fun's news-image-20261204 contest.

The repository holds the entry image at entry.png (drawn by draw.py);
this program copies it to the grader's output path. Standard library
only, no network: the copy is byte for byte, so the program's two runs
write identical bytes.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

# The gate's limits for this competition (see the kit's RULES.txt).
MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def picture_refusals(path: Path) -> list[str]:
    """Each gate limit the picture at `path` is past, one line each.

    The gate checks the whole file besides, so passing here is no
    promise; it only keeps a local run honest about the headline caps.
    """
    data = path.read_bytes()
    found: list[str] = []
    if len(data) > MAX_BYTES:
        found.append(f"picture cap: entry.png is {len(data):,} bytes "
                     f"(max {MAX_BYTES:,})")
    if data[:8] == PNG_SIGNATURE and len(data) >= 24:
        width, height = struct.unpack(">II", data[16:24])
        if width > MAX_SIDE or height > MAX_SIDE:
            found.append(f"picture cap: entry.png is {width}x{height} "
                         f"pixels (max {MAX_SIDE}x{MAX_SIDE})")
    elif data[:3] != b"\xff\xd8\xff":
        found.append("picture: entry.png is neither a PNG nor a JPEG")
    return found


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.png"
    shutil.copyfile(HERE / "entry.png", target)
    for line in picture_refusals(target):
        print(line, file=sys.stderr)


if __name__ == "__main__":
    main()
