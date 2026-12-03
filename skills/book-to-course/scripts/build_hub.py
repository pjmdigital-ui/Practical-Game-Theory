#!/usr/bin/env python3
"""Build the one-page hub that links every recording deck ("all the slides in one place").

Usage:  python3 build_hub.py project.json SLIDES_DIR hub.json OUT.html
SLIDES_DIR holds mNN/project/ deck sources (slide counts and note words are read from them).
hub.json:
  {"parts": [{"name": "Start here", "sub": "", "modules": [0]},
             {"name": "Part I", "sub": "Part title", "modules": [1, 2, 3]}],
   "decks": [{"title": "Orientation", "question": "The module's question?",
              "url": "https://claude.ai/artifact/XXXX"}, ...]}      # index = module number
Colors come from project.json "deck.colors" (dark, accent, accent_text) or "colors".
Publish OUT.html as its own Artifact (icon "slides"), and save a copy as SLIDES_DIR/index.html.
"""
import json
import re
import sys
from pathlib import Path

cfg = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
slides_dir, hub = Path(sys.argv[2]), json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
tpl = (Path(__file__).resolve().parent.parent / "assets" / "hub-template.html").read_text(encoding="utf-8")
WPM = 150

rows, total_slides, total_min = [], 0, 0.0
for i, d in enumerate(hub["decks"]):
    proj = slides_dir / f"m{i:02d}" / "project"
    order = json.loads((proj / "deck.json").read_text(encoding="utf-8"))["order"]
    words = 0
    for sid in order:
        m = re.search(r"<aside>(.*?)</aside>", (proj / "slides" / f"{sid}.html").read_text(encoding="utf-8"), re.S)
        words += len(m.group(1).split()) if m else 0
    mins = round(words / WPM, 1)
    total_slides, total_min = total_slides + len(order), total_min + mins
    deck_id = d["url"].rstrip("/").split("/")[-1]
    rows.append([d["title"], d["question"], len(order), mins, deck_id])

parts = [{"name": p["name"], "sub": p.get("sub", ""), "ids": p["modules"]} for p in hub["parts"]]
col = {**cfg.get("colors", {}), **cfg.get("deck", {}).get("colors", {})}
h, m = divmod(round(total_min), 60)
brand = cfg["title"]
rep = {
    "__BRAND__": brand, "__COUNT__": str(len(rows)), "__SLIDES__": str(total_slides),
    "__TOTAL__": f"{h}h {m:02d}m" if h else f"{m}m", "__AVG__": str(round(total_min / len(rows))),
    "__PARTS__": json.dumps(parts, ensure_ascii=False), "__DECKS__": json.dumps(rows, ensure_ascii=False),
    "__KEY__": re.sub(r"[^a-z0-9]+", "-", brand.lower()).strip("-") + "-recorded",
    "__DARK__": col.get("dark", col.get("primary", "#14213D")), "__ACCENT_TEXT__": col.get("accent_text", "#B45309"),
    "__ACCENT__": col.get("accent", "#FCA311"),
}
for k, v in rep.items():
    tpl = tpl.replace(k, v)
Path(sys.argv[4]).write_text(tpl, encoding="utf-8")
print(f"wrote {sys.argv[4]}: {len(rows)} decks, {total_slides} slides, {rep['__TOTAL__']}")
