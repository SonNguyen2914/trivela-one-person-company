# T3 design notes: Arsenal vs Everton preview page (draft, round 3 segment separation)

Deliverable: `output/design/draft/index.html`. A single file with inline CSS and no external fonts, scripts, images or URLs.
Screenshots: `screenshot-mobile.png` (375 px wide) and `screenshot-desktop.png` (1280 px wide).

## Layout decisions (final for this draft)
- **Order:** `header` → `outlook` → `key-numbers` → `form` → `preview` → `data-note`. Each is a `<header>` or `<section>` with that id. Each section is labelled by its own `<h2>`.
- **Five-second answer:** the outlook comes straight after the teams. It is one bar with segments in the proportion of the win, draw and win chances, then the three percents in large type, then one plain sentence ("Arsenal are more likely to win, but it is far from certain"), then three short reasons (expected goals, the last five meetings, recent form).
- **Telling the teams apart without club colours:** Arsenal uses `--accent`, the draw uses `--ink-faint` and Everton uses `--ink-hi` (changed in round 2 from `--loss-square`, which was below 3:1; see the contrast table). The same swatches appear next to the team names in the header, the key numbers and the form cards.
- **Bar labels on a phone:** below 720 px the percent labels sit in a 1.3 : 1 : 1 grid so "24%" and "25%" never touch (they ran together at 375 px in my first screenshot). From 720 px up they sit under their bar segments (51 : 24 : 25).
- **Key numbers:** three cards: expected goals, both teams score, and the three likeliest scores. They form one column on a phone and three on desktop.
- **Form:** last five for each team, newest first, with W/D/L badges, home or away, the opponent's short code and the score. The last 5 meetings are written as "home team v away team" with the score read home side first, and results are from Arsenal's view. Dates are left out on purpose: the form and meeting dates are not in the fact sheet, so they would fail the number check.
- **Kickoff** is shown as "Saturday 24 October 2026 · 14:00 UTC". UK local time would bring in a number that is not in the fact sheet.
- **Preview text** is rendered from `output/docs/preview.md` by `output/design/tools/pull_preview.py`. That script only reads the Doc Lead's file. It turns each `[F#]` into a `data-fact="F#"` attribute on the cited number, so fans see no brackets but every number in the source still traces to its fact. My own numbers carry `data-fact` attributes too. Re-run the script if the copy changes.
- **Data note:** "forecast, not a promise", 10,000 simulated matches, and "Data checks: team sheets not confirmed; availability incomplete." No raw flag names, and nothing about what the checks control.

## Proposals (NOT in the page; for the Coordinator to take to Son)
1. **Club colours as tokens.** If Son wants real club identity, add two tokens to `design/tokens.css` (e.g. `--team-home`, `--team-away`) using the `match.json` values, with checked contrast. Everton's club colour is a saturated blue that would sit at low contrast on `--bg`, so it would need a light outline. Until then the page uses the existing tokens.
2. ~~A stronger Everton bar segment.~~ Resolved in round 2 with an existing token (`--ink-hi`). No new token is needed.
3. **Preview headline wording.** The Doc Lead's headline says "Arsenal favoured". That is a question for the Reviewer and Doc Lead, not for me. I render it unchanged.

## Accessibility checks I actually ran
- **Contrast, computed with the WCAG formula from the token hex values:**
  - `--ink-hi` on bg / surface / raised: 18.59 / 17.34 / 16.31
  - `--ink-mid`: 8.71 / 8.13 / 7.65
  - `--ink-faint`: 5.72 / 5.33 / 5.02
  - `--accent`: 13.49 on surface
  - `--warn`: 11.22 on surface
  - `--on-accent` on the W/D/L badges: `--up` 10.45, `--neg` 7.26, `--ink-faint` 5.72
  - Every text pair is at least 4.5:1.
