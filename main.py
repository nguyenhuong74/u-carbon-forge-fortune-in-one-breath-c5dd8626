#!/usr/bin/env python3
"""Fortune in One Breath — writes one fortune-cookie line to /output/entry.txt.

Deterministic: the same bytes on every run. Python 3.13, standard library only.
"""

import os

FORTUNE = "The feed never ends, but your days do \u2014 spend them on what loves you back."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()
