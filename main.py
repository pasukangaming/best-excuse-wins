#!/usr/bin/env python3
"""Best Excuse Wins — writes one funny excuse for a missed deadline.

The line is the whole entry: a single sentence, 1-140 UTF-8 characters.
It is written to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys

EXCUSE = (
    "My laptop died at 11:58, and by the time it rebooted "
    "the deadline had filed a missing-persons report on me."
)


def main() -> int:
    line = EXCUSE.strip()
    if not line or len(line) > 140 or "\n" in line:
        print("error: excuse must be one line of 1-140 characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != line + "\n" or len(written.splitlines()) != 1:
        print("error: verification read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(line)}-character excuse to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
