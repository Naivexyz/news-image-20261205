#!/usr/bin/env python3
"""news-image-20261205 entrypoint.

Copies the pre-rendered front page (entry.png, shipped in this repo)
into the grader's output directory. Standard library only, no network.
Deterministic: the same bytes are written on every run.
"""
import os
import shutil
import stat
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
NAME = "entry.png"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Only create the directory if it does not exist; never chmod it
    # (in the grader sandbox /output is a root-owned mount point and
    # chmod on it fails with EPERM).
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    dst = os.path.join(out_dir, NAME)
    shutil.copyfile(SRC, dst)
    os.chmod(dst, 0o644)
    mode = stat.S_IMODE(os.stat(dst).st_mode)
    if mode != 0o644:
        print("unexpected output mode: %o" % mode, file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, mode %o)" % (dst, os.path.getsize(dst), mode))
    return 0


if __name__ == "__main__":
    sys.exit(main())
