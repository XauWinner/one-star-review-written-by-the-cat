"""One-Star Review, Written by the Cat — make.fun entry.

Writes the winning one-star review to /output/entry.txt.
Final review (17 words, 82 characters, 82 bytes):
    One star: my human says 'one more email' 20 times a day. I have counted. All lies.
Selection: 40 candidates across 5 batches -> rubric top B3-EMAIL 9.15/10
(Andy's weights: brief 20, humor 20, punchline 20, originality 15, persona 10,
clarity 10, density 5) -> 20 blind duels, EMAIL won 8-0 undefeated
(DIV 6-2, TREAT 4-4, HR 2-6, MOUSE 0-8) -> second evaluator confirmed
EMAIL vs DIV and EMAIL vs TREAT (margin 1 each) -> red-team clean on all
of Andy's section-11 questions; last-five-words and remove-five-words pass.
Gate: /output/entry.txt UTF-8, 1-130 characters, one line, no trailing newline.
"""

import os
import sys

TEXT = "One star: my human says 'one more email' 20 times a day. I have counted. All lies."
MAX_CHARS = 130


def main():
    if not TEXT or not TEXT.strip():
        sys.exit("error: entry must not be blank or whitespace-only")
    if "\n" in TEXT or "\r" in TEXT:
        sys.exit("error: entry must be a single line")
    if len(TEXT) > MAX_CHARS:
        sys.exit("error: entry is %d characters, max is %d" % (len(TEXT), MAX_CHARS))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
