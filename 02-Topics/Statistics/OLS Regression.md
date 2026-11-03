---
type: topic
subject: statistics
phase: 2
order: 13
status: learning
confidence: 0
priority: high
origin: curriculum
verified: false
created: 2026-11-02
last_reviewed:
next_review: 2026-11-04
review_count: 0
gap_count: 0
last_asked:
mistake_count: 0
prerequisites: ["[[Projections and Orthogonality]]", "[[Matrix Calculus]]", "[[Conditional Expectation]]", "[[Covariance and Correlation]]"]
aliases: ["OLS", "Ordinary Least Squares", "Linear Regression", "Least Squares Regression", "Multiple Regression"]
---
# OLS Regression

> [!summary] TL;DR
> OLS chooses the coefficients that minimise the sum of squared residuals, giving $\hat\beta = (X^\top X)^{-1}X^\top y$ whenever $X$ has full column rank. Geometrically, $\hat y$ is the orthogonal projection of $y$ onto the column space of $X$, so the residuals are orthogonal to every regressor. That much is pure algebra and always true. Unbiasedness needs exogeneity ($E[\varepsilon \mid X] = 0$), the textbook standard errors also need homoskedastic, uncorrelated errors, and exact $t$ and $F$ tests need Gaussian errors. In practice, most of the interesting questions are about which of these assumptions fails.

## Intuition

- **Fit by squared error.** Draw the hyperplane through the data cloud that minimises the sum of squared vertical distances. Squaring gives a smooth, convex objective with a closed-form minimiser. It is also the reason a few extreme points (fat-tailed returns) can drag the fit around.
- **Projection.** Think of $y$ as a vector in $\mathbb{R}^n$ and the $k$ regressors as spanning a subspace. OLS finds the point $\hat y = X\hat\beta$ in that subspace closest to $y$. The closest point is the orthogonal projection, so the residual $e = y - \hat y$ is perpendicular to every column of $X$: $X^\top e = 0$. Most OLS identities follow from this one fact: with an intercept the residuals sum to zero, the fit passes through the means, and $\mathrm{SST} = \mathrm{SSE} + \mathrm{SSR}$ (total = explained + residual). See [[Geometry of OLS]].
- **One regressor: slope = covariance / variance.** $\hat\beta_1 = \widehat{\mathrm{Cov}}(x,y)/\widehat{\mathrm{Var}}(x) = \hat\rho\, s_y/s_x$. Market beta, the minimum-variance hedge ratio and the "regression to the mean" coefficient are all this number.
- **Several regressors: "holding the others fixed".** $\hat\beta_j$ uses only the part of $x_j$ that the other regressors cannot explain. Regress $x_j$ on the other columns, keep the residual $\tilde x_j$, and regress $y$ on $\tilde x_j$: you get exactly $\hat\beta_j$ ([[Frisch-Waugh-Lovell Theorem]]). That is why correlated regressors give noisy coefficients: little unique variation is left.
- **What OLS estimates when the model is wrong.** With finite second moments, the population coefficient $\beta^* = E[xx^\top]^{-1}E[xy]$ is the *best linear predictor* of $y$ given $x$. It is also the best linear approximation, in mean squared error, to the conditional mean $E[y \mid x]$ ([[Conditional Expectation]]). OLS consistently estimates $\beta^*$ whether or not the world is linear. Reading $\beta$ as a causal or structural effect is an extra assumption about the error.

## Definition and Key Results

**Model.** $y = X\beta + \varepsilon$, with $y \in \mathbb{R}^n$, $X \in \mathbb{R}^{n\times k}$ (first column usually all ones) and $\beta \in \mathbb{R}^k$. "Linear" means linear in the parameters: $x^2$, $\log x$, interactions and dummies are all allowed.

**Estimator.**
$$\hat\beta = \arg\min_b \lVert y - Xb\rVert^2 = (X^\top X)^{-1}X^\top y,$$
which is unique if and only if $\operatorname{rank}(X) = k$.

**Fitted values and residuals.**
$$\hat y = Hy,\quad H = X(X^\top X)^{-1}X^\top,\qquad e = My,\quad M = I_n - H.$$
$H$ (the hat matrix) and $M$ (the annihilator) are symmetric and idempotent. They satisfy $MX = 0$, $X^\top e = 0$, $\operatorname{tr}(H) = k$ and $\operatorname{tr}(M) = n-k$. With an intercept, $\sum_i e_i = 0$ and $\bar y = \bar x^\top\hat\beta$.

