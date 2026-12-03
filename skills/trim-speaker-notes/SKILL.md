---
name: trim-speaker-notes
description: Shorten the speaker notes of one or more claude.ai Slides decks so each records in a target time (e.g. 25–30 minutes), without changing anything visible on the slides. Use whenever the user says their decks take too long to record, asks to cut, condense or tighten speaker notes or talk tracks, gives a recording-time target for existing decks, or pastes deck links with "make these shorter". Not for building new decks (that's book-to-course).
---

# Trim speaker notes to a recording time

Cuts the talk track in each slide's `<aside>` down to word targets, keeps the author's voice, and publishes back to the same deck links. Nothing visible changes. No slides are added, removed or reordered.

## The rules (the author's, verbatim in spirit)

**Time math.** Recording time = total note words ÷ 150 words per minute. A 25–30 min deck is about 3,750–4,500 words. A ~50-slide deck lands near 4,300 with the targets below.

**Word targets per slide. Never go over. Never pad.**

| Slide | Target |
|---|---|
| Teaching, example, drill, research, terms, tool, practice, mistakes | 90–140 words |
| Objectives | 50–80 |
| Lesson dividers and takeaways | 1–2 sentences, 40 words max |
| Cover and closing | 40–70 |
| "This week's practice" / field assignment | 70–110 |

**How to cut.** Condense the existing note. Keep, in this order:
1. The point.
2. The single most useful piece of context, or the book's example.
3. One question for the viewer OR the common misunderstanding. Not both.
4. A short lead-in to the next slide.

**Add nothing new.** No new facts, numbers, studies, names, analogies or quotes. Every fact must already be in the current note.

**Voice.** First person, warm, direct. Short sentences. At most one comma per sentence. No em dashes as comma substitutes. Plain text only.

If the user gives a different time range or targets, use theirs and scale the table.

## Process

1. **Read the live deck first.** The author may have edited it in the app. For each deck URL: `Artifact action:"list" scope:"files" url:<deck>` then `Artifact action:"read" url:<deck> paths:[project/deck.json, project/slides/…] out_dir:<work>/<deck>/orig`. Never start from a repo copy alone.
2. **Copy** `orig` → `work` for each deck. One folder per deck.
3. **Edit notes only.** For more than two decks, fan out one subagent per deck (in parallel, background) using `references/brief.md`. A script that rewrites only `<aside>` contents is fine and safer than hand edits.
4. **Check every deck yourself**, even if a subagent says it passed:
   `python3 <skill>/scripts/check_notes.py <work>/<deck>/orig <work>/<deck>/work`
   It fails on any change outside the notes, order changes, over-target notes, takeaways over 2 sentences, 2+ comma sentences and em dashes. It prints words before → after and minutes.
5. **Publish to the same URL.** `Artifact publish` with `url:<deck>`, `root:<work>/<deck>/work`, `file_path:<work>/<deck>/work/project/deck.json`, and a `files` map of only the changed slides (`project/slides/<id>.html`). Never create a new deck. Links must stay the same.
6. **Read back** 2–3 slides from the live deck and confirm the new note is there and the markup matches.
7. **Sync the repo copy** of each deck if the project keeps one (e.g. `course/slides/mNN/`), then `git diff` should show `<aside>` changes only. Commit.
8. **Report** a table, then any judgment calls:

| Deck | Note words before → after | Est. recording time |
|---|---|---|
| Module 0 | 9,663 → 4,320 | 28.8 min |

Judgment calls worth reporting: caveats you dropped (e.g. research limits), model answers you shortened, a line rebuilt from the slide's own text because the note had nothing usable.

## Gotchas

- Dividers and takeaways are often already under 40 words but run 3–4 sentences. Merge to 2.
- Teaching notes naturally settle at 90–105 words when you keep only the four parts. That's fine. Don't stretch toward 140.
- Artifact read paths include `project/` (`project/deck.json`, not `deck.json`). List files first if unsure.
- A session can watch only about 10 artifacts. With more decks, some won't be watched for later edits, so re-read before any future change.
- Detect takeaways by id (`*-take`) or a "Takeaway" eyebrow on the slide. Detect dividers by id `l1`, `l2`…. Adjust `kind()` in the checker if a deck uses other ids.
