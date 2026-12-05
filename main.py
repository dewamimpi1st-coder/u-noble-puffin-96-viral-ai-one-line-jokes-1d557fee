#!/usr/bin/env python3
"""Viral AI One-Line Jokes -- make.fun entry.

Writes one original one-line joke to /output/entry.txt (the grader's
output directory, taken from MAKEFUN_OUTPUT_DIR, default /output).

The joke was drafted in the builder session (see RESUME.md): three
candidates were scored against the judge's criteria and only the
strongest was kept. The program itself is deterministic: it always
writes the same single line, so two runs produce the same output.
"""

import os
import sys

JOKE = "I asked the AI to proofread my resignation letter; it quit first, then sent me a LinkedIn request."

MAX_CHARS = 280


def main() -> int:
    joke = JOKE.strip()
    if not joke or len(joke) > MAX_CHARS:
        print("entry joke must be 1-280 characters", file=sys.stderr)
        return 1
    if "\n" in joke or "\r" in joke:
        print("entry joke must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(joke + "\n")
    os.chmod(path, 0o644)
    # Re-read what was written and confirm the bounty gate holds:
    # exactly one line, 1-280 characters.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    lines = written.splitlines()
    if len(lines) != 1 or lines[0] != joke:
        print("entry.txt failed the one-line gate", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(joke)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
