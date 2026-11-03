---
type: moc
subject: time-series
phase: 2
folder: Time-Series
---
# Time Series

> [!abstract] Why it matters
> Returns are sequential, dependent and non-stationary. Volatility models, mean reversion and the traps of predictive regressions.

## Foundations
- [[Stationarity and Unit Roots]]
- [[Autocorrelation and Partial Autocorrelation]]
- [[AR and MA Processes]]
- [[ARMA and ARIMA Models]]
- [[Random Walk Hypothesis]]
- [[Spurious Regression]]

## Volatility
- [[Volatility Clustering and ARCH]]
- [[GARCH Models]]
- [[Exponentially Weighted Moving Average]]
- [[Realized Volatility Estimators]]

## Multivariate and Mean Reversion
- [[Cointegration]]
- [[Ornstein-Uhlenbeck Process]]
- [[Vector Autoregression]]
- [[Kalman Filter and State Space Models]]

## Prediction Pitfalls
- [[Predictive Regressions and Stambaugh Bias]]
- [[Overlapping Observations]]
- [[Structural Breaks]]
- [[Regime Switching Models]]

## Progress
```dataview
TABLE WITHOUT ID file.link AS Topic, status AS Status, confidence AS Conf, priority AS Priority, next_review AS "Next review"
FROM "02-Topics/Time-Series"
WHERE type = "topic"
SORT order ASC
```
