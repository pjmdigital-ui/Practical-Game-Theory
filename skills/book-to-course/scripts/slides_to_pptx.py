"""Combine rendered slide images and speaker notes into one PowerPoint.
Usage: python3 -I slides_to_pptx.py DECKS_DIR IMAGES_DIR OUT.pptx
DECKS_DIR holds chNN/project/{deck.json,slides/*.html}; IMAGES_DIR holds chNN/NNN.jpg from render_slides.js.
Each slide becomes a full-bleed image with its <aside> notes in the speaker notes (text on the slide is not editable).
"""
import json, re, sys
from pathlib import Path
from bs4 import BeautifulSoup
from pptx import Presentation
from pptx.util import Inches

decks, images, out = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
count = 0
for d in sorted(p for p in decks.iterdir() if (p / "project/deck.json").exists()):
    deck = json.loads((d / "project/deck.json").read_text())
    for i, sid in enumerate(deck["order"], 1):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        slide.shapes.add_picture(str(images / d.name / f"{i:03d}.jpg"), 0, 0, prs.slide_width, prs.slide_height)
        aside = BeautifulSoup((d / "project/slides" / f"{sid}.html").read_text(), "html.parser").find("aside")
        slide.notes_slide.notes_text_frame.text = re.sub(r"\s+", " ", aside.get_text(" ")).strip() if aside else ""
        count += 1
prs.save(out)
print(f"{count} slides -> {out}")
