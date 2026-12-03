# Review round 4 · Arsenal vs Everton matchday preview

| Check | Result | Evidence |
|---|---|---|
| 1. Number traceability | PASS | `python3 scripts/check_numbers.py output/docs/preview.md output/docs/release-note.md output/design/draft/index.html` → `numbers: all traced to the fact sheet`. |
| 2. Banned words | PASS | `python3 scripts/banned_words.py output` → `off-topic words: CLEAN`. |
| 3. Readability | PASS | `python3 scripts/readability.py output/docs/preview.md` → `readability: PASS`. |
| 4. Citations | PASS | Spot checks match `input/factsheet.md`: preview row 5 has `51% [F1]`, `25% [F3]`, `24% [F2]`; row 7 has `1.63 [F4]`, `1.05 [F5]`, `1.05 [F14]`; row 11 has `3 [F20]`, `8 [F21]`, `6 [F22]`, `2 [F23]`, `4 [F24]`, `4 [F25]`; release row 1 has `10,000 [F19]`. Probability values use whole percents. |
| 5. Page checks | PASS | `python3 scripts/check_page.py output/design/draft/index.html` → `page checks: PASS`; no new colour tokens are present. |
| 6. Quality bars and regression | PASS | Preview body remains 322 words in 6 paragraphs; headline is 8 words, standfirst is 1 sentence, change list has 3 items, and release note is 113 words. Sections remain `header → outlook → key-numbers → form → preview → data-note`; title remains exact and there is 1 `h1`. Phone CSS remains at HTML rows 131–139. `grep -n "http" output/design/draft/index.html` returns no matches. `git diff --stat -- design/tokens.css` is empty. Copy, colours, layout and section order are unchanged from round 3 apart from the requested bar separation and related notes/screenshots. |
| 7. Honesty and scope | PASS | Uncertainty is stated in preview row 5 (`close to a coin flip plus a bit`) and row 15. Team-sheet and availability caveats are present in rows 15 and 19. No player names or hype detected. |
| 8. Non-text contrast | PASS | Fresh inline WCAG computation: `.seg-home` `--accent` on `--surface` **13.49:1**; `.seg-draw` `--ink-faint` on `--surface` **5.33:1**; `.seg-away` `--ink-hi` on `--surface` **17.34:1**; `.sw-home` on `--surface` **13.49:1** and `--raised` **12.69:1**; `.sw-away` on `--surface` **17.34:1** and `--raised` **16.31:1**; `.res-w` `--up` on `--raised` **9.17:1**; `.res-d` `--ink-faint` on `--raised` **5.02:1**; `.res-l` `--neg` on `--raised` **6.37:1**. Every required fill remains at least 3:1 against its own background. The colours remain `--accent`, `--ink-faint`, and `--ink-hi`. |
| 9. Segment separation and other fills | PASS | The outcome bar uses `gap: calc(var(--space) * 2)` at HTML rows 118–120; `--space` is 4 px, so each gap is 8 px of the outlook card's `--surface`. The mobile screenshot shows both gaps as deliberate breaks, not hairlines. The bar keeps `grid-template-columns: 51fr 24fr 25fr`; after removing the two gaps, CSS gives exact 51/24/25 shares, consistent with NOTES rows 57–62's measured mobile 50.9/24.2/24.9 and desktop 50.9/24.0/25.1. No other meaningful fills touch: swatches have 8 px margins; W/D/L badges are separated by list-entry padding/dividers; cards are separated by spacing. NOTES rows 63–67 document the same inspection. |

## Verdict: PASS

The separation fix, contrast checks, and full regression pass. The deliverables are ready for the conditional publication path; this review does not itself publish files or approve beyond the stated gate condition.
