# Memory: coordinator

Short rules learned on the job. Each one has **Why** and **How to apply**.

## The vocabulary check covers all of `output/`, not just the public page
**Why:** Round 1 of request 01 was sent back for a single word — `▇▇▇` — in the Storage
agent's own `output/ops/LOG.md`. The Reviewer runs `banned_words.py output`, so internal
logs and notes are scanned exactly like the published page. Ordinary operational words
(`▇▇▇`, `▇▇▇`, and also `▇▇▇` and `▇▇▇`) are on the ▇▇▇-vocabulary list and fail
there even though no fan will ever read the file.
**How to apply:** In every task file, tell the agent the scan covers everything it writes
under `output/`, including its own logs and NOTES, and name the easy accidents: `▇▇▇`,
`▇▇▇`, `▇▇▇`, `▇▇▇`. Say "entry", "row" or "step" instead of "▇▇▇".

## Check a boss's condition is possible before writing a task file
**Why:** At the gate on request 01, Son approved publication on condition that adjacent bar
segments reach 3:1 against each other. Computing it first showed no combination of the ten
solid tokens could satisfy it — on a dark theme every readable fill is pushed into a narrow
light band, so a middle segment can clear 3:1 on one side or the other, never both. Sending
that to the Designer would have cost a full round and come back `blocked`.
**How to apply:** When a gate answer adds a numeric or structural condition, test whether it
is satisfiable before writing the send-back. If it is not, do not route it — take the working
back to Son with options. A refusal to send an impossible task is part of running the team,
not a failure to obey.

## A quality bar only catches what it names
**Why:** The round-1 task files said "text contrast at least 4.5:1" and said nothing about
non-text elements. The Designer measured a swatch at 1.9:1, wrote it in NOTES.md as a
footnote, and marked done; the Reviewer passed it twice. Nobody broke their brief. Son found
it on sight at the gate.
**How to apply:** When a brief sets a threshold, ask what the threshold does not cover, and
name that too. For anything visual, state the non-text bar (3:1 for bars, swatches, badges
and meaningful borders) alongside the text bar. See [[the-vocabulary-check-covers-all-of-output]].
