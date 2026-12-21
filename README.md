# How Predictable Is European Football?

SQL analysis of 25,979 matches from 11 European leagues (2008/09 to 2015/16), covering home advantage, recent form and how results compared with bookmakers' odds.

**Tools:** SQL (SQLite), Python (pandas, matplotlib), Jupyter

**Findings report:** [report/findings.md](report/findings.md)

**Full analysis:** [notebooks/analysis.ipynb](notebooks/analysis.ipynb)

## Key findings

### 1. Longshots are the worst bets
Betting the same amount on every outcome at odds of 8 or more lost 26.8% of the money staked, against 2.1% for heavy favourites (odds under 1.5).

![Return on stakes by odds band](output/longshots.png)

### 2. Leicester City's 2015/16 title was the biggest surprise
Leicester finished with 81 points, 27.7 more than Bet365's odds implied. That is the largest gap of any team in any season covered.

![Teams that most beat expectations](output/expected_points.png)

### 3. Home advantage got smaller
Home wins fell from 47.1% of matches in 2008/09 to 43.9% in 2015/16, while away wins rose from 27.9% to 30.4%.

![Home and away wins by season](output/home_advantage.png)

## SQL files

| File | Question | Techniques |
|---|---|---|
| [00_explore.sql](sql/00_explore.sql) | What is in the database? | Joins, aggregation |
| [01_data_quality.sql](sql/01_data_quality.sql) | Where are the gaps? | Conditional aggregation |
| [02_views.sql](sql/02_views.sql) | Can the league tables be rebuilt from results? | Views, `UNION ALL`, `RANK` |
| [03_home_advantage.sql](sql/03_home_advantage.sql) | Is home advantage shrinking? | CTE, `LAG` |
| [04_recent_form.sql](sql/04_recent_form.sql) | Does form predict the next match? | Rolling window |
| [05_unbeaten_runs.sql](sql/05_unbeaten_runs.sql) | What were the longest unbeaten runs? | Gaps and islands |
| [06_longshots.sql](sql/06_longshots.sql) | Do longshots pay off? | `CASE` bands, return on stakes |
| [07_expected_points.sql](sql/07_expected_points.sql) | Which teams beat expectations? | Multiple CTEs, odds to probabilities |

Files 04, 05 and 07 use the temporary views in `02_views.sql`, so run that file first in the same session.

## How to run it

1. Install the packages: `pip install -r requirements.txt`
2. Open `notebooks/analysis.ipynb` and change `project` in the first code cell to the folder where you saved this repo.
3. Run all cells. The first run downloads the database (about 300 MB) from Kaggle.

## Data and limitations

Data: [European Soccer Database](https://www.kaggle.com/datasets/hugomathien/soccer) by Hugo Mathien on Kaggle. It is not included in this repo because of its size.

- The data ends in 2016, so it does not describe football today.
- Switzerland and Poland have no Bet365 odds, so findings 1 and 2 leave them out.
- Belgium's 2013/14 season has only 12 matches.
- The data shows that home advantage fell, but not why.
