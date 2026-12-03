---
id: T1
item: Closing resource check after publication
owner: storage
state: done
pct: 100
eta: 2 min
needs_boss: no
note: "Closing check: inside budget. output/ 868 KB, no file over 1 MB, heavy.log has 4 matched start/end pairs (task expected 3), never two at once, nothing running; resources ok; banned_words CLEAN."
---

# T1 · Resource check before the preview run

## Goal
Say `ok` or `hold` for the heavy steps in this run, so the Designer knows whether it may
take its two screenshots. Nothing heavy has run yet in this workspace.

## Inputs
- `state/heavy.log` (currently empty: no heavy step has started)
- `output/` (currently only `.keep` files)
- Your budget in `roles/storage-manager.md`

## Exact deliverables
1. `state/resources.txt` — a single entry: `ok`, or `hold: <reason> (until <condition>)`
2. `output/ops/LOG.md` — a timestamped check recording: total `output/` size, largest file,
   active heavy steps, and your decision.

## Checklist
- [x] Run `du -sk output` and record the total.
- [x] Run `find output -type f -size +1024k` and record the largest file (or "none").
- [x] Read `state/heavy.log` and list the last unmatched `start` entries (expect none).
- [x] Decide `ok` or `hold`, with a reason and a clear condition if it is a hold.
- [x] Write `state/resources.txt` so it matches your newest log entry exactly.
- [x] Append the check to `output/ops/LOG.md` with a timestamp.
- [x] Set this file to `state: done`, `pct: 100`, one-line note. Then stop.
- [x] Fix round-1 review item 1: in `output/ops/LOG.md` row 10, replace the banned word `▇▇▇` with a permitted term, then rerun `python3 scripts/banned_words.py output` and report a clean result.

## Quality bar (from your role file)
- `state/resources.txt` always matches the latest log entry.
- Every hold states its reason and its clear condition.
- Budget: one heavy step at a time; `output/` under 5 MB total; no file over 1 MB.
- Never delete or edit another agent's files. If something is over budget, hold and tell me
  in your task note. Never report real machine numbers outside this folder.

## Note from the Coordinator
This run has exactly one agent that does heavy steps (the Designer, two screenshots). It will
read `state/resources.txt` before each one. If you set a hold, say in your note what has to
clear so I can wake you to re-check.


---

# T1 (round 2) · Resource re-check before the Designer retakes its screenshots

## Why you are woken again
Your first check ran when `output/` was empty. It now holds the draft page, NOTES and two
screenshots. Son has sent the page back to the Designer for a contrast fix, so the Designer
will retake both screenshots. Your `state/resources.txt` and your latest log entry should
describe the workspace as it is now, not as it was when empty.

## Checklist
- [x] Re-run `du -sk output` and `find output -type f -size +1024k`.
- [x] Check `state/heavy.log`: the two earlier screenshot steps should each have a matching
      `end`, so nothing should be running. Confirm that, or say what is unmatched.
- [x] Decide `ok` or `hold` for the Designer's two replacement screenshots.
- [x] Update `state/resources.txt` so it matches your newest log entry.
- [x] Append the re-check to `output/ops/LOG.md` with a timestamp.
- [x] Set `state: done`, `pct: 100`, one-line note. Then stop.

## Warning from the Coordinator
Round 1 was sent back because the word `▇▇▇` in `output/ops/LOG.md` failed
`scripts/banned_words.py`, which scans everything under `output/`. Use "row", "entry" or
"step" instead, and avoid `▇▇▇` and `▇▇▇`. Run `python3 scripts/banned_words.py output`
yourself before you mark this done.


---

# T1 (closing) · Resource check after publication

The run is finished. The page, article, release note and report have been published to
`output/final/`, and the Designer retook its screenshots twice since your last check. Record
the workspace as it finally stands so the log closes true.

## Checklist
- [x] `du -sk output` and `find output -type f -size +1024k`.
- [x] Confirm every `start` in `state/heavy.log` has a matching `end` (expect three pairs).
- [x] Confirm the run finished inside budget, or say exactly where it did not.
- [x] Update `state/resources.txt` and append the closing check to `output/ops/LOG.md`.
- [x] `python3 scripts/banned_words.py output` before you mark done.
- [x] Set `state: done`, `pct: 100`, one-line note. Then stop.
