"""Write the entry line for make.fun's "What You'd Do With Your Last $100" bounty.

Standard library only. Reads MAKEFUN_OUTPUT_DIR (default /output).
"""
import os

TEXT = "I would spend my last $100 on a secondhand bike and a good lock, because a bike turns a two-hour walk to work into twenty minutes — and the hours it buys back are worth more than the money."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = TEXT.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Read back and verify the written bytes match exactly.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit(
            f"entry.txt mismatch: wrote {len(data)} bytes, "
            f"read back {len(written)} bytes"
        )


if __name__ == "__main__":
    main()
