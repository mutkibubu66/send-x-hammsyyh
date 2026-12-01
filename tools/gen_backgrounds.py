#!/usr/bin/env python3
"""Hand-rolled PNG writer (pure stdlib, no Pillow): vertical gradient backgrounds
for the follow-@hammsyyh_ video. Run from the repo root: python3 tools/gen_backgrounds.py"""
import os
import struct
import zlib


def _chunk(kind: bytes, data: bytes) -> bytes:
    c = struct.pack(">I", len(data)) + kind + data
    return c + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)


def write_png(path: str, w: int, h: int, top: tuple, bottom: tuple) -> None:
    raw = bytearray()
    for y in range(h):
        f = y / max(h - 1, 1)
        r = round(top[0] + (bottom[0] - top[0]) * f)
        g = round(top[1] + (bottom[1] - top[1]) * f)
        b = round(top[2] + (bottom[2] - top[2]) * f)
        raw.append(0)  # filter: none
        raw.extend(bytes((r, g, b)) * w)
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr)
    png += _chunk(b"IDAT", zlib.compress(bytes(raw), 6))
    png += _chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)
    print(f"wrote {path} ({w}x{h})")


def main() -> None:
    os.makedirs("video/frames", exist_ok=True)
    # Scene 1: dark navy — the hook, "@hammsyyh_"
    write_png("video/frames/bg1.png", 1280, 720, (11, 16, 38), (27, 42, 107))
    # Scene 2: deep teal — "AI Agents • Web3 • Crypto"
    write_png("video/frames/bg2.png", 1280, 720, (8, 48, 52), (14, 124, 107))
    # Scene 3: purple/magenta — the follow call
    write_png("video/frames/bg3.png", 1280, 720, (26, 5, 51), (123, 30, 91))


if __name__ == "__main__":
    main()
