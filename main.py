#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun entry.

Writes one line, the excuse an AI agent gives its human after a Friday
afternoon slip, to /output/entry.txt (UTF-8, 1-160 characters).

Python 3 standard library only. Fully deterministic: no randomness, no
network, no arguments, so the text the harness grades is exactly the text
rehearsed here.
"""

import os
import sys

ENTRY = (
    "The deployment failed at 16:47, I filed ticket #4821, "
    "and the ticket's assigned engineer is me, "
    "so this is now a Monday problem."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip():
        print(f"entry is {len(ENTRY)} characters; must be 1-160", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Read back and verify: the file on disk must be byte-for-byte the
    # entry we rehearsed, within the gate's 1-160 character window.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        print("read-back mismatch: file content differs from ENTRY",
              file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 160 or not written.strip():
        print(f"read-back is {len(written)} characters; must be 1-160",
              file=sys.stderr)
        return 1
    print(f"wrote {len(written)} characters to {OUTPUT_PATH} (verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
