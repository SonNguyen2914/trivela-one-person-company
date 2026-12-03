#!/usr/bin/env python3
"""Turn a saved TRIVELA match snapshot into a clean, public input file.

Whitelist, not blacklist: only the fields listed here are copied. A second
pass then fails loudly if any key outside the allowed set, or any long
code-like identifier string, survived.

usage: python3 scripts/scrub.py <snapshot.json> input/match.json
"""
import json, re, sys

ALLOWED_KEYS = {
    "source", "league", "saved_at", "match", "kickoff", "venue", "name", "city", "country", "home", "away",
    "abbrev", "color", "alt_color", "form", "team", "games", "result", "team_score", "opponent_score", "at_vs",
    "opponent", "date", "head_to_head", "perspective", "home_score", "away_score", "forecast", "model_version",
    "simulations", "outcomes", "home_win", "draw", "away_win", "expected_goals", "top_scorelines", "score", "prob",
    "goal_chances", "both_teams_score", "three_or_more_goals", "home_scores_first", "away_scores_first", "no_goals",
    "team_ratings", "home_games", "away_games", "league_gpg", "venue_home", "home_attack", "home_defence",
    "away_attack", "away_defence", "data_quality", "TEAM_DATA_FRESH", "PLAYER_DATA_FRESH", "AVAILABILITY_COMPLETE",
    "LINEUP_CONFIRMED", "GOALKEEPER_CONFIRMED",
}
CODE_LIKE = re.compile(r"^[A-Z0-9]{2,}-[A-Z0-9-]{6,}$")  # long exchange-style identifiers never belong here


def team(t):
    return {k: t.get(k) for k in ("name", "abbrev", "color", "alt_color")}


def game(g):
    return {k: g.get(k) for k in ("result", "team_score", "opponent_score", "at_vs", "opponent", "date")}


def h2h(g):
    return {k: g.get(k) for k in ("perspective", "result", "home_score", "away_score", "at_vs", "opponent", "date")}


def scrub(d):
    m = d["match"]
    run = (d.get("model") or {}).get("primary") or (d.get("model") or {}).get("latest") or {}
    p = run.get("props", {})
    venue = (d.get("venue_class") or {}).get("venue") or {}
    sc = m.get("scouting", {})
    return {
        "source": "TRIVELA saved match snapshot (frozen, scrubbed for public use)",
        "league": (d.get("_demo") or {}).get("league"),
        "saved_at": (d.get("_demo") or {}).get("saved_at"),
        "match": {
            "kickoff": m.get("date"),
            "venue": {"name": venue.get("name") or m.get("venue"), "city": venue.get("city"), "country": venue.get("country")},
            "home": team(m["home"]),
            "away": team(m["away"]),
        },
        "form": [
            {"team": f.get("team"), "abbrev": f.get("abbrev"), "form": f.get("form"), "games": [game(g) for g in f.get("games", [])]}
            for f in sc.get("last_five", [])
        ],
        "head_to_head": [h2h(g) for g in sc.get("head_to_head", [])],
        "forecast": {
            "model_version": (d.get("model") or {}).get("model_version"),
            "simulations": run.get("n_simulations"),
            "outcomes": run.get("outcomes"),
            "expected_goals": run.get("xg"),
            "top_scorelines": run.get("scorelines", [])[:5],
            "goal_chances": {
                "both_teams_score": p.get("btts"),
                "three_or_more_goals": p.get("over_2_5"),
                "home_scores_first": p.get("home_first_goal"),
                "away_scores_first": p.get("away_first_goal"),
                "no_goals": p.get("no_goal"),
            },
            "team_ratings": run.get("basis"),
            "data_quality": run.get("input_quality"),
        },
    }


def audit(o, path="$"):
    bad = []
    if isinstance(o, dict):
        for k, v in o.items():
            if k not in ALLOWED_KEYS:
                bad.append(f"{path}.{k}")
            bad += audit(v, f"{path}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            bad += audit(v, f"{path}[{i}]")
    elif isinstance(o, str) and CODE_LIKE.search(o):
        bad.append(f"{path} = {o!r}")
    return bad


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    clean = scrub(json.load(open(src)))
    problems = audit(clean)
    if problems:
        sys.exit("scrub failed, unexpected content survived:\n  " + "\n  ".join(problems))
    json.dump(clean, open(dst, "w"), indent=2)
    print(f"wrote {dst}: clean ({len(json.dumps(clean))} bytes)")
