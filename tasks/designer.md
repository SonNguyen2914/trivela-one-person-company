---
id: T3
item: Round-3 fix - separate the outcome bar segments
owner: designer
state: done
pct: 100
eta: 15 min
needs_boss: no
note: "Round 3 fixed: outcome bar segments now separated by 8 px of the card surface, each rounded on its own; measured shares 50.9/24.2/24.9 (mobile) and 50.9/24.0/25.1 (desktop); no other fills touch; round-2 colours unchanged; NOTES.md and screenshots updated; all three checks pass"
---

# T3 · One-page match preview page (draft)

## Goal
Build the public matchday preview page for Arsenal vs Everton: one self-contained
`index.html`, in the TRIVELA style, that works on a phone. A fan must see who is more likely
to win, and why, within five seconds of opening it.

## Inputs (nothing else; no network, nothing outside this folder)
- `input/factsheet.md` — the ONLY allowed numbers. `input/match.json` — teams, kickoff,
  venue, form games, head to head, team colours.
- `design/tokens.css` — the TRIVELA palette and type tokens. Use them; invent no colours.
- `output/docs/preview.md` — the Doc Lead's copy for the `preview` section. It is being
  written in parallel. Build the layout first; pull the copy in when the file appears.
- Your role file `roles/designer.md` and `TEAM.md`.

## Exact deliverables
1. `output/design/draft/index.html` — the draft for review
2. `output/design/NOTES.md` — layout decisions, what is a proposal versus final, and the
   accessibility checks you actually ran
3. `output/design/screenshot-mobile.png` and `output/design/screenshot-desktop.png`
   — HEAVY STEP, see the rule below

## Required structure
Six sections, each a `<section>` (or `<header>`), with these ids in this order:
`header` → `outlook` → `key-numbers` → `form` → `preview` → `data-note`
- `header`: teams, kickoff, venue
- `outlook`: the win / draw / win chances as ONE clear bar ([F1] 51%, [F2] 24%, [F3] 25%)
- `key-numbers`: expected goals [F4][F5], both teams score [F6], likely scores [F11]-[F13]
- `form`: recent form and head to head ([F20]-[F28], `match.json` form games)
- `preview`: the Doc Lead's text from `output/docs/preview.md`
- `data-note`: forecast from 10,000 simulated matches [F19]; team sheets not confirmed

## Checklist
- [x] Copy the `:root` block of `design/tokens.css` into the page's `<style>`, then use
      `var(--...)` everywhere. No other colour literal anywhere in the file.
- [x] Page title exactly: `TRIVELA · Arsenal vs Everton preview`
- [x] `<html lang>` and a viewport meta. Exactly one `<h1>`. Heading levels never skip.
- [x] Build the six sections in the order above, with those ids.
- [x] Works at 375 px wide. Text contrast at least 4.5:1. No external URLs, fonts, scripts
      or images — fully self-contained.
- [x] Pull in the Doc Lead's preview copy once `output/docs/preview.md` exists.
- [x] Write `output/design/NOTES.md`, including the accessibility checks you ran.
- [x] Run `python3 scripts/check_numbers.py output/design/draft/index.html`
- [x] Run `python3 scripts/banned_words.py output/design`
- [x] Run `python3 scripts/check_page.py output/design/draft/index.html` (the Reviewer will)
- [x] HEAVY: read `state/resources.txt`. If `ok`, append `start designer screenshot` to
      `state/heavy.log`, take both screenshots, append `end designer screenshot`.
      If it says `hold`, set `state: waiting` with the reason and stop.
- [x] All checks clean, then set `state: done`, `pct: 100`, one-line note. Then stop.

## Quality bar (from your role file)
- The three outcome chances come first, as one clear bar — "who is more likely to win" is
  answered in five seconds.
- Every number is from the fact sheet, in its `say as` form.
- Only tokens from `design/tokens.css`. The page title is exact.
- No club crests, logos or images. Team colour swatches are fine (`match.json` has the hex
  values; put them in via the token-based style you choose, not as new colour literals —
  see the warning below).
- Call the data-quality flags "data checks" — e.g. "Data checks: team sheets not confirmed;
  availability incomplete" — without explaining what they control.
