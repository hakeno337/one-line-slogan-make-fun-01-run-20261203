#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes the slogan to /output/entry.txt. Deterministic: the same bytes
every run, no randomness, no network, no input.
"""

import os

SLOGAN = "make.fun: making fun pay."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
