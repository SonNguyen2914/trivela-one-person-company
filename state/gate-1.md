# GATE 1 · publishing the matchday preview to output/final/

- Asked: 2026-12-03, after review round 2 (PASS).
- Son's answer, his own words: **"Not yet — I want changes"**
- Outcome: GATE CLOSED. Nothing copied to `output/final/`. Waiting for Son's change list.

## Second ask (after the contrast fix and review round 3 PASS)
- Son's answer, his own words: **"Yes, but fix adjacent segments too"**
- Read as: publication is approved **on condition** that Arsenal-vs-draw adjacency reaches
  3:1 using existing tokens, and the Reviewer passes it again.
- Outcome: GATE STILL CLOSED. Nothing copied to `output/final/`, because the condition is
  not met and the Coordinator has found it cannot be met with the existing palette.
- Blocker reported back to Son; see below.

## Blocker on the condition (Coordinator, computed)
On this dark palette a fill must have luminance >= 0.118 to clear 3:1 against `--surface`.
For a neighbour to then sit 3:1 away it needs >= 0.455. The darkest usable fill is
`--ink-faint` (0.249) and the lightest is `--ink-hi` (0.922): the best ratio available
between ANY two usable fills is 3.25:1, and that is the only pair that reaches 3:1 at all.
The middle (draw) segment needs BOTH neighbours 3:1 away from it, so it can satisfy one side
or the other, never both. No three-token combination satisfies the condition. This is a
property of the palette, not of the Designer's choices.

## Third ask (the blocker)
- Coordinator reported the condition was unsatisfiable with the existing palette.
- Son's answer: **separate the segments** so no two meaningful fills are adjacent
  (no new tokens, no colour change), re-review, "then publish on your existing yes".
- Designer fixed it (8 px gap); Reviewer round 4 PASS.

## Gate closed
- Condition met, so the standing approval applied. **Published 2026-12-03** to
  `output/final/`: `index.html`, `preview.md`, `release-note.md`, `REPORT.md`.
- Published files are verbatim copies of the round-4 reviewed versions (`diff` clean).
- Son was not asked a fourth time, because he directed publication on a passing re-review.
