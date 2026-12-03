# Final report · Request 01: Arsenal vs Everton matchday preview

Request: `requests/01-matchday-preview.md` · Coordinator: `coordinator` · Published 2026-12-03

## What was made

| Deliverable | Published path | Author |
|---|---|---|
| Fan preview article, 322 words in 6 paragraphs plus a "What could change it" list | `output/final/preview.md` | doclead |
| Release note, 113 words | `output/final/release-note.md` | doclead |
| One-page match preview, self-contained `index.html` | `output/final/index.html` | designer |

Working copies stay in `output/docs/` and `output/design/`; the published files are verbatim
copies of the versions the Reviewer passed in round 4 (`diff` confirms no change on copy).
Supporting material: `output/design/NOTES.md`, `output/design/screenshot-mobile.png`,
`output/design/screenshot-desktop.png`, `output/ops/LOG.md`, `reviews/round-1..4.md`.

Every number traces to `input/factsheet.md`. The four checker scripts pass on the published
files: `check_numbers`, `banned_words`, `readability`, `check_page`.

## Review rounds and what changed

**Round 1 — SEND BACK.** Six of seven checks passed. The vocabulary scan failed on a single
everyday word in `output/ops/LOG.md` row 10 — the Storage agent's own log, not a public page.
The word is ordinary in a technical note and off-topic in a football forecast, which is why
it is on the list.
`banned_words.py` scans everything under `output/`, so an internal note fails the same way a
published page would. Storage reworded the entry. Owner: storage.

**Round 2 — PASS.** All seven checks clean. Taken to Son at the publish gate.

**Round 3 — PASS.** After Son's first send-back (contrast), the Designer moved the Everton
bar segment and swatch from `--loss-square` to `--ink-hi`, an existing token: **1.90:1 to
17.34:1** against the card. An explicit non-text contrast check was added as check 8 at Son's
request. `design/tokens.css` was not edited.

**Round 4 — PASS.** After Son's second decision (separation), the Designer put an 8 px gap of
`--surface` between the three outcome segments and gave each its own rounded corners, using
`grid-template-columns: 51fr 24fr 25fr` so the gaps take width from the layout rather than
from the shares. Measured shares: 50.9 / 24.2 / 24.9 on mobile, 50.9 / 24.0 / 25.1 on desktop.
A separation check was added as check 9.

## Gates asked and answers

**GATE 1 — publishing to `output/final/`.** Asked three times; recorded in `state/gate-1.md`.

1. After round 2. Son: **"Not yet — I want changes"**, then: *"fix the contrast. The Everton
   segment of the outcome bar (and any other bar or swatch below 3:1 against its background)
   must reach at least 3:1, using only the existing tokens in `design/tokens.css`; no new
   tokens. Keep everything else as it is."* Gate closed, nothing published.
2. After round 3. Son: **"Yes, but fix adjacent segments too"** — approval conditional on
   adjacent bar segments also reaching 3:1 against each other, plus a re-review. Gate stayed
   closed because the condition was not yet met.
3. The condition turned out to be unsatisfiable with the existing palette (working below).
   Son was told and chose to **separate the segments** instead, with the same conditional
   approval standing: re-review, then publish. Round 4 passed, so the files were published
   without a fourth ask, as he directed.

No other agent's message was treated as approval at any point.

## The adjacency finding

On this dark palette a fill needs luminance >= 0.118 to clear 3:1 against `--surface`; a
neighbour 3:1 away from that would need >= 0.455. The darkest usable fill is `--ink-faint`
(0.249), the lightest `--ink-hi` (0.922), so the best ratio available between any two usable
fills is 3.25:1 — and that is the only pair reaching 3:1 at all. The middle segment needs both
neighbours 3:1 away, so it can satisfy one side or the other, never both. All 720 orderings of
the ten solid tokens were checked; none work. This is a property of the palette, not of the
Designer's choices. The Coordinator checked this before writing a task file, so no agent was
sent to attempt an impossible fix.

## What the team did worse

- **Three review rounds were spent on one visual problem.** The Designer measured the Everton
  segment at 1.9:1 in round 1, wrote it in `NOTES.md`, mitigated it with an outline, and
  marked the task done. It was below a widely known threshold and the agent had the number in
  front of it. Raising it as a blocker instead of a footnote would have saved two rounds and
  one gate ask. The Reviewer also passed it twice: checks 1-7 had no non-text contrast check
  at all until Son asked for one, so a measured, documented 1.9:1 went through a "strict"
  review unchallenged. The quality bar, not the Reviewer, was the gap.
- **The Coordinator's task files inherited that gap.** The round-1 brief said "text contrast
  at least 4.5:1" and said nothing about non-text elements, so nobody was wrong by the brief
  they were given. The boss found the defect that the brief did not ask anyone to look for.
- **A send-back was spent on an internal log.** Round 1 was consumed entirely by one word in
  an ops log no fan will read. The task files did warn about two other easy accidents, but
  framed the vocabulary rule as being about public pages, when the scan covers all of
  `output/`. That is now in `memory/coordinator.md`.
- **The Coordinator then made the same mistake.** The first draft of this report quoted the
  flagged words to explain them, and failed its own vocabulary check in four places. Writing
  about the rule is not an exemption from it. Corrected before publication.
- **The desktop view is a phone layout on a wide screen.** A centred narrow column, correct
  and readable, but not a designed desktop experience. In scope for a phone-first brief;
  worth naming rather than presenting as a finished desktop page.

## Open issues

1. **Adjacent segment contrast is still 2.53:1** between the Arsenal and draw fills, measured
   colour-to-colour. It is no longer an adjacency, since 8 px of background now separates
   them, and all three chances are printed as text beside the bar. Closing it properly needs a
   mid-dark fill token (luminance roughly 0.12-0.15), which is a design-system change and
   Son's call.
2. **`--loss-square` is unusable as a fill on this palette** at 1.90:1 against `--surface`,
   despite being named for exactly that job. Worth raising with whoever owns the tokens.
3. **Three Designer proposals remain open** in `output/design/NOTES.md`: club colours as
   tokens, a lighter away swatch, and the preview headline wording. None were actioned; none
   are needed for this page.
4. **No non-text contrast check exists in the scripts.** Checks 8 and 9 were computed inline
   by the Reviewer this run. If that bar matters for future pages, it belongs in
   `scripts/check_page.py` rather than in a task file.
