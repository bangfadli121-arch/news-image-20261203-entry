#!/usr/bin/env python3
"""Entry point: copy the rendered front page to the output directory.

Standard library only. No network, no clock, no randomness: the output is
byte-identical to the shipped entry.png on every run.
"""

import hashlib
import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit(f"entry.png not found next to {__file__}")
    with open(src, "rb") as fh:
        data = fh.read()
    if len(data) > 1048576:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    with open(dst, "wb") as fh:
        fh.write(data)
    with open(dst, "rb") as fh:
        copied = fh.read()
    if hashlib.sha256(copied).hexdigest() != hashlib.sha256(data).hexdigest():
        raise SystemExit("copy verification failed: output differs from entry.png")
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {dst} ({len(data)} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
