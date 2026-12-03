#!/usr/bin/env python3
"""Check that every number in a deliverable comes from the fact sheet.

Accepted: a fact's value in any normal rendering (51%, 0.51, 1.63, 1.6,
10,000), scorelines and dates that appear in input/match.json, and a few
structural numbers listed in STRUCTURAL. Anything else is reported as
UNVERIFIED with its row number, so the Reviewer can send the work back.

usage: python3 scripts/check_numbers.py <file> [...]
exit 0 = every number traced, exit 1 = unverified numbers found
"""
import html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
facts = json.load(open(ROOT / "input/factsheet.json"))["facts"]
match = json.load(open(ROOT / "input/match.json"))
STRUCTURAL = {"30", "400", "1.00", "2026", "5", "3"}  # "30-second script", "~400 words", rating scale, season, "last 5", "3+ goals"

ok = {}
for f in facts:
    v = f["value"]
    forms = {str(v), f["say_as"], f["say_as"].rstrip("%")}
    if f["kind"] == "prob":
        forms |= {f"{round(v * 100)}", f"{v * 100:.1f}", f"{v * 100:.2f}", f"{round(v * 100)}%", f"{v:.2f}", f"{v}"}
    elif isinstance(v, float):
        forms |= {f"{v:.1f}", f"{v:.2f}"}
    else:
        forms |= {f"{v:,}"}
    for x in forms:
        ok[x.rstrip("%")] = f["id"]
for t in match["form"]:
    for g in t["games"]:
        ok[f"{g['team_score']}-{g['opponent_score']}"] = "form"
        ok[f"{g['opponent_score']}-{g['team_score']}"] = "form"
for g in match["head_to_head"]:
    ok[f"{g['home_score']}-{g['away_score']}"] = "h2h"
for s in match["forecast"]["top_scorelines"]:
    ok[s["score"]] = "scoreline"
kick = match["match"]["kickoff"]  # e.g. 2026-10-24T14:00Z
for part in re.findall(r"\d+", kick):
    ok[part] = ok[str(int(part))] = "kickoff"


def text_of(p):
    t = p.read_text(errors="ignore")
    if p.suffix == ".html":
        t = re.sub(r"(?is)<(style|script)\b.*?</\1>", " ", t)
        t = re.sub(r"(?s)<!--.*?-->", " ", t)
        t = re.sub(r"<[^>]+>", " ", t)
        t = html.unescape(t)
    t = t.replace("\u2013", "-").replace("\u2014", " ")  # en dash in scorelines
    t = re.sub(r"\[F\d+\]", " ", t)          # citations are fine
    t = re.sub(r"#[0-9a-fA-F]{3,8}\b", " ", t)  # colours in markdown
    return t


NUM = re.compile(r"(?<![\w.])\d+(?:-\d+)?(?:[.,]\d+)*%?")
bad = 0
for arg in sys.argv[1:]:
    p = pathlib.Path(arg)
    for n, row in enumerate(text_of(p).splitlines(), 1):
        for m in NUM.finditer(row):
            tok = m.group(0).rstrip("%").rstrip(".,")
            if tok in ok or tok in STRUCTURAL:
                continue
            bad += 1
            print(f"{p}:{n}: UNVERIFIED number '{m.group(0)}'  →  {row.strip()[:100]}")
print("numbers: all traced to the fact sheet" if not bad else f"numbers: {bad} unverified")
sys.exit(1 if bad else 0)
