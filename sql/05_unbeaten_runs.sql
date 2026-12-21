-- Longest unbeaten league runs (gaps and islands: each defeat starts a new run)
-- Run 02_views.sql first, in the same session.

WITH runs AS (
    SELECT *, SUM(gf < ga) OVER (PARTITION BY team_id ORDER BY match_date
                                 ROWS UNBOUNDED PRECEDING) AS run_id
    FROM team_matches
)
SELECT t.team_long_name AS team,
       MIN(CASE WHEN gf >= ga THEN match_date END) AS run_start,
       MAX(match_date) AS run_end,
       SUM(gf >= ga) AS unbeaten_matches
FROM runs r
JOIN Team t ON t.team_api_id = r.team_id
GROUP BY r.team_id, r.run_id
ORDER BY unbeaten_matches DESC
LIMIT 10;