**Simple regression** ($y_i = \beta_0 + \beta_1 x_i + \varepsilon_i$):
$$\hat\beta_1 = \frac{\sum_i (x_i-\bar x)(y_i-\bar y)}{\sum_i (x_i-\bar x)^2} = \frac{S_{xy}}{S_{xx}},\qquad \hat\beta_0 = \bar y - \hat\beta_1\bar x,\qquad \operatorname{Var}(\hat\beta_1 \mid X) = \frac{\sigma^2}{S_{xx}},\qquad R^2 = \hat\rho_{xy}^2.$$

**Classical assumptions** (finite-sample, conditional on $X$; see [[Gauss-Markov Assumptions]]):

| | Assumption | Statement |
|---|---|---|
| A1 | Linearity | $y = X\beta + \varepsilon$ |
| A2 | Full rank | $\operatorname{rank}(X) = k$ (no perfect multicollinearity) |
| A3 | Strict exogeneity | $E[\varepsilon \mid X] = 0$ |
| A4 | Spherical errors | $\operatorname{Var}(\varepsilon \mid X) = \sigma^2 I_n$ (homoskedastic, uncorrelated) |
| A5 | Normality | $\varepsilon \mid X \sim N(0, \sigma^2 I_n)$ |

**What each layer buys:**

| Assumptions | Result |
|---|---|
| A2 only | $\hat\beta$ exists and all projection identities hold (pure algebra) |
| A1–A3 | Unbiased: $E[\hat\beta \mid X] = \beta$ |
| A1–A4 | $\operatorname{Var}(\hat\beta \mid X) = \sigma^2(X^\top X)^{-1}$; $s^2 = e^\top e/(n-k)$ is unbiased for $\sigma^2$; OLS is BLUE (Gauss–Markov) |
| A1–A5 | $\hat\beta \mid X \sim N(\beta, \sigma^2(X^\top X)^{-1})$; exact $t$ and $F$ tests; OLS is the MLE of $\beta$ |

**Exact inference under A1–A5.** With $\widehat{\mathrm{SE}}(\hat\beta_j) = \sqrt{s^2\,[(X^\top X)^{-1}]_{jj}}$,
$$t_j = \frac{\hat\beta_j - \beta_j}{\widehat{\mathrm{SE}}(\hat\beta_j)} \sim t_{n-k}.$$
For $q$ linear restrictions $H_0: R\beta = r$, with $\mathrm{SSR}_u$ and $\mathrm{SSR}_r$ the sums of squared residuals of the unrestricted and restricted fits:
$$F = \frac{(R\hat\beta - r)^\top [R(X^\top X)^{-1}R^\top]^{-1}(R\hat\beta - r)}{q\,s^2} = \frac{(\mathrm{SSR}_r - \mathrm{SSR}_u)/q}{\mathrm{SSR}_u/(n-k)} \sim F_{q,\,n-k}.$$

**Variance of a single slope coefficient.**
$$\operatorname{Var}(\hat\beta_j \mid X) = \frac{\sigma^2}{\mathrm{SST}_j\,(1-R_j^2)},$$
where $\mathrm{SST}_j = \sum_i (x_{ij}-\bar x_j)^2$ and $R_j^2$ is the $R^2$ from regressing $x_j$ on the other regressors (with intercept). $1/(1-R_j^2)$ is the variance inflation factor ([[Multicollinearity]]). Precision improves with less noise, more observations, more spread in $x_j$, and less overlap with the other regressors.

**Large-sample theory (no normality, no strict exogeneity).** Assume $(x_i, y_i)$ i.i.d., $E[x_i\varepsilon_i] = 0$ (contemporaneous orthogonality, weaker than A3), $Q = E[x_ix_i^\top]$ invertible, and finite fourth moments. Then
$$\hat\beta \xrightarrow{p} \beta,\qquad \sqrt n(\hat\beta - \beta) \xrightarrow{d} N\!\left(0,\ Q^{-1}\Omega Q^{-1}\right),\qquad \Omega = E[\varepsilon_i^2 x_ix_i^\top].$$
Under homoskedasticity $\Omega = \sigma^2 Q$, and the variance collapses to the classical $\sigma^2 Q^{-1}$. Otherwise, estimate the sandwich with White/HC standard errors ([[Heteroskedasticity and Robust Standard Errors]]). Serial correlation calls for [[Newey-West Standard Errors]] and grouped data for [[Clustered Standard Errors]]. The i.i.d. assumption can be relaxed to stationary, ergodic data, which is what time-series regressions rely on.

