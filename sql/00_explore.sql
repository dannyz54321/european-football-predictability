-- First look at the database

-- How big is each table?
SELECT 'Match' AS table_name, COUNT(*) AS row_count FROM Match
UNION ALL SELECT 'Team',              COUNT(*) FROM Team
UNION ALL SELECT 'League',            COUNT(*) FROM League
UNION ALL SELECT 'Country',           COUNT(*) FROM Country
UNION ALL SELECT 'Player',            COUNT(*) FROM Player
UNION ALL SELECT 'Player_Attributes', COUNT(*) FROM Player_Attributes
UNION ALL SELECT 'Team_Attributes',   COUNT(*) FROM Team_Attributes;

-- Matches with team names (Team is joined twice: home and away)
SELECT m.season, date(m.date) AS match_date, l.name AS league,
       ht.team_long_name AS home_team, m.home_team_goal, m.away_team_goal,
       at.team_long_name AS away_team, m.B365H, m.B365D, m.B365A
FROM Match m
JOIN League l ON l.id           = m.league_id
JOIN Team  ht ON ht.team_api_id = m.home_team_api_id
JOIN Team  at ON at.team_api_id = m.away_team_api_id
ORDER BY m.date
LIMIT 20;

-- Which leagues are covered?
SELECT l.name AS league, c.name AS country, COUNT(*) AS matches
FROM Match m
JOIN League  l ON l.id = m.league_id
JOIN Country c ON c.id = m.country_id
GROUP BY l.name, c.name
ORDER BY matches DESC;
