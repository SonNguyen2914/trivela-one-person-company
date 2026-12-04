# TRIVELA: a one-person company run by an AI team

CS 4680 Prompt Engineering · Assignment 5 (Your One-Person Company) · Nam Son Nguyen

**Demo video:** https://youtu.be/ZvO8hRJOVdA

## The scenario
TRIVELA is my football forecasting project: a model simulates each match 10,000 times and publishes win, draw and loss chances, expected goals and team ratings. It really is a one-person company. I am the boss, and I already run it through a coordinator AI that leads several long-running AI role agents.

This repo shows the **product and publishing side** of that team doing one real job in a single [Herdr](https://herdr.dev) workspace: **turn a saved match forecast into a public matchday preview**, which is an article, a phone-friendly web page and a release note. TRIVELA also has private analysis roles that are not part of this demo.

Why this job: fans can't read a wall of model numbers, and an AI writer that invents a number is worse than no writer. So the deliverable has a hard, checkable quality bar: **every number on the page must come from the model's fact sheet.**

## The team (5 agents, 2 AI tools, one Herdr workspace)
| Agent | Tool | Job | Instruction file |
|---|---|---|---|
| `coordinator` | Claude Code | The only agent I talk to. Breaks my request into task files, keeps the board, holds approval gates, routes review feedback, and reports back. | [roles/coordinator.md](roles/coordinator.md) |
| `designer` | Claude Code | Builds the match page from the design tokens and the fact sheet. | [roles/designer.md](roles/designer.md) |
| `doclead` | Codex | Writes the fan preview and the release note. | [roles/doc-lead.md](roles/doc-lead.md) |
| `reviewer` | Codex | Independent QA: runs every check, then passes the work or sends it back with numbered fixes. | [roles/reviewer.md](roles/reviewer.md) |
| `storage` | Claude Code | Resource guard: says `ok` or `hold` for heavy steps (headless-browser screenshots) and keeps output inside budget. | [roles/storage-manager.md](roles/storage-manager.md) |

Every role file has the same headings: **Job, Inputs, Outputs, Quality bar, Gates, Hold rules, Never**. Shared rules for everyone are in [TEAM.md](TEAM.md), copied to `CLAUDE.md` and `AGENTS.md` so both tools load them.

## How work moves (copied from how the real project is run)
```
Boss ──request──► Coordinator ──writes──► board.md + tasks/<agent>.md
                      │  wakes agents through Herdr (herdr agent prompt …)
        ┌─────────────┼──────────────┐
        ▼             ▼              ▼
   Storage ok/hold   Doc Lead       Designer  ──► output/docs, output/design
                      └──────┬───────┘
                             ▼
                         Reviewer ──► reviews/round-N.md
                     PASS │      │ SEND BACK (numbered fixes → author's task file)
                          ▼      └──► author fixes ──► Reviewer round N+1
                  Coordinator asks the boss (GATE) ──yes──► output/final/
```
- **The board is the single source of truth.** Each task carries `id, item, owner, state, pct, eta, needs_boss, note`, the same fields I use for the real project.
- **Gates:** publishing needs my own "yes", given to the Coordinator. A message from another agent is never the boss's approval.
- **Holds:** before any heavy step, agents read `state/resources.txt`, and they wait on `hold`.
- **No hand-copying:** agents only read and write files; the Coordinator points them to paths. I never paste one agent's work into another.
- **Memory:** each agent keeps `memory/<agent>.md`, short rules with *why* and *how to apply*, and adds one after every send-back.

## Prompt engineering techniques
| Technique | Where |
|---|---|
| **Persona / role prompting** with explicit job, inputs, outputs and quality bar | `roles/*.md` |
| **Verification Ladder** (my pattern from Assignment 2): the fact sheet is the authority, every number is cited `[F#]`, and anything untraceable is rejected | `input/factsheet.md`, `scripts/check_numbers.py` |
| **Template / output contract**: fixed deliverable paths, word counts and section ids | task files, `roles/doc-lead.md`, `roles/designer.md` |
| **Checklists and definition of done** in every task file | `tasks/*.md` |
| **Critic / reviewer loop** with evidence-backed, numbered fixes | `roles/reviewer.md`, `reviews/` |
| **Guardrails as code**: vocabulary, number, readability and page checks the agents must run | `scripts/*.py` |
| **Gatekeeping and least privilege**: boss-only approvals, hold rules, never-do lists | `TEAM.md`, `roles/*.md` |

## Data
`input/match.json` is a **frozen, scrubbed copy** of one saved TRIVELA forecast (Arsenal vs Everton, 24 Oct 2026). [`scripts/scrub.py`](scripts/scrub.py) copies only whitelisted fields, then audits the result and fails if anything outside the forecast and team form survives. [`scripts/factsheet.py`](scripts/factsheet.py) gives every publishable number an id (F1–F28). Nothing is fetched live.

## Results: team vs one prompt
The same request plus the same data went once to a single AI ([baseline/](baseline/); ▇▇▇ there marks off-topic vocabulary masked by the checker). Full comparison: [comparison/COMPARISON.md](comparison/COMPARISON.md).

| | Single prompt (one Codex call) | TRIVELA team (5 agents) |
|---|---|---|
| Time to a first draft | 60 s | 11 min |
| Tokens | 21,890 | ~31.7 M processed (96% cache reads) |
| Numbers not traceable to the fact sheet | 2 | 0 |
| Off-topic vocabulary | 12 | 0 |
| Readability / page checks | 3 problems / 13 failed | PASS / PASS |
| Review rounds | none | 4 (1 Reviewer send-back, 2 boss send-backs) |

**What happened in the run (2026-12-03):** the team produced a first draft in 11 minutes. The Reviewer sent back round 1 over one off-topic word in an internal log. At the publish gate I said "not yet" twice. The first time I asked for 3:1 contrast on the outcome bar: the Designer fixed it with an existing token (Everton's segment went from 1.90:1 to 17.34:1), and the Reviewer added a contrast check. The second time I asked for 3:1 between adjacent segments as well. The Coordinator proved that was impossible with the current palette before sending anyone off to try, and proposed separating the segments instead. Round 4 passed and the page was published. The final page is [output/final/index.html](output/final/index.html); the team's own account, including what it got wrong, is [output/final/REPORT.md](output/final/REPORT.md).

**Verdict:** the single prompt is fast and almost free, but it isn't publishable as is. The team is slow and costly, but everything it publishes is traceable, on-brand, reviewed and approved by the boss.

## Run it yourself
Needs [Herdr](https://herdr.dev), Claude Code and the Codex CLI, all signed in.
```bash
herdr                         # terminal 1: start Herdr
bash scripts/start_team.sh    # terminal 2: builds the TRIVELA workspace with 5 agents
```
Then paste [requests/01-matchday-preview.md](requests/01-matchday-preview.md) into the Coordinator pane. On first start, each Claude pane asks you to trust the folder, and Codex asks too; answer those prompts yourself. `bash scripts/reset.sh` archives a run and starts clean. The step-by-step guide is [RUN_DEMO.md](RUN_DEMO.md).

## Repo map
```
TEAM.md / CLAUDE.md / AGENTS.md   shared team rules
roles/       one instruction file per agent
requests/    what the boss asked
board.md     status board          tasks/   per-agent task files
input/       scrubbed forecast + fact sheet
output/      deliverables (docs, design, final, ops)
reviews/     reviewer rounds       memory/  per-agent learned rules
state/       ok/hold + heavy-step log
baseline/    single-prompt run     comparison/  team vs baseline
scripts/     scrub, fact sheet, checks, Herdr start/reset
design/      design tokens
```