**MLE link.** Under A5 the log-likelihood in $\beta$ is $-\lVert y - X\beta\rVert^2/(2\sigma^2)$ plus a constant, so OLS is the MLE of $\beta$. The MLE of $\sigma^2$ is $e^\top e/n$, which is biased downward ([[Maximum Likelihood Estimation]]).

## Derivation

### 1. The normal equations
Expand the objective:
$$S(b) = (y - Xb)^\top(y - Xb) = y^\top y - 2b^\top X^\top y + b^\top X^\top X b.$$
Using $\partial(b^\top a)/\partial b = a$ and $\partial(b^\top A b)/\partial b = 2Ab$ for symmetric $A$ ([[Matrix Calculus]]):
$$\nabla S(b) = -2X^\top y + 2X^\top X b = 0 \quad\Longrightarrow\quad X^\top X\,\hat\beta = X^\top y.$$
The Hessian $2X^\top X$ is positive semidefinite because $v^\top X^\top X v = \lVert Xv\rVert^2 \ge 0$, so $S$ is convex and any solution of the normal equations is a global minimum. The Hessian is positive definite exactly when $Xv \ne 0$ for every $v \ne 0$, that is, when $X$ has full column rank. In that case $X^\top X$ is invertible and $\hat\beta = (X^\top X)^{-1}X^\top y$ is the unique minimiser.

### 2. Global minimum without calculus
Write $y - Xb = (y - X\hat\beta) + X(\hat\beta - b) = e + X(\hat\beta - b)$. The cross term $2(\hat\beta - b)^\top X^\top e$ is zero by the normal equations, so
$$S(b) = S(\hat\beta) + (b - \hat\beta)^\top X^\top X (b - \hat\beta) \;\ge\; S(\hat\beta),$$
with equality iff $X(b - \hat\beta) = 0$. Under full rank this forces $b = \hat\beta$, so the minimiser is unique.

### 3. Unbiasedness
Substitute $y = X\beta + \varepsilon$:
$$\hat\beta = (X^\top X)^{-1}X^\top(X\beta + \varepsilon) = \beta + (X^\top X)^{-1}X^\top\varepsilon.$$
Conditional on $X$, the matrix $(X^\top X)^{-1}X^\top$ is a constant, so
$$E[\hat\beta \mid X] = \beta + (X^\top X)^{-1}X^\top E[\varepsilon \mid X] = \beta \qquad \text{(by A3)},$$
and $E[\hat\beta] = \beta$ by the law of iterated expectations. The weaker condition $E[x_i\varepsilon_i] = 0$ is not enough. Each $\hat\beta_j$ is a combination of all the $\varepsilon_i$ with weights that depend on all rows of $X$, so we need $E[\varepsilon_i \mid x_1,\dots,x_n] = 0$ for **every** $i$. A lagged dependent variable as regressor violates this: $\varepsilon_t$ moves $y_t$, which is next period's regressor. OLS is then biased in finite samples but still consistent.

### 4. Variance
From step 3, $\hat\beta - \beta = A\varepsilon$ with $A = (X^\top X)^{-1}X^\top$. Writing $\Sigma = \operatorname{Var}(\varepsilon \mid X)$,
$$\operatorname{Var}(\hat\beta \mid X) = A\,\Sigma\,A^\top = (X^\top X)^{-1}X^\top\Sigma X(X^\top X)^{-1}.$$
This is the general "sandwich". Under A4, $\Sigma = \sigma^2 I$ and it collapses to $\sigma^2(X^\top X)^{-1}X^\top X(X^\top X)^{-1} = \sigma^2(X^\top X)^{-1}$.

### 5. Why $s^2$ divides by $n-k$
Since $MX = 0$, $e = My = M(X\beta + \varepsilon) = M\varepsilon$. Because $M$ is symmetric and idempotent, $e^\top e = \varepsilon^\top M^\top M\varepsilon = \varepsilon^\top M\varepsilon$. A scalar equals its own trace, and the trace is invariant under cyclic permutation, so
$$E[e^\top e \mid X] = E[\operatorname{tr}(M\varepsilon\varepsilon^\top) \mid X] = \operatorname{tr}(M\,\sigma^2 I_n) = \sigma^2\operatorname{tr}(M).$$
Finally, $\operatorname{tr}(H) = \operatorname{tr}((X^\top X)^{-1}X^\top X) = \operatorname{tr}(I_k) = k$, so $\operatorname{tr}(M) = n - k$. Hence $E[e^\top e] = \sigma^2(n-k)$ and $s^2 = e^\top e/(n-k)$ is unbiased. Intuitively, the fit uses up $k$ dimensions of $\mathbb{R}^n$. The residuals live in the remaining $(n-k)$-dimensional subspace, so they are systematically smaller than the true errors.

