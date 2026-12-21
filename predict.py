"""Predict one match from the saved model.

Usage: python predict.py "Arsenal" "Chelsea"    (home team first)
"""
import argparse
import sys

import joblib
import pandas as pd

from src.config import CLASSES, MODELS


def find_team(ratings, name):
    """Match a full or partial team name, ignoring case."""
    names = ratings["team"].str.lower()
    found = ratings[names == name.lower()]
    if found.empty:
        found = ratings[names.str.contains(name.lower(), regex=False)]
    if found.empty:
        sys.exit(f"No team matches '{name}'.")
    if len(found) > 1:
        options = ", ".join(f"{t.team} ({t.league})" for t in found.head(8).itertuples())
        sys.exit(f"'{name}' matches more than one team: {options}")
    return found.iloc[0]


def predict(home, away, model):
    elo = pd.DataFrame({"elo": [(home["elo"] - away["elo"]) / 100]})
    return dict(zip(CLASSES, model.predict_proba(elo)[0]))


def main():
    parser = argparse.ArgumentParser(description="Predict one match.")
    parser.add_argument("home", help="home team")
    parser.add_argument("away", help="away team")
    args = parser.parse_args()

    if not (MODELS / "model.joblib").exists():
        sys.exit("No saved model yet. Run: python run_pipeline.py")
    ratings = pd.read_csv(MODELS / "ratings.csv", parse_dates=["last_match"], encoding="utf-8-sig")
    model = joblib.load(MODELS / "model.joblib")

    home, away = find_team(ratings, args.home), find_team(ratings, args.away)
    if home["team_id"] == away["team_id"]:
        sys.exit("Choose two different teams.")
    if home["league"] != away["league"]:
        sys.exit("Both teams must be in the same league: ratings cannot be compared across leagues.")

    chances = predict(home, away, model)
    print(f"{home['team']} v {away['team']} ({home['league']})")
    print(f"  Home win {chances['Home']:.0%}   Draw {chances['Draw']:.0%}   Away win {chances['Away']:.0%}")
    oldest = min(home["last_match"], away["last_match"])
    print(f"  Based on results up to {oldest:%B %Y}")


if __name__ == "__main__":
    main()
