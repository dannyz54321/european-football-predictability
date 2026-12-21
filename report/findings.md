# How Predictable Is European Football?

This report examines 25,979 league matches from 11 European leagues, played between the 2008/09 and 2015/16 seasons. It compares results with bookmakers' odds, looks at how home advantage and recent form relate to the outcome of a match, and tests how well results can be forecast from past scores.

## Summary

European football is predictable up to a point. Outcomes that Bet365 priced below 1.5 came in 75.6% of the time, so strong favourites usually won, but roughly one in four still failed to do so. Over a full season the surprises can be much larger, as Leicester City showed in 2015/16 by finishing 27.7 points above the total implied by the odds.

The odds themselves were least generous on unlikely outcomes. Bets at 8 or more lost 26.8% of the money staked, compared with 2.1% for heavy favourites. Home advantage also weakened over the period, with home wins falling from 47.1% of matches to 43.9%.

A forecasting model based only on past results picked the correct outcome in 50.4% of matches in 2015/16, a season it had not seen. Bet365's odds managed 52.0%, and always choosing a home win would have managed 44.3%. The model's probabilities were also broadly reliable: when it gave one result a chance of 70% or more, that result happened 78.0% of the time.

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

Form is therefore a useful signal, though it should be read with care. Better teams tend to have better form, so part of the gap reflects underlying quality rather than momentum. The forecasting model in the next section allows the two to be separated, and suggests that quality accounts for most of it.

## Forecasting results

The model gives every team an Elo rating, a measure of strength that rises after good results and falls after poor ones. The difference between the two ratings before kick-off is then converted into the chance of a home win, draw or away win. The model was trained on seasons up to 2013/14, adjusted using 2014/15, and tested on 2015/16 after retraining on all earlier seasons.

Of the settings tried, the best were those that moved ratings only slightly after each match. This suggests that a single result says little about how good a team is.

Forecasts were scored using log loss, which rewards accurate probabilities and penalises confident mistakes. A lower score is better.

| 2015/16, 2,905 matches | Correct results | Log loss |
|---|---:|---:|
| Average home, draw and away rates | 44.3% | 1.0710 |
| Elo model | 50.4% | 0.9941 |
| Bet365 | 52.0% | 0.9781 |

The model covers about 83% of the distance in log loss between the simple average and Bet365. The remaining difference is small but unlikely to be chance, with a 95% confidence interval of 0.0104 to 0.0222. Bookmakers can also take account of injuries, line-ups and transfers, none of which the model sees.

Even Bet365 was right only about half the time, which says a good deal about the sport itself. Neither forecast ever made a draw the most likely outcome, although a quarter of the matches ended level.

Adding recent form to the model made almost no difference. In the 2014/15 season used for tuning, log loss moved from 0.9822 to 0.9821. Once a team's strength is known, its last five results appear to say little more.

### Reliability of the probabilities

A forecast is only useful if its percentages can be trusted. Home teams given a 60% chance, for example, should win about 60% of the time.

![Predicted and actual home wins](../output/forecast_calibration.png)

Both the model and Bet365 follow the diagonal line, which marks a perfect match, fairly closely. The model was too generous to home teams in the middle of the range: those given a chance of 50% to 60% won 48.2% of their matches, against an average forecast of 54.6%. One possible reason is that home advantage was weaker in 2015/16 than in the seasons used for training.

The model was also right more often when it was more confident.

| Chance given to the most likely result | Matches | Correct |
|---|---:|---:|
| Under 40% | 396 | 34.6% |
| 40% to 50% | 968 | 40.0% |
| 50% to 60% | 679 | 49.3% |
| 60% to 70% | 476 | 63.7% |
| 70% or more | 386 | 78.0% |

Nearly half of all matches fell into the first two rows, where no result was given an even chance. This helps to explain why overall accuracy stays close to 50%.

### Differences between leagues

![Prediction error by league](../output/forecast_by_league.png)

Measured by log loss, the Premier League was the hardest of the nine leagues to predict in 2015/16, for both the model and Bet365, and Portugal's was the easiest. The model roughly matched Bet365 in the Netherlands and trailed it everywhere else.

