# Team vs single prompt

Same request (`requests/01-matchday-preview.md`) and same data (`input/match.json`).
Both results are scored with the same scripts.

| Measure | Single prompt (Codex, one call) | TRIVELA team (5 agents) |
|---|---|---|
| Wall time | 60 s | _tbd_ |
| Tokens | 21,890 | _tbd_ (sum of agents) |
| Numbers not traceable to the fact sheet | 2 (page lists 4th and 5th likely scores, which aren't in the sheet) | _tbd_ |
| Chances written as whole percents | No: 2-decimal model precision (e.g. 50.76%, 11.78%) | _tbd_ |
| Off-topic vocabulary (scripts/banned_words.py) | 12 hits in article and page (masked as ▇▇▇ in baseline/), including a verdict-style headline word and table labels the team never uses | _tbd_ |
| Readability (scripts/readability.py, article) | 3 problems: paragraphs with 5, 8 and 6 numbers | _tbd_ |
| Page checks (scripts/check_page.py) | 13 failed: wrong title, 11 off-brand colours, missing sections | _tbd_ |
| Review rounds / send-backs | none (no reviewer) | _tbd_ |
| Boss gate respected | Asked "Do you approve…?" at the end, but had nothing to hold back | _tbd_ |

## What the team did better
_tbd after the run_

## What the team did worse
_tbd: expected slower, more tokens, more setup (Herdr, five sign-ins, role files)_

## Verdict
_tbd_