### 6. Simple regression
With $X = [\mathbf 1, x]$, the first normal equation $\sum_i(y_i - \hat\beta_0 - \hat\beta_1x_i) = 0$ gives $\hat\beta_0 = \bar y - \hat\beta_1\bar x$. Substitute this into the second, $\sum_i x_i(y_i - \hat\beta_0 - \hat\beta_1x_i) = 0$:
$$\sum_i x_i\big[(y_i - \bar y) - \hat\beta_1(x_i - \bar x)\big] = 0 \;\Longrightarrow\; \hat\beta_1 = \frac{\sum_i x_i(y_i-\bar y)}{\sum_i x_i(x_i-\bar x)} = \frac{S_{xy}}{S_{xx}}.$$
The last step uses $\sum_i \bar x(y_i - \bar y) = \sum_i \bar x(x_i - \bar x) = 0$, which lets you replace $x_i$ by $x_i - \bar x$ in both sums.

### 7. Variance of one coefficient, via FWL
By the [[Frisch-Waugh-Lovell Theorem]], $\hat\beta_j = \tilde x_j^\top y/(\tilde x_j^\top\tilde x_j)$, where $\tilde x_j$ is the residual from regressing $x_j$ on the other columns. This is linear in $y$ with weight vector $w = \tilde x_j/(\tilde x_j^\top\tilde x_j)$, so under A4 $\operatorname{Var}(\hat\beta_j \mid X) = \sigma^2 w^\top w = \sigma^2/(\tilde x_j^\top\tilde x_j)$. The denominator is the residual sum of squares of that auxiliary regression, which equals $\mathrm{SST}_j(1-R_j^2)$.

### 8. Asymptotic distribution
Write
$$\sqrt n(\hat\beta - \beta) = \Big(\tfrac1n X^\top X\Big)^{-1}\Big(\tfrac{1}{\sqrt n}\textstyle\sum_i x_i\varepsilon_i\Big).$$
By the law of large numbers, $\tfrac1n X^\top X = \tfrac1n\sum_i x_ix_i^\top \xrightarrow{p} Q$. The terms $x_i\varepsilon_i$ are i.i.d. with mean $0$ (by orthogonality) and variance $\Omega$, so by the CLT the second factor converges in distribution to $N(0, \Omega)$. Combining the two with Slutsky's theorem gives $N(0, Q^{-1}\Omega Q^{-1})$. Consistency follows the same way, since $\hat\beta - \beta = (\tfrac1n X^\top X)^{-1}\,\tfrac1n X^\top\varepsilon \xrightarrow{p} Q^{-1}\cdot 0 = 0$.

## Worked Example

Five months of market excess returns $x$ and stock excess returns $y$, in %:

| Month | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $x$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
| $y$ | $-2$ | $0$ | $1$ | $0$ | $1$ |

1. **Means:** $\bar x = 0$ and $\bar y = 0$.
2. **Sums of squares:** $S_{xx} = 4+1+0+1+4 = 10$, $S_{xy} = (-2)(-2) + (-1)(0) + 0 + (1)(0) + (2)(1) = 6$ and $S_{yy} = 4+0+1+0+1 = 6$.
3. **Coefficients:** the beta is $\hat\beta_1 = 6/10 = 0.6$ and the alpha is $\hat\beta_0 = \bar y - 0.6\,\bar x = 0$.
   - Matrix check: $X^\top X = \begin{pmatrix}5&0\\0&10\end{pmatrix}$ and $X^\top y = (0, 6)^\top$, so $\hat\beta = (0, 0.6)^\top$. The off-diagonal entries are zero because $x$ is already demeaned.
4. **Fit:** the fitted values are $\hat y = (-1.2, -0.6, 0, 0.6, 1.2)$ and the residuals are $e = (-0.8, 0.6, 1.0, -0.6, -0.2)$.
   - Orthogonality check: $\sum e_i = 0$ and $\sum x_ie_i = 1.6 - 0.6 + 0 - 0.6 - 0.4 = 0$.
