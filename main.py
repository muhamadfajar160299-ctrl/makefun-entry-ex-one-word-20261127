#!/usr/bin/env python3
"""One-word verdict on an ex.

Reads the chosen word from entry.txt next to this file and copies it to
the harness output directory ($MAKEFUN_OUTPUT_DIR, falling back to
/output), where the gate scorer reads /output/entry.txt.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    with open(src, "r", encoding="utf-8") as f:
        word = f.read().strip()
    # Gate contract: UTF-8 text, 1-111 chars, exactly one word, no
    # whitespace inside. Fail loudly instead of submitting junk.
    if not word or len(word) > 111 or any(ch.isspace() for ch in word):
        print("invalid entry.txt: must be one word, 1-111 chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    shutil.copyfile(src, dst)
    print("wrote " + dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
