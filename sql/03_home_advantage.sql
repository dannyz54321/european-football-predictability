-- Is home advantage shrinking?

WITH by_season AS (
    SELECT season,
           ROUND(100.0 * AVG(home_team_goal > away_team_goal), 1) AS home_win_pct,
           ROUND(100.0 * AVG(home_team_goal < away_team_goal), 1) AS away_win_pct
    FROM Match
    GROUP BY season
)
SELECT *, ROUND(home_win_pct - LAG(home_win_pct) OVER (ORDER BY season), 1) AS change
FROM by_season;
