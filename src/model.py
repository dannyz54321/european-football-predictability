"""Tune, train and score the match model."""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import log_loss

from src.config import (CLASSES, K_VALUES, NEW_TEAM_RATINGS, ODDS, TEST_SEASON,
                        TRAIN_START, VALIDATION_SEASON)
from src.elo import add_elo

FEATURES = ["elo"]


def split(matches, season):
    """Earlier seasons for training, and one held-out season (matches with odds only)."""
    earlier = matches[(matches["season"] >= TRAIN_START) & (matches["season"] < season)]
    held_out = matches[(matches["season"] == season) & matches["odds_home"].notna()]
    return earlier, held_out


def train(matches, features=FEATURES):
    return LogisticRegression(max_iter=1000).fit(matches[features], matches["result"])


def validation_loss(matches, features=FEATURES):
    """Log loss on the validation season, after training on the seasons before it."""
    earlier, valid = split(matches, VALIDATION_SEASON)
    probs = train(earlier, features).predict_proba(valid[features])
    return log_loss(valid["result"], probs, labels=CLASSES)


def tune(matches):
    """Try every Elo setting on the validation season, best first."""
    matches = matches[matches["season"] < TEST_SEASON]    # the test season is never seen here
    rows = []
    for k in K_VALUES:
        for new_team in NEW_TEAM_RATINGS:
            rated, _ = add_elo(matches, k, new_team)
            rows.append((k, new_team, validation_loss(rated)))
    return pd.DataFrame(rows, columns=["k", "new_team", "log_loss"]).sort_values("log_loss", ignore_index=True)


def forecast(rated):
    """Forecast the test season with the baseline, the model and Bet365's odds."""
    earlier, test = split(rated, TEST_SEASON)
    average = earlier["result"].value_counts(normalize=True)[CLASSES].to_numpy()
    bet365 = 1 / test[ODDS].to_numpy()
    return test, {
        "Baseline": np.tile(average, (len(test), 1)),
        "Elo model": train(earlier).predict_proba(test[FEATURES]),
        "Bet365": bet365 / bet365.sum(axis=1, keepdims=True),    # margin removed
    }


def score(test, forecasts):
    """Log loss and % of results picked correctly for each forecast."""
    rows = {}
    for name, probs in forecasts.items():
        picks = np.array(CLASSES)[probs.argmax(axis=1)]
        rows[name] = {"log_loss": round(float(log_loss(test["result"], probs, labels=CLASSES)), 4),
                      "correct_pct": round(100 * float((picks == test["result"]).mean()), 1)}
    return pd.DataFrame(rows).T


def prediction_table(test, forecasts):
    table = test[["date", "league", "home_team", "away_team", "home_goals", "away_goals", "result"]].copy()
    for i, side in [(2, "home"), (1, "draw"), (0, "away")]:
        table[f"model_{side}"] = forecasts["Elo model"][:, i].round(3)
        table[f"bet365_{side}"] = forecasts["Bet365"][:, i].round(3)
    return table
