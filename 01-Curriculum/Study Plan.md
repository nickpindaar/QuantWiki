---
type: plan
start_date: 2026-11-02
---
# Study Plan

Six phases of about a month each at 15–20 hours a week. Phases are a guide, not a gate: reviews and problems continue in every phase.

## Targets (weighted equally)

**1. Equity mid-frequency alpha research:** predicting cross-sectional stock returns over horizons of roughly a day to a few weeks, at systematic funds and multi-manager pods. Interviews test four things:
1. **Research judgement:** designing and validating a signal honestly, covering look-ahead and survivorship bias, overfitting, costs and capacity.
2. **Inference on noisy panel data:** regression, standard errors that survive dependence, and multiple testing.
3. **The signal-to-portfolio pipeline:** normalising and residualising signals, risk models, neutralisation, cost-aware optimisation and turnover.
4. **Speed:** timed brainteasers and live Python/pandas.

**2. Prediction-market research (Polymarket, Kalshi):** see [[Prediction Markets and Forecasting]]. Doing research there well means four things:
1. **Knowing exactly what a contract pays:** resolution rules, oracle and dispute risk, fees, and capital locked until resolution.
2. **Evaluating forecasts honestly:** calibration, proper scoring rules and closing line value. With few, correlated events, a lucky run looks like skill.
3. **Finding edge:** behavioural biases (such as favourite-longshot), slow reaction to news, inconsistent prices across linked contracts and venues, and outside models (polls, sports ratings, option-implied probabilities).
4. **Execution:** thin order books, adverse selection around news, and sizing when your own probability estimate is uncertain.

The two tracks share most of their foundations: probability, statistics, ML, research methods, sizing and market microstructure. Phases 1–3 build that shared base, each track then gets its own specialisation phase (4 for equities, 5 for prediction markets), and each has a core project.

Everything is studied from scratch: the math degrees were long ago, so earlier exposure only speeds up the refresher. Two equal tracks make the plan dense. If `/progress` shows you falling behind, extend Phase 5 into May rather than cutting depth.

| Phase | Month | Subjects | Equity track | Prediction-market track | Milestones |
|---|---|---|---|---|---|
| 1 | Nov 2026 | [[Probability]], [[Linear Algebra]], [[Programming]] | Projections, eigenvectors and SVD, PCA, fast pandas on panel data | Probability is the core of this track: conditional probability, Bayes, expected value, martingales | Daily brainteasers and coding reps start |
| 2 | Dec 2026 | [[Statistics and Econometrics]], [[Time Series]], [[Optimization]] | Panel inference, robust and clustered standard errors, multiple testing, predictive regressions, overlapping data, volatility | [[Proper Scoring Rules and Calibration]], [[Bayesian Inference Basics]] | Equity data pipeline for Project 1 (point-in-time, survivorship-free). Start a prediction-market price and order-book collector: snapshots generally can't be backfilled later. |
| 3 | Jan 2027 | [[Machine Learning]], [[Research Methods]] | Regularised models and gradient boosting for return prediction, leakage-free validation | Calibrated probability models (logistic regression, calibrated boosting); effective sample size with correlated events | Project 1 signals evaluated (IC, decay, turnover); first pass of the calibration project |
| 4 | Feb 2027 | [[Asset Pricing and Factors]], [[Portfolio Construction and Risk]] | **Specialisation:** factors and anomalies, Fama-MacBeth, residual returns, risk models, neutralisation, cost-aware optimisation | [[Kelly Criterion and Bet Sizing]] and sizing a book of correlated binary bets | Project 1 done (net of costs); calibration project done |
| 5 | Mar 2027 | [[Prediction Markets and Forecasting]], [[Microstructure and Execution]] | Spreads, impact, borrow, intraday patterns | **Specialisation:** mechanics, interpreting prices, efficiency, forecasting models, arbitrage, market making | Stretch project from either track |
| 6 | Apr 2027 | Interview prep, [[Stochastic Calculus and Derivatives]] (basics) | Mock research cases, your QIS project story | Mock research cases on event contracts | Applications sent; write-ups on GitHub once compliance allows |

## Weekly Rhythm
- **Daily:** `/today`, the reviews that are due (`/quiz due`), 2–3 problems (`/problem`), and a 20–30 minute Python/pandas rep.
- **3–4 sessions a week:** `/learn` the next topic, read it in Obsidian, ask questions, `/quiz` it the next day.
- **Weekly:** `/progress`, then adjust the plan.

## Projects
**Core (one per track):**
- [[Project - Cross-Sectional Equity Factor Backtest]]: equities, Dec–Feb
- [[Project - Prediction Market Calibration]]: prediction markets, Jan–Feb

**Stretch (Phase 5 onward, if time allows):**
- [[Project - Event Model vs Market]]: prediction markets
- [[Project - Factor Risk Model]]: equities
- [[Project - Paper Replication]]: equities (residual reversal in the style of Avellaneda and Lee fits the target)

## Reading List
```dataview
TABLE WITHOUT ID file.link AS Source, kind AS Kind, year AS Year, status AS Status
FROM "04-Sources"
WHERE type = "source"
SORT choice(status = "reading", 1, choice(status = "to-read", 2, 3)) ASC, kind ASC, file.name ASC
```
