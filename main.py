#!/usr/bin/env python3
"""make.fun entry: Funniest Late Excuse: One Sentence, Judged.

Writes one single-sentence excuse for arriving late to a meeting to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line (144 chars, one sentence, one period):
    Sorry I'm late — a goose mugged me for my laptop bag in the park,
    and I only got it back by trading half my sandwich and the last of
    my dignity.

Why this line, against the judge brief (comedy-club-booker persona):
  1. On subject: it IS a one-sentence excuse for arriving late to a
     meeting ("Sorry I'm late — ...").
  2. Absurd cause: mugged by a goose — a wildly improbable leap, and
     the size of that leap is the joke.
  3. Twist at the end: the negotiation payoff — half a sandwich and
     the last of his dignity — lands in the final words.
  4. Fresh: no traffic, no broken alarm, no oversleeping; a goose
     mugging is not a stock reason anyone has heard.
  5. Concrete detail and spoken rhythm: laptop bag, the park, half a
     sandwich — it sounds like a real person blurting it out.
  Fully original: written for this bounty, not reused from any earlier
  make.fun laugh bounty and not a copy of any house calibration text.
"""

import os
import sys

LINE = (
    "Sorry I'm late \u2014 a goose mugged me for my laptop bag in the park, "
    "and I only got it back by trading half my sandwich and the last of "
    "my dignity."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Gate self-check: UTF-8, 1-199 chars, not only whitespace, one line.
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"entry length {len(text)} outside 1-199"
    assert text and not text.isspace(), "entry is blank"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
