#!/usr/bin/env python3
"""Prediction entry: Solana's lowest price in the next 24 hours.

Deterministic: no network, no randomness, no time dependence.
Writes the entry line exactly to /output/entry.txt (creating /output
if needed).
"""

import os

ENTRY = "$57.50 — SOL retests its Dec 5 crash low, then buyers defend the level."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
