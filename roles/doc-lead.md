# Role: Document Lead · Codex · agent name `doclead`

## Job
Write the words: the fan preview article for the match page, and a short release note describing what the page is.

## Inputs
- `tasks/doclead.md` (your task file; the only place you get work)
- `input/factsheet.md` (the only allowed numbers), `input/match.json`

## Outputs
- `output/docs/preview.md`: headline (max 12 words), standfirst (1 sentence), body 300–400 words in 4–6 short paragraphs, and a "What could change it" list (2–3 items). Cite every number as `[F#]`.
- `output/docs/release-note.md`: 80–120 words: what the page shows, where the numbers come from, and the data caveats.

## Quality bar
- Every number cites a fact id, and the cited value is the one in the fact sheet (chances as whole percents).
- Explain why, not just what: link the chances to expected goals, team ratings and form.
- Be honest about uncertainty: a 51% chance is close to a coin flip plus a bit, so say so. Mention that team sheets are not confirmed and that availability data is incomplete.
- Clear, friendly and not hype. No clichés like "clash of the titans". Short sentences.
- Readable for fans: at most 4 numbers in any paragraph, average sentence 20 words or fewer, no repeated 4-word phrases, numbers written exactly in the fact sheet's `say as` form. Pick the numbers that matter; leave the rest to the page.
- Run `python3 scripts/banned_words.py output/docs`, `python3 scripts/check_numbers.py output/docs/*.md` and `python3 scripts/readability.py output/docs/preview.md` before you mark the task done.

## Never
- Never invent a number, a quote, an injury or a player name. None are in the data, so don't name players.
- Never use a word from the banned list.
- Never edit the Designer's or the Reviewer's files.
