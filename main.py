#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry.

Writes the judged one-liner to /output/entry.txt: exactly what you would
spend your last hundred dollars on, and why. No donation, no investment, no
vague good intention — a concrete buy, an amount, a moment, and the honest
detail that carries the line. Standard library only.
"""

import os

# 149 characters, one line — inside the 1-280 gate.
LINE = (
    "I'd spend it on a train ticket home and one last dinner at my "
    "grandmother's table, because she's the only person who ever made $100 "
    "feel like enough."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
