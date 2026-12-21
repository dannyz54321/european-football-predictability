# How Predictable Is European Football?

This project looks at how predictable football results are, using 25,979 matches from 11 European leagues (2008/09 to 2015/16). It covers home advantage, recent form, and how results compared with bookmakers' odds.

**Tools:** SQL (SQLite), Python (pandas, matplotlib), Jupyter

The written report is in [report/findings.md](report/findings.md), and the queries and charts are in [notebooks/analysis.ipynb](notebooks/analysis.ipynb).

## What the data shows

Strong favourites usually win, but not reliably. Outcomes that Bet365 priced below 1.5 came in 75.6% of the time, so about one in four did not.

Long odds were poor value. Betting the same amount on every outcome priced at 8 or more lost 26.8% of the money staked, compared with 2.1% for outcomes under 1.5.

![Return on stakes by odds band](output/longshots.png)

Whole seasons can also go against expectations. Leicester City won the 2015/16 Premier League with 81 points, 27.7 more than the odds implied and the largest gap of any team in the data.

![Teams that most beat expectations](output/expected_points.png)

Home advantage weakened over the period. Home wins fell from 47.1% of matches in 2008/09 to 43.9% in 2015/16, while away wins rose from 27.9% to 30.4%.

![Home and away wins by season](output/home_advantage.png)

## SQL files

| File | Contents | SQL used |
|---|---|---|
| [00_explore.sql](sql/00_explore.sql) | Table sizes, sample matches and leagues | Joins, aggregation |
| [01_data_quality.sql](sql/01_data_quality.sql) | Missing odds and incomplete seasons | Conditional aggregation |
| [02_views.sql](sql/02_views.sql) | League tables rebuilt from match results | Views, `UNION ALL`, `RANK` |
| [03_home_advantage.sql](sql/03_home_advantage.sql) | Home and away wins by season | CTE, `LAG` |
| [04_recent_form.sql](sql/04_recent_form.sql) | Win rate by form over the last five matches | Rolling window |
| [05_unbeaten_runs.sql](sql/05_unbeaten_runs.sql) | Longest unbeaten league runs | Gaps and islands |
| [06_longshots.sql](sql/06_longshots.sql) | Betting returns by odds | `CASE`, `UNION ALL` |
| [07_expected_points.sql](sql/07_expected_points.sql) | Actual points against points implied by the odds | Multiple CTEs |

Files 04, 05 and 07 need the temporary views from `02_views.sql`, so run that file first in the same session.

## Running the notebook

1. Install the packages with `pip install -r requirements.txt`.
2. In `notebooks/analysis.ipynb`, set `project` under "Loading the data" to the folder where the repo is saved.
3. Run all cells. The first run downloads the database (about 300 MB) from Kaggle.

## About the data

The data comes from the [European Soccer Database](https://www.kaggle.com/datasets/hugomathien/soccer) by Hugo Mathien on Kaggle. The file is too large to include here.

It ends in 2016, so it does not describe football today. Switzerland and Poland have no Bet365 odds and are left out of the betting results, and Belgium's 2013/14 season has only 12 matches. The data shows that home advantage fell, but not why.
