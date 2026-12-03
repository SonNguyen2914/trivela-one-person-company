# Review round 3 · Arsenal vs Everton matchday preview

| Check | Result | Evidence |
|---|---|---|
| 1. Number traceability | PASS | `python3 scripts/check_numbers.py output/docs/preview.md output/docs/release-note.md output/design/draft/index.html` → `numbers: all traced to the fact sheet`. |
| 2. Banned words | PASS | `python3 scripts/banned_words.py output` → `off-topic words: CLEAN`. |
| 3. Readability | PASS | `python3 scripts/readability.py output/docs/preview.md` → `readability: PASS`. |
| 4. Citations | PASS | Spot checks against `input/factsheet.md`: preview row 5 has `51% [F1]`, `25% [F3]`, `24% [F2]`; row 7 has `1.63 [F4]`, `1.05 [F5]`, `1.05 [F14]`; row 11 has `3 [F20]`, `8 [F21]`, `6 [F22]`, `2 [F23]`, `4 [F24]`, `4 [F25]`; release row 1 has `10,000 [F19]`. Values and whole-percent forms match. |
| 5. Page checks | PASS | `python3 scripts/check_page.py output/design/draft/index.html` → `page checks: PASS`; no new colour tokens are present. |
| 6. Quality bars and unchanged scope | PASS | Preview body remains 322 words in 6 paragraphs; headline is 8 words, standfirst is 1 sentence, and the change list has 3 items. Release note remains 113 words. HTML sections remain `header → outlook → key-numbers → form → preview → data-note`, with the exact title and one `h1`. Phone CSS remains at HTML rows 132–140 and 233–240. NOTES rows 23–50 record the contrast work; `grep -n "http" output/design/draft/index.html` returns no matches. `git diff --stat -- design/tokens.css` is empty. The only intended page change is the Everton fill moving to existing `--ink-hi`, with the related NOTES and screenshots update. |
| 7. Honesty and scope | PASS | Uncertainty is stated in preview row 5 (`close to a coin flip plus a bit`) and row 15. Team-sheet and availability caveats are present in rows 15 and 19. No player names or hype detected. |
| 8. Non-text contrast | PASS | Inline WCAG computation from `design/tokens.css` and the copied HTML tokens: `.seg-home` `--accent` on `--surface` **13.49:1**; `.seg-draw` `--ink-faint` on `--surface` **5.33:1**; `.seg-away` `--ink-hi` on `--surface` **17.34:1**; `.sw-home` on `--surface` **13.49:1** and `--raised` **12.69:1**; `.sw-away` on `--surface` **17.34:1** and `--raised` **16.31:1**; `.res-w` `--up` on `--raised` **9.17:1**; `.res-d` `--ink-faint` on `--raised` **5.02:1**; `.res-l` `--neg` on `--raised` **6.37:1**. Every required fill is at least 3:1. Adjacent segment distinction: home/draw is **2.53:1** by colour, draw/away is **3.25:1**; home/draw is the weak pair, but the segments are separated by a 3 px `--surface` gap and Arsenal is cyan versus grey. Meaningful-area borders are not sole separators: `--line` on `--bg` **1.19:1**, `--line` on `--raised` **1.27:1**, and `--accent-dim` on `--bg` **2.53:1** are below 3:1 but remain decorative. |

## Verdict: PASS

The contrast fix and all earlier checks pass. The deliverables are ready to return to Son's boss gate; this review does not approve publication.
