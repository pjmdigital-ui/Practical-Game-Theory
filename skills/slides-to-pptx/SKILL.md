---
name: slides-to-pptx
description: Export claude.ai Slides decks (the project/deck.json + project/slides/*.html format) to downloadable PowerPoint files with the speaker notes intact, one .pptx per deck plus a zip of all of them. Use when the user asks for "the PowerPoint", a .pptx to download, their decks as PowerPoint, or wants to record or present outside the Slides app. Pairs with book-to-course.
---

# Slides decks → PowerPoint

Each slide becomes a full-bleed 16:9 picture rendered from the deck's own HTML, so it looks exactly like the deck. The talk track goes into PowerPoint's speaker notes, so presenter view works. Slide text is not editable in PowerPoint. Say so, and point the user to the Slides app's own download if they need to edit text.

## Steps

1. **Use the live version.** If the decks may have been edited in the app since the last sync, re-read them first (Artifact `read` with `paths` into the local deck folders). Otherwise use the repo copies (e.g. `course/slides/mNN/`).
2. **Render** every slide at 1920x1080 (needs Playwright with Chromium and network access to Google Fonts; about 30 seconds per deck):
   `node <skill>/scripts/render.js SLIDES_ROOT <scratch>/img [m00 m01 …]`
3. **Spot-check** a contact sheet of one or two decks (PIL grid of the JPEGs). Look for text running past the bottom, into the footer, or fonts that failed to load.
4. **Build** the files:
   `python3 <skill>/scripts/build_pptx.py SLIDES_ROOT <scratch>/img <scratch>/out --author "Author Name" --prefix Brand`
5. **Validate** one file with the pptx skill's `validate.py`, and read its notes back with `slide_text.py`.
6. **Zip** the folder and send the zip plus the deck the user is looking at with SendUserFile (`display: attach`). Keep the outputs in the scratchpad. They are large and don't belong in the repo.

## Gotchas

- `render.js` adds a small base stylesheet (section size, margin reset, table rules, hidden `<aside>`). That approximates the Slides viewer. If a slide uses a new element kind, check its render.
- About 5–6 MB per 50-slide deck at JPEG quality 88. 13 decks zip to about 75 MB.
- Rendering all slides takes several minutes. Use a long command timeout.
