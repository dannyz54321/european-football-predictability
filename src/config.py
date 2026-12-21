from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATABASE = ROOT / "data" / "database.sqlite"
CLEAN_DATA = ROOT / "data" / "matches_clean.csv"
MODELS = ROOT / "models"
OUTPUT = ROOT / "output"

# Cleaning rules
MIN_SEASON_MATCHES = 100    # smaller seasons are treated as incomplete
MAX_MARGIN = 0.2            # highest believable bookmaker margin

# The first season only warms up the ratings
TRAIN_START = "2009/2010"
VALIDATION_SEASON = "2014/2015"
TEST_SEASON = "2015/2016"

HOME_ADVANTAGE = 60                          # rating points
K_VALUES = [5, 10, 15, 20, 30]               # how far one result moves a rating
NEW_TEAM_RATINGS = [1350, 1400, 1450, 1500]  # start for teams that join later

# Season simulation: leagues where the title is settled by the matches in the database
SIMULATED_LEAGUES = ["England Premier League", "France Ligue 1", "Germany 1. Bundesliga", "Italy Serie A",
                     "Netherlands Eredivisie", "Portugal Liga ZON Sagres", "Spain LIGA BBVA"]
RATING_SPREAD = 25                           # uncertainty in ratings after the summer break

CLASSES = ["Away", "Draw", "Home"]           # alphabetical, the order scikit-learn uses
ODDS = ["odds_away", "odds_draw", "odds_home"]
