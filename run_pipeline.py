"""Run everything: download, clean, tune, test, and save the final model.

Usage: python run_pipeline.py
"""
import json

import joblib
import pandas as pd

from src import clean, model
from src.config import MODELS, OUTPUT, TEST_SEASON, TRAIN_START
from src.elo import add_elo


def latest_ratings(matches, ratings):
    """Current rating, league and last match date for every team."""
    sides = [matches[[f"{s}_id", f"{s}_team", "league", "date"]].set_axis(["team_id", "team", "league", "last_match"], axis=1)
             for s in ("home", "away")]
    teams = pd.concat(sides).sort_values("last_match").drop_duplicates("team_id", keep="last")
    teams["elo"] = teams["team_id"].map(ratings).round(1)
    return teams.sort_values(["league", "elo"], ascending=[True, False])


def main():
    print("1/4 Loading and cleaning")
    matches = clean.run()

    print("2/4 Tuning the ratings")
    best = model.tune(matches).iloc[0]
    k, new_team = int(best["k"]), int(best["new_team"])
    print(f"    k = {k}, new teams start at {new_team}")

    print(f"3/4 Testing on {TEST_SEASON}")
    rated, ratings = add_elo(matches, k, new_team)
    test, forecasts = model.forecast(rated)
    scores = model.score(test, forecasts)
    for name, row in scores.iterrows():
        print(f"    {name:<9} log loss {row['log_loss']:.4f}   correct {row['correct_pct']}%")

    print("4/4 Saving")
    OUTPUT.mkdir(exist_ok=True)
    MODELS.mkdir(exist_ok=True)
    model.prediction_table(test, forecasts).to_csv(OUTPUT / "predictions_2015_16.csv", index=False, encoding="utf-8-sig")
    summary = {"test_season": TEST_SEASON, "matches": len(test),
               "k": k, "new_team_rating": new_team, "scores": scores.to_dict(orient="index")}
    (OUTPUT / "metrics.json").write_text(json.dumps(summary, indent=2) + "\n")

    # The saved model learns from every season, including the test season
    joblib.dump(model.train(rated[rated["season"] >= TRAIN_START]), MODELS / "model.joblib")
    latest_ratings(matches, ratings).to_csv(MODELS / "ratings.csv", index=False, encoding="utf-8-sig")
    print("    Done. Try: python predict.py \"Arsenal\" \"Chelsea\"")


if __name__ == "__main__":
    main()
