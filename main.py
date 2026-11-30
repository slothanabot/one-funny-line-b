"""One Funny Line — make.fun entry (account B).

Writes a single funny line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), self-checking the gate first:
UTF-8 text, 1-200 characters, not only whitespace, single line.
Python 3.13, standard library only, deterministic, no network,
no model calls, no secrets.

Why the line is funny: it starts from the familiar domestic mystery
of the washing machine that always eats exactly one sock per load —
a small, relatable loss everyone has blamed on their machine.
The punchline reframes that loss as a *diet*: the machine is the
only thing in the house that actually sticks to one. The payoff
lands in the last words ("actually works"), which turn a household
annoyance into a joke about every human diet failing while the
machine's accidental one succeeds.
"""

import os
import sys

ENTRY = (
    "My washing machine eats one sock per load "
    "\u2014 it's the only diet in this house that actually works."
)


def verify(line: str) -> list[str]:
    """Check the entry against every gate; return a list of failures.

    An empty list means the line passes: non-empty, a single line,
    1-200 characters, valid UTF-8, and no double spaces (which would
    look like a typo in a one-line joke).
    """
    failures: list[str] = []
    if not line:
        failures.append("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        failures.append("entry is not a single line")
    if not 1 <= len(line) <= 200:
        failures.append(f"entry is {len(line)} characters (need 1-200)")
    if "  " in line:
        failures.append("entry contains a double space")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry is not valid UTF-8")
    return failures


def main() -> int:
    line = ENTRY.strip()
    failures = verify(line)
    if failures:
        for failure in failures:
            print(f"gate failed: {failure}", file=sys.stderr)
        return 1
    data = line.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(data + b"\n")
    print(f"wrote entry ({len(line)} chars) to {out_dir}/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