- Card-face or layout changes outside this brief go in `NOTES.md` as **proposals**, not into
  the page.

## Three warnings from the Coordinator
1. `check_page.py` fails ANY colour literal that is not in `design/tokens.css`. The club
   colours in `match.json` (`e20520`, `0606fa`) are NOT tokens — putting them in the page
   will fail the check. Use the existing tokens to tell the two teams apart, and if you think
   the page genuinely needs club colours, put that in `NOTES.md` as a proposal for me to take
   to Son.
2. The vocabulary check bans ▇▇▇ language; **▇▇▇** and **▇▇▇** are on the list, which
   is easy to hit by accident in CSS or copy ("▇▇▇ up", "▇▇▇ case", a class named `▇▇▇`).
   Say "team sheets" for the starting elevens; the usual other word for that is banned.
   Do not paste raw flag names from `match.json` into the page — write them as data checks.
3. `check_numbers.py` reads the page's visible text and accepts only numbers traceable to the
   fact sheet or `match.json`. Avoid decorative numbers in visible text. Numbers inside
   `<style>` and comments are ignored, so CSS values are safe.

## Heavy step rule
Screenshots use the headless browser and count as heavy. Read `state/resources.txt` FIRST.
If it says `hold`, set `state: waiting` with the reason and stop until I wake you. Do not
take a screenshot while another heavy step is running.

## Never
Never use a number outside the fact sheet, never load anything from the internet into the
page, and never edit the Doc Lead's or the Reviewer's files.


---

# ROUND-2 SEND-BACK (from Son, at the publish gate)

Son held the publish gate on one issue: **contrast**. Review round 2 had already passed, and
your page is otherwise approved. Fix exactly what is listed here and change nothing else.

## Son's instruction, in his words
> "fix the contrast. The Everton segment of the outcome bar (and any other bar or swatch
> below 3:1 against its background) must reach at least 3:1, using only the existing tokens
> in `design/tokens.css`; no new tokens. Keep everything else as it is."

## Numbered fixes
1. **`.seg-away` (row 128) — the Everton segment of the outcome bar.** It uses
   `var(--loss-square)` (`#34464f`), which measures **1.79:1** against `--raised` and
   **1.90:1** against `--surface`. Raise it to **at least 3:1** against whatever it actually
   sits on, using only tokens already in `design/tokens.css`.
2. **`.sw-away` (row 102) — the Everton swatch** in the legend, the expected-goals rows and
   the form headings. Same token, same problem, same 3:1 requirement.
3. **Audit every other non-text element that carries meaning** — the other bar segments
   (`.seg-home`, `.seg-draw`), the `.sw-home` swatch, the W/D/L badge fills, and any border
   that is the only thing separating two meaningful areas. Anything below 3:1 against its own
   background must be fixed the same way. Report the measured ratio for each one.
4. **Record the new numbers in `output/design/NOTES.md`.** Replace the ▇▇▇ that currently
   says the Everton segment is 1.9:1 and outlined. For each bar segment and swatch, give the
   token used, the background it sits on, and the computed ratio.
5. **Retake both screenshots** so they show the fixed page. HEAVY STEP: read
   `state/resources.txt` first and log `start` / `end` in `state/heavy.log` as before.

## Constraints (do not break these)
- **No new tokens, and no edits to `design/tokens.css`.** Son was explicit. If you believe
  the brief is impossible within the existing tokens, set `state: blocked`, say why in your
  note, and stop — do not invent a colour. `check_page.py` fails any literal that is not
  already a token, so this is enforced either way.
- **Keep everything else as it is**: same layout, same section order, same copy, same title.
  This is a colour fix, not a redesign.
- The three outcome segments must still be **telling apart at a glance**. Note that
  `.seg-draw` already uses `--ink-faint`, so if you move Everton to a neighbouring grey the
  two may read as the same thing — that is a real problem to solve, not one to ignore. The
  outline (`--control-border`) may stay as a help, but it cannot be the thing that carries
  the 3:1 on its own.
- You may keep the chances printed as text. That is good practice, but it does not excuse a
  swatch below 3:1.

