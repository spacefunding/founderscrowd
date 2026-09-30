---
name: founderscrowd-linkedin-weekly
description: Use when asked for José Ruiz's weekly LinkedIn posts, "this week's LinkedIn content", "5 posts for next week", or LinkedIn trends for FoundersCrowd. Researches the week's trends in startup fundraising, private-market access, equity crowdfunding and fan/sports investing, picks the five strongest against José's positioning brief, drafts five accessible posts, lints them with the linkedin-content tools, and writes content/linkedin/<YYYY>-W<NN>.md.
---

# FoundersCrowd — José Ruiz weekly LinkedIn pack

Five posts a week for José Ruiz (CEO & Founder, FoundersCrowd). They should reach **founders
raising outside the top-tier VC circuit** and **everyday investors who want access to private
deals**, in language anyone can follow.

This skill sits on top of the installed LinkedIn plugin (`.claude/skills/linkedin-*`). Its rules
apply: nothing is posted automatically, no numbers are made up, and no Unicode pseudo-bold.

## Inputs to read first

1. `content/linkedin/positioning_brief.json`: objective, audience, pillars and exclusions. Every
   post maps to one pillar. If an idea fits no pillar, drop it.
2. The last 4 `content/linkedin/*-W*.md` files, so no story, stat or angle repeats.
3. `.claude/skills/linkedin-content/references/hook_and_fold_mechanics.md` and
   `accessibility_and_inclusion.md`.

## Weekly mix (matches the pillar shares)

| Slot | Pillar | Typical source |
|---|---|---|
| 2 posts | Raising capital without gatekeepers (40%) | VC/seed data (PitchBook, Crunchbase, Carta), Reg CF / Reg A+ market data |
| 1–2 posts | Private markets explained for everyday investors (30%) | SEC / FINRA / FCA / ESMA actions, accredited-investor rules, investor-protection news |
| 1 post | Fans as investors: sports and community rounds (20%) | Club and brand fan-investment raises, sports-business news |
| 0–1 post | Founder field notes (10%, experimental) | José's own story, exits and M&A, lessons from FoundersCrowd raises |

Friday is the best slot for the personal or evergreen post. Put the most time-sensitive news
first.

## Workflow

1. **Research this week's trends.** Use WebSearch with the current month and year. Suggested queries:
   - `startup fundraising venture capital news <month> <year>`
   - `SEC private markets retail investors <month> <year>` / `accredited investor definition`
   - `Regulation CF equity crowdfunding news <month> <year>`
   - `fan ownership club crowdfunding <month> <year>`
   - `seed funding data <quarter> <year> Crunchbase PitchBook`

   Prefer primary sources (SEC, PitchBook, Crunchbase, press releases) over blogs. LinkedIn
   itself cannot be fetched from this environment, so don't try to scrape it.
2. **Pick five.** Score each candidate on three things: fits a pillar, José has a real angle,
   and it happened in the last 14 days (or it's evergreen and suits Friday). Drop anything on
   the brief's exclusion list, including investment advice and return promises.
3. **Draft to the fold.** The first ~140 characters must be a complete sentence with a number,
   a change, or a clear stake. Then add a plain-English explanation, José's view, and one
   practical takeaway for founders and/or investors. End with a question the post has earned.
   - Aim for grade 8 reading level: short sentences, and define each term on first use
     (accredited investor, Reg CF, seed round).
   - Speak to both audiences where it's natural ("If you are a founder… If you are an investor…").
   - Only use FoundersCrowd facts published on the site: over $210M raised, the $1B-by-2030
     goal, pay only when you raise, the e-commerce-style checkout, and the sports clubs listed.
     If a post needs a personal detail, add a **Make it José's** prompt. Never invent one.
4. **Lint every post** until each one exits 0:
   ```bash
   python3 .claude/skills/linkedin-content/scripts/post_linter.py --input post.md --output human
   ```
   Add `--has-image` when the post has a visual.
5. **Write `content/linkedin/<YYYY>-W<NN>.md`** (ISO week of the Monday you post). Use
   `content/linkedin/2026-W41.md` as the model: a schedule table, then for each post the text,
   a first comment with sources, a visual and alt-text idea, and a **Check first** list of facts
   José should confirm. Close with the manual engagement plan.
6. **Hand it over.** Tell the user José is the author of record and should read every line.
   Flag any number you could not verify from a primary source.

## Guardrails

- Not investment advice. Never predict returns or recommend a specific offering. For
  regulatory posts, add "Not investment advice." to the first comment.
- No engagement bait ("comment YES", "like if you agree"), no pods, no automated posting or
  commenting (User Agreement §8.2; see `linkedin-skills`).
- Don't name competitors negatively. Neutral mentions in sources are fine.
- Every quoted number needs a link in the first comment.