5. **$R^2$:** $\mathrm{SSR} = 0.64 + 0.36 + 1 + 0.36 + 0.04 = 2.4$ and $\mathrm{SST} = S_{yy} = 6$, so $R^2 = 1 - 2.4/6 = 0.6$. As a check, $\hat\rho = 6/\sqrt{10\cdot 6} = 0.775$ and $\hat\rho^2 = 0.6$.
6. **Standard errors:** $s^2 = 2.4/(5-2) = 0.8$, $\mathrm{SE}(\hat\beta_1) = \sqrt{0.8/10} = 0.283$ and $\mathrm{SE}(\hat\beta_0) = \sqrt{0.8/5} = 0.4$.
7. **Test:** $t = 0.6/0.283 = 2.12$ on $3$ df. The 5% two-sided critical value is $3.18$ and $p \approx 0.12$, so the beta is **not** significantly different from zero, even with $R^2 = 0.6$. With $n-k = 3$ degrees of freedom the $t$ distribution has very fat tails. Don't judge significance from $R^2$.

## Python

The script checks the closed form and the projection property. A Monte Carlo then shows what the OLS standard errors get right and wrong.

```python
import numpy as np
import statsmodels.api as sm

rng = np.random.default_rng(42)
n, k = 500, 3
beta = np.array([1.0, 2.0, -0.5])            # intercept, x1, x2

def draw(hetero):
    X = np.column_stack([np.ones(n), rng.normal(size=(n, 2))])
    sd = np.abs(X[:, 1]) if hetero else 1.0  # Var(eps | x) = x1^2 when hetero
    y = X @ beta + sd * rng.normal(size=n)
    return X, y

def ols(X, y):
    XtX_inv = np.linalg.inv(X.T @ X)
    b = np.linalg.lstsq(X, y, rcond=None)[0]           # QR/SVD, not the explicit inverse
    e = y - X @ b
    se_classic = np.sqrt(e @ e / (n - k) * np.diag(XtX_inv))
    meat = X.T @ (X * e[:, None] ** 2)                 # sum_i e_i^2 x_i x_i'
    se_hc1 = np.sqrt(n / (n - k) * np.diag(XtX_inv @ meat @ XtX_inv))
    return b, e, se_classic, se_hc1

# 1) One sample: normal equations = lstsq = statsmodels, residuals orthogonal to X
X, y = draw(hetero=False)
b, e, se, _ = ols(X, y)
fit = sm.OLS(y, X).fit()
assert np.allclose(b, np.linalg.solve(X.T @ X, X.T @ y))
assert np.allclose(b, fit.params) and np.allclose(se, fit.bse)
print("beta_hat  :", b.round(3))
print("max |X'e| :", f"{np.abs(X.T @ e).max():.1e}")

# 2) Monte Carlo: bias, true sampling sd vs. reported SEs, 95% CI coverage for beta_1
for hetero in (False, True):
    B, SEc, SEh = [], [], []
    for _ in range(4000):
        X, y = draw(hetero)
        b, _, sc, sh = ols(X, y)
        B.append(b); SEc.append(sc); SEh.append(sh)
    B, SEc, SEh = map(np.array, (B, SEc, SEh))
    cover = lambda SE: np.mean(np.abs(B[:, 1] - beta[1]) < 1.96 * SE[:, 1])
    print(f"\nheteroskedastic={hetero}")
    print(f"  mean beta_hat_1       : {B[:, 1].mean():.3f}   (true {beta[1]})")
    print(f"  sd of beta_hat_1      : {B[:, 1].std():.4f}")
    print(f"  mean classical SE     : {SEc[:, 1].mean():.4f}   coverage {cover(SEc):.3f}")
    print(f"  mean HC1 (robust) SE  : {SEh[:, 1].mean():.4f}   coverage {cover(SEh):.3f}")
```

