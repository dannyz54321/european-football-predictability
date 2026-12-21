-- Reusable temporary views: they last until the session closes.
-- team_matches: one row per team per match
-- standings: league tables rebuilt from raw results

DROP VIEW IF EXISTS temp.standings;
DROP VIEW IF EXISTS temp.team_matches;

CREATE TEMP VIEW team_matches AS
SELECT id AS match_id, league_id, season, date(date) AS match_date,
       home_team_api_id AS team_id, 'home' AS venue,
       home_team_goal AS gf, away_team_goal AS ga,
       CASE WHEN home_team_goal > away_team_goal THEN 3
            WHEN home_team_goal = away_team_goal THEN 1 ELSE 0 END AS pts
FROM Match
UNION ALL
SELECT id, league_id, season, date(date),
       away_team_api_id, 'away',
       away_team_goal, home_team_goal,
       CASE WHEN away_team_goal > home_team_goal THEN 3
            WHEN away_team_goal = home_team_goal THEN 1 ELSE 0 END
FROM Match;

CREATE TEMP VIEW standings AS
WITH totals AS (
    SELECT league_id, season, team_id,
           COUNT(*) AS played, SUM(pts) AS points, SUM(gf - ga) AS goal_diff
    FROM team_matches
    GROUP BY league_id, season, team_id
)
SELECT *, RANK() OVER (PARTITION BY league_id, season
                       ORDER BY points DESC, goal_diff DESC) AS position
FROM totals;

-- Check: 2015/16 Premier League top five
SELECT s.position, t.team_long_name AS team, s.played, s.points, s.goal_diff
FROM standings s
JOIN Team t   ON t.team_api_id = s.team_id
JOIN League l ON l.id = s.league_id
WHERE l.name = 'England Premier League' AND s.season = '2015/2016'
ORDER BY s.position
LIMIT 5;
