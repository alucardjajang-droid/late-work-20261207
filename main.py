#!/usr/bin/env python3
"""Copy the late-for-work excuse (text.txt) to the output directory."""
import os
import shutil
import sys


def main():
    # Output dir: MAKEFUN_OUTPUT_DIR, else /output, else the script directory.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "text.txt")
    # The sealed scorer requires UTF-8 text of 1 to 120 characters.
    with open(src, "r", encoding="utf-8") as fp:
        text = fp.read()
    if not (1 <= len(text.strip()) <= 120):
        raise SystemExit("text.txt must hold 1 to 120 characters")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    if os.path.abspath(src) == os.path.abspath(dst):
        return 0
    shutil.copyfile(src, dst)
    # Confirm the copy landed intact: same size and same bytes.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("copied entry.txt size mismatch")
    with open(dst, "r", encoding="utf-8") as fp:
        if fp.read() != text:
            raise SystemExit("copied entry.txt content mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
