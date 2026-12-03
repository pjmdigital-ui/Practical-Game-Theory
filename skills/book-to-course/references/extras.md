# Stage 4: Extras and bonuses

After the course and decks, the author will ask for "the additional deliverables". That means three things:

1. **The book itself** (Stage 1 output: PDF and DOCX). Just hand it over.
2. **The Worksheet Pack**: every module's tool on its own pages, ready to print. Built from the course modules. No new writing.
3. **Three bonuses**: new, standalone products that sell the course. Each one PDF plus an editable DOCX.

Build with:

```
python3 <skill>/scripts/build_extras.py project.json course [reference.docx]
```

Add a `"bonuses"` list to `project.json` first: `[{"file": "bonus-1-x.md", "title": "Bonus Title"}, …]`. Optional `"stem"` overrides the output file name. Outputs land in `course/extras/`. Add an "Extras and bonuses" table to `course/README.md`.

## Choosing the bonuses (author's correction)

**Don't default to a cheat sheet, a diagnosis matrix or a prep checklist.** The author rejected those as "the same matrix checklist stuff". They repeat the course in a new layout and add little.

Instead, propose 5–6 fresh concepts with a one-line pitch each and let the author pick three (AskUserQuestion, multi-select). A good bonus does something the course doesn't:

| Concept type | What it does | Example that was chosen |
|---|---|---|
| Teardowns | Walk through real-feeling conversations line by line, naming the move and the better reply | 9 conversation teardowns |
| Practice partner | Ready-to-paste role-play prompts for an AI chat assistant to play the other side with hidden motives, plus a debrief prompt | Master prompt + 18 scenarios |
| Field playbooks | Domain-specific guides (work, relationships, negotiation…) mapping the course's ideas to the 5 situations that come up most | 3 playbooks × 5 situations |
| Others worth offering | Scripts library, decision journal, 30-day challenge, case-study casebook, "what would you do" quiz deck | |

Rules:
- Use only the book's ideas and examples, with the same never-invent rule as the course. Scenarios may be new situations, but no invented studies, stats or quotes.
- **Never name AI tools or vendors in client-facing text.** Say "an AI chat assistant", not a product name.
- Same voice and comma rules as everything else.
- Move rejected or superseded bonuses to `course/bonuses/archive/`. Don't delete them.
- Fan out one subagent per bonus, each with its own file and a shared brief (voice rules, format conventions below, the course README and one finished module as reference).

## Markdown conventions the builder understands

| Write | Renders as |
|---|---|
| A paragraph that is only `______________________________` (30 underscores) | A full-width ruled writing line |
| The same blank inside a sentence | A short inline writing line |
| `- [ ] item` | A printable checkbox |
| A 2-column table | Label/value table: narrow label column, kept on one page |
| A table whose first header is `Who` | Dialogue table: narrow speaker column |
| A fenced code block | A shaded prompt box that never splits across pages (use it for copy-paste prompts) |
| `::: {.pagebreak}` / `:::` | A page break (removed in DOCX) |
| `::: {.box}` … `:::` | A highlighted callout |
| `#### Heading` | Small accent-colored label |

Module tools for the Worksheet Pack must sit under `## The tool: Name` in each module file, with `> **The question:** …` near the top.

## Gotchas (all fixed in the script; know why)

- WeasyPrint ignores `<ol start="N">`, so numbered lists that resume after a break show "1." every time. The script converts `start` to a CSS counter reset.
- Running heads that use `string-set: content()` pick up the "Module N" label span too. Tool headings use `data-title` + `attr()`.
- Pandoc's `<input type=checkbox>` renders on its own line. The script swaps in an inline `.cb` span.
- Check every PDF as PNGs (`pdftoppm -r 50`) before handing over: look for wide label columns, split tables and list numbering.
