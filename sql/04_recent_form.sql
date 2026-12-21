-- Does recent form predict the next match?
-- Run 02_views.sql first, in the same session.

WITH form AS (
    SELECT gf, ga, pts,
           AVG(pts) OVER last5 AS form_ppg,
           COUNT(*) OVER last5 AS games
    FROM team_matches
    WINDOW last5 AS (PARTITION BY team_id, season ORDER BY match_date
                     ROWS BETWEEN 5 PRECEDING AND 1 PRECEDING)
)
SELECT CASE WHEN form_ppg < 0.8 THEN '1. Poor (under 0.8)'
            WHEN form_ppg < 1.4 THEN '2. Average (0.8 to 1.4)'
            WHEN form_ppg < 2.0 THEN '3. Good (1.4 to 2.0)'
            ELSE                     '4. Excellent (2.0+)' END AS recent_form,
       COUNT(*) AS team_matches,
       ROUND(100.0 * AVG(gf > ga), 1) AS next_match_win_pct
FROM form
WHERE games = 5
GROUP BY recent_form;
