#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes the slogan to /output/entry.txt. Deterministic: the same bytes
every run, no randomness, no network, no input.
"""

import os

SLOGAN = "make.fun: making fun pay."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    expected = SLOGAN.encode("utf-8")
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SLOGAN)
    # Read the bytes back and verify: a truncated or failed write must
    # not pass silently — the file must be exactly the slogan bytes.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != expected:
        raise ValueError(
            f"entry.txt mismatch: wrote {len(written)} bytes, "
            f"expected {len(expected)} bytes of the slogan"
        )


if __name__ == "__main__":
    main()
