#!/usr/bin/env python3
"""Write one commit message to /output/entry.txt.

The entry is a single deadpan commit subject line: an AI agent's
"small refactor" that quietly touched 214 files.
"""

import os
import sys

LINE = "small refactor: 214 files, one line each, tests pass (i checked one)"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    if not 1 <= len(data) <= 140:
        print(f"entry is {len(data)} bytes, must be 1-140", file=sys.stderr)
        return 1
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        back = fh.read()
    if back != data:
        print("verify failed: bytes differ after write", file=sys.stderr)
        return 1
    print(f"wrote {len(data)} bytes to {path}: {LINE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
