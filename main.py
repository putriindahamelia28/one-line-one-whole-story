#!/usr/bin/env python3
"""One Line, One Whole Story — entry program (acct_02).

Writes one line holding a complete tiny story to /output/entry.txt.
Stdlib only. The output directory honours MAKEFUN_OUTPUT_DIR and falls
back to /output, then ./output if /output is not writable.
"""

import os

# Competition gate: the entry line must fit in 1-240 characters.
GATE_MAX_CHARS = 240

ENTRY = (
    "I mailed my father a birthday card every year for ten years, and "
    "the one that finally came back stamped 'deceased' was the first I "
    "had signed with my married name."
)


def main():
    if len(ENTRY) > GATE_MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % GATE_MAX_CHARS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = "./output"
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print("wrote %s (%d characters)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
