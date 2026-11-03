---
type: plan
start_date: 2026-11-02
---
# Study Plan

Six phases of about a month each at 15–20 hours a week. Phases are a guide, not a gate: reviews and problems continue in every phase.

| Phase | Month | Subjects | Milestone |
|---|---|---|---|
| 1 | Nov 2026 | [[Probability]], [[Linear Algebra]], [[Programming]] | Daily brainteasers start |
| 2 | Dec 2026 | [[Statistics and Econometrics]], [[Time Series]], [[Optimization]] | Notebook deriving OLS and testing it on real returns |
| 3 | Jan 2027 | [[Machine Learning]], [[Research Methods]] | [[Project - Cross-Sectional Equity Factor Backtest]] started |
| 4 | Feb 2027 | [[Asset Pricing and Factors]], [[Portfolio Construction and Risk]] | Project 1 done, [[Project - Factor Risk Model]] started |
| 5 | Mar 2027 | [[Microstructure and Execution]], [[Stochastic Calculus and Derivatives]] | [[Project - Paper Replication]]; write-ups on GitHub |
| 6 | Apr 2027 | Interview prep: problems, mock interviews, weak spots | Applications sent |

## Weekly Rhythm
- **Daily:** `/today`, the reviews that are due (`/quiz due`), and 2–3 problems (`/problem`).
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
