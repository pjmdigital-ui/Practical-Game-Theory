#!/usr/bin/env python3
"""Pack rendered slide images into one .pptx per deck, with speaker notes.

Usage:  python3 build_pptx.py SLIDES_ROOT IMG_DIR OUT_DIR [--author "Name"] [--prefix Brand]
SLIDES_ROOT holds mNN/project/{deck.json,slides/*.html}; IMG_DIR holds mNN/NNN-<id>.jpg from render.js.
Each slide = one full-bleed 16:9 picture (alt text = the slide heading) + notes from its <aside>.
"""
import glob, html, json, os, re, sys
from pptx import Presentation
from pptx.util import Inches
a = sys.argv
root, img, out = a[1:4]
author = a[a.index("--author") + 1] if "--author" in a else ""
prefix = a[a.index("--prefix") + 1] if "--prefix" in a else ""
os.makedirs(out, exist_ok=True)
strip = lambda s: html.unescape(re.sub(r"<[^>]+>", " ", s)).split()
for d in sorted(glob.glob(os.path.join(root, "m[0-9][0-9]"))):
    m, proj = os.path.basename(d), os.path.join(d, "project")
    deck = json.load(open(os.path.join(proj, "deck.json"), encoding="utf-8"))
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    prs.core_properties.title, prs.core_properties.author = deck["title"], author
    for i, sid in enumerate(deck["order"], 1):
        s = prs.slides.add_slide(prs.slide_layouts[6])
        pic = s.shapes.add_picture(os.path.join(img, m, f"{i:03d}-{sid}.jpg"), 0, 0, prs.slide_width, prs.slide_height)
        t = open(os.path.join(proj, "slides", sid + ".html"), encoding="utf-8").read()
        n = re.search(r"<aside>(.*?)</aside>", t, re.S)
        if n:
            s.notes_slide.notes_text_frame.text = " ".join(strip(n.group(1)))
        h = re.search(r"<h[12][^>]*>(.*?)</h[12]>", t, re.S)
        pic.name = f"Slide {i}"
        pic._element.nvPicPr.cNvPr.set("descr", " ".join(strip(h.group(1))) if h else sid)
    title = deck["title"].split(": ", 1)[-1]
    fn = os.path.join(out, "-".join(x for x in (prefix, f"Module-{int(m[1:]):02d}", re.sub(r"[^A-Za-z0-9]+", "-", title).strip("-")) if x) + ".pptx")
    prs.save(fn)
    print(os.path.basename(fn), len(deck["order"]), "slides")
