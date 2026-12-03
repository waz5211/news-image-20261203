#!/usr/bin/env python3
"""Copy the pre-drawn front-page image to the output directory.

Entry for make.fun news-image-20261203: a newspaper front page summing up
the world news of Thursday 3 December 2026. No network, deterministic.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_dimensions(path):
    """Return (width, height) read from the PNG IHDR chunk."""
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file: %s" % path)
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    size = os.path.getsize(dst)
    width, height = png_dimensions(dst)
    print("wrote %s (%d bytes, %dx%d)" % (dst, size, width, height),
          file=sys.stderr)
    if size > MAX_BYTES or width > MAX_WIDTH or height > MAX_HEIGHT:
        print("warning: output exceeds gate limits "
              "(max %d bytes, %dx%d)" % (MAX_BYTES, MAX_WIDTH, MAX_HEIGHT),
              file=sys.stderr)
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
