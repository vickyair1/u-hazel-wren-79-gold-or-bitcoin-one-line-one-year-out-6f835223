#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty
"Gold or Bitcoin: One Line, One Year Out".

The harness (program/v1) reads the entry text from /output/entry.txt.
The gate requires UTF-8 text of 1 to 140 characters, not only white
space. This program writes exactly one validated line, with no
trailing newline, and exits 0.
"""

import os
import sys

LINE = (
    "Gold: 1,000t/yr price-blind sovereign buying, and no new mine "
    "opens in a year; if real yields rise, the bid outlasts "
    "Bitcoin's ETF flows."
)

MAX_CHARS = 140


def validate(line):
    if not line or not line.strip():
        raise ValueError("entry line is empty or only white space")
    if line != line.strip():
        raise ValueError("entry line has leading or trailing white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line is not a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry line is outside the 1-140 character gate")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def write_atomically(path, data):
    """Stage beside the target, fsync, rename over it, verify bytes.

    The grader reads entry.txt as another user, so the file must land
    complete at mode 0644: staging + rename means it never observes a
    truncated write, and the directory fsync makes the rename itself
    durable against a power loss right after the swap.
    """
    folder = os.path.dirname(path)
    os.makedirs(folder, exist_ok=True)
    staging = os.path.join(folder, ".entry-staging-%d" % os.getpid())
    try:
        with open(staging, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(staging, 0o644)
        os.replace(staging, path)
        dir_fd = os.open(folder, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except BaseException:
        try:
            os.unlink(staging)
        except OSError:
            pass
        raise
    with open(path, "rb") as fh:
        if fh.read() != data:
            raise OSError("entry.txt read-back mismatch after rename")


def main():
    validate(LINE)
    data = LINE.encode("utf-8")
    path = output_path()
    try:
        write_atomically(path, data)
    except OSError:
        # Local fallback when /output is not writable outside the sandbox.
        fallback_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        path = os.path.join(fallback_dir, "entry.txt")
        write_atomically(path, data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
