---
type: project
status: idea
phase: 4
started:
repo:
topics: ["[[Sports Rating Models]]", "[[Pricing Event Contracts from Options]]", "[[Macro Event Forecasting]]", "[[Closing Line Value]]", "[[Kelly Criterion and Bet Sizing]]", "[[Backtesting Prediction Market Strategies]]", "[[Proper Scoring Rules and Calibration]]"]
created: 2026-11-03
---
# Project - Event Model vs Market

## Question
Can an independent forecasting model in one domain beat prediction-market prices out of sample, after fees? Candidate domains are sports, macro data releases, or contracts on financial prices valued from options.

## Plan
1. Pick one domain and build the model.
2. Freeze the model before the test period.
3. Before each event, compare its forecasts with the market price using log score, Brier score and closing line value.
4. Simulate trading with fees, spread and fractional-Kelly sizing.
5. Report the effective sample size and confidence intervals, not just the P&L.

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
- [[Sports Rating Models]]
- [[Pricing Event Contracts from Options]]
- [[Macro Event Forecasting]]
- [[Closing Line Value]]
- [[Kelly Criterion and Bet Sizing]]
- [[Backtesting Prediction Market Strategies]]
- [[Proper Scoring Rules and Calibration]]
