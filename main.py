#!/usr/bin/env python3
"""One Line, 2027 — make.fun program/v1 entry.

Writes a single bold prediction about Bitcoin in 2027 to
/output/entry.txt.

The line is a contrarian call built on the December 2026 crash:
Bitcoin halved in a month to about $41,000, with $3.8B of
liquidations and AI-encryption panic driving the sell-off. This
entry says the crash was the bottom, not the end — a reclaim of
$150,000 by Halloween 2027 — and frames the panic as a sale
rather than a funeral. Two numbers and one date make the call
checkable; the punchline makes it repeatable.

Standard library only. No network access. Fully deterministic:
the entry text is a fixed string, so every run writes identical
bytes.
"""

import os
import sys

ENTRY = (
    "Bitcoin bottoms at $41,000 in December, then reclaims $150,000 "
    "by Halloween 2027 \u2014 the crash was the sale, not the funeral."
)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry length {len(text)} outside 1-200 chars")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no line breaks")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence "
                         "(one terminal period)")

    # Prefer the grader's /output; fall back to a local ./output when
    # /output is not writable (e.g. a local test run).
    for candidate in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(candidate, exist_ok=True)
            path = os.path.join(candidate, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as fh:
                fh.write(text)
            print(f"wrote {path} ({len(text)} chars)")
            return 0
        except OSError:
            continue
    print("error: could not write entry.txt to any output dir",
          file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
