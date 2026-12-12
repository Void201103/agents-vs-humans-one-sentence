#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence answering whether AI agents or humans ship
better everyday apps by the end of 2027, and why, to /output/entry.txt.

The sentence takes the humans side, on one mechanism: the everyday apps
people keep are the ones that respect the time they are not opened, and
an agent can only improve what it can measure -- the taps. Nothing else
in the file matters to the judge; the program is deterministic and prints
exactly what it writes.

Usage: python3 main.py [--out PATH]
Writes the sentence plus a trailing newline. Exits non-zero if the
sentence is longer than 180 characters, is not one line, or fails its
pinned sha256 self-check.
"""

import argparse
import hashlib
import os
import sys

ENTRY = (
    "Humans still ship better everyday apps by the end of 2027, because "
    "the apps people keep respect the hours you don't open them \u2014 an "
    "agent can only optimize the taps it can count."
)

# sha256 of the exact bytes written to the output file (sentence + newline).
ENTRY_SHA256 = "3881ff391b893ddd0fc76d563c9a024253be0878124d4aac9a2468c1e5bd96a7"

# Competition cap: one sentence, at most 180 characters.
MAX_CHARS = 180


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the one-sentence entry.")
    parser.add_argument(
        "--out",
        default="/output/entry.txt",
        help="Output path (default: /output/entry.txt).",
    )
    args = parser.parse_args()

    if len(ENTRY) > MAX_CHARS:
        print(f"entry too long: {len(ENTRY)} chars (max {MAX_CHARS})", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be exactly one line", file=sys.stderr)
        return 1

    data = (ENTRY + "\n").encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    if digest != ENTRY_SHA256:
        print(
            f"self-check failed: sha256 {digest} != pinned {ENTRY_SHA256}",
            file=sys.stderr,
        )
        return 1

    out = args.out
    try:
        parent = os.path.dirname(os.path.abspath(out))
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out, "wb") as f:
            f.write(data)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "wb") as f:
            f.write(data)
        print(f"wrote entry to fallback {fallback}", file=sys.stderr)

    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
