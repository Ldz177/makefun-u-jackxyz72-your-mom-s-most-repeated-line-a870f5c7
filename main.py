#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes the final one-line mom quote to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it to stdout.

Deterministic: no clock, no randomness, no network, no reads outside the
program itself. The line is a fixed literal chosen after scoring 24 candidate
lines against the judge's criteria (see candidates.md).
"""

import os
import sys

ENTRY = (
    # 49 characters, well under the 200-character gate.
    "大昭，过年你回来不回来妈不逼你，你就回妈一句话——回来，妈给你杀鸡；"
    "不回来，妈把鸡杀了给你寄过去。"
)


def main() -> int:
    # Gate check: the entry must be exactly one non-blank line of 1-200 chars.
    if not ENTRY or ENTRY != ENTRY.strip() or "\n" in ENTRY or len(ENTRY) > 200:
        sys.stderr.write("entry fails the gate: not a single line of 1-200 chars\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (ENTRY + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
