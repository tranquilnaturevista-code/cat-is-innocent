#!/usr/bin/env python3
"""Entrypoint: validate entry.png against the gate and copy it to
$MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png).

Standard library only, so it runs in the program/v1 sandbox with no
network and no third-party packages. The picture itself is drawn by
render_cat.py (Pillow, build time); rendering twice gives identical
bytes, and this script copies them byte-identically.
"""
import os
import shutil
import struct
import sys
import zlib
from pathlib import Path

MAX_BYTES = 1_048_576  # 1 MiB
MAX_DIM = 1024


def validate_png(data: bytes) -> tuple[int, int]:
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG")
    pos, width, height, saw_iend = 8, None, None, False
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        kind = data[pos + 4:pos + 8]
        chunk = data[pos + 8:pos + 8 + length]
        if len(chunk) != length:
            raise ValueError("truncated PNG chunk")
        (crc,) = struct.unpack(">I", data[pos + 8 + length:pos + 12 + length])
        if zlib.crc32(kind + chunk) & 0xFFFFFFFF != crc:
            raise ValueError(f"bad CRC in {kind!r} chunk")
        if kind == b"IHDR":
            width, height = struct.unpack(">II", chunk[:8])
        if kind == b"IEND":
            saw_iend = True
            break
        pos += 12 + length
    if not saw_iend or width is None:
        raise ValueError("PNG has no complete IHDR/IEND")
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"entry.png is {width}x{height}, over 1024x1024")
    return width, height


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    data = src.read_bytes()
    width, height = validate_png(data)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    if dst.resolve() != src.resolve():
        shutil.copyfile(src, dst)
    print(f"entry.png {width}x{height} {len(data)} bytes -> {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
