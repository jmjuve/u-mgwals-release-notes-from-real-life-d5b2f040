"""Release Notes From Real Life — one brutally honest changelog line.

Writes the entry to entry.txt in $MAKEFUN_OUTPUT_DIR (fallback ./out),
exactly, with no trailing newline.
"""

import os
import sys

ENTRY = "v1.4.2 — Fixed: fridge opened 11 times in one evening; contents unchanged, hope remains unfixed. [BUG-0918]"

MAX_CHARS = 160


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        print(f"error: entry length {len(ENTRY)} outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if ENTRY.strip() == "":
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("error: read-back mismatch", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
