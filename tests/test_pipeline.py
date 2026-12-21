"""Run with: python -m pytest"""
import numpy as np
import pandas as pd
import pytest

from src.clean import check, clean
from src.elo import add_elo
from src.model import train
from src.simulate import final_table, prepare, simulate, summarise


@pytest.fixture
def raw():
    """Two made-up seasons with six teams."""
    rng = np.random.default_rng(0)
    rows = []
    for season, start in [("2008/2009", "2008-08-01"), ("2009/2010", "2009-08-01")]:
        for i in range(120):
            home, away = rng.choice(6, 2, replace=False)
            rows.append({"match_id": len(rows), "league": "Test", "season": season,
                         "date": pd.Timestamp(start) + pd.Timedelta(days=i),
                         "home_id": home, "home_team": f"Team {home}", "away_id": away, "away_team": f"Team {away}",
                         "home_goals": rng.integers(0, 5), "away_goals": rng.integers(0, 4),
                         "odds_home": 2.0, "odds_draw": 3.4, "odds_away": 3.8})
    return pd.DataFrame(rows)


def test_clean_removes_duplicates_and_partial_seasons(raw):
    partial = raw.head(5).assign(season="2010/2011", match_id=range(900, 905),
                                 date=pd.date_range("2010-08-01", periods=5))
    cleaned, report = clean(pd.concat([raw, raw.head(3), partial], ignore_index=True))
    assert len(cleaned) == len(raw)
    assert "2010/2011" not in set(cleaned["season"])
    counts = report.set_index("rule")["matches"]
    assert counts["Duplicate match"] == 3
    assert counts["Incomplete season"] == 5


def test_bad_odds_are_removed_but_the_match_is_kept(raw):
    raw.loc[0, "odds_home"] = 50.0      # the three chances now add up to less than 1
    cleaned, _ = clean(raw)
    assert len(cleaned) == len(raw)
    assert cleaned.loc[cleaned["match_id"] == 0, "odds_home"].isna().all()


def test_check_stops_on_bad_data(raw):
    cleaned, _ = clean(raw)
    check(cleaned)
    with pytest.raises(ValueError, match="date order"):
        check(cleaned.iloc[::-1])


def test_ratings_do_not_use_future_results(raw):
    matches, _ = clean(raw)
    changed = matches.copy()
    changed.loc[150:, ["home_goals", "away_goals", "result"]] = [9, 0, "Home"]
    before, _ = add_elo(matches, 20, 1400)
    after, _ = add_elo(changed, 20, 1400)
    assert np.allclose(before.loc[:150, "elo"], after.loc[:150, "elo"])
    assert not np.allclose(before["elo"], after["elo"])


def test_stronger_teams_get_better_chances():
    rng = np.random.default_rng(1)
    elo = rng.normal(0, 2, 3000)
    result = np.where(elo + rng.normal(0, 1, 3000) > 0.5, "Home", np.where(elo + rng.normal(0, 1, 3000) < -0.5, "Away", "Draw"))
    model = train(pd.DataFrame({"elo": elo, "result": result}))
    probs = model.predict_proba(pd.DataFrame({"elo": [-2.0, 0.0, 2.0]}))
    assert np.allclose(probs.sum(axis=1), 1)
    assert list(model.classes_) == ["Away", "Draw", "Home"]
    assert probs[0, 2] < probs[1, 2] < probs[2, 2]


@pytest.fixture
def league():
    """Three seasons of four teams playing each other home and away. Team 0 is the best, team 3 the worst."""
    rng = np.random.default_rng(2)
    rows = []
    for year in (2008, 2009, 2010):
        for home in range(4):
            for away in range(4):
                if home != away:
                    gap = int(np.clip(rng.normal(away - home, 1), -3, 3))
                    rows.append({"match_id": len(rows), "season": f"{year}/{year + 1}",
                                 "date": pd.Timestamp(f"{year}-08-01") + pd.Timedelta(days=len(rows) % 12),
                                 "home_id": home, "home_team": f"Team {home}", "away_id": away, "away_team": f"Team {away}",
                                 "home_goals": max(gap, 0), "away_goals": max(-gap, 0),
                                 "result": "Home" if gap > 0 else "Away" if gap < 0 else "Draw"})
    return pd.DataFrame(rows)


def test_simulated_seasons_add_up(league):
    fixtures = league[league["season"] == "2010/2011"]
    simulated = simulate(fixtures, prepare(league, "2010/2011", 20, 1400), 20, 1400, spread=25, runs=300)
    teams, points, positions = simulated
    assert (np.sort(positions, axis=1) == [1, 2, 3, 4]).all()
    assert (points.sum(axis=1) >= 2 * len(fixtures)).all() and (points.sum(axis=1) <= 3 * len(fixtures)).all()
    assert np.isclose(summarise(fixtures, simulated)["title"].sum(), 1)
    assert points[:, 0].mean() > points[:, 3].mean()


def test_simulation_does_not_use_the_season_it_predicts(league):
    changed = league.copy()
    changed.loc[changed["season"] == "2010/2011", ["home_goals", "away_goals", "result"]] = [0, 9, "Away"]
    runs = []
    for matches in (league, changed):
        fixtures = matches[matches["season"] == "2010/2011"]
        runs.append(simulate(fixtures, prepare(matches, "2010/2011", 20, 1400), 20, 1400, spread=25, runs=100))
    assert (runs[0][1] == runs[1][1]).all()
    assert not final_table(league[league["season"] == "2010/2011"]).equals(final_table(changed[changed["season"] == "2010/2011"]))
