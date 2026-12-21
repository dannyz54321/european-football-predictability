# How Predictable Is European Football?

This project looks at how predictable football results are, using 25,979 matches from 11 European leagues (2008/09 to 2015/16). It covers home advantage, recent form, and how results compared with bookmakers' odds. It also includes a forecasting model, tested on a season it had not seen and compared with Bet365, and a simulation of the 2015/16 season.

**Tools:** SQL (SQLite), Python (pandas, scikit-learn, matplotlib), Power BI, Jupyter, pytest

The written report is in [report/findings.md](report/findings.md). The SQL analysis is in [notebooks/analysis.ipynb](notebooks/analysis.ipynb), and the model is explained step by step in [notebooks/forecasting.ipynb](notebooks/forecasting.ipynb). The season simulation is in [notebooks/season_simulation.ipynb](notebooks/season_simulation.ipynb).

## What the data shows

Strong favourites usually win, but not reliably. Outcomes that Bet365 priced below 1.5 came in 75.6% of the time, so about one in four did not.

Long odds were poor value. Betting the same amount on every outcome priced at 8 or more lost 26.8% of the money staked, compared with 2.1% for outcomes under 1.5.

![Return on stakes by odds band](output/longshots.png)

Whole seasons can also go against expectations. Leicester City won the 2015/16 Premier League with 81 points, 27.7 more than the odds implied and the largest gap of any team in the data.

![Teams that most beat expectations](output/expected_points.png)

Home advantage weakened over the period. Home wins fell from 47.1% of matches in 2008/09 to 43.9% in 2015/16, while away wins rose from 27.9% to 30.4%.

![Home and away wins by season](output/home_advantage.png)

## Can results be forecast?

The model gives each team an Elo rating, which rises and falls with its results, and turns the difference between two teams into the chance of a home win, draw or away win. It was built on seasons up to 2014/15 and tested on 2,905 matches from 2015/16.

| 2015/16 | Correct results | Log loss (lower is better) |
|---|---:|---:|
| Average home, draw and away rates | 44.3% | 1.0710 |
| Elo model | 50.4% | 0.9941 |
| Bet365 | 52.0% | 0.9781 |

Using past scores alone, the model gets most of the way from a simple average to the bookmaker. Recent form added almost nothing once team strength was known. By log loss, the Premier League was the hardest of the nine leagues to predict.

![Prediction error by league](output/forecast_by_league.png)

## How unlikely was Leicester's title?

The 2015/16 Premier League was simulated 100,000 times, using only what was known before the season began. Leicester won it 3 times, or about 1 in 33,000, and finished 15th on average. Checks on earlier seasons suggest that chances this small are slightly underestimated, but the title was still a remarkable result.

![Simulated and actual points, Premier League 2015/16](output/season_simulation.png)

## Dashboard

![Overview page of the Power BI dashboard](output/dashboard.png)

The Power BI dashboard has three pages: the forecast results by league, a match explorer that starts with the biggest upsets, and home advantage by season. Each page can be filtered by league.

To use it, download [football.pbix](dashboard/football.pbix) and open it in Power BI Desktop, which is free on Windows. The data is included in the file. Switzerland and Poland only have results on the home advantage page, as they were not part of the model test.

## Running the forecasting system

```
pip install -r requirements.txt
python run_pipeline.py
python predict.py "Leicester City" "Arsenal"
```

`run_pipeline.py` downloads the data (about 300 MB, first run only), cleans and checks it, tunes and tests the model, and saves the results. `predict.py` then gives the chances for any two teams in the same league, with the home team first:

```
Leicester City v Arsenal (England Premier League)
  Home win 31%   Draw 28%   Away win 41%
  Based on results up to May 2016
```

The code is in [src](src):

| File | Purpose |
|---|---|
| [data.py](src/data.py) | Downloads the database and loads the matches |
| [clean.py](src/clean.py) | Cleans and checks the matches, and reports what each rule removed |
| [elo.py](src/elo.py) | Calculates team ratings |
| [model.py](src/model.py) | Tunes, trains and tests the model |
| [simulate.py](src/simulate.py) | Plays out whole seasons using the model |
| [config.py](src/config.py) | Settings |

The cleaning can be run by itself with `python -m src.clean`. The source data is in good condition, so only 12 of the 25,979 matches are removed, all from Belgium's incomplete 2013/14 season.

`forecasting.ipynb` imports the same code, so the notebook and the pipeline always run the same model. `python -m pytest` runs the tests.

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

## Running the notebooks

1. Install the packages with `pip install -r requirements.txt`.
2. Open any notebook in the `notebooks` folder and run all cells.

The database is downloaded automatically if it is missing.

## About the data

The data comes from the [European Soccer Database](https://www.kaggle.com/datasets/hugomathien/soccer) by Hugo Mathien on Kaggle. The file is too large to include here.

It ends in 2016, so it does not describe football today, and predictions use team strengths from that point. Switzerland and Poland have no Bet365 odds and are left out of the betting results and the model test, and Belgium's 2013/14 season has only 12 matches. The data shows that home advantage fell, but not why.
