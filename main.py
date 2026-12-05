#!/usr/bin/env python3
"""news-image-20261204 entrypoint (acct030).

Copies the pre-rendered 1024x1024 newspaper image (entry.png, shipped
beside this file) into the grader's output directory and exits 0.

Stdlib only. Never writes inside the repo: the destination is
MAKEFUN_OUTPUT_DIR when set, otherwise a folder under the system temp
directory, outside this repository.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT_NAME = "entry.png"


def output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path(os.environ.get("TMPDIR", "/tmp")) / "news-image-20261204-acct030-out"


def main() -> int:
    if not SRC.is_file():
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / OUT_NAME
    shutil.copyfile(SRC, dest)
    src_size = SRC.stat().st_size
    dest_size = dest.stat().st_size
    if dest_size != src_size:
        print(
            "copy incomplete: %d bytes written, expected %d"
            % (dest_size, src_size),
            file=sys.stderr,
        )
        return 1
    print("copied entry.png (%d bytes) to %s" % (dest_size, dest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
