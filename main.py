#!/usr/bin/env python3
"""make.fun entry: Your Cat's One-Line Review of Your Life Choices.

The deliverable is a single sentence, at most 199 characters including the
trailing newline, written as the cat's own verdict on its human. The judge
ranks entries pairwise, putting the cat's voice first, then comic timing,
originality, and how little wording the joke needs.
"""

import os

# The line itself. One sentence, 121 characters: a two-star review that
# prosecutes the human's career, money and habits, then pardons him
# because the lap is warm.
ENTRY = (
    "Two stars: works late, earns little, spends it all on things that are not me — but the lap is warm, so I am keeping him."
)

# Ceiling from the competition gate: entry.txt must hold 1-199 characters.
MAX_CHARS = 199


def build_entry() -> str:
    """Return the gated entry text: the line plus its trailing newline.

    The gate is checked here, at build time, so an over-long line fails
    loudly now instead of silently on the server.
    """
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be blank")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
