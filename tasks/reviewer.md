---
id: T4
item: Review round 4 - segment separation fix
owner: reviewer
state: done
pct: 100
eta: 0 min
needs_boss: no
note: "Round 4 PASS: separation, contrast, and full regression checks pass; conditional publication path is clear."
---

# T4 · Review round 2 (re-check after the round-1 send-back)

## Round 2 — what changed since your round 1
Your round-1 verdict was SEND BACK on one item: the banned word in `output/ops/LOG.md`
row 10 (owner: storage). Storage has reworded that entry and set T1 back to `done`.
Nothing else was touched: the Doc Lead's and Designer's files are unchanged from round 1.
Re-run every check below (not only check 2) so the round-2 record stands on its own, and
confirm the reworded entry in `output/ops/LOG.md`. If everything passes, your verdict is
PASS and I take it to Son for the publish gate.

## Goal
Independent quality gate on the Arsenal vs Everton matchday preview, before I take it to Son
for the publish gate. Pass it, or send it back with exact, numbered fixes. You never fix the
work yourself, and you never approve the gate — only Son can.

## What is under review
- `output/docs/preview.md` (Doc Lead, T2): headline max 12 words, standfirst 1 sentence,
  body 300-400 words in 4-6 paragraphs, "What could change it" list of 2-3 items
- `output/docs/release-note.md` (Doc Lead, T2): 80-120 words
- `output/design/draft/index.html` (Designer, T3)
- `output/design/NOTES.md` (Designer, T3)

Authors' quality bars are in `roles/doc-lead.md` and `roles/designer.md`. The content rules
are in `TEAM.md`. The boss's request is `requests/01-matchday-preview.md` — check the work
answers what he actually asked for: who is more likely to win and why, honestly; a phone-first
one-page preview; a short release note.

## Exact deliverable
`reviews/round-2.md` — a table of each check below → PASS / FAIL with evidence (file and row
number, or the command output), then a verdict:
- **PASS** — ready for the boss gate, or
- **SEND BACK** — numbered fixes, each naming the owner, the file and the exact change.

## Checks (run all; record each result)
- [ ] 1. `python3 scripts/check_numbers.py output/docs/preview.md output/docs/release-note.md output/design/draft/index.html`
- [ ] 2. `python3 scripts/banned_words.py output`
- [ ] 3. `python3 scripts/readability.py output/docs/preview.md`
- [ ] 4. Citations: spot-check at least 5 `[F#]` against `input/factsheet.md` — right fact,
       right value, whole percents for chances.
- [ ] 5. `python3 scripts/check_page.py output/design/draft/index.html`
- [ ] 6. Quality bars: Doc Lead's word counts and structure; Designer's section order,
       375 px layout (read the CSS), contrast of the text tokens used, exact title, and
       `grep -n "http" output/design/draft/index.html`.
- [ ] 7. Honesty: uncertainty is stated (51% is close to a coin flip plus a bit), the data
       caveats are present (team sheets not confirmed, availability incomplete), no player
       names, no hype.
- [ ] Write `reviews/round-2.md` with the table and the verdict.
- [ ] On a send-back: set that author's task file to `state: sent-back`, add the numbered
       fixes to its checklist, and set THIS file to `state: done` for the round.
- [ ] On a pass: set this file to `state: done`, `pct: 100`, note the verdict. Then stop.
- [ ] Confirm the reworded entry in `output/ops/LOG.md` row 10 is clean.

## Quality bar (from your role file)
- Every FAIL has evidence — a file and row number, or the command output. No vague notes
  like "improve tone".
- Never pass with a failing script check.
- Stay strict: anything below the bar goes back, whichever round it is.

## Never
Never edit the deliverables. Never approve the boss gate.


---

# T4 (round 3) · Contrast fix after Son's send-back

## What happened since your round-2 PASS
Your round-2 verdict was PASS. I took it to Son at the publish gate and **he did not
approve it**. He held the gate on one issue and sent the page back to the Designer:

> "fix the contrast. The Everton segment of the outcome bar (and any other bar or swatch
> below 3:1 against its background) must reach at least 3:1, using only the existing tokens
> in `design/tokens.css`; no new tokens. Keep everything else as it is."

The Designer has made that change and set T3 back to `done`. The Doc Lead's files were not
touched in this round. Son has asked for the Reviewer to run again **with an explicit
contrast check**, so that check is check 8 below and it is not optional.

