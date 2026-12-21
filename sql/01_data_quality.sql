-- Which leagues have missing odds or incomplete seasons?

SELECT l.name AS league,
       COUNT(*) AS matches,
       ROUND(100.0 * AVG(m.B365H IS NULL), 1) AS pct_missing_odds,
       SUM(m.season = '2013/2014') AS matches_2013_14
FROM Match m
JOIN League l ON l.id = m.league_id
GROUP BY l.name
ORDER BY pct_missing_odds DESC;