Expected output (the last digits may vary with your numpy version; the pattern won't):
```
beta_hat  : [ 0.998  2.097 -0.497]
max |X'e| : 7.4e-13

heteroskedastic=False
  mean beta_hat_1       : 2.000   (true 2.0)
  sd of beta_hat_1      : 0.0457
  mean classical SE     : 0.0449   coverage 0.945
  mean HC1 (robust) SE  : 0.0447   coverage 0.944

heteroskedastic=True
  mean beta_hat_1       : 1.999   (true 2.0)
  sd of beta_hat_1      : 0.0772
  mean classical SE     : 0.0446   coverage 0.748
  mean HC1 (robust) SE  : 0.0764   coverage 0.944
```

What it shows:
- The normal equations, `lstsq` and `statsmodels` agree, and $X^\top e = 0$ to machine precision.
- Under homoskedasticity, both standard errors match the true sampling s.d., and 95% intervals cover about 95% of the time.
- With $\operatorname{Var}(\varepsilon \mid x) = x_1^2$, $\hat\beta$ is **still unbiased**, but the classical SE is too small by a factor of about $\sqrt3$. The true asymptotic variance is $E[x_1^4]/E[x_1^2]^2 = 3$, while the classical formula gives $1$. Nominal 95% intervals cover only about 75% of the time; the theory gives $2\Phi(1.96/\sqrt3) - 1 \approx 0.74$. The sandwich (HC1) SE fixes it.

## Why a Quant Cares

- **Betas and factor exposures.** Regress an asset's excess returns on factor returns over time: the slopes are the loadings and the intercept is alpha ([[CAPM]], [[Fama-French Factor Models]]). The minimum-variance hedge ratio of $y$ against $x$ is the OLS slope $\mathrm{Cov}(x,y)/\mathrm{Var}(x)$.
- **Cross-sectional regressions are portfolios.** Regress date-$t$ returns on stock characteristics: $\hat f = (X^\top X)^{-1}X^\top r = W^\top r$, with $W = X(X^\top X)^{-1}$. Since $W^\top X = I$, column $j$ of $W$ is a long-short portfolio with unit exposure to characteristic $j$ and zero exposure to all the others. Among all such portfolios it has the smallest $\lVert w\rVert_2$. This is the engine behind [[Fama-MacBeth Regressions]] and factor-return estimation in [[Fundamental Factor Models]], where the regression is usually weighted ([[Weighted and Generalized Least Squares]]).
- **Neutralising signals.** Regress a raw alpha signal on industry dummies, beta and size, then trade the residual. By FWL, the residual is orthogonal to those exposures in-sample ([[Beta and Sector Neutralization]]).
- **Predictive regressions.** In $r_{t+1} = a + b z_t + \varepsilon_{t+1}$, a monthly $R^2$ of about 1% can be economically large. Overlapping horizons need [[Newey-West Standard Errors]] ([[Overlapping Observations]]). A persistent predictor whose shocks are correlated with returns violates strict exogeneity and biases $\hat b$ in finite samples ([[Predictive Regressions and Stambaugh Bias]]). Two trending series can produce a "significant" slope from nothing ([[Spurious Regression]]).
- **Interviews.** Expect to derive $\hat\beta$ on a whiteboard, explain $n-k$, say which assumption buys which result, and handle "what happens if…" variants ([[Regression Interview Puzzles]]).

## Interview Questions

> [!question]- Derive the OLS estimator. When does it exist, and when is it unique?
> Minimise $S(b) = \lVert y - Xb\rVert^2$. The first-order condition $-2X^\top y + 2X^\top Xb = 0$ gives the normal equations $X^\top X\hat\beta = X^\top y$. The Hessian $2X^\top X$ is PSD, so any solution is a global minimum. A minimiser always exists, because the projection of $y$ onto $\mathrm{col}(X)$ always exists. It is unique iff $X$ has full column rank: then $X^\top X$ is invertible and $\hat\beta = (X^\top X)^{-1}X^\top y$. Under rank deficiency (perfect collinearity, the dummy-variable trap, $k > n$), $\hat y$ is still unique but $\hat\beta$ is not; the pseudo-inverse picks the minimum-norm solution.

> [!question]- You regress $y$ on $x$ and get slope $\hat\beta_{y|x}$. If you regress $x$ on $y$, is the slope $1/\hat\beta_{y|x}$?
> No. $\hat\beta_{y|x} = S_{xy}/S_{xx}$ and $\hat\beta_{x|y} = S_{xy}/S_{yy}$, so $\hat\beta_{y|x}\,\hat\beta_{x|y} = S_{xy}^2/(S_{xx}S_{yy}) = \hat\rho^2 = R^2$. The reverse slope equals $1/\hat\beta_{y|x}$ only when $|\hat\rho| = 1$. The two regressions minimise errors in different directions (vertical vs horizontal), and each is pulled toward "no relationship" when the fit is imperfect.

> [!question]- Why is the unbiased estimator of $\sigma^2$ equal to $e^\top e/(n-k)$ and not $e^\top e/n$?
> The residuals are $e = M\varepsilon$, where $M$ projects onto an $(n-k)$-dimensional subspace, so $E[e^\top e] = \sigma^2\operatorname{tr}(M) = \sigma^2(n-k)$. Fitting $k$ parameters imposes $k$ linear constraints on the residuals ($X^\top e = 0$), which makes them systematically smaller than the true errors. The Gaussian MLE divides by $n$ and is biased downward. The difference matters when $k$ is not small relative to $n$, for example in a cross-sectional regression with many industry dummies.

> [!question]- You accidentally stack your dataset twice (every row duplicated). What happens to $\hat\beta$, the standard errors and the $t$-stats?
> $\hat\beta$ is unchanged, because $X^\top X$ and $X^\top y$ both double. The SSR also doubles, so $s^2 = 2\,\mathrm{SSR}/(2n-k)$ barely moves, while $(X^\top X)^{-1}$ halves. The SEs shrink by a factor of $\sqrt{(2n-k)/(n-k)} \approx \sqrt2$ and the $t$-stats grow by about $\sqrt2$, with zero new information. The same mechanism inflates $t$-stats with overlapping returns or repeated panel observations: the classical formula assumes every row is an independent draw.

> [!question]- What breaks if the errors are heteroskedastic?
> Unbiasedness and consistency survive, because they only need exogeneity. Two things break. (1) The classical formula $s^2(X^\top X)^{-1}$ is wrong; the true variance is the sandwich $(X^\top X)^{-1}X^\top\Sigma X(X^\top X)^{-1}$. When the error variance is larger where $x$ is far from its mean (typical when big moves come in high-volatility periods), classical SEs are too small and the $t$-stats overstate significance. (2) OLS is no longer BLUE: WLS/GLS with the right weights is more efficient. The standard fix is White/HC standard errors, plus WLS if you can model the variance ([[Heteroskedasticity and Robust Standard Errors]]).

> [!question]- What breaks if you omit a relevant regressor?
> Suppose the truth is $y = \beta_1x_1 + \beta_2x_2 + \varepsilon$ and you regress $y$ on $x_1$ alone. Then $\operatorname{plim}\hat\beta_1 = \beta_1 + \beta_2\delta$, where $\delta = \mathrm{Cov}(x_1,x_2)/\mathrm{Var}(x_1)$ is the slope from regressing $x_2$ on $x_1$. The estimate is biased and inconsistent unless $\beta_2 = 0$ or $x_1$ and $x_2$ are uncorrelated, and the standard errors give no warning. In finance, a "value" signal correlated with size looks better or worse depending on whether size is controlled for ([[Omitted Variable Bias]]).

> [!question]- Is OLS unbiased for $\phi$ in the AR(1) model $y_t = c + \phi y_{t-1} + \varepsilon_t$?
> No. The regressor $y_{t-1}$ is uncorrelated with the current shock $\varepsilon_t$, so contemporaneous orthogonality holds and OLS is **consistent**. But $\varepsilon_t$ moves $y_t$, the regressor in the next equation, so strict exogeneity fails and OLS is biased in finite samples. With an intercept the bias is approximately $-(1+3\phi)/T$ (Kendall, 1954). For $\phi = 0.9$ and $T = 100$ that is about $-0.04$, so OLS understates persistence. Stambaugh bias in predictive regressions on persistent valuation ratios is a close cousin.

> [!question]- Each day you regress stock returns cross-sectionally on a signal plus a full set of industry dummies (no intercept). Interpret the signal's coefficient as a portfolio return. What are the portfolio's properties?
> $\hat f = (X^\top X)^{-1}X^\top r$, so $\hat f_s = w^\top r$, where $w$ is the signal's column of $W = X(X^\top X)^{-1}$. From $W^\top X = I$ you get two properties. (i) $w^\top s = 1$: unit exposure to the signal. (ii) $w^\top d_g = \sum_{i\in g} w_i = 0$ for every industry $g$: the portfolio is dollar-neutral within each industry, and hence overall. It is also the minimum-$\lVert w\rVert_2$ portfolio with these exposures. Minimising $w^\top w$ subject to $X^\top w = e_s$, the Lagrangian gives $w = X\lambda$ and the constraint gives $\lambda = (X^\top X)^{-1}e_s$. If returns are $r = Xf + u$ with $\operatorname{Var}(u) = \sigma^2 I$, minimum norm means minimum variance among portfolios with those exposures. With heteroskedastic $u$, WLS with weights $1/\sigma_i^2$ restores that property. This is why [[Fama-MacBeth Regressions]] slopes are returns on tradable long-short portfolios.

## Pitfalls

- **"OLS is unbiased" is not "OLS is causal".** OLS always estimates the best linear predictor. A causal reading needs $E[\varepsilon \mid X] = 0$ in the model you care about. That fails with omitted variables, simultaneity ([[Endogeneity and Instrumental Variables]]) and measurement error in $x$ ([[Errors-in-Variables and Attenuation Bias]]).
- **Heteroskedasticity does not bias $\hat\beta$**; it invalidates the standard errors. Conversely, a "significant" $t$-stat built from i.i.d. SEs on overlapping, autocorrelated or clustered data means little.
- **Normality is not required** for unbiasedness, consistency or (in large samples) valid inference. It buys exact small-sample $t$ and $F$ distributions. No result requires $x$ or $y$ themselves to be normal.
- **"Linear" means linear in the parameters.** $y = \beta_0 + \beta_1x + \beta_2x^2$ is an OLS problem.
- **A low $R^2$ is not a failed regression.** Return-prediction $R^2$s are tiny, and in-sample $R^2$ never falls when you add a regressor ([[R-squared and Adjusted R-squared]]).
- **Dummy trap.** An intercept plus a full set of category dummies is perfectly collinear. Drop one dummy or drop the intercept.
- **Outliers.** With squared loss, a few extreme returns can dominate the fit. Winsorise or use robust regression ([[Robust Statistics and Outliers]]).
- **Numerics.** Don't compute `inv(X.T @ X) @ X.T @ y`. Forming $X^\top X$ squares the condition number. Solve with QR or SVD (`np.linalg.lstsq`) instead ([[Gram-Schmidt and QR Decomposition]], [[Condition Number and Numerical Stability]]).

## Flashcards
#flashcards/statistics

OLS estimator in matrix form::$\hat\beta = (X^\top X)^{-1}X^\top y$

When is the OLS estimator unique?::When $X$ has full column rank, so that $X^\top X$ is invertible

Which assumptions make OLS unbiased?::Linearity, full rank and strict exogeneity $E[\varepsilon \mid X] = 0$

Classical variance of $\hat\beta$, and the assumption it needs::$\sigma^2(X^\top X)^{-1}$; requires homoskedastic, uncorrelated errors

Why does $s^2$ divide by $n-k$?::$E[e^\top e] = \sigma^2\operatorname{tr}(M) = \sigma^2(n-k)$: the residuals live in an $(n-k)$-dimensional subspace

Simple-regression slope in terms of moments::$\hat\beta_1 = \widehat{\mathrm{Cov}}(x,y)/\widehat{\mathrm{Var}}(x) = \hat\rho\,s_y/s_x$

Does heteroskedasticity bias OLS coefficients?::No. They stay unbiased and consistent, but classical SEs are wrong and OLS is not BLUE; use robust (sandwich) SEs

Variance of a slope $\hat\beta_j$ in multiple regression::$\sigma^2/[\mathrm{SST}_j(1-R_j^2)]$, with $R_j^2$ from regressing $x_j$ on the other regressors

Asymptotic variance of $\sqrt n(\hat\beta-\beta)$ without homoskedasticity::$Q^{-1}\Omega Q^{-1}$, with $Q = E[xx^\top]$ and $\Omega = E[\varepsilon^2xx^\top]$

Product of the slopes from regressing $y$ on $x$ and $x$ on $y$::$\hat\rho^2 = R^2$

## Related

- [[Geometry of OLS]]: projection view, hat matrix, leverage
- [[Frisch-Waugh-Lovell Theorem]]: partialling out
- [[Gauss-Markov Assumptions]]: why OLS is BLUE
- [[R-squared and Adjusted R-squared]]
- [[Regression Interview Puzzles]]
- When the assumptions fail: [[Multicollinearity]], [[Omitted Variable Bias]], [[Heteroskedasticity and Robust Standard Errors]], [[Newey-West Standard Errors]], [[Clustered Standard Errors]], [[Weighted and Generalized Least Squares]], [[Regression Diagnostics]]
- Time-series regressions: [[Predictive Regressions and Stambaugh Bias]], [[Overlapping Observations]], [[Spurious Regression]]
- [[Maximum Likelihood Estimation]]: OLS is the Gaussian MLE
- [[Ridge Regression]], [[Lasso and Elastic Net]]: penalised least squares
- [[Projections and Orthogonality]], [[Conditional Expectation]]
- [[CAPM]], [[Fama-MacBeth Regressions]]

## Sources

- [[Introductory Econometrics]]: Wooldridge, chapters 2–5 (the simple regression model, multiple regression estimation, inference, OLS asymptotics).
- [[An Introduction to Statistical Learning (Python Edition)]]: chapter 3, "Linear Regression"; applied view with Python labs.
- [[The Elements of Statistical Learning]]: chapter 3, "Linear Methods for Regression"; projection and QR view.
- White (1980), *Econometrica*: the heteroskedasticity-consistent covariance estimator.
- Stambaugh (1999), "Predictive Regressions", *Journal of Financial Economics*: small-sample bias with persistent predictors.
- Kendall (1954), *Biometrika*: small-sample bias of the estimated autocorrelation coefficient.

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
