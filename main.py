#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer excuse line to /output/entry.txt.

The excuse: the apology for the missed deadline missed its own deadline.
One sentence, specific, sayable out loud, with the joke landing on the turn.
"""

import os
import sys

EXCUSE = (
    "I was writing my apology for missing the deadline "
    "when I missed the deadline for the apology."
)


def main() -> int:
    line = EXCUSE.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # one line, not whitespace-only, or the entry is never judged.
    if not line:
        print("excuse is empty", file=sys.stderr)
        return 1
    if len(line) > 140:
        print(f"excuse is {len(line)} characters, over the 140 limit", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("excuse must be a single line", file=sys.stderr)
        return 1
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
