---
type: project
status: idea
phase: 3
started:
repo:
topics: ["[[Proper Scoring Rules and Calibration]]", "[[Favorite-Longshot Bias]]", "[[Interpreting Prediction Market Prices]]", "[[Prediction Market Data]]", "[[Backtesting Prediction Market Strategies]]", "[[Logistic Regression]]", "[[Clustered Standard Errors]]"]
created: 2026-11-03
---
# Project - Prediction Market Calibration

## Question
Are prediction-market prices calibrated probabilities? Where do they deviate (by price level, category, liquidity, time to resolution and venue)? Is any deviation large enough to trade after fees and spread?

## Plan
1. Collect resolved markets with their price histories.
2. Take prices at fixed horizons before resolution (for example 1 day, 1 week and 1 month) and compare them with the outcomes.
3. Measure calibration three ways:
   - reliability diagrams;
   - Brier and log scores, with their decomposition;
   - a logistic regression of the outcome on logit(price), whose calibration slope and intercept should be 1 and 0. Cluster standard errors by underlying event.
4. Test for a favourite-longshot pattern.
5. Check whether exploiting it survives fees, the bid-ask spread and realistic fills.

## Data

## Method

## Results

## Biases Checked
- [ ] Look-ahead bias (timestamps aligned; no information from after the price snapshot)
- [ ] Survivorship bias (cancelled, voided and disputed markets included)
- [ ] Fees, spread and realistic fills
- [ ] Capital lockup until resolution (returns measured per unit of time)
- [ ] Correlated events (effective sample size; cluster by underlying event)
- [ ] Multiple testing / number of variants tried
- [ ] Out-of-sample period untouched until the end

## Next Steps

## Related Topics
- [[Proper Scoring Rules and Calibration]]
- [[Favorite-Longshot Bias]]
- [[Interpreting Prediction Market Prices]]
- [[Prediction Market Data]]
- [[Backtesting Prediction Market Strategies]]
- [[Logistic Regression]]
- [[Clustered Standard Errors]]