## Check 8 — non-text contrast (new; Son asked for this by name)
Compute, do not eyeball. Read the colours out of `output/design/draft/index.html` and
`design/tokens.css` and compute the WCAG contrast ratio for every non-text element that
carries meaning:
- the three outcome bar segments `.seg-home`, `.seg-draw`, `.seg-away`
- the team swatches `.sw-home`, `.sw-away` (legend, expected-goals rows, form headings)
- the W/D/L badge fills
- any border that is the only thing separating two meaningful areas

For each one record: the token used, the background it sits on, and the computed ratio.
**Son's bar is 3:1 minimum against its own background.** Anything below that is a FAIL with
its measured number as the evidence.
Compute it inline (for example `python3 -c "..."`); do not add a script or any file under
`output/`. Also confirm the three segments can still be told apart from one another, and say
so plainly in your evidence if any adjacent pair is weak.

## Also re-run every earlier check
Checks 1-7 above, in full, so the round-3 record stands on its own. In particular:
- `python3 scripts/check_page.py output/design/draft/index.html` — this is what enforces
  "no new tokens": it fails any colour literal that is not already in `design/tokens.css`.
- Confirm `design/tokens.css` itself was **not edited** (`git diff --stat design/tokens.css`
  should be empty). Son forbade new tokens.
- Confirm "keep everything else as it is": the copy, section order, title and layout should
  be unchanged from round 2. Report anything else that moved.
- Confirm `output/design/NOTES.md` now records the new ratios and no longer claims the
  Everton segment is 1.9:1.

## Deliverable
`reviews/round-3.md` — the same table format, with check 8 included and every ratio shown,
then **PASS** or **SEND BACK** with numbered fixes. On a pass, set this file to
`state: done`, `pct: 100`, and note the verdict. Then stop.

## Reminder
You do not approve the gate. Only Son does. A PASS from you means I may take it back to him.


---

# T4 (round 4) · Segment separation fix

## What happened since your round-3 PASS
Your round-3 verdict was PASS. I took it back to Son, who approved publication **on condition**
that the adjacent bar segments also clear 3:1 against each other. I computed that and found it
impossible on this palette: a fill needs luminance >= 0.118 to clear 3:1 on the background, a
neighbour would then need >= 0.455, and the best ratio available between any two usable fills
is 3.25:1 (`--ink-faint` 0.249 to `--ink-hi` 0.922) — the only pair reaching 3:1 at all. The
middle segment cannot satisfy both sides. All 720 orderings were checked; none work. The
working is in `state/gate-1.md`.

Son was told, and chose a different fix: **separate the segments so no two meaningful fills
are adjacent.** The Designer has done that and set T3 to `done`. The Doc Lead's files were
not touched in this round or the last.

## Check 9 — separation (new this round)
- Confirm no two meaningful colour fills are adjacent in the outcome bar: there must be a
  real gap of a background token between segments. Report the gap width and the token.
- Confirm the gap reads as a deliberate separation at 375 px, not a hairline — look at
  `output/design/screenshot-mobile.png`.
- Confirm the segments still represent 51% / 24% / 25% [F1][F2][F3] and are not visibly
  distorted by the gaps. The Designer reports measured shares in `NOTES.md`; check that
  claim against the CSS (`grid-template-columns`) and say whether it holds.
- Check the rest of the page for any other two meaningful fills that touch with less than
  3:1 between them (swatch rows, W/D/L badge strips, form tables). Report what you find.

## Keep check 8 (contrast) and re-run checks 1-7
Round 3's colours were meant to be unchanged: `--accent` home, `--ink-faint` draw, `--ink-hi`
away. Confirm that, re-measure every fill against its background (still 3:1 minimum), and
confirm `git diff --stat -- design/tokens.css` is still empty. Also confirm "keep everything
else as it is": copy, section order, title and layout unchanged from round 3. Report anything
else that moved.

## Deliverable
`reviews/round-4.md` — same table format, with checks 8 and 9 included, then **PASS** or
**SEND BACK** with numbered fixes. Set this file to `state: done`, `pct: 100`, note the
verdict. Then stop.

## What your verdict means this time
Son's approval is already given and is conditional on this round passing. If you PASS, I
publish to `output/final/` without asking him a third time. If you SEND BACK, I do not
publish. Review it on its merits — but know that this one is load-bearing.
