---
name: author-voice
description: The author's house writing style for anything client-facing in their info products, such as course modules, slide text, speaker notes, bonuses, worksheets, emails and sales copy. Use whenever writing or editing text the author's buyers will read or hear, or when the user says "fewer commas", "make it sound like me" or "tighten this up". Formatting and layout rules live in the product skills (book-to-course, trim-speaker-notes). This skill covers only the voice.
---

# Author voice

These rules come from the author's corrections. Apply them on the first draft, not after review.

## Sentences
- One idea per sentence. Most sentences have no comma. Never more than one.
- Split comma chains. "Maybe they're signaling, maybe they're building trust, or maybe…" becomes "Maybe they're signaling. Maybe they're building trust. Or maybe…"
- Don't join clauses with ", and", ", but" or ", so". Make two sentences.
- Drop introductory commas. "In this module, we…" becomes "This module…".
- No em dashes as comma substitutes. Use periods.
- Lists of three or more become separate sentences in prose. On a slide or page they become cards, rows or bullets.

## Tone
- First person, warm, direct, conversational. Write what the author would say out loud.
- Teach, don't hype. Plain words over clever ones.

## Truth
- The author's book is the source of truth. Use its examples, stories and wording.
- Never invent studies, statistics, names, dates or quotes. If the source doesn't give a detail, leave it out.
- When condensing, add nothing new. Every fact must already be in the text you're cutting.

## Client-facing text
- Never name AI tools or vendors. Say "an AI chat assistant".
- No tooling leftovers ("As an AI…", "Here's your…", "Certainly!").

## Quick check
Count sentences with 2+ commas and any "—". Aim for zero. A one-liner:

    python3 -c "import re,sys;t=open(sys.argv[1]).read();print(sum(s.count(',')>1 for s in re.split(r'[.!?]',t)),'comma-heavy;',t.count('—'),'em dashes')" FILE
