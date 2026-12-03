# Running the TRIVELA team (for the demo video)

## Once
1. Sign Claude Code in again (its terminal sign-in has expired): run `claude`, type `/login`, finish in the browser, then `/exit`.
2. Codex is already signed in with ChatGPT (`codex login status`).

## Each run (about 15–25 minutes)
1. Start screen recording.
2. Open a terminal and run `herdr` (or open the Herdr app). Leave it open.
3. In a second terminal: `cd ~/dev/cs4680-course/trivela-one-person-company && bash scripts/start_team.sh`
   It builds the TRIVELA workspace with five panes. Each agent reads its role and replies with its job.
4. Click the Coordinator pane (left) and paste the request from `requests/01-matchday-preview.md`.
5. Watch: board.md fills, the Storage Manager says ok/hold, the Doc Lead (Codex) and Designer (Claude) work, then the Reviewer (Codex) checks and sends work back. The fixes land and the Reviewer passes.
6. If the Reviewer passed everything in round 1 (no send-back yet), use your gate answer to send work back as the boss, with a real change request. For example: "Not yet: add a two-sentence 'In short' box at the top of the page and the article." The Coordinator turns it into task updates, the authors fix it, and the Reviewer runs round 2. The brief needs at least one send-back.
7. The Coordinator asks you the publish gate question. Answer it yourself ("yes, publish").
8. Open `output/final/index.html` in a browser for the closing shot.

## If something sticks
- An agent asks for a permission: approve it in that pane (Codex runs without asks; Claude allows file edits and the team scripts).
- To start over: run `herdr workspace list`, then `herdr workspace close <id>`, then `bash scripts/reset.sh`.
