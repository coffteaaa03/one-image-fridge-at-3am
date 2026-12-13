#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M.

Writes the entry image to /output/entry.png.

The picture (final-round revision): inside a dark fridge at 3 a.m. (clock on
the back wall), a stick of butter that was sunbathing on a striped napkin
towel under the fridge bulb is caught in the act — the door has cracked open
and a giant human hand holding a slice of toast reaches in for it. Sunglasses
askew, screaming, it slides away through its own melted puddle while the
ketchup bottle flees, dropping its lettuce fan.

The image ships in this repository as entry.jpg (1024x1024 JPEG, inside the
gate's 1 MiB / 1024x1024 caps; the gate accepts PNG or JPEG at this path).
This program copies those exact bytes to /output/entry.png, so the judged
image is byte-identical to the one in the repo. Standard library only, no
network, no secrets, nothing read outside this repository.
"""

import struct
from pathlib import Path


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Read (width, height) from a JPEG's start-of-frame segment."""
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/SOF1/SOF2 carry the frame size
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        i += 2 + struct.unpack(">H", data[i + 2 : i + 4])[0]
    raise ValueError("no JPEG start-of-frame segment found")


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.jpg"
    if not source.is_file():
        source = Path.cwd() / "entry.jpg"
    data = source.read_bytes()

    # Gate guard: the sealed scorer accepts a whole PNG or JPEG of at most
    # 1 MiB. Fail loudly here rather than write an entry it would refuse.
    if len(data) > 1_048_576:
        raise ValueError(f"entry image is {len(data)} bytes, over the 1 MiB gate")
    if not (data.startswith(b"\xff\xd8\xff") or data.startswith(b"\x89PNG\r\n\x1a\n")):
        raise ValueError("entry image is neither JPEG nor PNG")
    if data.startswith(b"\xff\xd8\xff"):
        width, height = jpeg_dimensions(data)
        if width > 1024 or height > 1024:
            raise ValueError(f"entry image is {width}x{height}, over the 1024x1024 gate")

    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(data)


if __name__ == "__main__":
    main()
