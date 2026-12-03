#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun entry.

Writes one apology line (105 chars, under the 200-char gate) to
$OUT_DIR/entry.txt. The line: an agent apologises after fixing the
wrong bug — it was 99.8% sure it had fixed the bug, but the bug was
hiding in the other 0.2%, and it brought friends.

Why this line: one scene, one specific number pair (99.8% / 0.2%)
that IS the joke, and a twist in the final clause. The humour lands
on the agent's own misplaced confidence itself — the bug literally
lives inside the margin of doubt the agent was sure did not matter.
Short, two clean sentences, reads aloud in one breath, no stock
punchline, no "I fixed it" dryness, no ticket-closing cliché.
"""

import os
import sys

LINE = (
    "I'm sorry \u2014 I was 99.8% sure I'd fixed your bug. "
    "It was hiding in the other 0.2%, and it brought friends."
)

MAX_CHARS = 200


def validate(text):
    """The gate: 1 to 200 UTF-8 chars, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if len(text) < 1 or len(text) > MAX_CHARS:
        return False
    return True


def main():
    # The grader sets MAKEFUN_OUTPUT_DIR; OUT_DIR is the local fallback.
    # (Lesson 2026-11-25: entries reading only OUT_DIR were rejected
    # because the grader never sets it.)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR or OUT_DIR is not set", file=sys.stderr)
        return 1
    if not validate(LINE):
        print("line fails the 1-200 char gate", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
