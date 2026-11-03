---
type: moc
subject: prediction-markets
phase: 5
folder: Prediction-Markets
---
# Prediction Markets and Forecasting

> [!abstract] Why it matters
> Event contracts (Polymarket, Kalshi) turn forecasts into tradable prices. Research here combines probability and forecast evaluation with market mechanics and microstructure. It also needs care with data: the events are few, often correlated, and each one resolves only once.

## Shared Foundations
Topics from other subjects that this track depends on:
- [[Bayes Theorem]], [[Bayesian Inference Basics]]
- [[Martingales and Optional Stopping]]
- [[Proper Scoring Rules and Calibration]]
- [[Logistic Regression]]
- [[Kelly Criterion and Bet Sizing]]
- [[Limit Order Books]], [[Market Makers and Liquidity Provision]], [[Adverse Selection and Informed Trading]]
- [[Data Snooping and Backtest Overfitting]]

## Market Mechanics
- [[Prediction Markets]]
- [[Event Contract Mechanics and Resolution]]
- [[Market Scoring Rules and LMSR]]
- [[Prediction Market Regulation]]

## Prices and Efficiency
- [[Interpreting Prediction Market Prices]]
- [[Favorite-Longshot Bias]]
- [[Prediction Market Efficiency]]
- [[Prediction Market Prices as Martingales]]

## Data and Research Method
- [[Prediction Market Data]]
- [[Backtesting Prediction Market Strategies]]
- [[Closing Line Value]]

## Forecasting Models
- [[Forecast Aggregation and Extremizing]]
- [[Election Forecasting Models]]
- [[Sports Rating Models]]
- [[Pricing Event Contracts from Options]]
- [[Macro Event Forecasting]]

## Trading
- [[Prediction Market Arbitrage]]
- [[Market Making in Prediction Markets]]

## Progress
```dataview
TABLE WITHOUT ID file.link AS Topic, status AS Status, confidence AS Conf, priority AS Priority, next_review AS "Next review"
FROM "02-Topics/Prediction-Markets"
WHERE type = "topic"
SORT order ASC
```
