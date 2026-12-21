"""Clean the match data and report what each rule did.

Run on its own with: python -m src.clean
"""
import numpy as np
import pandas as pd

from src import data
from src.config import CLEAN_DATA, MAX_MARGIN, MIN_SEASON_MATCHES, ODDS


def clean(matches):
    """Return the cleaned matches and a report of how many each rule affected."""
    report = []

    def drop(rule, bad):
        nonlocal matches
        report.append((rule, "removed", int(bad.sum())))
        matches = matches[~bad]

    drop("Duplicate match", matches.duplicated(["date", "home_id", "away_id"]))
    drop("Missing or unreadable date", matches["date"].isna())
    drop("Missing or negative score", ~(matches[["home_goals", "away_goals"]] >= 0).all(axis=1))
    drop("Team listed against itself", matches["home_id"] == matches["away_id"])
    season_size = matches.groupby(["league", "season"])["match_id"].transform("size")
    drop("Incomplete season", season_size < MIN_SEASON_MATCHES)

    # Without usable odds a match cannot be compared with Bet365, but its result still counts
    matches = matches.copy()
    missing = matches[ODDS].isna().any(axis=1)
    margin = (1 / matches[ODDS]).sum(axis=1, skipna=False) - 1
    invalid = ~missing & ~margin.between(0, MAX_MARGIN)
    matches.loc[missing | invalid, ODDS] = np.nan
    report.append(("Impossible odds", "odds blanked", int(invalid.sum())))
    report.append(("No odds available", "kept", int(missing.sum())))

    matches["result"] = np.select([matches["home_goals"] > matches["away_goals"],
                                   matches["home_goals"] == matches["away_goals"]],
                                  ["Home", "Draw"], "Away")
    matches = matches.sort_values(["date", "match_id"]).reset_index(drop=True)
    return matches, pd.DataFrame(report, columns=["rule", "action", "matches"])


def check(matches):
    """Stop the run if the cleaned data is not safe to use."""
    problems = []
    if matches.empty:
        problems.append("no matches left after cleaning")
    if matches["match_id"].duplicated().any():
        problems.append("duplicate match IDs")
    if not matches["date"].is_monotonic_increasing:
        problems.append("matches are not in date order")
    if problems:
        raise ValueError("Data check failed: " + "; ".join(problems))


def run():
    """Load, clean, check and save the matches."""
    data.download()
    raw = data.load()
    matches, report = clean(raw)
    check(matches)
    matches.to_csv(CLEAN_DATA, index=False)
    print(report.to_string(index=False))
    print(f"{len(raw):,} matches loaded, {len(matches):,} kept")
    return matches


if __name__ == "__main__":
    run()
