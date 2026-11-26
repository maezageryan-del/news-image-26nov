#!/usr/bin/env python3
"""news-image-20261126 entrypoint: place the front page in the output dir.

Standard library only. No network and no randomness, so both runs write
exactly the same bytes. The picture lives in this repository as entry.png;
this program copies it to $MAKEFUN_OUTPUT_DIR/entry.png.
"""
import os
import shutil
import sys

MAX_BYTES = 1048576


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "out")
    os.makedirs(out_dir, exist_ok=True)
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB limit", file=sys.stderr)
        return 1
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    # Verify the copy is byte-identical to the bundled image, so a
    # truncated write can never pass as a finished entry.
    with open(src, "rb") as f:
        want = f.read()
    with open(os.path.join(out_dir, "entry.png"), "rb") as f:
        got = f.read()
    if got != want:
        print("output bytes differ from entry.png", file=sys.stderr)
        return 1
    print(f"wrote entry.png ({size} bytes, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
