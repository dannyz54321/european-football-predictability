"""Play out a league season many times, using only what was known before it started."""
import numpy as np
import pandas as pd
from joblib import Parallel, delayed

from src.config import HOME_ADVANTAGE, SIMULATED_LEAGUES, TRAIN_START
from src.elo import add_elo
from src.model import train

OUTCOMES = {"Home": (3, 0, 1.0), "Draw": (1, 1, 0.5), "Away": (0, 3, 0.0)}   # home points, away points, Elo score


def prepare(matches, season, k, new_team):
    """Ratings, match model and winning margins from the seasons before this one."""
    rated, ratings = add_elo(matches[matches["season"] < season], k, new_team)
    rated = rated[rated["season"] >= TRAIN_START]
    margin = (rated["home_goals"] - rated["away_goals"]).abs()
    margins = {r: margin[rated["result"] == r].to_numpy() for r in OUTCOMES}
    return ratings, train(rated), margins


def simulate(fixtures, prepared, k, new_team, spread=0, runs=10_000, seed=42):
    """Return the teams, their points and their finishing positions in every run.

    Ratings keep moving within each run, following that run's own results.
    `spread` is the uncertainty in the starting ratings, in rating points.
    """
    ratings, model, margins = prepared
    rng = np.random.default_rng(seed)
    teams = np.unique(fixtures[["home_id", "away_id"]])
    index = {t: i for i, t in enumerate(teams)}
    elo = np.array([ratings.get(t, new_team) for t in teams], dtype=float)
    elo = elo + rng.normal(0, 1, (runs, len(teams))) * spread
    points, goals = np.zeros((runs, len(teams))), np.zeros((runs, len(teams)))

    for home_id, away_id in fixtures[["home_id", "away_id"]].itertuples(index=False):
        h, a = index[home_id], index[away_id]
        diff = elo[:, h] - elo[:, a]
        chances = model.predict_proba(pd.DataFrame({"elo": diff / 100}))       # away, draw, home
        draw = rng.random(runs)
        result = np.where(draw < chances[:, 0], "Away", np.where(draw < chances[:, :2].sum(axis=1), "Draw", "Home"))

        margin, score = np.zeros(runs), np.zeros(runs)
        for name, (home_points, away_points, elo_score) in OUTCOMES.items():
            chosen = result == name
            points[chosen, h] += home_points
            points[chosen, a] += away_points
            score[chosen] = elo_score
            margin[chosen] = rng.choice(margins[name], chosen.sum())
        signed = np.where(result == "Home", margin, -margin)
        goals[:, h] += signed
        goals[:, a] -= signed

        expected = 1 / (1 + 10 ** (-(diff + HOME_ADVANTAGE) / 400))
        change = k * np.log2(1 + np.maximum(margin, 1)) * (score - expected)
        elo[:, h] += change
        elo[:, a] -= change

    # Rank on points, then goal difference, then at random
    order = np.argsort(-(points * 1000 + goals + rng.random(points.shape) / 2), axis=1)
    positions = np.empty_like(order)
    np.put_along_axis(positions, order, np.arange(1, len(teams) + 1)[None, :], axis=1)
    return teams, points, positions


def final_table(fixtures):
    """The real table: points and position for each team."""
    diff = fixtures["home_goals"] - fixtures["away_goals"]
    home = pd.DataFrame({"team_id": fixtures["home_id"], "team": fixtures["home_team"], "goals": diff,
                         "points": np.select([diff > 0, diff == 0], [3, 1], 0)})
    away = pd.DataFrame({"team_id": fixtures["away_id"], "team": fixtures["away_team"], "goals": -diff,
                         "points": np.select([diff < 0, diff == 0], [3, 1], 0)})
    table = pd.concat([home, away]).groupby(["team_id", "team"], as_index=False).sum()
    table = table.sort_values(["points", "goals"], ascending=False, ignore_index=True)
    table["position"] = table.index + 1
    return table


def summarise(fixtures, simulated):
    """Chances for each team, next to what really happened."""
    teams, points, positions = simulated
    chances = pd.DataFrame({
        "team_id": teams,
        "expected_points": points.mean(axis=0),
        "low": np.percentile(points, 5, axis=0),
        "high": np.percentile(points, 95, axis=0),
        "title": (positions == 1).mean(axis=0),
        "top_four": (positions <= 4).mean(axis=0),
        "bottom_three": (positions > len(teams) - 3).mean(axis=0),
    })
    return final_table(fixtures).merge(chances, on="team_id")


def points_error(actual, points):
    """Average error of the simulated points (CRPS). Lower is better."""
    runs = len(points)
    weights = 2 * np.arange(1, runs + 1) - runs - 1
    spread = weights @ np.sort(points, axis=0) / runs ** 2
    return np.abs(points - actual).mean(axis=0) - spread


def season_chances(matches, season, k, new_team, spread, runs):
    """Simulate one season in every league with a complete fixture list."""
    prepared = prepare(matches, season, k, new_team)
    tables = []
    for league in SIMULATED_LEAGUES:
        fixtures = matches[(matches["season"] == season) & (matches["league"] == league)]
        teams = fixtures["home_id"].nunique()
        if len(fixtures) != teams * (teams - 1):
            continue
        simulated = simulate(fixtures, prepared, k, new_team, spread, runs)
        table = summarise(fixtures, simulated)
        actual = table.set_index("team_id")["points"].loc[simulated[0]].to_numpy()
        error = dict(zip(simulated[0], points_error(actual, simulated[1])))
        tables.append(table.assign(league=league, season=season, spread=spread,
                                   error=table["team_id"].map(error)))
    return pd.concat(tables, ignore_index=True)


def backtest(matches, seasons, spreads, k, new_team, runs=2000):
    """Simulate past seasons, each time using only the seasons before it."""
    jobs = [delayed(season_chances)(matches, season, k, new_team, spread, runs)
            for spread in spreads for season in seasons]
    return pd.concat(Parallel(n_jobs=4)(jobs), ignore_index=True)
