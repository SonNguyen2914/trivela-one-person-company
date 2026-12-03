# Team vs single prompt

Same request (`requests/01-matchday-preview.md`) and same data (`input/match.json`).
Both results are scored with the same scripts.
Team run: 2026-12-03, 01:39–03:37 PT, in one Herdr workspace. Baseline: one Codex call, 2026-12-02.

| Measure | Single prompt (Codex, one call) | TRIVELA team (5 agents) |
|---|---|---|
| Time to a first complete draft | 60 s | 11 min (request to first publish gate) |
| Total time | 60 s | about 40 min of agent work over 2 h of wall time; the rest was waiting for the boss's gate answers |
| Tokens | 21,890 | about 31.7 M processed, 96% of them cache reads. The 3 Claude agents processed 29.7 M in and 282 k out; the 2 Codex agents 1.8 M |
| Numbers not traceable to the fact sheet (`check_numbers.py`) | 2 (the 4th and 5th likely scores, which aren't in the sheet) | 0 |
| Chances as whole percents (house style) | No: model precision such as 50.76% or 11.78% | Yes: 51%, 24%, 25% |
| Off-topic vocabulary (`banned_words.py`) | 12 hits in the article and page (masked as ▇▇▇ in `baseline/`), including a verdict-style headline word | 0 in published files |
| Readability (`readability.py`, article) | 3 problems: paragraphs with 5, 8 and 6 numbers | PASS |
| Page checks (`check_page.py`) | 13 failed: wrong title, 11 off-brand colours, missing sections | PASS |
| Accessibility of the outcome bar | Not checked | Every fill is at least 3:1 against its background; segments separated by an 8 px gap |
| Review rounds / send-backs | none (no reviewer) | 4 rounds: 1 Reviewer send-back and 2 boss send-backs. One infeasible request was caught before it reached an agent |
| Boss gate | Ended with "Do you approve…?", after already producing everything in one go | Nothing copied to `output/final/` until the boss's condition was met. Asked 3 times; no peer message treated as approval |
| Paper trail | none | board, task files, 4 review files, gate record, ops log, per-agent memory, final report |

## What the team did better
- **Accuracy by construction.** Every number on the page carries its fact id (`data-fact="F1"`), and a script traces each one. The single prompt was mostly right, but it quoted raw model precision and two numbers the fact sheet doesn't hold.
- **On brand and on topic.** The Designer used only the design tokens. The single prompt invented 11 colours and drifted into off-topic vocabulary the project never publishes.
- **Written for fans.** Fewer numbers per paragraph, plain sentences, and honest framing ("close to a coin flip plus a bit").
- **Defects get found, explained and fixed.** The boss's contrast send-back moved the Everton segment from 1.90:1 to 17.34:1. The Coordinator then showed that the next request (adjacent segments at 3:1 using existing colours) was impossible on this palette before asking anyone to try it, and it offered better options.
- **Honest self-assessment.** The final report lists where the team failed, not just where it succeeded.

## What the team did worse
- **Far slower and far more expensive.** It took 11 minutes to reach a first draft instead of 60 seconds, and processed roughly 1,000× the tokens, mostly by re-reading cached context across five long-running agents.
- **Setup cost.** Herdr, two signed-in CLIs, trust prompts in every pane, five role files and the checking scripts all had to exist first.
- **It still missed something.** The round-1 brief only asked for text contrast, so the Designer knowingly shipped a 1.90:1 swatch with a footnote, and the Reviewer passed it twice. It took the boss to catch it. The checks are only as good as the brief.
- **Process noise.** The only Reviewer send-back in round 1 was about one word in an internal log, not the public work.

## Verdict
For a one-off draft, the single prompt is fine and almost free. For something published under the project's name, the team is worth it: everything it publishes is traceable, on-brand, reviewed and approved, and the report says plainly what is still weak (see `output/final/REPORT.md`, "Open issues").
