# Importing a finished book and correcting it

Use this when the book already exists as a PDF (often designed in another tool) and the author wants slides, or asks you to "correct the book".

## 1. Get the complete text

- A Google Doc made from a PDF can be cut off; the Drive text reader can also truncate. Compare the chapter list with the table of contents.
- Download the PDF itself (`download_file_content`, base64 → file) and extract it.
- For slides only, `pdftotext` plain text split per chapter is enough. Note: Python's `str.splitlines()` also splits on form feeds, so line numbers from `grep` won't match. Use `split("\n")` after removing `\f`, and never drop a whole line just because it starts with `\f` (that loses the first line of every page).

## 2. Convert to manuscript Markdown (for a rebuilt book)

`references/example_pdf_to_md.py` converts using PyMuPDF font sizes. Map the book's styles first: print `(font, size)` counts and a few pages of `font size | text`. Typical mapping: big bold = Part, small "Chapter N" + large bold = chapter title, medium bold = section, standalone bold body line = section in later chapters, bold "Label:" = keep inline, tiny = running footer (drop). Join lines into paragraphs by vertical gap, and continue a paragraph across a page break when the previous line didn't end a sentence. Adapt the sizes to the book; it's an example, not a general tool.

Then write a small cleaning script (`references/example_clean_manuscript.py` is the model): normalize headings to the `book.md` conventions and delete editorial leftovers ("End of Part …", "Coming next: …", stray bylines). Report every removal.

## 3. Collect what needs correcting

Sources: the subagents' "places to check" (`chapter-decks.md`) plus your own pass. Look for:
- chapters that contradict each other (names, timings, number of types);
- wrong cross-references ("covered in Chapter 9" when it's Chapter 1; "the previous chapter" pointing at the wrong one);
- instructions that say the opposite of what they mean;
- inconsistent figures for the same thing;
- a parallel example whose emphasis was lost (italics dropped in the PDF);
- research claims: misattributed studies, findings that failed to replicate, statistics quoted as a universal rule. Verify with a web search before changing them, and keep the fix proportionate (state what the research found, add the caveat, keep the author's point).

Leave uncited claims as written unless you have sources; list them for the author instead.

## 4. Apply corrections

Put each correction in a script as an exact (old, new) pair that must match exactly once (`scripts/corrections_template.py`). This keeps the edits reviewable and re-runnable from the cleaned text. Keep the author's voice; change only what's wrong. Rebuild with `build_book.py`. If the original copyright page has its own wording (publisher, support email), patch a local copy of the build script to use it rather than the default text.

Then carry the corrections into any decks (`revise-decks.md`).

## 5. Report

List every correction in plain language, grouped by chapter, plus what you deliberately left alone and why. Send the PDF and DOCX. If the author asks for the manuscript as Markdown, send `manuscript.md` and explain the `{.chapter}`/`{.part}` markers and the title block.
