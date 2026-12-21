# How Predictable Is European Football?

This report examines 25,979 league matches from 11 European leagues, played between the 2008/09 and 2015/16 seasons. It compares results with bookmakers' odds and looks at how home advantage and recent form relate to the outcome of a match.

## Summary

European football is predictable up to a point. Outcomes that Bet365 priced below 1.5 came in 75.6% of the time, so strong favourites usually won, but roughly one in four still failed to do so. Over a full season the surprises can be much larger, as Leicester City showed in 2015/16 by finishing 27.7 points above the total implied by the odds.

The odds themselves were least generous on unlikely outcomes. Bets at 8 or more lost 26.8% of the money staked, compared with 2.1% for heavy favourites. Home advantage also weakened over the period, with home wins falling from 47.1% of matches to 43.9%.

## Returns on favourites and longshots

The table below shows the return from placing the same stake on every home win, draw and away win at Bet365's odds.

| Odds | Bets | Won | Return on stakes |
|---|---:|---:|---:|
| Under 1.5 | 4,397 | 75.6% | -2.1% |
| 1.5 to 2.5 | 15,754 | 49.5% | -4.2% |
| 2.5 to 4 | 29,939 | 28.9% | -7.3% |
| 4 to 8 | 13,785 | 18.5% | -8.5% |
| 8 or more | 3,901 | 7.0% | -26.8% |

![Return on stakes by odds band](../output/longshots.png)

Some loss is to be expected in every band, since bookmakers build a margin into their prices. What is notable is how sharply the loss grows once the odds reach 8. Returns on longshots vary a great deal, but the 95% confidence interval of -35.5% to -18.1% sits well clear of the interval for heavy favourites, -3.8% to -0.4%, so chance alone is an unlikely explanation.

Economists call this the favourite-longshot bias. It is often put down to bettors overpaying for a small chance of a large win, although this dataset cannot confirm the cause. In practical terms, long odds overstate an underdog's real chances, and any forecast built on them should be adjusted accordingly.

## Teams that exceeded expectations

A league table shows how many points a team won, but not how surprising that total was. To measure this, each match's odds were converted into probabilities, the bookmaker's margin was removed, and the expected points were added up across the season.

| Team | Season | Expected points | Actual points | Difference |
|---|---|---:|---:|---:|
| Leicester City | 2015/16 | 53.3 | 81 | +27.7 |
| Montpellier | 2011/12 | 60.6 | 82 | +21.4 |
| Hannover 96 | 2010/11 | 39.5 | 60 | +20.5 |
| Zulte-Waregem | 2012/13 | 43.3 | 63 | +19.7 |
| Juventus | 2013/14 | 82.6 | 102 | +19.4 |

![Teams that most beat expectations](../output/expected_points.png)

Leicester's margin is the largest of any team in the seasons covered. It is all the more striking because odds are set match by match, which gave the bookmaker the whole season to adjust to the team's results.

Underdogs do not have the list to themselves. Juventus were already expected to collect more than 82 points in 2013/14 and still finished well above that. By this measure, however, Hannover's 60 points in 2010/11 were a slightly bigger surprise than Juventus's 102.

## The decline in home advantage

Home teams won 47.1% of matches in 2008/09 and 43.9% in 2015/16, a fall of 3.2 percentage points. Away wins rose from 27.9% to 30.4% over the same period.

![Home and away wins by season](../output/home_advantage.png)

The decline was uneven, and home wins recovered briefly in 2013/14. Even so, the difference between the first and last seasons is unlikely to be chance alone, with a 95% confidence interval of 0.8 to 5.6 points. The result also holds when Belgium, which has an incomplete season, is left out.

Playing at home remained a clear benefit throughout. The data does not explain why that benefit shrank, but it does suggest that forecasts should not treat home advantage as fixed.

## Recent form

Teams that had averaged at least 2 points per game over their previous five matches won 49.7% of their next matches. For teams averaging below 0.8, the figure was 30.2%.

Form is therefore a useful signal, though it should be read with care. Better teams tend to have better form, so part of the gap reflects underlying quality rather than momentum. Separating the two would require a model that also accounts for team strength.

## Data and method

The analysis uses the [European Soccer Database](https://www.kaggle.com/datasets/hugomathien/soccer) from Kaggle and was carried out in SQL (SQLite) and Python. League tables were rebuilt from the raw match results as a check on the data. The rebuilt 2015/16 Premier League table has Leicester first with 81 points and Arsenal second with 71.

The betting results rely on Bet365 odds, which are available for 22,592 matches in nine leagues. Confidence intervals use the normal approximation, with bets on the same match grouped together. They were calculated separately and do not appear in the notebook.

## Limitations

- The data ends in 2016 and does not describe football today.
- Switzerland and Poland have no Bet365 odds, so the betting results exclude them.
- Belgium's 2013/14 season contains only 12 matches, and Italy's 2011/12 season contains 358 of 380.
- The odds come from a single bookmaker, and others may differ.
- The results describe what happened. They do not establish what caused it.

## Next steps

The natural extension is a forecasting model that combines team strength, recent form and home advantage. Testing it on seasons it has not seen, with the bookmaker's odds as the benchmark, would show how much of a match can realistically be predicted. Adding seasons after 2016 would also show whether home advantage has continued to decline.
