---
type: moc
subject: statistics
phase: 2
folder: Statistics
---
# Statistics and Econometrics

> [!abstract] Why it matters
> The core of the job: regression in depth, inference that survives scrutiny, and knowing exactly when standard errors lie.

## Estimation
- [[Sampling Distributions and Standard Errors]]
- [[Bias, Variance and MSE of Estimators]]
- [[Maximum Likelihood Estimation]]
- [[Method of Moments and GMM]]
- [[Bayesian Inference Basics]]
- [[Shrinkage and the James-Stein Estimator]]

## Inference
- [[Confidence Intervals]]
- [[Hypothesis Testing and p-values]]
- [[Multiple Testing Corrections]]
- [[Bootstrap]]

## Dependence and Robustness
- [[Pearson vs Rank Correlation]]
- [[Robust Statistics and Outliers]]

## Linear Regression
- [[OLS Regression]]
- [[Geometry of OLS]]
- [[Frisch-Waugh-Lovell Theorem]]
- [[Gauss-Markov Assumptions]]
- [[R-squared and Adjusted R-squared]]
- [[Regression Interview Puzzles]]

## When Regression Breaks
- [[Multicollinearity]]
- [[Omitted Variable Bias]]
- [[Heteroskedasticity and Robust Standard Errors]]
- [[Newey-West Standard Errors]]
- [[Clustered Standard Errors]]
- [[Weighted and Generalized Least Squares]]
- [[Errors-in-Variables and Attenuation Bias]]
- [[Endogeneity and Instrumental Variables]]
- [[Regression Diagnostics]]

## Panel Data
- [[Panel Regressions and Fixed Effects]]

## Forecast Evaluation
- [[Proper Scoring Rules and Calibration]]

## Progress
```dataview
TABLE WITHOUT ID file.link AS Topic, status AS Status, confidence AS Conf, priority AS Priority, next_review AS "Next review"
FROM "02-Topics/Statistics"
WHERE type = "topic"
SORT order ASC
```