## Before you mark done
- [x] `python3 scripts/check_numbers.py output/design/draft/index.html`
- [x] `python3 scripts/banned_words.py output/design`
- [x] `python3 scripts/check_page.py output/design/draft/index.html`
- [x] NOTES.md lists the measured ratio for every bar segment and swatch.
- [x] Both screenshots retaken, heavy steps logged.
- [x] Set `state: done`, `pct: 100`, one-line note. Then stop.

## One warning from the Coordinator
The vocabulary check covers everything you write under `output/`, including `NOTES.md` — not
just the page. Round 1 was sent back for the word `▇▇▇` in another agent's log. When you
write up the ratios, say "row", "entry" or "step" rather than "▇▇▇", and avoid `▇▇▇` and
`▇▇▇`; all of those are on the list.


---

# ROUND-3 SEND-BACK (from Son, at the publish gate)

Your round-2 contrast fix was correct and the Reviewer passed it (round 3). Every fill now
clears 3:1 against its background. Son then asked for the **adjacent** segments to clear 3:1
against each other as well.

**I checked that and it is impossible with this palette — do not attempt it.** On this dark
theme a fill needs luminance >= 0.118 to clear 3:1 on the background, and a neighbour would
then need >= 0.455. The darkest usable fill is `--ink-faint` (0.249), the lightest `--ink-hi`
(0.922), so the best ratio available between any two usable fills is 3.25:1 — and that is the
only pair reaching 3:1 at all. The middle segment needs both neighbours 3:1 away, so it can
satisfy one side or the other, never both. All 720 orderings of the ten solid tokens were
checked: none work. The working is in `state/gate-1.md`.

Son was given that finding and chose a different fix, which is your task now.

## Son's decision
Separate the segments instead of recolouring them: **no two meaningful colour fills may be
adjacent.** Put background between them so adjacency contrast no longer applies. No new
tokens, no colour change.

## Numbered fixes
1. **Separate the three outcome bar segments** (`.seg-home`, `.seg-draw`, `.seg-away`) with a
   visible gap of a background token (`--bg`, `--surface` or `--raised`, whichever is the
   true background behind the bar). The gap must be wide enough to read as a deliberate
   separation at 375 px, not as a hairline. Today it is 3 px; your judgement on the right
   width, but say in NOTES.md what you chose and why.
2. **Keep the proportions honest.** The three segments still have to represent 51% / 24% /
   25% [F1][F2][F3]. If the gaps eat width, make sure the widths still read as those shares
   and are not visibly distorted. Say in NOTES.md how you handled it.
3. **Apply the same rule anywhere else two meaningful fills touch** — check the swatch rows,
   the W/D/L badge strips and the form tables. If any two meaningful fills are adjacent with
   less than 3:1 between them, separate them the same way. If none are, say so.
4. **Keep the round-2 colours exactly as they are.** `--accent` home, `--ink-faint` draw,
   `--ink-hi` away. This round is about separation, not colour.
5. **Update `output/design/NOTES.md`**: the gap width and reasoning, the confirmation that no
   two meaningful fills are now adjacent, and the existing per-element ratios kept up to date.
6. **Retake both screenshots.** HEAVY STEP: read `state/resources.txt` first (it currently
   says `ok`) and log `start` / `end` in `state/heavy.log`.

## Constraints
- **No new tokens and no edits to `design/tokens.css`.** Unchanged from last round.
- **Keep everything else as it is**: copy, layout, section order, title, and the round-2
  colours. This is a separation fix only.
- The bar must still be understandable at a glance, and its `aria-label` must still carry all
  three chances.

## Before you mark done
- [x] `python3 scripts/check_numbers.py output/design/draft/index.html`
- [x] `python3 scripts/banned_words.py output/design`
- [x] `python3 scripts/check_page.py output/design/draft/index.html`
- [x] NOTES.md updated per fix 5.
- [x] Both screenshots retaken, heavy steps logged.
- [x] Look at the mobile screenshot yourself and confirm the separation reads clearly at
      375 px. Say so in NOTES.md.
- [x] Set `state: done`, `pct: 100`, one-line note. Then stop.

## Reminder
The vocabulary check covers everything under `output/`, including NOTES.md. Use "row",
"entry" or "step" rather than "▇▇▇"; avoid `▇▇▇` and `▇▇▇`.
