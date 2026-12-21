-- Do longshots pay off? Return from equal stakes on every outcome at Bet365 odds

WITH bets AS (
    SELECT B365H AS odds, home_team_goal > away_team_goal AS won FROM Match
    UNION ALL
    SELECT B365D, home_team_goal = away_team_goal FROM Match
    UNION ALL
    SELECT B365A, home_team_goal < away_team_goal FROM Match
)
SELECT CASE WHEN odds < 1.5 THEN '1. Under 1.5'
            WHEN odds < 2.5 THEN '2. 1.5 to 2.5'
            WHEN odds < 4   THEN '3. 2.5 to 4'
            WHEN odds < 8   THEN '4. 4 to 8'
            ELSE                 '5. 8 or more' END AS odds_band,
       COUNT(*) AS bets,
       ROUND(100.0 * AVG(won), 1) AS win_pct,
       ROUND(100.0 * AVG(CASE WHEN won THEN odds - 1 ELSE -1 END), 1) AS roi_pct
FROM bets
WHERE odds IS NOT NULL
GROUP BY odds_band;
