#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting
to /output/entry.txt (and prints it to stdout).
"""

import os

LINE = "Sorry I'm late — a street magician bet me he could make my car disappear, and technically he won, so I walked."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(path, "r", encoding="utf-8") as f:
        saved = f.read()
    if saved.strip() != LINE:
        raise SystemExit("entry.txt does not match the excuse")
    if not 1 <= len(LINE) <= 199:
        raise SystemExit("excuse is outside the 1-199 character gate")
    print(LINE)

if __name__ == "__main__":
    main()
