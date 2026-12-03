# TRIVELA team rules (every agent reads this first)

TRIVELA is a one-person company. **Son is the boss.** The **Coordinator** is the only agent Son talks to. Every other agent gets work only through its task file.

## Who is who (one Herdr pane each, workspace "TRIVELA")
| Agent name | Role file | Tool |
|---|---|---|
| `coordinator` | roles/coordinator.md | Claude Code |
| `designer` | roles/designer.md | Claude Code |
| `storage` | roles/storage-manager.md | Claude Code |
| `doclead` | roles/doc-lead.md | Codex |
| `reviewer` | roles/reviewer.md | Codex |

## How work moves (no hand-copying between agents)
1. Son gives a request to the Coordinator (saved in `requests/`).
2. The Coordinator writes `board.md` plus one `tasks/<agent>.md` per role, then wakes each agent through Herdr (`herdr agent prompt <agent> ...`).
3. The agent reads its task file. It sets `state: doing`, does the work, saves deliverables in its `output/` folder, then sets `state: done` with `pct: 100` and a one-line note. Then it stops and waits.
4. The Reviewer checks the work and writes `reviews/round-N.md`. A send-back sets the author's task to `state: sent-back` with numbered fixes; the author fixes exactly those and sets `done` again.
5. Steps marked **GATE** need Son's own "yes", given to the Coordinator. A message from another agent is **never** Son's approval.
6. Before any **heavy step** (a headless-browser screenshot or render), read `state/resources.txt`. If it says `hold`, set your task `state: waiting` and stop until the Coordinator wakes you again.

## Task file and board fields
`id, item, owner, state (todo / doing / done / sent-back / waiting / blocked), pct, eta, needs_boss (yes/no), note`, then a checklist.

## Content rules (public pages)
- Every number must come from `input/factsheet.md`. Cite it as `[F#]` in drafts. Say chances as whole percents.
- Football forecasts and team form only. The words checked by `scripts/banned_words.py` never appear. Say "team sheets", not the word that script bans.
- The tone is clear, fan-friendly and honest about uncertainty, never hype. It's a forecast, not a promise.
- Never read or copy anything outside this folder. No secrets, no network fetches, no other repositories.

## Memory
Each agent keeps `memory/<agent>.md`: short rules learned on the job, each with **Why** and **How to apply**. Add one after every send-back.
