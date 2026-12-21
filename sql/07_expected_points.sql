-- Which teams most beat expectations?
-- Expected points come from Bet365 odds with the bookmaker's margin removed.
-- Run 02_views.sql first, in the same session.

WITH probs AS (
    SELECT *, 1.0/B365H AS h, 1.0/B365D AS d, 1.0/B365A AS a,
           1.0/B365H + 1.0/B365D + 1.0/B365A AS total
    FROM Match
    WHERE B365H IS NOT NULL AND B365D IS NOT NULL AND B365A IS NOT NULL
),
expected AS (
    SELECT id AS match_id, home_team_api_id AS team_id, (3*h + d) / total AS exp_pts FROM probs
    UNION ALL
    SELECT id, away_team_api_id, (3*a + d) / total FROM probs
)
SELECT l.name AS league, tm.season, t.team_long_name AS team,
       ROUND(SUM(e.exp_pts), 1) AS expected_points,
       SUM(tm.pts) AS actual_points,
       ROUND(SUM(tm.pts) - SUM(e.exp_pts), 1) AS difference
FROM expected e
JOIN team_matches tm ON tm.match_id = e.match_id AND tm.team_id = e.team_id
JOIN Team t   ON t.team_api_id = e.team_id
JOIN League l ON l.id = tm.league_id
GROUP BY tm.league_id, tm.season, e.team_id
ORDER BY difference DESC
LIMIT 10;
