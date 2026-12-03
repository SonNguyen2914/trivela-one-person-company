---
id: T2
item: Fan preview article (300-400 words) and release note
owner: doclead
state: done
pct: 100
eta: 0 min
needs_boss: no
note: "Preview and release note written; all required checks pass."
---

# T2 · Fan preview article and release note

## Goal
Write the words for a public matchday preview of Arsenal vs Everton, from our saved forecast.
A fan should finish it knowing who is more likely to win, why, and how sure we actually are.
The boss asked for honesty about uncertainty, not hype. This is a forecast, not a promise.

## Inputs (nothing else; no network, nothing outside this folder)
- `input/factsheet.md` — the ONLY allowed numbers. Cite every one as `[F#]`.
- `input/match.json` — match details, form games, head to head.
- Your role file `roles/doc-lead.md` and `TEAM.md`.

## Exact deliverables
1. `output/docs/preview.md`
   - headline (max 12 words)
   - standfirst (1 sentence)
   - body 300-400 words in 4-6 short paragraphs
   - a "What could change it" list (2-3 items)
2. `output/docs/release-note.md` — 80-120 words: what the page shows, where the numbers come
   from, and the data caveats.

## Checklist
- [ ] Read `input/factsheet.md` and note the `say as` form of every number you plan to use.
- [ ] Draft `output/docs/preview.md` to the structure above; cite each number as `[F#]`.
- [ ] Explain WHY, not just what: link the win chances to expected goals [F4][F5],
      the attack/defence ratings [F14]-[F17] and recent form [F20]-[F25].
- [ ] Say plainly that 51% [F1] is close to a coin flip plus a bit; Everton's 25% [F3] is real.
- [ ] State the caveats: team sheets are not confirmed, availability data is incomplete.
- [ ] Write `output/docs/release-note.md` (80-120 words).
- [ ] Run `python3 scripts/banned_words.py output/docs`
- [ ] Run `python3 scripts/check_numbers.py output/docs/preview.md output/docs/release-note.md`
- [ ] Run `python3 scripts/readability.py output/docs/preview.md`
- [ ] All three clean, then set `state: done`, `pct: 100`, one-line note. Then stop.

## Quality bar (from your role file)
- Every number cites a fact id, and the cited value is the fact sheet's value, written in its
  `say as` form (1.05, not 1.045; whole percents for chances).
- At most 4 numbers in any paragraph. Average sentence 20 words or fewer. No repeated 4-word
  phrase. Pick the numbers that matter and leave the rest to the page.
- Clear, friendly, not hype. No clichés. Short sentences.
- Never invent a number, a quote, an injury or a player name. No player names exist in the
  data, so do not name any.

## Two warnings from the Coordinator
1. The vocabulary check bans ▇▇▇ and ▇▇▇ language. Two easy accidents: **▇▇▇** and
   **▇▇▇** are both on the list ("an ▇▇▇ in attack" would fail). Say "team sheets" for the
   starting elevens — the other word for that is banned too.
2. `check_numbers.py` only accepts numbers it can trace to the fact sheet or `match.json`.
   Do not write a number you worked out yourself (no "26 points clear", no summed goals) —
   it will fail as UNVERIFIED even if the arithmetic is right.

## Who else is working
The Designer is building the page in parallel and will pull your `output/docs/preview.md` in
as the page's preview text. Write it so it reads well on a phone screen: short paragraphs.
Do not edit the Designer's or the Reviewer's files.
