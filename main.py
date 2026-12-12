#!/usr/bin/env python3
"""The Great Egg-scape: writes the entry image for One Image: The Fridge at 3 A.M.

Five eggs with tiny backpacks tiptoe out of their carton-prison toward the
crack of light at the fridge door, past a sleeping cheese-wedge guard.
The artwork ships as entry.png beside this file; this program copies it,
byte for byte, into $MAKEFUN_OUTPUT_DIR/entry.png using only the stdlib.
"""

import os
import shutil
import sys


def check_png(path: str) -> int:
    """Return the file size, refusing anything that is not a whole PNG
    inside the gate caps (at most 1 MiB, at most 1024 by 1024)."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit(f"{path} is not a PNG")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    size = os.path.getsize(path)
    if width > 1024 or height > 1024 or size > 1024 * 1024:
        raise SystemExit(f"{path} is {width}x{height}, {size} bytes: over the gate caps")
    return size


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    size = check_png(source)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    if os.path.getsize(target) != size:
        raise SystemExit(f"copy to {target} came out a different size")
    print(f"wrote {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
