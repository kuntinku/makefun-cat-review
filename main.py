#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices — make.fun entry.

One line, at most 199 characters — the review a cat would write about its human's life choices, in the cat's own voice. An AI judge compares the lines two at a time, weighing the cat's voice first, then comic timing, originality and economy of words.
"""

import os

ENTRY = (
    "Two stars: works late, earns little, spends it all on things that are not me — but the lap is warm, so I am keeping him."
)

# The competition gates entry.txt at 1-199 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 199


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be blank")
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    if "\n" in line:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
