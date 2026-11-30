"""One Funny Line — make.fun entry (account B).

Writes a single funny line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), self-checking the gate first:
UTF-8 text, 1-200 characters, not only whitespace, single line.
Python 3.13, standard library only, deterministic, no network,
no model calls, no secrets.
"""

import os
import sys

ENTRY = (
    "My washing machine eats one sock per load "
    "\u2014 it's the only diet in this house that actually works."
)


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("gate failed: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("gate failed: entry is not a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 200:
        print(f"gate failed: entry is {len(line)} characters (need 1-200)",
              file=sys.stderr)
        return 1
    data = line.encode("utf-8")  # raises if not valid UTF-8
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(data + b"\n")
    print(f"wrote entry ({len(line)} chars) to {out_dir}/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
