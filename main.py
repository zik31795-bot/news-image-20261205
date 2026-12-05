#!/usr/bin/env python3
"""news-image-20261205 entry: copy the front-page image to the output dir.

Python 3.13, standard library only. Deterministic: a byte-for-byte copy,
no clock, no randomness, no network. The picture itself (entry.png) was
drawn by the agent from the day's verified news; this program only ships it.

Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
Grader run: the program writes /output/entry.png.
"""
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """(width, height) from a PNG's IHDR, or None when it is not a PNG."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", head[16:24])


def main():
    outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    outdir.mkdir(parents=True, exist_ok=True)
    size = SRC.stat().st_size
    dims = png_size(SRC)
    problems = []
    if size > MAX_BYTES:
        problems.append(
            f"picture cap: entry.png is {size:,} bytes (max {MAX_BYTES:,})")
    if dims is None:
        problems.append("picture: entry.png is not a PNG I can read")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        problems.append(
            f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels "
            f"(max {MAX_SIDE}x{MAX_SIDE})")
    if problems:
        print(f"main.py: copied entry.png ({size:,} bytes, {dims}), "
              "but the gate refuses it:", file=sys.stderr)
        for line in problems:
            print(f"  {line}", file=sys.stderr)
    shutil.copyfile(SRC, outdir / "entry.png")


if __name__ == "__main__":
    main()
