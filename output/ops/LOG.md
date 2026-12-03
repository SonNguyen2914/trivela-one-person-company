# Storage log (agent `storage`)

Budget: one heavy step at a time · `output/` under 5 MB total · no file in `output/` over 1 MB.

## 2026-12-03 01:42:06 PST · T1 resource check before the preview run
- Total `output/` size (`du -sk output`): 0 KB (budget 5120 KB)
- Files over 1 MB (`find output -type f -size +1024k`): none
- Largest file: all files are 0 bytes (`output/docs/.keep`, `output/final/.keep`, `output/ops/.keep`)
- Active heavy steps (unmatched `start` in `state/heavy.log`): none (log is empty)
- Decision: `ok`. The Designer may take one screenshot at a time. Each step starts with `start designer <step>` in `state/heavy.log` and ends with a matching `end` entry.

## 2026-12-03 02:05:41 PST · T1 round 2 re-check before the Designer retakes its screenshots
- Total `output/` size (`du -sk output`): 824 KB (budget 5120 KB)
- Files over 1 MB (`find output -type f -size +1024k`): none
- Largest file: `output/design/screenshot-desktop.png`, 409808 bytes (about 400 KB); next is `output/design/screenshot-mobile.png`, 381830 bytes (about 373 KB)
- Active heavy steps (`state/heavy.log`): none. Rows 1-2 are a start/end pair for designer screenshot (01:44:45 to 01:44:46), and rows 3-4 are a start/end pair for designer screenshot (01:45:25 to 01:45:25). Nothing is unmatched.
- Headroom: even if both replacement screenshots are added next to the old ones (about 0.8 MB more), `output/` would be about 1.6 MB, well under 5 MB. Each screenshot is well under 1 MB.
- Decision: `ok`. The Designer may retake its two screenshots, one at a time, with a `start designer <step>` entry before each and a matching `end` entry after it.

## 2026-12-03 03:36:39 PST · T1 closing check after publication
- Total `output/` size (`du -sk output`): 868 KB (budget 5120 KB). By folder: `design/` 820 KB, `final/` 36 KB, `docs/` 8 KB, `ops/` 4 KB.
- Files over 1 MB (`find output -type f -size +1024k`): none
- Largest file: `output/design/screenshot-desktop.png`, 409649 bytes (about 400 KB); next is `output/design/screenshot-mobile.png`, 381733 bytes (about 373 KB). Everything in `output/final/` is under 20 KB.
- Heavy steps (`state/heavy.log`): 8 rows, 4 start/end pairs, all `designer screenshot`: 01:44:45-01:44:46, 01:45:25-01:45:25, 02:07:08-02:07:09, 03:32:18-03:32:19. Every `start` has a matching `end`, and no pair overlaps another, so at most one heavy step ran at a time. Nothing is running now.
- Difference from the task: the task expected three pairs; the log has four. Two pairs come from the first run (01:44 and 01:45) and one from each of the two retakes (02:07 and 03:32). Both screenshot files carry the 03:32 time, so each retake seems to have logged its two screenshots as one step. This does not break the budget, but every step uses the same name (`screenshot`), so the log cannot show which screenshot each pair covers.
- Budget result: the run finished inside budget. One heavy step at a time: kept. `output/` under 5 MB: kept (868 KB at the end; it was 824 KB at the round 2 check). No file over 1 MB: kept. Writes outside this folder: none seen in `output/` or `state/`; I can only check inside this folder.
- Decision: `ok`. No heavy step is running and the budget has room. The run is closed.
