"""Combine Slides decks into one script document (slide text + speaker notes).
Usage: python3 -I decks_to_doc.py LIVE_DIR OUT.docx "Doc title" "Subtitle line" """
import json, re, sys
from pathlib import Path
from bs4 import BeautifulSoup
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_BREAK

live, out, title, subtitle = Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
doc = Document()
st = doc.styles["Normal"]; st.font.name = "Georgia"; st.font.size = Pt(11)
doc.add_heading(title, 0)
doc.add_paragraph(subtitle)

def clean(s): return re.sub(r"\s+", " ", s).strip()

def screen_lines(sec):
    lines = []
    for el in sec.find_all(["h1", "h2", "h3", "p", "li", "tr"]):
        if el.find_parent("aside") or el.name == "aside":
            continue
        style = el.get("style", "")
        if "position:absolute" in style and "bottom:64px" in style:   # footer
            continue
        if el.name in ("p", "h3") and el.find_parent(["li", "td", "th"]):
            continue
        if el.name == "tr":
            cells = [clean(c.get_text(" ")) for c in el.find_all(["td", "th"])]
            if any(cells): lines.append(("row", " | ".join(cells)))
            continue
        # card container: h3 followed by p inside same div -> join
        if el.name == "p" and el.find_previous_sibling("h3") is not None and el.parent.name == "div" and len(el.parent.find_all(["h3", "p"], recursive=False)) == 2:
            continue
        if el.name == "h3" and el.parent.name == "div":
            sib = el.find_next_sibling("p")
            t = clean(el.get_text(" ")) + (": " + clean(sib.get_text(" ")) if sib else "")
            lines.append(("item", t)); continue
        t = clean(el.get_text(" "))
        if t:
            lines.append((el.name, t))
    return lines

decks = sorted(p for p in live.iterdir() if (p / "project" / "deck.json").exists())
total = 0
for i, d in enumerate(decks):
    deck = json.loads((d / "project" / "deck.json").read_text())
    if i:
        doc.paragraphs[-1].add_run().add_break(WD_BREAK.PAGE)
    name = deck["title"].split("—", 1)[-1].strip() if "—" in deck["title"] else deck["title"]
    doc.add_heading(name, 1)
    words = 0
    for n, sid in enumerate(deck["order"], 1):
        f = d / "project" / "slides" / f"{sid}.html"
        sec = BeautifulSoup(f.read_text(), "html.parser").find("section")
        aside = sec.find("aside")
        notes = clean(aside.get_text(" ")) if aside else ""
        words += len(notes.split())
        lines = screen_lines(sec)
        head = next((t for k, t in lines if k in ("h1", "h2")), lines[0][1] if lines else sid)
        doc.add_heading(f"Slide {n}: {head}", 3)
        for k, t in lines:
            if t == head and k in ("h1", "h2"):
                continue
            p = doc.add_paragraph(t, style="List Bullet")
        p = doc.add_paragraph()
        r = p.add_run("Speaker notes: "); r.bold = True
        p.add_run(notes)
    total += words
    doc.add_paragraph().add_run(f"About {round(words/150)} minutes to record ({len(deck['order'])} slides).").italic = True
doc.save(out)
print(f"{len(decks)} decks, {total} note words, ~{round(total/150)} min")
