# Recording decks straight from a book (no course step)

Use this route when the author wants one recording deck per book chapter and no course guide or workbook. It reuses every rule in `slides.md`. Only the deck plan and the fan-out brief differ.

## Setup

1. **Find the full manuscript.** Ask where it is. Check the repo, then Google Drive. A Google Doc copy can stop partway: compare its chapter list with the table of contents before you trust it. A PDF of the book is often the only complete copy (see `source-import.md`).
2. **Split it into one text file per chapter** (`chapters/chNN.txt`, plus `00-introduction.txt` and `NN-conclusion.txt`). Put a Part opener at the start of the chapter that follows it.
3. **Brand.** If the product already has a sales page or book design, take the palette and fonts from it (count the hex colors in the sales page HTML; the book's own heading font is a good heading face). Check that `accent_text` is readable on the light background; darken it if not.
4. **Build Chapter 1 yourself, publish it and get the author's approval** before fanning out.

## Deck plan for one chapter

- `cover`: eyebrow `Brand · Part N: Part name · Chapter N`, h1 = short chapter title, sub-line = the chapter subtitle. Footer = author name.
- `why`, `objectives` (5–6 one-line objectives).
- If the chapter opens a Part, an `l1-part` slide after the first divider.
- 3–4 lessons built from the chapter's own sections, in book order. Each: divider, 3–6 teaching slides, 1–2 example slides (only examples the chapter actually contains; if none, use another slide kind), a takeaway.
- Drills become 1–2 slides each (purpose, setup, steps, progression). "The neuroscience" sections become a statement or process slide stating only what the book says.
- Closing: an optional perception/summary from→to slide, `terms` (≤7 rows), `tool` (a practice-plan table built from the chapter's drills), `practice` + `practice-answer` (a self-audit grounded in the chapter, e.g. "record yourself and listen for…"), `mistakes` (+ `mistakes-2`, two cards each with "The fix:"), `field` (this week's practice), `carry` (≤ ~32 characters so it fits 120px in two lines).
- Size by chapter length: ≥1,900 words → 38–46 slides; 1,300–1,900 → 32–40; under 1,300 → 26–34.
- Footer: `Brand · Chapter N — Short title`. Closing: `Brand · Next: Chapter N+1 — Short title`. Last chapter: `Brand · Book complete`. Fold a short conclusion into the last chapter's deck as a final lesson.
- If two chapters share a title, give each a distinct subtitle (e.g. "The Fundamentals" / "Advanced Timing and Status") in the book, deck titles, covers, footers and the "Next:" footers that point to them.

## Fan-out brief

Write one brief file and give each subagent 2–3 decks. The brief must include:
- the paths of `slides.md`, the approved Chapter 1 deck (in the reference palette) and the chapter text files;
- the deck plan above, a table of short titles and Parts, and the footer rules;
- the accuracy rule (book examples, numbers and names only; research stated exactly as the book states it, with the book's own caveat and nothing more);
- the writing and notes-length rules from `slides.md`;
- "write each slide yourself; no generator scripts; do not publish; do not run git";
- the checks to run (`check_deck.py`, `fitcheck.js`) and a final report that lists any place the chapter text was thin, garbled, contradictory or cited research loosely.

Collect those "places to check" from every report. They become the list of book corrections to offer the author (`source-import.md`, step 4).
