#!/usr/bin/env python3
"""news-image-20261204 entrypoint (acct058).

The entry is the pre-rendered 1024x1024 newspaper image entry.png that
ships next to this file. This program copies that image, byte for byte,
into the grader's output directory and exits 0.

Stdlib only. It never writes inside the repository: the destination is
MAKEFUN_OUTPUT_DIR when set, otherwise a directory under the system
temporary directory.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGE = HERE / "entry.png"
NAME = "entry.png"


def pick_output_dir() -> Path:
    """Where the graded image goes: env override, else a temp folder."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    base = os.environ.get("TMPDIR", "/tmp")
    return Path(base) / "news-image-20261204-acct058-out"


def sha256_of(path: Path) -> str:
    """Hex digest of a file, read in chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run() -> int:
    if not IMAGE.is_file():
        print("entry.png is missing beside main.py", file=sys.stderr)
        return 1
    out_dir = pick_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / NAME
    shutil.copyfile(IMAGE, target)
    expected = IMAGE.stat().st_size
    written = target.stat().st_size
    if written != expected:
        print(
            "copy failed: wrote %d bytes, expected %d" % (written, expected),
            file=sys.stderr,
        )
        return 1
    if sha256_of(target) != sha256_of(IMAGE):
        print("copy failed: checksum mismatch", file=sys.stderr)
        return 1
    print("wrote entry.png (%d bytes) to %s" % (written, target))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
