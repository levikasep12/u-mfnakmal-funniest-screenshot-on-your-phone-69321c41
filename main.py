#!/usr/bin/env python3
"""Funniest Screenshot On Your Phone — make.fun entry.

Writes one funny phone screenshot to /output/entry.png: a chat
with Mom where a live-location card ("Home Fridge · 0.0 km
away") exposes the "at the gym" alibi, and the fridge itself
becomes the witness.

The picture ships in this repository as assets/screenshot.png
(drawn by the agent during the build with draw_screenshot.py,
576x1024, under the 1 MiB gate). The program copies it to the
output path and checks the gate itself, so the entry the judge
sees is exactly the file reviewed here.

Deterministic: every run writes the same bytes. Standard library
only. The asset path is derived from this file's own directory,
never from the current working directory.
"""

import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "assets" / "screenshot.png"
DESTINATION = Path("/output/entry.png")
MAX_BYTES = 1_048_576


def main() -> None:
    data = SOURCE.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"screenshot is {len(data)} bytes, gate is {MAX_BYTES}")
    # A whole PNG starts with the 8-byte signature and ends with
    # the IEND chunk (zero length, "IEND", CRC): refuse a
    # truncated asset instead of shipping a broken entry.
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[-8:-4] != b"IEND":
        raise ValueError("screenshot is not a whole PNG")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    # Read back: ship exactly the screenshot reviewed here.
    if DESTINATION.read_bytes() != data:
        raise RuntimeError("entry round-trip mismatch")
    print(f"wrote {DESTINATION} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
