"""World's Worst Alarm Clock: Wake the Cat.

Writes one caption-free funny image to /output/entry.png: a huge,
impossibly sleepy orange cat blissfully asleep in the morning sun
with one heavy paw pinning down a tiny twin-bell alarm clock, which
sweats, trembles, and waves a little white surrender flag. The gag
reads at a glance: the alarm has not just failed, it has given up.

The picture ships as asset.png (1024x1024, under 1 MiB). This program
validates it against the gate limits before writing it out, using
only the Python standard library.
"""

import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "asset.png")
MAX_BYTES = 1_048_576  # 1 MiB gate limit
MAX_DIM = 1024


def check_png(data: bytes) -> None:
    """Raise unless data is a PNG within the size/dimension gate."""
    if len(data) > MAX_BYTES:
        raise ValueError(f"image is {len(data)} bytes, over 1 MiB")
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError("asset is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"image is {width}x{height}, over {MAX_DIM}px")


def main() -> None:
    with open(ASSET, "rb") as f:
        data = f.read()
    check_png(data)

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(HERE, "output")
        os.makedirs(out_dir, exist_ok=True)

    tmp = os.path.join(out_dir, ".entry.png.tmp")
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
