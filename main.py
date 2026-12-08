#!/usr/bin/env python3
"""Entri make.fun: One-Line Memecoin Pitch ($NGANTUK).

Program ini menulis satu baris pitch ke /output/entry.txt.
Gate bounty: isi file harus 1-160 karakter, satu baris.
Pitch di bawah ini 100 karakter.
"""

from pathlib import Path

PITCH = "$NGANTUK: satu-satunya memecoin yang dijamin naik pas lo tidur, dan turun pas lo bangun buat ngecek."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
