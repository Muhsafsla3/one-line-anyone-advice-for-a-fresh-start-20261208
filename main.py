#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes the one-line entry to /output/entry.txt (or to the directory
given as argv[1] / $OUTPUT_DIR). Python 3.13 standard library only,
no network. The entry text is a literal in this file; nothing is
resolved from the repo at runtime.
"""

import os
import sys

ENTRY = "Start with one small thing you can finish today \u2014 a finished task is the first proof you can begin again."

def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only files inside the output dir; never remove the dir itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
