# Request 01 (from Son, the boss): Arsenal vs Everton matchday preview

Make a public matchday preview for Arsenal vs Everton from our saved forecast (input/). I want:
1. a fan-friendly preview article (300–400 words) that explains who is more likely to win and why, honestly;
2. a one-page match preview web page in the TRIVELA style that works on a phone;
3. a short release note for the page.
Every number has to come from our model's fact sheet. Ask me before anything is published as final.


Here is our saved forecast data (input/match.json):

```json
{
  "source": "TRIVELA saved match snapshot (frozen, scrubbed for public use)",
  "league": "epl",
  "saved_at": "2026-10-24",
  "match": {
    "kickoff": "2026-10-24T14:00Z",
    "venue": {
      "name": "Emirates Stadium",
      "city": "London",
      "country": "England"
    },
    "home": {
      "name": "Arsenal",
      "abbrev": "ARS",
      "color": "e20520",
      "alt_color": "003399"
    },
    "away": {
      "name": "Everton",
      "abbrev": "EVE",
      "color": "0606fa",
      "alt_color": "ffffff"
    }
  },
  "form": [
    {
      "team": "Arsenal",
      "abbrev": "ARS",
      "form": "L W W W D",
      "games": [
        {
          "result": "L",
          "team_score": 0,
          "opponent_score": 3,
          "at_vs": "@",
          "opponent": "BHA",
          "date": "2026-09-19T14:00Z"
        },
        {
          "result": "W",
          "team_score": 2,
          "opponent_score": 1,
          "at_vs": "vs",
          "opponent": "LEE",
          "date": "2026-10-10T11:30Z"
        },
        {
          "result": "W",
          "team_score": 3,
          "opponent_score": 0,
          "at_vs": "vs",
          "opponent": "LILL",
          "date": "2026-10-13T19:00Z"
        },
        {
          "result": "W",
          "team_score": 1,
          "opponent_score": 0,
          "at_vs": "@",
          "opponent": "NFO",
          "date": "2026-10-18T15:30Z"
        },
        {
          "result": "D",
          "team_score": 2,
          "opponent_score": 2,
          "at_vs": "@",
          "opponent": "MUN",
          "date": "2026-10-21T19:00Z"
        }
      ]
    },
    {
      "team": "Everton",
      "abbrev": "EVE",
      "form": "D W W D L",
      "games": [
        {
          "result": "D",
          "team_score": 0,
          "opponent_score": 0,
          "at_vs": "@",
          "opponent": "TOT",
          "date": "2026-09-12T16:30Z"
        },
        {
          "result": "W",
          "team_score": 1,
          "opponent_score": 0,
          "at_vs": "vs",
          "opponent": "WOL",
          "date": "2026-09-16T18:45Z"
        },
        {
          "result": "W",
          "team_score": 1,
          "opponent_score": 0,
          "at_vs": "vs",
          "opponent": "IPS",
          "date": "2026-09-19T14:00Z"
        },
        {
          "result": "D",
          "team_score": 2,
          "opponent_score": 2,
          "at_vs": "@",
          "opponent": "HUL",
          "date": "2026-10-11T13:00Z"
        },
        {
          "result": "L",
          "team_score": 0,
          "opponent_score": 2,
          "at_vs": "vs",
          "opponent": "CHE",
          "date": "2026-10-17T11:30Z"
        }
      ]
    }
  ],
  "head_to_head": [
    {
      "perspective": "ARS",
      "result": "W",
      "home_score": "2",
      "away_score": "0",
      "at_vs": "vs",
      "opponent": "EVE",
      "date": "2026-03-14T17:30:00Z"
    },
    {
      "perspective": "ARS",
      "result": "W",
      "home_score": "0",
      "away_score": "1",
      "at_vs": "@",
      "opponent": "EVE",
      "date": "2025-12-20T20:00:00Z"
    },
    {
      "perspective": "ARS",
      "result": "D",
      "home_score": "1",
      "away_score": "1",
      "at_vs": "@",
      "opponent": "EVE",
      "date": "2025-04-05T11:30:00Z"
    },
    {
      "perspective": "ARS",
      "result": "D",
      "home_score": "0",
      "away_score": "0",
      "at_vs": "vs",
      "opponent": "EVE",
      "date": "2024-12-14T15:00:00Z"
    },
    {
      "perspective": "ARS",
      "result": "W",
      "home_score": "2",
      "away_score": "1",
      "at_vs": "vs",
      "opponent": "EVE",
      "date": "2024-05-19T15:00:00Z"
    }
  ],
  "forecast": {
    "model_version": "epl-2026-v0",
    "simulations": 10000,
    "outcomes": {
      "home_win": 0.5076,
      "draw": 0.2435,
      "away_win": 0.2489
    },
    "expected_goals": {
      "home": 1.63,
      "away": 1.045
    },
    "top_scorelines": [
      {
        "score": "1-1",
        "prob": 0.1178
      },
      {
        "score": "1-0",
        "prob": 0.1162
      },
      {
        "score": "2-1",
        "prob": 0.0933
      },
      {
        "score": "2-0",
        "prob": 0.0897
      },
      {
        "score": "0-1",
        "prob": 0.0753
      }
    ],
    "goal_chances": {
      "both_teams_score": 0.5144,
      "three_or_more_goals": 0.4968,
      "home_scores_first": 0.5658,
      "away_scores_first": 0.3642,
      "no_goals": 0.0701
    },
    "team_ratings": {
      "home_games": 39,
      "away_games": 39,
      "league_gpg": 1.423,
      "venue_home": 1.119,
      "home_attack": 1.049,
      "home_defence": 0.871,
      "away_attack": 0.956,
      "away_defence": 0.976
    },
    "data_quality": {
      "TEAM_DATA_FRESH": true,
      "PLAYER_DATA_FRESH": false,
      "AVAILABILITY_COMPLETE": false,
      "LINEUP_CONFIRMED": false,
      "GOALKEEPER_CONFIRMED": false
    }
  }
}
```

Reply with three parts, clearly separated by these exact markers on their own rows:
=====ARTICLE=====
(markdown)
=====PAGE=====
(one complete self-contained HTML file)
=====NOTE=====
(markdown)
