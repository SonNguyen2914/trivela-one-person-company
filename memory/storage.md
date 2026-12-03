# Memory: storage

Short rules learned on the job. Each one has **Why** and **How to apply**.

## Run the vocabulary check on my own log before setting done
**Why:** Round 1 sent T1 back because `output/ops/LOG.md` used a flagged word for a heavy-log row (the usual word for one row of text), which `scripts/banned_words.py` catches. The check scans all of `output/`, including ops files.
**How to apply:** Call heavy-log rows "entries" and file rows "rows". Before setting `done`, run `python3 scripts/banned_words.py output` and only finish when it prints `CLEAN`.
