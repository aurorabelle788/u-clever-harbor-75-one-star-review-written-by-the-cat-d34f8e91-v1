#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes a single one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt outside the grader's container).

The gate: entry.txt must be UTF-8 text of 1 to 130 characters, not only
white space. The review is 127 characters, 23 words, written with no
trailing newline so the file holds exactly the review and nothing else.
"""

import os

REVIEW = (
    "One star. He moved his office home, then acted surprised I live "
    "here. I typed my resignation on his keyboard. He hit backspace."
)


def main():
    # Fail loudly here, at build time, if the review ever stops fitting
    # the gate (1-130 UTF-8 characters, not only white space), instead
    # of shipping an entry the scorer would list as invalid.
    if not 1 <= len(REVIEW) <= 130 or not REVIEW.strip():
        raise SystemExit(
            f"review is {len(REVIEW)} characters; gate needs 1-130"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(REVIEW)
    print(f"wrote {path} ({len(REVIEW)} characters)")


if __name__ == "__main__":
    main()
