#!/usr/bin/env python3
"""Check a speaker-note trim: only notes changed, every note on target, voice rules kept.

Usage:  python3 check_notes.py ORIG_DIR WORK_DIR [--wpm 150]
Each DIR holds project/deck.json and project/slides/<id>.html (Slides artifact layout).
ORIG_DIR is the live deck as read before editing. WORK_DIR is your edited copy.

Fails (exit 1) on: any change outside <aside>…</aside>, changed slide order or ids,
a note over its word target, a takeaway/divider over 2 sentences, a sentence with
2+ commas, an em dash. Reports teaching notes under target as info only (never pad).
Prints words before → after and minutes at --wpm.
"""
import json
import re
import sys
from pathlib import Path

args = [a for a in sys.argv[1:] if not a.startswith("--")]
WPM = float(sys.argv[sys.argv.index("--wpm") + 1]) if "--wpm" in sys.argv else 150.0
if "--wpm" in sys.argv:
    args.remove(sys.argv[sys.argv.index("--wpm") + 1])
orig, work = (Path(a) / "project" for a in args[:2])

ASIDE = re.compile(r"<aside>(.*?)</aside>", re.S)


def load(d):
    deck = json.loads((d / "deck.json").read_text(encoding="utf-8"))
    return deck, {s: (d / "slides" / f"{s}.html").read_text(encoding="utf-8") for s in deck["order"]}


def words(t):
    return len(re.sub(r"<[^>]+>", " ", t).split())


def kind(sid, html):
    """Target (min, max, max_sentences) for one slide."""
    if sid in ("cover", "carry", "thanks"):
        return "cover/closing", 40, 70, None
    if sid == "objectives":
        return "objectives", 50, 80, None
    if re.fullmatch(r"l\d+", sid) or sid.endswith("-take") or re.search(r">\s*Takeaway\s*<", html):
        return "divider/takeaway", 0, 40, 2
    if sid == "field":
        return "this week's practice", 70, 110, None
    return "teaching", 90, 140, None


(od, os_), (wd, ws) = load(orig), load(work)
fails, info = [], []
if od["order"] != wd["order"]:
    fails.append("slide order or ids changed")
if {k: v for k, v in od.items() if k != "order"} != {k: v for k, v in wd.items() if k != "order"}:
    fails.append("deck.json changed outside order (it should not change at all)")

before = after = 0
for sid in od["order"]:
    o, w = os_[sid], ws.get(sid)
    if w is None:
        continue
    if ASIDE.sub("<aside></aside>", o) != ASIDE.sub("<aside></aside>", w):
        fails.append(f"{sid}: visible markup changed")
    on, wn = ASIDE.search(o), ASIDE.search(w)
    on, wn = (on.group(1) if on else ""), (wn.group(1) if wn else "")
    b, a = words(on), words(wn)
    before, after = before + b, after + a
    label, lo, hi, max_s = kind(sid, w)
    if a > hi:
        fails.append(f"{sid} ({label}): {a} words, max {hi}")
    elif a < lo and a < b:
        info.append(f"{sid} ({label}): {a} words, under {lo} (fine if the original had no more)")
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", wn.strip()) if s.strip()]
    if max_s and len(sentences) > max_s:
        fails.append(f"{sid} ({label}): {len(sentences)} sentences, max {max_s}")
    for s in sentences:
        if s.count(",") >= 2:
            fails.append(f"{sid}: 2+ commas: {s[:80]}")
    if "—" in wn:
        fails.append(f"{sid}: em dash in note")

print(f"{len(od['order'])} slides · notes {before} → {after} words · "
      f"{before / WPM:.1f} → {after / WPM:.1f} min at {WPM:.0f} wpm")
for i in info:
    print("  info:", i)
if fails:
    print("FAIL:\n  " + "\n  ".join(fails))
    sys.exit(1)
print("OK: only notes changed, all on target")
