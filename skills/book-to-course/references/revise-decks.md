# Revising published decks

Three revisions came up after decks were live: shortening the speaker notes, carrying book corrections into the slides, and renaming a chapter everywhere. All three follow the same safety rules.

## Safety rules (every revision)

1. **Start from the live deck.** The author edits slides in the app. Read every file you will change (`Artifact action:"read"`, `url`, `paths`, `out_dir`) and edit that copy, not an older local one.
2. **Change only what the revision needs.** For notes, only the text inside `<aside>`. Strip the asides from the before and after copies and diff them: nothing else may differ.
3. **Publish only the changed files**, in one call per deck, to the same URL. Don't send `deck.json` unless the title, order or sections changed.
4. **Read a few files back** from the live deck after publishing and compare them byte for byte.
5. **With subagents, give each its own working folder** (`<scratchpad>/work_chNN/`). Shared helper folders get overwritten by other agents and a script can silently apply nothing, or the wrong notes. Before publishing, each agent confirms every aside matches the note it wrote for that slide.
6. Re-run `check_deck.py` and, if anything visible changed, `fitcheck.js`.

## Shortening the speaker notes

Ask the target recording time first (offer 25–30 minutes as the default). Then apply the length table in `slides.md` §5:
- Condense the existing note. Keep the point, the most useful context or the book's example, one question OR misunderstanding, and a short transition.
- Cut repetition, re-reading the slide, extra rhetorical questions and duplicate examples.
- Add nothing new: no new facts, numbers, studies, names, analogies or quotes.
- Same voice and comma rules.
- After cuts, read each note once: fix dangling references ("that", "their power", "three examples" after one was cut).
- Report per deck: words before → after and minutes (words ÷ 150). Short decks may land under target; don't pad.

The slide count doesn't change. Tell the author so if they ask.

### Paste-ready prompt for another chat

```
I have slide decks (claude.ai Slides artifacts) that I record as video lessons. The speaker notes are too long: each deck takes close to an hour to record. Shorten ONLY the speaker notes so each deck takes about [25–30] minutes to record. Do not change anything visible on the slides, and do not add, remove or reorder slides.

Decks:
[paste deck links here, one per line]

Word targets per slide (speaker notes only):
- Teaching, example, drill, research, terms, tool, practice, mistakes slides: 90–140 words (about 1 minute spoken)
- Objectives slide: 50–80 words
- Lesson dividers and takeaway slides: 1–2 sentences, 40 words max
- Cover and closing slide: 40–70 words
- "This week's practice" slide: 70–110 words
- Never go over a target. Don't pad short decks to hit the time.

How to cut each note:
Condense the existing note. Keep, in this order:
1. The point, stated plainly
2. The single most useful piece of context or the book's example (keep the book's example if there is one)
3. One question for the viewer OR the common misunderstanding (not both)
4. A short lead-in to the next slide
Cut repetition, re-reading what's on the slide, extra rhetorical questions and duplicate examples.
Add nothing new: no new facts, numbers, studies, names, analogies or quotes. Every fact must already be in the current note.
Keep my voice: first person, warm, direct. Short sentences, at most one comma per sentence, no em dashes as comma substitutes. Plain text only.

Process for each deck:
1. Read the LIVE version of the deck first (I may have edited it in the app), including every slide file.
2. Change only the speaker-note text of each slide. Leave every other character of every slide unchanged.
3. Check that every note is within its word target, that nothing outside the notes changed, and that each note still matches its own slide.
4. Publish the changed slides back to the same deck link (same URL, don't create a new deck).
5. Read a few slides back from the live deck to confirm they published correctly.
6. If you use helpers or subagents, give each its own working folder so their files don't overwrite each other.

When done, give me a table: deck, total note words before → after, and estimated recording time (total words ÷ 150 words per minute). The links should stay the same.
```

## Carrying book corrections into the decks

1. Keep the corrections as a list of exact (old text, new text) pairs (`scripts/corrections_template.py`).
2. Grep every deck (slide text and notes) for the affected terms: names, numbers, chapter cross-references, renamed items, removed leftover lines. Other decks may repeat a corrected fact.
3. Edit only those slides, keep markup and ids, and republish per the safety rules.
4. If a correction renames something a section description mentions, update `deck.json` `sections` too.

## Renaming a chapter

Change it in the book heading, the deck `title` in `deck.json`, the cover sub-line, every footer of that deck, and the "Next: Chapter N — …" footer on the previous deck's closing slide. Then hand the author the updated schedule lines.

## Exporting every deck as one recording script

When the author wants all decks in one file (for example a Google Doc to record from):
1. Download the live decks, read-only: per deck, read `project/deck.json`, then every `project/slides/<id>.html` in `order`, into `<scratchpad>/live/chNN/`. Parallel helpers work well; each reports only slide counts.
2. Run `scripts/decks_to_doc.py` on that folder. Decks sort by folder name, so name them in teaching order.
3. Check the document has one heading per deck, one entry per slide, and sensible minutes per deck.
4. Upload the .docx with the Drive create tool (it converts to a Google Doc) and confirm the content arrived with a search for a phrase from a late deck.

## Exporting every deck as one designed slide file

When the author wants the actual designed slides in one file:
1. Download the live decks as above.
2. `NODE_PATH=$(npm root -g) node scripts/render_slides.js DECKS_DIR IMAGES_DIR` renders every slide to a 1920x1080 JPEG (fonts load from Google Fonts). Spot-check a few images against the live decks.
3. `python3 -I scripts/slides_to_pptx.py DECKS_DIR IMAGES_DIR OUT.pptx` builds one PowerPoint: each slide is a full-bleed image and keeps its speaker notes. Text on the slides isn't editable; the live decks stay the editable version.
4. A full course runs to tens of MB. Drive uploads from a session are capped at about 10 MB, so send the file to the author directly, or split it per chapter if they want it in Drive.