The order is different when only correct picks are counted: the model did worst in Scotland (43.9%) and best in the Netherlands (55.9%). Log loss is the fuller measure, as it takes account of how confident each forecast was. These figures cover one season, and the order could change from year to year.

### The biggest upsets

The table shows the five results in 2015/16 that the model considered least likely.

| Date | Match | Model | Bet365 |
|---|---|---:|---:|
| 4 April 2016 | Porto 0-1 Tondela | 2.2% | 4.1% |
| 7 February 2016 | Porto 1-2 Arouca | 3.1% | 5.0% |
| 19 December 2015 | Celtic 1-2 Motherwell | 3.2% | 5.0% |
| 2 March 2016 | Bayern Munich 1-2 Mainz | 5.2% | 4.6% |
| 5 December 2015 | Chelsea 0-1 Bournemouth | 5.4% | 10.2% |

All five were home defeats for strong favourites. Bet365 gave the winner a better chance in four of them, although this is partly because the list was chosen from the model's own largest misses.

### Leicester City

![Elo ratings for Leicester and three contenders](../output/elo_leicester.png)

Leicester's title season also exposes the model's main weakness. Their rating rose from 1386 to 1533 over the campaign, yet going into the final match they were rated only eighth in the league, having already won it. Ratings that move slowly are more reliable on average, but they are late to recognise a team that improves quickly.

### How unlikely was the title?

To put a figure on it, the 2015/16 season was simulated 100,000 times using only what was known before it began. Results were drawn at random from the model's probabilities, and ratings were updated as each simulated season went on.

![Simulated and actual points](../output/season_simulation.png)

Leicester won the league in 3 of the 100,000 simulations, or about 1 in 33,000. On average they finished 15th with 39 points, 42 fewer than they went on to collect. Chelsea were the season's other great surprise: second favourites with a 29.9% chance of the title, they finished 10th.

The same method worked well elsewhere. Across seven leagues, 90% of teams finished 2015/16 inside the range that the simulation gave a 90% chance. The favourite won the title in five of the other six leagues, and in the Netherlands it went to the second favourite, PSV.

Very small chances should be treated with caution. In the five earlier seasons used to check the method, two champions came from teams given 1% or less, Montpellier in 2011/12 and Atlético Madrid in 2013/14, when fewer than one would be expected. Leicester's true chance was therefore probably somewhat higher than 1 in 33,000, though still very small.

## Data and method

The analysis uses the [European Soccer Database](https://www.kaggle.com/datasets/hugomathien/soccer) from Kaggle and was carried out in SQL (SQLite) and Python. League tables were rebuilt from the raw match results as a check on the data. The rebuilt 2015/16 Premier League table has Leicester first with 81 points and Arsenal second with 71.

The betting results rely on Bet365 odds, which are available for 22,592 matches in nine leagues. Confidence intervals use the normal approximation, with bets on the same match grouped together. They were calculated separately and do not appear in the notebook.

The interval for the forecasting model was found by resampling the test matches 2,000 times, and is included in the forecasting notebook. A Power BI dashboard in the project repository presents the forecast results by league and match, along with home advantage by season. Belgium's incomplete 2013/14 season was removed before the model was built. The season simulation covers the seven leagues where the title is decided by a full set of home and away matches in the data.

## Limitations

- The data ends in 2016 and does not describe football today.
- Switzerland and Poland have no Bet365 odds, so the betting results and the model test exclude them.
- Belgium's 2013/14 season contains only 12 matches, and Italy's 2011/12 season contains 358 of 380.
- The odds come from a single bookmaker, and others may differ.
- The model was tested on a single season and uses only final scores.
- The results describe what happened. They do not establish what caused it.

## Next steps

The most useful extension would be to add seasons after 2016. This would test the model on more than one season, show whether home advantage has continued to decline, and allow current matches to be predicted. Line-ups and player ratings, which are already in the database, could also help close the remaining gap to the bookmaker.
