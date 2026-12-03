#!/usr/bin/env python3
"""Give every number the team may publish a stable id (F1, F2, ...).

Writers cite facts as [F3]; the Reviewer checks every number in the output
against this sheet with scripts/check_numbers.py.

usage: python3 scripts/factsheet.py input/match.json input/factsheet
       (writes input/factsheet.json and input/factsheet.md)
"""
import json, sys

d = json.load(open(sys.argv[1]))
out = sys.argv[2]
home, away = d["match"]["home"]["name"], d["match"]["away"]["name"]
f = d["forecast"]
src = f"TRIVELA forecast model {f['model_version']} ({f['simulations']:,} simulated matches)"
facts, notes = [], []


def half_up(v):
    from decimal import Decimal, ROUND_HALF_UP
    return str(Decimal(str(v)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def add(label, value, kind, source=src):
    if value is None:
        return
    facts.append({"id": f"F{len(facts) + 1}", "label": label, "value": value, "kind": kind,
                  "say_as": f"{round(value * 100)}%" if kind == "prob" else (half_up(value) if isinstance(value, float) else str(value)), "source": source})


o, xg, gc, r = f["outcomes"], f["expected_goals"], f["goal_chances"], f["team_ratings"]
add(f"{home} win chance", o["home_win"], "prob")
add("Draw chance", o["draw"], "prob")
add(f"{away} win chance", o["away_win"], "prob")
add(f"{home} expected goals", xg["home"], "goals")
add(f"{away} expected goals", xg["away"], "goals")
add("Both teams score chance", gc["both_teams_score"], "prob")
add("Three or more goals chance", gc["three_or_more_goals"], "prob")
add(f"{home} scores first chance", gc["home_scores_first"], "prob")
add(f"{away} scores first chance", gc["away_scores_first"], "prob")
add("No goals chance", gc["no_goals"], "prob")
for s in f["top_scorelines"][:3]:
    add(f"Exact score {s['score']} chance", s["prob"], "prob")
add(f"{home} attack rating (1.00 = league average)", r["home_attack"], "rating")
add(f"{home} defence rating (lower is better)", r["home_defence"], "rating")
add(f"{away} attack rating (1.00 = league average)", r["away_attack"], "rating")
add(f"{away} defence rating (lower is better)", r["away_defence"], "rating")
add("League average goals per game", r["league_gpg"], "goals")
add("Simulated matches", f["simulations"], "count")
form_src = "Last five league and cup results"
for t in d["form"]:
    w = sum(1 for g in t["games"] if g["result"] == "W")
    gf = sum(g["team_score"] or 0 for g in t["games"])
    ga = sum(g["opponent_score"] or 0 for g in t["games"])
    add(f"{t['team']} wins in last five", w, "count", form_src)
    add(f"{t['team']} goals scored in last five", gf, "count", form_src)
    add(f"{t['team']} goals conceded in last five", ga, "count", form_src)
    notes.append(f"{t['team']} form, oldest to newest: {t['form']}")
h = d["head_to_head"]
add(f"{home} wins in last {len(h)} meetings", sum(1 for g in h if g["result"] == "W"), "count", "Head to head")
add(f"Draws in last {len(h)} meetings", sum(1 for g in h if g["result"] == "D"), "count", "Head to head")
add(f"{away} wins in last {len(h)} meetings", sum(1 for g in h if g["result"] == "L"), "count", "Head to head")
q = f.get("data_quality") or {}
if q.get("LINEUP_CONFIRMED") is False:
    notes.append("Team sheets are not confirmed yet.")
if q.get("AVAILABILITY_COMPLETE") is False:
    notes.append("Injury and availability data is incomplete.")

sheet = {"match": f"{home} vs {away}", "kickoff": d["match"]["kickoff"], "venue": d["match"]["venue"],
         "facts": facts, "notes": notes}
json.dump(sheet, open(out + ".json", "w"), indent=2)
md = [f"# Fact sheet: {home} vs {away}", "", f"Kickoff {d['match']['kickoff']} · {d['match']['venue']['name']}, {d['match']['venue']['city']}", "",
      "Cite every number as [F#]. Say probabilities as whole percents (the `say as` column). No other numbers may be published.", "",
      "| id | fact | say as | source |", "|---|---|---|---|"]
md += [f"| {x['id']} | {x['label']} | {x['say_as']} | {x['source']} |" for x in facts]
md += ["", "## Notes (no numbers)", ""] + [f"- {n}" for n in notes]
open(out + ".md", "w").write("\n".join(md) + "\n")
print(f"wrote {out}.json / .md with {len(facts)} facts")
