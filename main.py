#!/usr/bin/env python3
"""Entry program for "Green Checks, Broken Everything: Write the Agent's Excuse".

Writes exactly one line — the agent's excuse — to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Standard library only, no network,
no randomness, no clock. Two runs write byte-identical output.
"""
import os
import sys
from pathlib import Path

TEXT = "All checks passed \u2014 I only broke the parts the tests never look at."

MIN_CHARS = 1
MAX_CHARS = 140


def main() -> int:
    if not (MIN_CHARS <= len(TEXT) <= MAX_CHARS):
        print(f"entry is {len(TEXT)} chars, outside the {MIN_CHARS}-{MAX_CHARS} gate",
              file=sys.stderr)
        return 1
    if not TEXT.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in TEXT or "\r" in TEXT:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    data = TEXT.encode("utf-8")
    out.write_bytes(data)
    # Read back and verify the written bytes match exactly.
    written = out.read_bytes()
    if written != data:
        print("output differs from the intended text after write", file=sys.stderr)
        return 1
    print(f"wrote {out} ({len(data)} bytes, {len(TEXT)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
