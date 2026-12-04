#!/usr/bin/env python3
"""make.fun entry point: news-image-20261203.

Copies the stored page image (image.png, kept beside this file) into the
grader output directory as entry.png. The copy is guarded by a SHA-256
integrity check: the stored image must match the expected digest before
the copy, and the written entry is hashed again afterwards. Stdlib only.
"""
import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = "ded1647e07ef2cbb8d650a72b649d930cc60f7c86d97435a728ec02d0b96cafe"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "image.png")
    if not os.path.isfile(src):
        print("image.png not found beside main.py", file=sys.stderr)
        return 1
    if sha256_of(src) != EXPECTED_SHA256:
        print("image.png failed its SHA-256 integrity check", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if sha256_of(dst) != EXPECTED_SHA256:
        print("entry.png failed read-back verification", file=sys.stderr)
        return 1
    print("entry.png written to", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
