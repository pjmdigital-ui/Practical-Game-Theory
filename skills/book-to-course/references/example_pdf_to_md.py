"""EXAMPLE (adapt per book): convert a designed book PDF to build_book.py Markdown
using font sizes. This mapping fit one Montserrat-styled book; print your PDF's
(font, size) counts first and change SKIP_PAGES and the size checks to match.
Usage: python3 example_pdf_to_md.py SOURCE.pdf OUT.md
"""
import re, sys
import pymupdf

SKIP_PAGES = 7          # title, copyright, table of contents
FOOTER_MAX_SIZE = 8     # running footer and page numbers

doc = pymupdf.open(sys.argv[1])
items = []  # (font, size, text, gap_above, page)
for pno in range(SKIP_PAGES, doc.page_count):
    prev_bottom = None
    for block in doc[pno].get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            spans = [s for s in line["spans"] if s["text"].strip()]
            if not spans:
                continue
            font, size = spans[0]["font"], round(spans[0]["size"])
            if size <= FOOTER_MAX_SIZE:
                continue
            text = "".join(
                f"**{s['text'].strip()}** " if "Bold" in s["font"] and size == 11 and len(spans) > 1 else s["text"]
                for s in spans)
            gap = None if prev_bottom is None else line["bbox"][1] - prev_bottom
            prev_bottom = line["bbox"][3]
            items.append((font, size, text.rstrip(), gap, pno))

out, para, pending_label, i = [], [], None, 0
def flush():
    if para:
        out.append(re.sub(r"\s+", " ", " ".join(para)).strip()); para.clear()
def gather(i, font, size, pno):
    parts, j = [items[i][2]], i + 1
    while j < len(items) and items[j][:2] == (font, size) and items[j][4] == pno and (items[j][3] or 0) < 12:
        parts.append(items[j][2]); j += 1
    return " ".join(p.strip() for p in parts), j

while i < len(items):
    font, size, text, gap, pno = items[i]
    bold, s = "Bold" in font, text.strip()
    if bold and size == 34:                                   # Part / Introduction / Conclusion opener
        flush(); h, i = gather(i, font, size, pno)
        m = re.match(r"PART (\w+): (\w) — (.*)", h)
        if h.upper().startswith("INTRODUCTION"):
            out.append("# Introduction — " + h.split(":", 1)[1].strip() + " {.chapter}")
        elif m:
            out.append(f"# Part {m.group(1).title()} — {m.group(2)}: {m.group(3).title()} {{.part}}")
        elif h.upper().startswith("CONCLUSION"):
            out.append("# Conclusion {.chapter}")
        continue
    if "Italic" in font and size == 15:                       # Part tagline / conclusion subtitle
        flush(); h, i = gather(i, font, size, pno)
        if out and out[-1].startswith("# Conclusion"):
            out[-1] = f"# Conclusion — {h} {{.chapter}}"
        else:
            out.append(f"*{h}*")
        continue
    if size == 12 and not bold and re.match(r"Chapter \d+$", s):
        flush(); pending_label = s; i += 1; continue
    if bold and size == 24:                                   # chapter title (after label) or big section
        flush(); h, i = gather(i, font, size, pno)
        if pending_label:
            title, _, sub = h.partition(" — ")
            out.append(f"# {pending_label} — {title}" + (f": {sub}" if sub else "") + " {.chapter}")
            pending_label = None
        else:
            out.append(f"## {h}")
        continue
    if bold and size == 15:
        flush(); h, i = gather(i, font, size, pno); out.append(f"## {h}"); continue
    if bold and size in (11, 12) and not s.startswith("**"):
        flush(); out.append(f"**{s}**"); i += 1; continue
    continues = gap is None and para and not re.search(r'[.!?:"”)]\s*$', para[-1])
    if ((not continues) and (gap is None or gap > 6)) or s.startswith("•"):
        flush()
    para.append("- " + s.lstrip("• ").strip() if s.startswith("•") else s); i += 1
flush()
md = "\n\n".join(out)
md = re.sub(r"(\n- [^\n]+)\n\n(?=- )", r"\1\n", md)
md = re.sub(r"(\n- [^\n]+)\n\n(?=- )", r"\1\n", md)
front = '---\ntitle: "TITLE"\nsubtitle: "SUBTITLE"\nauthor: "AUTHOR"\nlang: en-US\n---\n\n'
open(sys.argv[2], "w", encoding="utf-8").write(front + md + "\n")
