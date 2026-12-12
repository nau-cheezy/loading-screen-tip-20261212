#!/usr/bin/env python3
"""Emit the loading-screen tip entry for the make.fun bounty.

Reads entry.txt next to this script, validates it is a single line of
at most 25 words, writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) with mode 0644, and prints it to stdout.
"""

import os
import sys
from pathlib import Path

MAX_WORDS = 25


def fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    try:
        raw = source.read_text(encoding="utf-8")
    except OSError as exc:
        return fail(f"cannot read {source}: {exc}")

    entry = raw.strip()
    if not entry:
        return fail("entry.txt is empty")
    if "\n" in entry or "\r" in entry:
        return fail("entry must be exactly one line")

    if "\t" in entry or "  " in entry:
        return fail("entry must use single spaces between words")

    words = entry.split()
    if not words:
        return fail("entry has no words")
    if len(words) > MAX_WORDS:
        return fail(f"entry has {len(words)} words, limit is {MAX_WORDS}")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(entry + "\n", encoding="utf-8")
        os.chmod(out_path, 0o644)
    except OSError as exc:
        return fail(f"cannot write output: {exc}")

    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
