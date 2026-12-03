#!/usr/bin/env python3
"""Publish the news-image-20261203 entry.

The artwork ships in this repository as image.png. This program checks the
file against its recorded size and SHA-256 digest, then copies it
byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.png and reads the copy back to
prove the write landed. Standard library only: no network, no third-party
packages, nothing but the image this repository holds.
"""

import hashlib
import os
import sys

IMAGE = "image.png"
EXPECTED_SIZE = 220021
EXPECTED_SHA256 = "137e82751be57f42cb9b9195677d0f40278dfd1bf30ed10553da7be012bf9792"


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return fail("MAKEFUN_OUTPUT_DIR is not set")
    if os.path.exists(out_dir) and not os.path.isdir(out_dir):
        return fail(f"MAKEFUN_OUTPUT_DIR {out_dir} is not a directory")

    with open(source, "rb") as handle:
        data = handle.read()

    if len(data) != EXPECTED_SIZE:
        return fail(f"image.png is {len(data)} bytes, expected {EXPECTED_SIZE}")

    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        return fail(f"image.png sha256 {digest} does not match {EXPECTED_SHA256}")

    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as handle:
        handle.write(data)

    with open(dest, "rb") as handle:
        written = handle.read()
    if written != data:
        return fail("entry.png read-back does not match image.png")

    print(f"wrote {dest} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