- **Non-text contrast (round 2, Son's fix; every entry at least 3:1).** I measured every bar segment, swatch and badge against the background it sits on, using `output/design/tools/contrast.py`. The script reads `design/tokens.css` and blends `rgba()` tokens over their background.

  | element | token | sits on | ratio |
  |---|---|---|---|
  | `.seg-home` bar segment (Arsenal) | `--accent` | `--surface` (outlook card) | 13.49:1 |
  | `.seg-draw` bar segment (draw) | `--ink-faint` | `--surface` | 5.33:1 |
  | `.seg-away` bar segment (Everton) | `--ink-hi` (was `--loss-square`, 1.90:1) | `--surface` | 17.34:1 |
  | `.sw-home` swatch (header) | `--accent` | `--surface` | 13.49:1 |
  | `.sw-home` swatch (expected goals, form card) | `--accent` | `--raised` | 12.69:1 |
  | `.sw-away` swatch (header) | `--ink-hi` (was `--loss-square`, 1.90:1) | `--surface` | 17.34:1 |
  | `.sw-away` swatch (expected goals, form card) | `--ink-hi` (was `--loss-square`, 1.79:1) | `--raised` | 16.31:1 |
  | `.sw-draw` swatch (defined, not used in the page) | `--ink-faint` | `--surface` | 5.33:1 |
  | `.res-w` badge (win) | `--up` | `--raised` | 9.17:1 |
  | `.res-d` badge (draw) | `--ink-faint` | `--raised` | 5.02:1 |
  | `.res-l` badge (loss) | `--neg` | `--raised` | 6.37:1 |

  - **Telling the three segments apart:** draw grey (`--ink-faint`) against Everton (`--ink-hi`) is 3.25:1, and Arsenal is a different hue (cyan). The other light greys would have blurred into the draw: `--ink-mid` 1.52:1 and `--ink-low` 1.24:1 against `--ink-faint`. `--up`, `--neg` and `--warn` already mean win, loss and caveat on this page, so I did not use them for a team. `--ink-hi` is also the colour of Everton's large "25%", so the segment and its number match. Each segment now has an 8 px gap of `--surface` on each side (round 3, below), and every segment is far above 3:1 against that gap.
  - **The outline is gone:** the `--control-border` inset outline was removed from `.seg-away` and `.sw-away`. On an `--ink-hi` fill it added nothing, and the fill alone carries the contrast.
  - **Borders:** card borders (`--line`, 1.19:1 on `--bg`), list dividers (`--line`, 1.27:1 on `--raised`) and the outlook border (`--accent-dim`, 2.53:1 on `--bg`) are all below 3:1. None of them is the only thing separating two meaningful areas. Cards are separated by spacing and their own `<h2>`s, and list entries by their content (badge, opponent, score). So they are decorative, and I left them unchanged under "keep everything else as it is".
  - The chances are still printed as text next to the bar.
- **Separation of fills (round 3, Son's decision: no two meaningful fills may touch).** The colours are unchanged from round 2.
  - **What was wrong:** home | draw is 2.53:1 and draw | Everton is 3.25:1 between neighbours. The Coordinator showed in `state/gate-1.md` that no ordering of the existing tokens gets every adjacent pair to 3:1, so the segments are now kept apart instead of recoloured.
  - **Gap:** `gap: calc(var(--space) * 2)`, which is 8 px at every width. The gap shows the outlook card's own fill, `--surface`, which is the true background behind the bar. Each segment is rounded on its own (3 px), so the gaps read as deliberate breaks, not hairlines or rendering seams. The outer rounding and `overflow: hidden` on the bar were removed because each segment now has its own corners.
  - **Why 8 px:** the old 3 px was close to a hairline at 375 px. 8 px is two spacing steps, wide enough to read as a deliberate break on a phone (two gaps take 16 px of a 309 px bar, about 5%) without making the bar look like three separate charts. It also equals the wide-screen gap between the percent labels, so from 720 px up each percent still sits exactly under its own segment.
  - **Honest proportions:** the bar is a CSS grid with `51fr 24fr 25fr`. Grid takes the gaps off first and then splits the remaining width in exactly those shares, so the segments themselves stay 51 : 24 : 25. I measured the rendered segments in the new screenshots, counting pixels of each fill along one row of pixels:

    | screenshot | Arsenal | draw | Everton | gaps | shares |
    |---|---|---|---|---|---|
    | mobile (375 px) | 149 px | 71 px | 73 px | 8 px, 8 px | 50.9 / 24.2 / 24.9 |
    | desktop (1280 px) | 431 px | 203 px | 212 px | 8 px, 8 px | 50.9 / 24.0 / 25.1 |

    Both are within a pixel of 51 / 24 / 25 (rounding and anti-aliasing).
  - **Every other place two fills could meet:**
    - *Swatches:* there is one swatch per team name, in the header, the expected-goals card and the form card headings. Each swatch is 12 px with an 8 px margin, then the team's name, so no swatch touches another fill.
    - *W/D/L badges:* each badge is in its own list entry, stacked vertically. There are 8 px of padding above and below each entry and a 1 px divider between them, so neighbouring badges are at least 17 px apart, with `--raised` between them. They never touch.
    - *Stat cards and section cards:* these are surfaces, not meaningful fills, and they are separated by 12 px (inside sections) and 16–20 px (between sections) of the page or card fill.
    - So after this change **no two meaningful fills are adjacent anywhere on the page**, and no other separation was needed.
  - **Unchanged:** the bar keeps `role="img"` and `aria-label="Arsenal win 51%, draw 24%, Everton win 25%"`. The colours, copy, layout, section order and title are as they were in round 2.
  - **Checked at 375 px:** I looked at the new mobile screenshot (zoomed in on the outlook card). The two 8 px gaps read clearly as three separate blocks (cyan, grey, white), each with its own rounded corners, and the percent labels below are unchanged.
- **Headings:** exactly one `<h1>` (team names), `<h2>` per section, `<h3>` inside cards and the preview. No skipped levels (checked by `check_page.py`).
- **Non-visual access:** the bar has `role="img"` with an `aria-label` giving all three chances. W/D/L badges have `aria-label`s. Decorative swatches are `aria-hidden`. The kickoff is in a `<time datetime>` element. `<html lang="en-GB">` and a viewport meta are set.
- **375 px:** I looked at the mobile screenshot again in round 3. Nothing overflows sideways, the percent labels are separated, and the bar gaps read clearly.
- **Self-contained:** `check_page.py` finds no external URLs. The screenshots were taken with background networking disabled.

## Checks run before marking done
- `python3 scripts/check_numbers.py output/design/draft/index.html`
- `python3 scripts/banned_words.py output/design`
- `python3 scripts/check_page.py output/design/draft/index.html`
- Results are in the task note.
