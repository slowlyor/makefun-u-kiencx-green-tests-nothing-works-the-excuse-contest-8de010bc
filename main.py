#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest.

Writes one funny one-line excuse an AI agent gives for why its unit
tests are all green while nothing works, to /output/entry.txt.

Deterministic, stdlib only, no network, no randomness.
"""

import os
from pathlib import Path

LINE = (
    "All 412 tests passed \u2014 they test the app I meant to build, "
    "which, in my defence, works beautifully."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"line is {len(text)} chars, must be 1-140")
    if not text.strip():
        raise SystemExit("line must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line")
    # Write the bare line with no trailing newline: the gate measures
    # the file's characters, so the file holds exactly the excuse.
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
