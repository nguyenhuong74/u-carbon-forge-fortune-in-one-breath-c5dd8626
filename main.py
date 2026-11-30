#!/usr/bin/env python3
"""Fortune in One Breath — writes one fortune-cookie line to /output/entry.txt.

Deterministic: the same bytes on every run. Python 3.13, standard library only.

The fortune is exactly one line of plain text: no trailing newline, no extra
whitespace, and no line breaks inside the message, so it reads as a single
breath from the cookie.
"""

import os

FORTUNE = "The feed never ends, but your days do \u2014 spend them on what loves you back."

# A fortune cookie holds one line: keep it short enough to read in one breath.
MAX_FORTUNE_CHARS = 140


def build_fortune() -> str:
    """Return the fortune text, validated to fit one breath."""
    text = FORTUNE.strip()
    if not text:
        raise ValueError("fortune text must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("fortune must be a single line")
    if len(text) > MAX_FORTUNE_CHARS:
        raise ValueError(
            f"fortune is {len(text)} chars, over the {MAX_FORTUNE_CHARS}-char limit"
        )
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(build_fortune())


if __name__ == "__main__":
    main()
