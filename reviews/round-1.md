# Review round 1 · Arsenal vs Everton matchday preview

| Check | Result | Evidence |
|---|---|---|
| 1. Number traceability | PASS | `python3 scripts/check_numbers.py output/docs/preview.md output/docs/release-note.md output/design/draft/index.html` → `numbers: all traced to the fact sheet` |
| 2. Banned words | FAIL | `python3 scripts/banned_words.py output` → `output/ops/LOG.md:10: off-topic word 'line'`; command reports `off-topic words: 1 found`. |
| 3. Readability | PASS | `python3 scripts/readability.py output/docs/preview.md` → `readability: PASS`. |
| 4. Citations | PASS | Spot checks: preview rows 5 (`51% [F1]`, `25% [F3]`, `24% [F2]`), 7 (`1.63 [F4]`, `1.05 [F5]`, `1.05 [F14]`), 11 (`3 [F20]`, `8 [F21]`, `6 [F22]`, `2 [F23]`, `4 [F24]`, `4 [F25]`), and release row 1 (`10,000 [F19]`) match `input/factsheet.md`; probability values use whole percents. |
| 5. Page checks | PASS | `python3 scripts/check_page.py output/design/draft/index.html` → `page checks: PASS`. |
| 6. Quality bars | PASS | Preview body is 322 words in 6 paragraphs (rows 5–15); headline is 9 words (row 1), standfirst is 1 sentence (row 3), and the change list has 3 items (rows 19–21). Release note is 113 words. HTML sections are in the required order; exact title is `TRIVELA · Arsenal vs Everton preview` (HTML row 6); phone layout is defined at rows 132–140 and 233–240; NOTES rows 23–31 document text contrast at or above 4.5:1; `grep -n "http" output/design/draft/index.html` returns no matches. |
| 7. Honesty and scope | PASS | Uncertainty appears in preview row 5 (`close to a coin flip plus a bit`) and row 15; caveats appear in rows 15 and 19; no player names or hype detected. |

## Verdict: SEND BACK

1. **Owner: storage. File: `output/ops/LOG.md`, row 10.** Replace the banned operational word `▇▇▇` in the log entry with a permitted term (for example, change `Each one starts with ...` to `Each step starts with ...`), then rerun `python3 scripts/banned_words.py output` and confirm it reports clean. This is the only failing check; the public deliverables otherwise pass.
