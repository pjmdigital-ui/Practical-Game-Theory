---
name: book-to-course
description: Turn a book manuscript into a full info product. Polish or correct it into a professional PDF and Word book with a table of contents and page numbers, build a video course from it (module guides, a course guide PDF and a student workbook), and make recording slide decks with speaker notes in the claude.ai Slides format, either per course module or straight from each book chapter. Also covers revising published decks (shortening speaker notes to a target recording time, carrying book corrections into slides, renaming chapters). Use this whenever the user wants to format, polish or fact-check a book they wrote, turn a book into a course or slides, make course modules or a workbook, create or fix slides they record from, or shorten deck notes, even if they only ask for one stage or say "do what we did with my last book".
---

# Book → Course → Recording Slides

This process has turned a raw manuscript into a ~400-page book, a 13-module course and 13 recording decks, and a finished 180-page book into 23 chapter decks (886 slides). It runs in stages. Each stands on its own, so start wherever the user is:

| Stage | Input | Output | Read |
|---|---|---|---|
| 1. Polish the book | raw manuscript (.md, .docx, pasted text) | `book/manuscript.md`, `<slug>.pdf`, `<slug>.docx` | `references/book.md` |
| 2. Build the course | clean manuscript | `course/modules/module-NN-*.md`, Course Guide PDF, Student Workbook PDF | `references/course.md`, `references/module-template.md` |
| 3. Recording slides | module files + book | one Slides deck per module, with speaker notes | `references/slides.md`, `assets/reference-deck/` |
| 3b. Slides straight from a book | finished book (often a PDF) | one deck per chapter | `references/chapter-decks.md` + `slides.md` |
| Import / correct a book | designed PDF, contradictions, shaky research | corrected manuscript, PDF, DOCX | `references/source-import.md` |
| Revise live decks | published decks | shorter notes, corrections, renames | `references/revise-decks.md` |

Read the reference file for a stage before starting it. They hold the conventions the scripts expect and the author's standing feedback.

## Principles

- **Polish, don't rewrite.** The author wrote this book and wants it to look finished, not to sound like someone else. Remove only what an editor would remove without asking (duplicate titles, chat leftovers, superseded drafts). Report every removal.
- **The book is the source of truth.** Course and slides use the book's examples, wording and stories. Never invent studies, statistics, names, dates or quotes.
- **Write the way the author talks.** First person, warm and direct. Short sentences with few commas. Each slide has enough on it to teach from.
- **Notes sized for recording.** Teaching slides get 90–140 words of notes (about a minute), so a deck records in 25–30 minutes. Earlier 180–350 word notes made decks take an hour, which the author rejected. Full table in `slides.md` §5.
- **Correct, don't silently propagate.** When the source contradicts itself or misstates research, list it for the author and offer fixes (`source-import.md`). Never fix it only in the slides.
- **Show one before making many.** Build Module 0 (or one chapter's worth) first, get the author's reaction, then fan out the rest with subagents in parallel.

## Setup

Create a `project.json` at the project root. All scripts read it:

```json
{
  "title": "Product Name",
  "subtitle": "The Subtitle",
  "author": "Author Name",
  "year": 2026,
  "slug": "Product-Name",
  "colors": {"primary": "#14213D", "accent": "#FCA311"},
  "deck": {"colors": {"dark": "#14213D", "accent": "#FCA311"},
           "heading_font": "Inter", "body_font": "Source Serif 4"}
}
```

If there's no product name or brand yet, ask. Naming may take a few rounds. Offer options with the reasoning behind each, and don't build anything with a placeholder name the user hasn't accepted.

Tools: `pandoc`, `pip install weasyprint python-docx`, and optionally LibreOffice (`soffice`) to pre-fill the Word TOC. Keep the user's original files untouched in `source/`.

## Scripts

| Script | Use |
|---|---|
| `scripts/build_book.py project.json book/manuscript.md book` | Book PDF (6x9, TOC, running heads, footnotes) and DOCX |
| `scripts/build_course.py project.json course/modules course` | Course Guide and Student Workbook PDFs |
| `scripts/check_deck.py DECK_DIR [--files]` | Validate a deck; `--files` prints the publish `files` map |
| `scripts/rebrand_deck.py DECK_DIR project.json` | Swap the reference palette and fonts for the product's |
| `NODE_PATH=$(npm root -g) node scripts/fitcheck.js DECK_DIR [SHOT_DIR]` | Render each slide; report text that overflows into the footer or off the edge |
| `scripts/corrections_template.py` | Copy and fill: reviewed (old, new) book corrections that must each match once |
| `python3 -I scripts/decks_to_doc.py DECKS_DIR OUT.docx "Title" "Subtitle"` | Combine downloaded decks (`chNN/project/...`) into one recording script: each slide's on-screen text, then its speaker notes, plus minutes per deck. Upload the .docx to Google Drive to get a Google Doc. |
| `node scripts/render_slides.js` + `python3 -I scripts/slides_to_pptx.py` | Render every slide and combine them into one designed PowerPoint with speaker notes (see `revise-decks.md`) |
| `scripts/make_reference_docx.py`, `scripts/update_docx_toc.py` | Used by build_book.py |

`references/example_clean_manuscript.py` (cleaning) and `references/example_pdf_to_md.py` (designed PDF → Markdown by font size) are examples to adapt, not general tools.

## Suggested layout

```
source/                 originals, untouched
book/manuscript.md      clean canonical text
book/<slug>.pdf/.docx
book/archive/           removed drafts, kept for reference
course/README.md        course map
course/modules/         module-00-orientation.md …
course/<slug>-Course-Guide.pdf, <slug>-Student-Workbook.pdf
course/slides/mNN/      deck sources + README with deck links
tools/                  the cleaning script for this book
```

Commit as each stage lands, but keep a paid book's full text and notes out of public repositories: ask where to save them (a private repo). At the end, give the user the book, the PDFs, a table of deck links grouped the way they'll use them, and one line on how to present (open a deck, press Present, and Esc exits the show). If they will run the decks as a weekly program, the `course-community-program` skill picks up from here.
