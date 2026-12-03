"""Apply reviewed corrections to a manuscript. Each pair must match exactly once.

Copy this file next to the book, fill EDITS, and run it on a fresh copy of the
cleaned manuscript (never on an already-corrected file):
    cp book/source/cleaned.md book/manuscript.md
    python3 corrections.py book/manuscript.md
Group pairs by chapter with a comment saying why each one changed.
"""
import sys

EDITS = [
    # Ch N: wrong cross-reference
    # ("covered in Chapter 9", "covered in Chapter 1"),
]

path = sys.argv[1]
text = open(path, encoding="utf-8").read()
for old, new in EDITS:
    count = text.count(old)
    assert count == 1, f"expected 1 match, found {count}: {old[:70]}"
    text = text.replace(old, new)
open(path, "w", encoding="utf-8").write(text)
print(f"applied {len(EDITS)} corrections")
