# Subagent brief template (one per deck)

Fill the braces. Give each subagent its own folder. Never let two agents share one.

---

You are trimming the speaker notes of one recording deck. Work only in `{WORK_ROOT}/{deck}/`.

- `orig/project/` is the live deck as I just read it. Do not touch it.
- `work/project/` is your copy. Edit only the text inside each slide's `<aside>…</aside>`.

**Goal:** total note words of about {TARGET_WORDS} (≈ {MINUTES} min at 150 wpm). Never go over a slide's target. Don't pad a short note.

**Targets by slide**
| Slide | Words |
|---|---|
| Teaching, example, drill, research, terms, tool, practice, mistakes | 90–140 |
| Objectives | 50–80 |
| Lesson dividers (`l1`, `l2`…) and takeaways (`*-take`, or eyebrow "Takeaway") | 1–2 sentences, 40 max |
| Cover and closing (`cover`, `carry`, `thanks`) | 40–70 |
| This week's practice (`field`) | 70–110 |

**How to cut.** Condense the existing note. Keep, in this order:
1. The point.
2. The single most useful piece of context or the book's example.
3. One question for the viewer OR the common misunderstanding. Not both.
4. A short lead-in to the next slide.

**Add nothing new.** No new facts, numbers, studies, names, analogies or quotes. Every fact must already be in the current note. Merging two existing sentences into one is fine.

**Voice.** First person, warm, direct. Short sentences. At most one comma per sentence. No em dashes. Plain text only.

**Method.** A small Python script that rewrites only the `<aside>` contents is fine (it is safer than hand-editing 50 files). Then run:

    python3 {SKILL}/scripts/check_notes.py {WORK_ROOT}/{deck}/orig {WORK_ROOT}/{deck}/work

Fix everything under FAIL. Repeat until it prints OK.

**Do not** publish, use the Artifact tool or touch any other folder.

**Report back:** the checker's summary line, plus any judgment call (a caveat you dropped, an answer you shortened, a line you rebuilt from the slide's own text).
