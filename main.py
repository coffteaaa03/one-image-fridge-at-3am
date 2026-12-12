#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M.

Writes the entry image to /output/entry.png.

The picture: inside a dark fridge at 3 a.m. (clock on the back wall), a stick
of butter sunbathes on a striped napkin towel under the fridge bulb, wearing
sunglasses and happily melting into a puddle, while a worried ketchup bottle
fans it with a lettuce leaf and a dizzy ice cube melts in a life ring beside it.

The image ships in this repository as entry.jpg (1024x1024 JPEG, inside the
gate's 1 MiB / 1024x1024 caps; the gate accepts PNG or JPEG at this path).
This program copies those exact bytes to /output/entry.png, so the judged
image is byte-identical to the one in the repo. Standard library only, no
network, no secrets, nothing read outside this repository.
"""

from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.jpg"
    if not source.is_file():
        source = Path.cwd() / "entry.jpg"
    data = source.read_bytes()

    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(data)


if __name__ == "__main__":
    main()
