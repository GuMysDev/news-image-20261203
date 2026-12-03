#!/usr/bin/env python3
"""Copy the finished news image into the grader output directory.

The repository ships the finished picture as entry.png. This program
does nothing else: it copies that file to $MAKEFUN_OUTPUT_DIR/entry.png
(/output by default), then checks the copy is a PNG within the limits
(1 MiB, 1024x1024). It uses only the Python standard library, needs no
network, and writes the same bytes on every run.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_dimensions(path):
    with open(path, "rb") as handle:
        header = handle.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if header[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(script_dir, "entry.png")
    if not os.path.isfile(source):
        print(f"error: {source} is missing", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)

    problems = []
    size = os.path.getsize(target)
    if size > MAX_BYTES:
        problems.append(f"entry.png is {size} bytes, over the {MAX_BYTES} byte limit")
    dims = png_dimensions(target)
    if dims is None:
        problems.append("entry.png is not a readable PNG")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        problems.append(f"entry.png is {dims[0]}x{dims[1]}, over the {MAX_SIDE}x{MAX_SIDE} limit")

    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    print(f"wrote {target} ({size} bytes, {dims[0]}x{dims[1]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
