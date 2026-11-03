---
type: plan
start_date: 2026-11-02
sprint_start: 2026-11-02
sprint_weeks: 8
sprint_themes: ["Probability core & prediction-market basics", "Probability II, Kelly & linear algebra", "Inference, calibration & pandas", "Regression & time series", "Optimisation & machine learning", "Research methods & backtest biases", "Factors & signal evaluation", "Portfolios, costs & market making"]
deepening_start: 2027-01-04
phase_days: 20
---
# Study Plan

Two stages:
1. **Essentials Sprint (8 weeks, 2026-11-02 to 2026-12-27).** The ~105 topics that matter most in interviews for both target roles, so you can interview from January.
2. **Deepening (from 2027-01-04).** The remaining topics in subject order, plus the research projects, while you interview.

`/today` puts the sprint topics first, in sequence. It also shows whether you're ahead of or behind the sprint pace.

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

Everything is studied from the basics: the math degrees were long ago, so earlier exposure only speeds up the refresher.

## Stage 1: Essentials Sprint

**Time:** about 3–3.5 hours a day (assumed: 2.5–3 h on weekdays and 4–5 h on weekend days, about 25 h a week). At 4+ hours a day the sprint takes about 6 weeks; at 2 hours a day, closer to 12. That works out to about 13 new topics a week, roughly 2 a day.

**Daily routine:**
1. **Reviews due** (`/quiz due`): 20–30 min.
2. **Two new topics**, about 2 h: `/learn`, read the note in Obsidian, ask about anything unclear, then say the "Explain it back" box aloud without looking.
3. **2–3 problems** (`/problem`) on the week's focus below: 30 min.
4. **Coding rep** (pandas or an algorithm problem): 20–30 min.

**Weekly:** run `/progress` on Sunday. From week 3, add one mock interview: a mixed `/quiz` across that week's topics, asked interview-style.

| Week | Dates | Theme | Problem focus |
|---|---|---|---|
| 1 | Nov 2–8 | Probability core; what prediction markets are and what their prices mean | Probability brainteasers, expected value |
| 2 | Nov 9–15 | CLT, Markov chains, random walks, martingales, Kelly sizing; linear algebra for covariance and PCA | Random walks, betting games, recursion |
| 3 | Nov 16–22 | Statistical inference, multiple testing, calibration, longshot bias; pandas | Statistics puzzles; pandas exercises |
| 4 | Nov 23–29 | Regression and when it breaks; time series and volatility | Regression interview puzzles |
| 5 | Nov 30–Dec 6 | Optimisation and machine learning | ML concept questions; algorithm problems |
| 6 | Dec 7–13 | Research methods and backtest biases (both tracks); event-contract mechanics | Research cases: "how would you test this signal / this market?" |
| 7 | Dec 14–20 | Returns, factors, signal evaluation (IC, Sharpe, fundamental law), residual returns | Factor and signal cases |
| 8 | Dec 21–27 | Portfolio construction, risk models, costs, microstructure; prediction-market pricing, arbitrage and market making | Market-making games, pricing event contracts |
| — | Dec 28–Jan 3 | Buffer: catch up, weak spots, timed mixed mock interviews | Timed mixed sets |

Optional during the sprint: spend an hour or two setting up a small prediction-market price and order-book collector (check compliance first). It runs in the background, and past order-book snapshots generally can't be downloaded later.

```dataview
TABLE WITHOUT ID sprint AS Week, file.link AS Topic, subject AS Subject, status AS Status, confidence AS Conf, next_review AS "Next review"
FROM "02-Topics"
WHERE type = "topic" AND sprint
SORT sprint_order ASC
```

## Stage 2: Deepening

The remaining ~165 topics, in the subject phases of the MOCs, at about 20 days per phase. The projects also run in this stage.

| Phase | Dates | Subjects (remaining topics) | Projects |
|---|---|---|---|
| 1 | Jan 4–23 | [[Probability]], [[Linear Algebra]], [[Programming]] | Equity data pipeline (point-in-time, survivorship-free); prediction-market data collection |
| 2 | Jan 24–Feb 12 | [[Statistics and Econometrics]], [[Time Series]], [[Optimization]] | [[Project - Cross-Sectional Equity Factor Backtest]]: signals; [[Project - Prediction Market Calibration]]: first pass |
| 3 | Feb 13–Mar 4 | [[Machine Learning]], [[Research Methods]] | Both core projects done and written up |
| 4 | Mar 5–24 | [[Asset Pricing and Factors]], [[Portfolio Construction and Risk]] | Stretch project from either track |
| 5 | Mar 25–Apr 13 | [[Microstructure and Execution]], [[Prediction Markets and Forecasting]] | Stretch project continued |
| 6 | Apr 14 onward | [[Stochastic Calculus and Derivatives]] (basics), weak spots, interview prep | Write-ups on GitHub once compliance allows |

Interviews will ask about your research. During the sprint, your QIS work is that story; prepare a 5-minute and a 30-minute version without proprietary details. The core projects add to it from February.

## Weekly Rhythm (Deepening)
- **Daily:** `/today`, the reviews that are due (`/quiz due`), 2–3 problems (`/problem`), and a 20–30 minute coding rep.
- **3–5 sessions a week:** `/learn` the next topic, read it, ask questions, and `/quiz` it the next day. The rest of the time goes to projects.
- **Weekly:** `/progress`, then adjust the plan.

## Projects
**Core (one per track):**
- [[Project - Cross-Sectional Equity Factor Backtest]]: equities
- [[Project - Prediction Market Calibration]]: prediction markets

**Stretch (if time allows):**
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
