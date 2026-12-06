#!/usr/bin/env python3
"""Emit what I would do with my last $100 for the make.fun bounty.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
then reads it back to confirm the bytes on disk are exactly the entry.
"""

import os

LINE = "I would spend my last $100 on a secondhand bike and a good lock, because a bike turns a two-hour walk to work into twenty minutes \u2014 and the hours it buys back are worth more than the money."


def main():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    payload = LINE.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        on_disk = handle.read()
    if on_disk != payload:
        raise SystemExit("entry.txt does not match the entry text")


if __name__ == "__main__":
    main()
