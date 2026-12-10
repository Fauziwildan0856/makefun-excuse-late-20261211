#!/usr/bin/env python3
"""Write the one-line excuse entry for the make.fun bounty.

The gate is entry.txt in UTF-8, 1-120 characters, one line.
The entry itself is 119 characters; with the trailing newline the
file is exactly 120 characters, which stays within the limit.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry I'm late: my neighbour's toddler hid my left shoe in the "
    "rice cooker, and I found it only when it began to steam."
)
MAX_CHARS = 120


def main() -> int:
    # One line only: no embedded newline characters in the entry.
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1

    # The entry itself must be non-empty with no stray edge whitespace,
    # so the character count reflects exactly the judged text.
    if not ENTRY or ENTRY != ENTRY.strip():
        print("entry must be non-empty without edge whitespace", file=sys.stderr)
        return 1

    payload = ENTRY + "\n"

    # Validate the full file content, newline included, against the gate.
    if not 1 <= len(payload) <= MAX_CHARS:
        print(
            f"entry file is {len(payload)} characters, limit is {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"

    data = payload.encode("utf-8")
    output_path.write_bytes(data)

    # Read back and verify the bytes on disk match what we intended.
    written = output_path.read_bytes()
    if written != data:
        print("read-back verification failed", file=sys.stderr)
        return 1
    if written.decode("utf-8") != payload:
        print("read-back UTF-8 verification failed", file=sys.stderr)
        return 1

    print(f"wrote {output_path} ({len(payload)} characters incl. newline)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
