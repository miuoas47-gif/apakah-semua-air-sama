#!/usr/bin/env python3
"""Apakah semua air sama? One-line answer, written to $MAKEFUN_OUTPUT_DIR/entry.txt.

Gate: UTF-8 text, 1-140 characters, not only whitespace, single line.
Stdlib only, no network, no arguments, deterministic, exit 0.

The joke: all water is H2O, but seawater is 3.5% salt, so drinking it
makes you thirstier instead of quenching thirst — while bottled mineral
water only makes your wallet thirsty. Same molecule, opposite thirst.
"""

import os
import sys

LINE = (
    "Tidak: semua air memang H2O, tapi air laut 3,5%-nya garam "
    "\u2014 diminum malah makin haus, sedangkan air mineral cuma "
    "bikin dompet yang haus."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
