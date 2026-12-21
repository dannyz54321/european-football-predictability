"""Elo ratings: one strength score per team, updated after every match."""
import numpy as np

from src.config import HOME_ADVANTAGE


def run_elo(matches, k, new_team):
    """Return the ratings before each match (home, away) and the final ratings.

    Matches must be in date order.
    """
    ratings, before = {}, []
    first_season = matches["season"].iloc[0]

    for m in matches.itertuples():
        for team in (m.home_id, m.away_id):
            if team not in ratings:
                ratings[team] = 1500 if m.season == first_season else new_team
        before.append((ratings[m.home_id], ratings[m.away_id]))

        diff = ratings[m.home_id] - ratings[m.away_id]
        expected = 1 / (1 + 10 ** (-(diff + HOME_ADVANTAGE) / 400))
        actual = {"Home": 1, "Draw": 0.5, "Away": 0}[m.result]
        goals = max(abs(m.home_goals - m.away_goals), 1)
        change = k * np.log2(1 + goals) * (actual - expected)
        ratings[m.home_id] += change
        ratings[m.away_id] -= change

    home, away = np.array(before, dtype=float).T
    return home, away, ratings


def add_elo(matches, k, new_team):
    """Add pre-match ratings to a copy of the matches."""
    home, away, ratings = run_elo(matches, k, new_team)
    matches = matches.assign(home_elo=home, away_elo=away, elo=(home - away) / 100)
    return matches, ratings
