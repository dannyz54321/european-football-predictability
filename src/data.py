"""Download the database and load the matches."""
import shutil
import sqlite3
from contextlib import closing
from pathlib import Path

import kagglehub
import pandas as pd

from src.config import DATABASE

QUERY = """
SELECT m.id AS match_id, l.name AS league, m.season, m.date,
       m.home_team_api_id AS home_id, ht.team_long_name AS home_team,
       m.away_team_api_id AS away_id, at.team_long_name AS away_team,
       m.home_team_goal AS home_goals, m.away_team_goal AS away_goals,
       m.B365H AS odds_home, m.B365D AS odds_draw, m.B365A AS odds_away
FROM Match m
JOIN League l ON l.id           = m.league_id
JOIN Team  ht ON ht.team_api_id = m.home_team_api_id
JOIN Team  at ON at.team_api_id = m.away_team_api_id
"""


def download():
    """Fetch the database from Kaggle if it is not here yet."""
    if DATABASE.exists():
        return
    folder = Path(kagglehub.dataset_download("hugomathien/soccer"))
    DATABASE.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(folder / "database.sqlite", DATABASE)


def load():
    with closing(sqlite3.connect(DATABASE)) as conn:
        matches = pd.read_sql_query(QUERY, conn)
    matches["date"] = pd.to_datetime(matches["date"], errors="coerce")
    return matches
