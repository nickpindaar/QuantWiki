---
type: plan
start_date: 2026-11-02
---
# Study Plan

Six phases of about a month each at 15–20 hours a week. Phases are a guide, not a gate: reviews and problems continue in every phase.

## Target
**Equity mid-frequency alpha research:** predicting cross-sectional stock returns over horizons of roughly a day to a few weeks, at systematic funds and multi-manager pods. Interviews for these roles test four things:
1. **Research judgement:** designing and validating a signal honestly, covering look-ahead and survivorship bias, overfitting, costs and capacity.
2. **Inference on noisy panel data:** regression, standard errors that survive dependence, and multiple testing.
3. **The signal-to-portfolio pipeline:** normalising and residualising signals, risk models, neutralisation, cost-aware optimisation and turnover.
4. **Speed:** timed brainteasers and live Python/pandas.

**Secondary interest: prediction markets** (Polymarket, Kalshi). The probability, calibration, Kelly sizing and market-making skills overlap heavily with the main track. The dedicated topics sit in Phase 5.

Everything is studied from scratch: the math degrees were long ago, so earlier exposure only speeds up the refresher.

| Phase | Month | Subjects | Focus for equity mid-frequency | Milestone |
|---|---|---|---|---|
| 1 | Nov 2026 | [[Probability]], [[Linear Algebra]], [[Programming]] | Full refresher. Prioritise conditional expectation, covariance, projections, eigen/SVD and PCA, and fast pandas on panel data. | Daily brainteasers and coding reps start |
| 2 | Dec 2026 | [[Statistics and Econometrics]], [[Time Series]], [[Optimization]] | The core phase: regression and inference on panels, robust and clustered standard errors, multiple testing, predictive regressions, overlapping data, volatility estimation. Optimisation: convexity, QP, cvxpy. | OLS notebook on real returns; a point-in-time, survivorship-free equity data pipeline for Project 1 |
| 3 | Jan 2027 | [[Machine Learning]], [[Research Methods]] | Regularised linear models and gradient boosting for return prediction, low signal-to-noise, leakage-free validation. Every Research Methods topic is high priority. | Project 1 signals built and evaluated (IC, decay, turnover) |
| 4 | Feb 2027 | [[Asset Pricing and Factors]], [[Portfolio Construction and Risk]] | Equity factors and anomalies, Fama-MacBeth, residual returns, risk models, neutralisation, cost-aware optimisation. | Project 1 done (net of costs); [[Project - Factor Risk Model]] started |
| 5 | Mar 2027 | [[Microstructure and Execution]], [[Stochastic Calculus and Derivatives]] | Microstructure is high priority (spreads, impact, borrow, intraday patterns), plus the Prediction Markets section. Stochastic calculus: interview basics only. | [[Project - Paper Replication]] (residual reversal in the style of Avellaneda and Lee fits the target); write-ups on GitHub once compliance allows |
| 6 | Apr 2027 | Interview prep | Timed problems, live coding, mock research case interviews, your QIS project story | Applications sent |

## Weekly Rhythm
- **Daily:** `/today`, the reviews that are due (`/quiz due`), 2–3 problems (`/problem`), and a 20–30 minute Python/pandas rep.
- **3–4 sessions a week:** `/learn` the next topic, read it in Obsidian, ask questions, `/quiz` it the next day.
- **Weekly:** `/progress`, then adjust the plan.

## Projects
- [[Project - Cross-Sectional Equity Factor Backtest]]
- [[Project - Factor Risk Model]]
- [[Project - Paper Replication]]

## Reading List
```dataview
TABLE WITHOUT ID file.link AS Source, kind AS Kind, year AS Year, status AS Status
FROM "04-Sources"
WHERE type = "source"
SORT choice(status = "reading", 1, choice(status = "to-read", 2, 3)) ASC, kind ASC, file.name ASC
```
