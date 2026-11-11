---
type: topic
subject: statistics
phase: 2
order: 15
sprint: 4
sprint_order: 41
status: learning
confidence: 0
priority: high
origin: curriculum
verified: false
created: 2026-11-02
last_reviewed:
next_review: 2026-11-08
review_count: 0
gap_count: 0
last_asked:
mistake_count: 0
prerequisites: ["[[OLS Regression]]", "[[Projections and Orthogonality]]", "[[Covariance and Correlation]]"]
aliases: ["FWL", "Frisch-Waugh Theorem", "Partialling Out", "Partialing Out", "Residual Regression"]
---
# Frisch-Waugh-Lovell Theorem

> [!summary] TL;DR
> In a regression with several inputs, you can get the coefficient on one input in three simple steps. First, strip out of that input everything the other inputs can explain. Second, strip the same things out of $y$. Third, run a one-input regression of what's left of $y$ on what's left of the input. You get **exactly** the same coefficient and the same residuals as the full regression. So "holding the others fixed" really means "using only the part of this input that the others can't explain". This explains three things. Demeaning can replace an intercept. Fixed effects can be handled by demeaning. And a neutralised signal gives the same answer as a regression with controls.

## Intuition

**The big idea.** A regression with several inputs says it gives "the effect of this input, with the other inputs held fixed". But in real data nothing is held fixed, because the inputs move together. The **Frisch-Waugh-Lovell theorem (FWL)** shows what the regression really does. It uses only the part of each input that the other inputs cannot explain.

**Why it matters.** Quants "control for" things all the time: the market, the sector, the size of the company. FWL tells you which ways of doing this are correct and which give a wrong answer. It is also the reason that neutralising a signal and adding controls to a regression are the same thing.

**A real-life analogy.** You want to know how much a swimming pool adds to the price of a house. But houses with pools are usually bigger, and bigger houses cost more. If you just compare houses with and without a pool, the pool gets credit for the size. So you ask a better question in two parts:
- *For its size*, is this house more likely than usual to have a pool?
- *For its size*, is its price higher than usual?

Then you compare the two answers across houses. The link between them is the true effect of the pool. "For its size" is what "holding size fixed" means.

## Simple Example

Take five stocks on one day. Each stock has a beta score, a momentum signal and a next-day return. All numbers are measured from the average of the five stocks.

| Stock | A | B | C | D | E |
|---|---|---|---|---|---|
| Beta score | −2 | −1 | 0 | 1 | 2 |
| Momentum signal | −1 | −1 | 0 | 1 | 1 |
| Next-day return (%) | −2 | −2 | 1 | 1 | 2 |

**Naive answer.** Look at momentum alone. Multiply momentum by return for each stock and add: $2 + 2 + 0 + 1 + 2 = 7$. Add the squares of momentum: $1 + 1 + 0 + 1 + 1 = 4$. The slope is $7/4 = 1.75$. So one unit of momentum seems to add 1.75% of return.

**The problem.** High-momentum stocks here are also high-beta stocks. Part of the 1.75 is really the effect of beta.

**Step 1: remove beta from momentum.** On average, momentum is 0.6 times the beta score. Subtract that part: momentum − 0.6 × beta gives $(0.2, -0.4, 0, 0.4, -0.2)$. This is the "pure" momentum.

**Step 2: remove beta from the returns.** On average, the return is 1.1 times the beta score. Subtract that part: return − 1.1 × beta gives $(0.2, -0.9, 1.0, -0.1, -0.2)$.

**Step 3: compare what is left.** Multiply pure momentum by cleaned return and add: $0.04 + 0.36 + 0 - 0.04 + 0.04 = 0.4$. Add the squares of pure momentum: $0.04 + 0.16 + 0 + 0.16 + 0.04 = 0.4$. The slope is $0.4/0.4 = 1.0$.

So the effect of momentum with beta held fixed is 1.0, not 1.75. A full regression of return on beta and momentum together gives exactly the same 1.0.

## Building Blocks

We use one running example: five stocks on one day. Every column has already been demeaned across the five stocks. (**Demeaned** means the average was subtracted. We'll see that this is the same as including an intercept.)

| Stock | A | B | C | D | E |
|---|---|---|---|---|---|
| Beta score $x_1$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
| Momentum signal $x_2$ | $-1$ | $-1$ | $0$ | $1$ | $1$ |
| Next-day return $y$ (%) | $-2$ | $-2$ | $1$ | $1$ | $2$ |

**1. A one-input slope is co-movement divided by own movement.** With demeaned data, the slope of $y$ on $x$ is $\sum x_iy_i / \sum x_i^2$. That is how much the two move together, per unit of $x$'s own movement.
- For momentum alone: $\sum x_2y = 2+2+0+1+2 = 7$ and $\sum x_2^2 = 4$, so the slope is $7/4 = 1.75$.

See [[OLS Regression]].

**2. A residual is "what's left over".** Regress one variable on another and keep the misses. The residual is the part the second variable can't explain. It has zero correlation with that variable.
- Regress momentum on beta: the slope is $\sum x_1x_2/\sum x_1^2 = 6/10 = 0.6$.
- The residual is $x_2 - 0.6\,x_1 = (0.2,\ -0.4,\ 0,\ 0.4,\ -0.2)$.
- Check that beta can't explain it: $\sum x_1 \times \text{residual} = -0.4 + 0.4 + 0 + 0.4 - 0.4 = 0$.

See [[Projections and Orthogonality]].

**3. Demeaning is the simplest residual.** Regressing a variable on a column of 1s just fits its average. So the residual is "value minus average". For $(3, 5, 7)$ the average is 5 and the residuals are $(-2, 0, 2)$. Remember this. It is the theorem below, with the intercept in the role of "the other input".

**4. Correlated inputs share credit.** When two inputs move together, a one-input regression gives the included input credit for the other's work.
- Momentum and beta here have correlation $6/\sqrt{10 \times 4} \approx 0.95$.
- On a day the market rose, high-beta stocks went up. Those stocks were also the momentum stocks. So momentum's slope of $1.75$ includes some of beta's effect.

See [[Covariance and Correlation]] and [[Omitted Variable Bias]].

## How It Works

### The problem
A multiple regression promises coefficients that mean "the effect of this input, *holding the others fixed*". But real data never holds anything fixed. High-momentum stocks are also high-beta stocks. So where does the regression get its answer from? The Frisch-Waugh-Lovell theorem (FWL) answers this. The answer is a three-step recipe you can do by hand.

### The recipe
To get the coefficient on the signal, controlling for beta:
1. **Clean the signal.** Regress the signal on beta (and the intercept) and keep the residual. This is the "pure signal". It is the part of the signal that beta can't explain.
2. **Clean the returns.** Regress returns on the same controls and keep the residual. This is the "beta-adjusted return".
3. **Regress cleaned on cleaned.** Run a simple one-input regression of step 2 on step 1. Its slope equals the multiple-regression coefficient on the signal. It is *exactly* equal, not approximately. Its residuals are exactly the multiple regression's residuals.

```mermaid
flowchart LR
    S["Signal"] --> S1["Regress on the controls,<br/>keep the residual<br/>(pure signal)"]
    R["Returns"] --> R1["Regress on the same controls,<br/>keep the residual<br/>(adjusted returns)"]
    S1 --> F["Simple regression:<br/>adjusted returns on pure signal"]
    R1 --> F
    F --> O["Slope = multiple-regression coefficient<br/>Residuals = multiple-regression residuals"]
```

In the running example, the pure signal is $(0.2, -0.4, 0, 0.4, -0.2)$. The slope on it is $1.0$, not $1.75$. Much of momentum's apparent effect was really beta.

![[Attachments/Frisch-Waugh-Lovell Theorem/partialling-out.svg]]
*120 simulated stocks. The signal's true effect is 1.0, and its correlation with beta is 0.8. Left: the raw slope is about 1.9, because the signal gets credit for beta's work. Right: after removing beta from both variables, the slope is the multiple-regression coefficient. The right panel is also narrower. Removing beta takes away much of the signal's spread, and less spread means a less precise slope.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> rng = np.random.default_rng(3)
> n = 120
> beta = rng.normal(size=n)                          # market-beta score
> signal = 0.8 * beta + 0.6 * rng.normal(size=n)     # signal, correlated 0.8 with beta
> ret = 1.0 * beta + 1.0 * signal + rng.normal(size=n)   # true effect of the signal: 1.0
>
> def resid(v, z):
>     Z = np.column_stack([np.ones_like(z), z])
>     return v - Z @ np.linalg.lstsq(Z, v, rcond=None)[0]
>
> s_res, r_res = resid(signal, beta), resid(ret, beta)
> xs = np.array([-3, 3])
> fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.4), sharex=True, sharey=True)
> panels = [(axes[0], signal, ret, "Raw: return vs signal"),
>           (axes[1], s_res, r_res, "After removing beta from both")]
> for ax, x, y, title in panels:
>     b, a = np.polyfit(x, y, 1)
>     dots(ax, x, y, size=6)
>     ax.plot(xs, a + b * xs, color=ORANGE)
>     ax.set_title(title)
>     ax.text(0.03, 0.96, f"slope = {b:.2f}", transform=ax.transAxes, va="top",
>             fontsize=11, color=INK, fontweight="bold")
>     ax.set_xlim(*xs); ax.set_ylim(-6, 6)
> axes[0].text(0.03, 0.88, "signal gets credit for beta's work", transform=axes[0].transAxes,
>              va="top", fontsize=10, color=INK2)
> axes[1].text(0.03, 0.88, "= the multiple-regression coefficient\n(true value 1.0)",
>              transform=axes[1].transAxes, va="top", fontsize=10, color=INK2)
> axes[0].set_xlabel("Signal")
> axes[1].set_xlabel("Signal residual (the part beta can't explain)")
> axes[0].set_ylabel("Return (left) / return residual (right)")
> save(fig, "Frisch-Waugh-Lovell Theorem", "partialling-out")
> ```

### Why it works, in words
Split the signal into two pieces. One is the part beta can explain (some multiple of beta). The other is the leftover (the pure signal).
- **The first piece moves exactly like beta.** The data can't tell whether an effect along that direction belongs to beta or to the signal. The multiple regression lets beta's coefficient absorb it.
- **The leftover is the only movement unique to the signal.** So it is the only thing that can identify the signal's own coefficient.

So the signal's coefficient is learned entirely from the pure signal. That is what "holding beta fixed" means in practice. Roughly, the regression asks this question. When a stock's signal is higher than is typical for its beta, is its return also higher than is typical for its beta?

### Which shortcuts are safe?
People "control for beta" in four different ways. Only some of them work:
- **Clean both** (the recipe): correct coefficient and correct residuals.
- **Clean only the signal**, then regress raw returns on it: **correct coefficient**. The pure signal is uncorrelated with beta. So the beta part of returns adds nothing to the co-movement. But the residuals still contain beta's effect. So the standard error and $R^2$ are wrong.
- **Clean only the returns**, then regress them on the raw signal: **wrong coefficient**. The adjusted returns only respond to the pure signal. But you divide by the variance of the *whole* signal, which is bigger. The coefficient shrinks toward zero by the factor $1-R^2$. Here $R^2$ is the share of the signal that beta explains. In the running example $R^2 = 0.9$, so you'd get $1.0 \times 0.1 = 0.1$.
- **Ignore beta**: the signal takes credit for beta's work through their correlation ([[Omitted Variable Bias]]).

![[Attachments/Frisch-Waugh-Lovell Theorem/shortcuts-vs-correlation.svg]]
*Population values when both true effects equal 1 and both inputs are standardised. Ignoring beta overstates the signal's effect. Cleaning only the returns understates it. The error is large when the correlation is high.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> rho = np.linspace(0, 0.95, 200)   # correlation between the signal and beta; true effects b1 = b2 = 1
> fig, ax = plt.subplots(figsize=(7.5, 4.4))
> ax.plot(rho, 1 + rho, color=ORANGE)
> ax.plot(rho, np.ones_like(rho), color=BLUE)
> ax.plot(rho, 1 - rho**2, color=AQUA)
> ax.text(0.12, 1.55, "ignore beta: 1 + ρ", color=ORANGE, fontsize=11, fontweight="bold")
> ax.text(0.02, 1.05, "residualise both, or just the signal: 1 (correct)", color=BLUE, fontsize=11, fontweight="bold")
> ax.text(0.04, 0.42, "residualise returns only: 1 − ρ²", color=AQUA, fontsize=11, fontweight="bold")
> ax.set_xlim(0, 0.95); ax.set_ylim(0, 2.05)
> ax.set_xlabel("Correlation ρ between the signal and beta")
> ax.set_ylabel("Estimated effect of the signal")
> ax.set_title("Three ways to 'control for beta' (true effect = 1)")
> save(fig, "Frisch-Waugh-Lovell Theorem", "shortcuts-vs-correlation")
> ```

### Things that are secretly FWL
- **An intercept is demeaning.** Including an intercept gives the same slopes as demeaning every variable and dropping the intercept. The "other input" is the column of 1s, and the residual from it is "value minus average".
- **Fixed effects are demeaning within groups.** A dummy for each industry, stock or date gives the same coefficients as subtracting each group's average from every variable. With 3,000 stock dummies you never build the dummy matrix. You just demean per stock. Date dummies in a stock panel are the same as subtracting each day's cross-sectional average.
- **Time trends and seasonal dummies.** Including a linear time trend gives the same slopes as detrending every variable first. That was Frisch and Waugh's original 1933 point. Lovell (1963) showed the same for seasonal dummies. The catch: you must clean **every** variable with the **same** regression. Ready-made "seasonally adjusted" data uses a different filter, so the equivalence fails.
- **Signal neutralisation.** Neutralise a signal against industry, beta and size. Then regress returns on it. You get the same coefficient as a regression of returns on the raw signal with those controls ([[Beta and Sector Neutralization]]).

### What it says about precision
The coefficient's uncertainty depends on the spread of the *pure* signal, not the raw one. Suppose the controls explain 90% of the signal's variance. Then only 10% is left to learn from, and the variance of the estimate is 10 times larger. That is [[Multicollinearity]] seen through FWL.

> [!tip] Explain it back (about 30 seconds)
> "In a regression with several inputs, each coefficient is supposed to be the effect holding the others fixed. FWL says how the regression actually does that. Say I want the coefficient on my signal while controlling for beta. I regress the signal on beta and keep the residual. That is the part of the signal that beta can't explain. I do the same with the returns. Then I regress the cleaned returns on the cleaned signal. The slope is exactly the multiple-regression coefficient, and the residuals are identical. So a coefficient is learned only from its input's unique movement. That explains three things. Correlated controls make estimates noisy. Demeaning replaces an intercept or fixed effects. And cleaning the returns but not the signal gives a coefficient that's too small."

## Definition and Key Results

**Setup.** Split the inputs into two groups:
$$y = X_1\beta_1 + X_2\beta_2 + \varepsilon$$
- **$y$:** the column of outcomes (for example the returns), one per observation.
- **$X_1$:** the table of controls (for example the intercept and beta). It has $k_1$ columns.
- **$X_2$:** the table of inputs you care about (for example the signal). It has $k_2$ columns. In total there are $k = k_1 + k_2$ columns.
- **$\beta_1$, $\beta_2$:** the coefficients of the two groups.
- **$\varepsilon$:** the noise.

In words: the outcome is a weighted sum of the controls, plus a weighted sum of the inputs of interest, plus noise.

**The residual-maker.**
$$M_1 = I - X_1(X_1^\top X_1)^{-1}X_1^\top$$
- **$I$:** the identity matrix, which leaves a vector unchanged.
- **$X_1(X_1^\top X_1)^{-1}X_1^\top$:** the matrix that gives the fitted values from a regression on the controls.
- **$M_1$:** the difference of the two. It gives "original minus fitted", which is the residual.

In words: multiply any vector by $M_1$ and you get what's left after the controls have explained what they can.

Write $\tilde y = M_1y$ and $\tilde X_2 = M_1X_2$ for the cleaned versions. Two facts do all the work:
- $M_1X_1 = 0$. The controls explain themselves completely, so nothing is left.
- $M_1$ is symmetric and $M_1M_1 = M_1$. Cleaning twice is the same as cleaning once.

**The theorem.** The OLS coefficients on $X_2$ in the full regression are
$$\hat\beta_2 = (\tilde X_2^\top\tilde X_2)^{-1}\tilde X_2^\top\tilde y.$$
- **$\hat\beta_2$:** the estimated coefficients on $X_2$ in the full regression.
- **$\tilde X_2$:** the inputs of interest, cleaned of the controls.
- **$\tilde y$:** the outcome, cleaned of the controls.

This is the OLS formula for regressing $\tilde y$ on $\tilde X_2$. The residuals of that regression equal the full regression's residuals $e$. In words: cleaned on cleaned gives the same coefficient and the same leftovers.

**One input at a time.** For a single coefficient $j$:
$$\hat\beta_j = \frac{\sum_i \tilde x_{ij}\,y_i}{\sum_i \tilde x_{ij}^2}$$
- **$\hat\beta_j$:** the estimated coefficient of input $j$.
- **$\tilde x_{ij}$:** the pure part of input $j$ for observation $i$. It is the residual from regressing $x_j$ on all the *other* inputs, intercept included.
- **$y_i$:** the outcome for observation $i$.
- **Top:** how $y$ moves with the pure part of $x_j$.
- **Bottom:** how much pure movement there is.

In words: it's co-movement over own movement again, using only $x_j$'s unique part. Note that $y$ itself doesn't need cleaning to get the coefficient.

**The shortcuts compared.** There is one input of interest, $x_2$, and an intercept among the controls. $R_2^2$ is the share of $x_2$'s variance that the controls explain.

| What you regress | Coefficient you get | Residuals |
|---|---|---|
| $\tilde y$ on $\tilde x_2$ | $\hat\beta_2$ ✓ | the full regression's ✓ |
| $y$ on $\tilde x_2$ | $\hat\beta_2$ ✓ | too big: they still contain the controls' effect |
| $\tilde y$ on $x_2$ | $\hat\beta_2\,(1 - R_2^2)$ ✗ | wrong |
| $y$ on $x_2$, no controls | $\hat\beta_2 + (\text{slope of } x_1 \text{ on } x_2)\,\hat\beta_1$ ✗ | wrong |

**Short versus long regression.** The "short" regression is $y$ on $X_1$ alone. Let $\tilde\beta_1$ be its coefficients. The "long" regression is the full one. Let $\hat\beta_1, \hat\beta_2$ be its coefficients. Then, exactly, in every sample:
$$\tilde\beta_1 = \hat\beta_1 + \hat\Delta\,\hat\beta_2,\qquad \hat\Delta = (X_1^\top X_1)^{-1}X_1^\top X_2$$
- **$\tilde\beta_1$:** the coefficients on $X_1$ when $X_2$ is left out.
- **$\hat\beta_1$:** the coefficients on $X_1$ when $X_2$ is included (the holding-fixed coefficients).
- **$\hat\beta_2$:** the effect of the left-out inputs.
- **$\hat\Delta$:** the slopes from regressing each column of $X_2$ on $X_1$. They say how much the left-out inputs move with the included ones.

In words: short coefficient = holding-fixed coefficient + (how the omitted input moves with the included one) × (the omitted input's effect). This is the in-sample version of [[Omitted Variable Bias]].

Special case: suppose $X_1^\top X_2 = 0$ (the two groups are orthogonal). Then $\hat\Delta = 0$, and adding or dropping $X_2$ doesn't change $\hat\beta_1$ at all.

**Precision.** Because $\hat\beta_2$ comes from a regression on $\tilde X_2$:
$$\operatorname{Var}(\hat\beta_2 \mid X) = \sigma^2(\tilde X_2^\top\tilde X_2)^{-1},\qquad \text{one input: } \operatorname{Var}(\hat\beta_j \mid X) = \frac{\sigma^2}{\sum_i\tilde x_{ij}^2} = \frac{\sigma^2}{\mathrm{SST}_j(1-R_j^2)}$$
- **$\sigma^2$:** the variance of the noise.
- **$\sum_i\tilde x_{ij}^2$:** the spread of the pure part of input $j$.
- **$\mathrm{SST}_j$:** the total spread of input $j$ around its average.
- **$R_j^2$:** the share of input $j$'s variance that the other inputs explain.

In words: the uncertainty depends only on the spread of the pure part. $1/(1-R_j^2)$ is the variance inflation factor from [[OLS Regression]].

**Degrees of freedom.** If you run step 3 in software, it estimates the noise as $s^2 = e^\top e/(n - k_2)$. The right divisor is $n - k$. The controls used up $k_1$ degrees of freedom in steps 1–2, and step 3 doesn't know that. The fix:
$$\mathrm{SE}_{\text{correct}} = \mathrm{SE}_{\text{step 3}} \times \sqrt{\frac{n-k_2}{n-k}}$$
- **$\mathrm{SE}_{\text{step 3}}$:** the standard error that the software reports in step 3.
- **$n$:** the number of observations.
- **$k_2$:** the number of inputs of interest. **$k$:** the number of all inputs, controls included.

In words: make the reported standard error a little bigger, to account for the degrees of freedom that the controls used.

- With a few controls and lots of data, the correction is negligible.
- With fixed effects it isn't. In a panel of 100 stocks × 3 days with stock dummies, the factor is $\sqrt{299/199} \approx 1.23$, so the naive SE is about 18% too small.
- Robust **HC0** standard errors match exactly with no fix. They use the same weights and the same residuals. HC1 and clustered SEs need their small-sample factors recomputed with the full $k$.

**Partial $R^2$ and the $t$-statistic.** The partial $R^2$ is the share of the cleaned $y$'s variation that the cleaned $x_j$ explains. It is what $x_j$ adds on top of the controls. It is tied to the $t$-stat by
$$R^2_{\text{partial}} = \frac{t_j^2}{t_j^2 + (n-k)}.$$
- **$t_j$:** the $t$-statistic of coefficient $j$ (the estimate divided by its standard error).
- **$n - k$:** the degrees of freedom, observations minus fitted coefficients.

In words: for a fixed $t$-statistic, the partial $R^2$ gets smaller as the sample gets bigger.

With a huge sample, a convincing $t$ can come with a tiny partial $R^2$. With $n = 250{,}000$ stock-days, $t = 3$ means a partial $R^2$ of $9/250{,}006 \approx 0.004\%$. Being significant and explaining a lot are different things.

> [!note]- Advanced: weights, penalties, nonlinear models, double ML and geometry
> - **Weighted least squares.** FWL holds if every step uses the same weights. Residualise with WLS using the final regression's weights ([[Weighted and Generalized Least Squares]]).
> - **Penalised regression with unpenalised controls.** Suppose only $\beta_2$ is penalised, as in ridge or lasso with unpenalised controls. For any $\beta_2$, the best $\beta_1$ is $(X_1^\top X_1)^{-1}X_1^\top(y - X_2\beta_2)$. Plugging it in leaves $\lVert M_1(y - X_2\beta_2)\rVert^2 + \text{penalty}(\beta_2)$. So partialling out the controls first gives the same answer ([[Ridge Regression]], [[Lasso and Elastic Net]]). If the controls are penalised too, it doesn't.
> - **Nonlinear models.** FWL is a fact about linear least squares. It fails for logistic regression ([[Logistic Regression]]). A rank IC of a neutralised signal is also not the same as a regression coefficient with controls.
> - **Double/debiased machine learning.** Take the partially linear model $y = \theta x + g(Z) + \varepsilon$, where $g$ is unknown and possibly nonlinear. Replace the linear cleaning steps with flexible predictions. Predict $y$ and $x$ from $Z$ with any ML model fitted on *other* folds of the data (cross-fitting). Then regress residual on residual. Robinson (1988) introduced this residual-on-residual estimator with kernel regressions. Chernozhukov et al. (2018) showed that ML first stages still give a $\sqrt n$-consistent, asymptotically normal $\hat\theta$. It is FWL with nonlinear controls.
> - **Two-way fixed effects.** In a balanced panel, one pass works: $x_{it} - \bar x_{i\cdot} - \bar x_{\cdot t} + \bar x$. In an unbalanced panel, alternate between demeaning by stock and by date until the result stops changing (alternating projections). Packages that "absorb" high-dimensional fixed effects work this way.
> - **Geometry.** The projection onto all inputs splits into two orthogonal pieces: $H = H_1 + H_{\tilde X_2}$. The first is the projection onto the controls, and the second is the projection onto the part of $X_2$ that is orthogonal to them ([[Geometry of OLS]]). You can apply this repeatedly, one column at a time. That is regression by successive orthogonalisation, which is Gram-Schmidt ([[Gram-Schmidt and QR Decomposition]]).

## Derivation

**Why it's true, in words.** Start from the full fit $y = X_1\hat\beta_1 + X_2\hat\beta_2 + e$. The residual $e$ is uncorrelated with every input. Now clean every term of that equation: regress it on the controls and keep the residual.
- $X_1\hat\beta_1$ is built from the controls, so cleaning removes it entirely.
- $e$ is already uncorrelated with the controls, so cleaning leaves it unchanged.
- $X_2\hat\beta_2$ becomes $\tilde X_2\hat\beta_2$.

That leaves $\tilde y = \tilde X_2\hat\beta_2 + e$, and $e$ is uncorrelated with $\tilde X_2$ as well. A fit whose leftover is uncorrelated with its input is exactly what OLS produces. So this *is* the OLS fit of $\tilde y$ on $\tilde X_2$, with coefficient $\hat\beta_2$ and residual $e$.

> [!note]- Full derivations (interviewers sometimes ask for proof 1 or 2)
> ### 1. Projection proof
> The full regression gives $y = X_1\hat\beta_1 + X_2\hat\beta_2 + e$ with $X_1^\top e = 0$ and $X_2^\top e = 0$. Multiply by $M_1$. Since $M_1X_1 = 0$ and $M_1e = e - X_1(X_1^\top X_1)^{-1}X_1^\top e = e$,
> $$M_1y = M_1X_2\,\hat\beta_2 + e.$$
> The residual is orthogonal to the cleaned inputs: $(M_1X_2)^\top e = X_2^\top M_1e = X_2^\top e = 0$. Hence $\tilde X_2^\top(\tilde y - \tilde X_2\hat\beta_2) = 0$, so $\hat\beta_2$ solves the normal equations of the regression of $\tilde y$ on $\tilde X_2$. $\tilde X_2$ has full column rank whenever $[X_1, X_2]$ does, so that solution is unique. It is therefore the OLS coefficient, and the residual is $e$.
>
> ### 2. Partitioned normal equations
> Write $X^\top X\hat\beta = X^\top y$ in blocks:
> $$X_1^\top X_1\hat\beta_1 + X_1^\top X_2\hat\beta_2 = X_1^\top y,\qquad X_2^\top X_1\hat\beta_1 + X_2^\top X_2\hat\beta_2 = X_2^\top y.$$
> The first gives $\hat\beta_1 = (X_1^\top X_1)^{-1}X_1^\top(y - X_2\hat\beta_2)$. Substitute it into the second, with $H_1 = X_1(X_1^\top X_1)^{-1}X_1^\top$:
> $$X_2^\top H_1(y - X_2\hat\beta_2) + X_2^\top X_2\hat\beta_2 = X_2^\top y \;\Longrightarrow\; X_2^\top M_1X_2\,\hat\beta_2 = X_2^\top M_1y.$$
> Because $M_1$ is symmetric and idempotent, $X_2^\top M_1X_2 = (M_1X_2)^\top(M_1X_2)$ and $X_2^\top M_1y = (M_1X_2)^\top(M_1y) = (M_1X_2)^\top y$. The first equality is the theorem. The second shows that cleaning $y$ is optional for the coefficient.
>
> ### 3. Short versus long regression
> $\tilde\beta_1 = (X_1^\top X_1)^{-1}X_1^\top y$. Substitute $y = X_1\hat\beta_1 + X_2\hat\beta_2 + e$ and use $X_1^\top e = 0$:
> $$\tilde\beta_1 = \hat\beta_1 + (X_1^\top X_1)^{-1}X_1^\top X_2\,\hat\beta_2 = \hat\beta_1 + \hat\Delta\,\hat\beta_2.$$
>
> ### 4. Cleaning only $y$
> Take one input $x_2$ and an intercept among the controls, and regress $\tilde y$ on $x_2$ with an intercept. Since $\tilde y$ has mean zero, the slope is $x_2^\top\tilde y/\mathrm{SST}_2$. By proof 2, $x_2^\top\tilde y = \tilde x_2^\top\tilde y$, and the normal equation of step 3 gives $\tilde x_2^\top\tilde y = \hat\beta_2\,\tilde x_2^\top\tilde x_2$. Finally, $\tilde x_2^\top\tilde x_2$ is the residual sum of squares from regressing $x_2$ on the controls, which is $\mathrm{SST}_2(1 - R_2^2)$. So the slope is $\hat\beta_2(1 - R_2^2)$.
>
> ### 5. Partial $R^2 = t^2/(t^2 + n - k)$
> The restricted regression (controls only) has residual $\tilde y$, so $\mathrm{SSR}_r = \tilde y^\top\tilde y$. From $\tilde y = \tilde x_j\hat\beta_j + e$ with $\tilde x_j \perp e$, $\mathrm{SSR}_r = \hat\beta_j^2\,\tilde x_j^\top\tilde x_j + \mathrm{SSR}$. Then
> $$R^2_{\text{partial}} = \frac{\mathrm{SSR}_r - \mathrm{SSR}}{\mathrm{SSR}_r} = \frac{\hat\beta_j^2\,\tilde x_j^\top\tilde x_j}{\hat\beta_j^2\,\tilde x_j^\top\tilde x_j + \mathrm{SSR}}.$$
> Use $t_j^2 = \hat\beta_j^2\,\tilde x_j^\top\tilde x_j/s^2$ and $\mathrm{SSR} = (n-k)s^2$, and divide top and bottom by $s^2$, to get $t_j^2/(t_j^2 + n - k)$.
>
> ### 6. Degrees of freedom
> Step 3's residuals are $e$, so its $\mathrm{SSR}$ is right, and $(\tilde X_2^\top\tilde X_2)^{-1}$ is the right matrix. Only the divisor differs: software uses $n - k_2$, but the unbiased estimator of $\sigma^2$ needs $n - k$ ([[OLS Regression]], derivation 5). Hence the factor $\sqrt{(n-k_2)/(n-k)}$.
>
> ### 7. The coefficient is a portfolio return
> With one input of interest, $\hat\beta_j = w^\top y$ with $w = \tilde x_j/(\tilde x_j^\top\tilde x_j)$.
> - Unit exposure to $x_j$: $w^\top x_j = \tilde x_j^\top x_j/(\tilde x_j^\top\tilde x_j) = 1$. This holds because $\tilde x_j^\top x_j = x_j^\top M x_j = \tilde x_j^\top\tilde x_j$, where $M$ is the residual-maker of the other inputs.
> - Zero exposure to every other input $x_m$: $w^\top x_m = 0$, because $\tilde x_j$ is orthogonal to all of them.
>
> If $y$ holds stock returns, $w$ is a portfolio with unit exposure to $x_j$ and zero exposure to every control.

## Worked Example

The five stocks from Building Blocks: beta score $x_1$, momentum $x_2$ and return $y$, all demeaned.

1. **Naive one-input slopes.** Momentum alone: $\sum x_2y/\sum x_2^2 = 7/4 = 1.75$. Beta alone: $\sum x_1y = 4+2+0+1+4 = 11$, so the slope is $11/10 = 1.1$.
2. **Clean the signal.** The slope of momentum on beta is $0.6$, so $\tilde x_2 = x_2 - 0.6x_1 = (0.2, -0.4, 0, 0.4, -0.2)$.
   - $\sum\tilde x_2^2 = 0.04 + 0.16 + 0 + 0.16 + 0.04 = 0.4$, against $\sum x_2^2 = 4$.
   - So beta explains $R_2^2 = 1 - 0.4/4 = 0.9$ of momentum's variation. Only 10% is left to learn from.
3. **Clean the returns.** $\tilde y = y - 1.1x_1 = (0.2, -0.9, 1.0, -0.1, -0.2)$.
4. **Regress cleaned on cleaned.** $\sum\tilde x_2\tilde y = 0.04 + 0.36 + 0 - 0.04 + 0.04 = 0.4$, so $\hat\beta_2 = 0.4/0.4 = 1.0$.
5. **Check against the full regression.** $X^\top X = \begin{pmatrix}10&6\\6&4\end{pmatrix}$ with determinant $4$, and $X^\top y = (11, 7)^\top$:
$$\hat\beta = \frac14\begin{pmatrix}4&-6\\-6&10\end{pmatrix}\begin{pmatrix}11\\7\end{pmatrix} = \frac14\begin{pmatrix}2\\4\end{pmatrix} = \begin{pmatrix}0.5\\1.0\end{pmatrix}. \;✓$$
6. **Same residuals.** Full regression: $y - 0.5x_1 - 1.0x_2 = (0, -0.5, 1, -0.5, 0)$. Step 4: $\tilde y - 1.0\,\tilde x_2 = (0, -0.5, 1, -0.5, 0)$. ✓
7. **The shortcuts.**
   - Raw $y$ on $\tilde x_2$: $\sum\tilde x_2y = -0.4 + 0.8 + 0 + 0.4 - 0.4 = 0.4$, giving $0.4/0.4 = 1.0$ ✓.
   - $\tilde y$ on raw $x_2$: $\sum x_2\tilde y = -0.2 + 0.9 + 0 - 0.1 - 0.2 = 0.4$, giving $0.4/4 = 0.1 = 1.0 \times (1 - 0.9)$ ✗.
8. **Short versus long.**
   - Momentum alone, $1.75 = 1.0 + 1.5 \times 0.5$, where $1.5 = 6/4$ is the slope of beta on momentum.
   - Beta alone, $1.1 = 0.5 + 0.6 \times 1.0$. ✓
9. **The same trick for beta.** $\tilde x_1 = x_1 - 1.5x_2 = (-0.5, 0.5, 0, -0.5, 0.5)$, $\sum\tilde x_1y = 1 - 1 + 0 - 0.5 + 1 = 0.5$ and $\sum\tilde x_1^2 = 1$, so $\hat\beta_1 = 0.5$. ✓
10. **Standard errors.** $\mathrm{SSR} = 0 + 0.25 + 1 + 0.25 + 0 = 1.5$.
    - The model has $k = 3$ parameters: the intercept, beta and momentum. Demeaning removed the intercept, but it still counts. So $s^2 = 1.5/(5-3) = 0.75$ and $\mathrm{SE}(\hat\beta_2) = \sqrt{0.75/0.4} = 1.37$.
    - Software running step 4 alone (no intercept, $k_2 = 1$) would use $s^2 = 1.5/4 = 0.375$ and report $\mathrm{SE} = \sqrt{0.375/0.4} = 0.97$. That is too small by a factor of $\sqrt2$.
11. **Partial $R^2$.** $\mathrm{SSR}_r = \sum\tilde y^2 = 0.04 + 0.81 + 1 + 0.01 + 0.04 = 1.9$, so $R^2_{\text{partial}} = (1.9 - 1.5)/1.9 = 0.21$. Check: $t^2 = 1/1.875 = 0.533$, and $0.533/(0.533 + 2) = 0.21$. ✓

With five stocks, $t = 1.0/1.37 = 0.73$, so nothing here is significant. The example is only for the mechanics.

## Common Mistakes

The three most common mistakes come first.

- **Cleaning only $y$.** This shrinks the coefficient by the factor $1 - R^2$ (attenuation). Clean the input, or both.
- **Trusting step-3 standard errors.** They use the wrong degrees of freedom. This matters most with many fixed effects.
- **"The residual signal is the causal part."** FWL is algebra. It tells you what the coefficient is computed from. It does not tell you that the coefficient is causal. A variable missing from the controls still biases it ([[Omitted Variable Bias]]).
- **Cleaning $y$ and $x$ with different controls, weights or samples.** For example, rows with missing values get dropped from one step but not the other. FWL then no longer holds. Use the identical $X_1$, rows and weights in every step.
- **Bad controls.** If you partial out something that the signal itself causes, you remove part of the effect you want. For example, controlling for analyst revisions when testing an earnings-surprise signal.
- **In-sample orthogonality isn't out-of-sample orthogonality.** A signal neutralised to beta in-sample can carry beta exposure next month, because exposures drift. Neutralise with information available at the time ([[Look-Ahead Bias]]).
- **It's a linear-least-squares result.** It doesn't hold for logit or probit, or for rank-based measures such as a Spearman IC.
- **Fixed effects remove between-group variation.** Check that the variation you care about survives the demeaning.

## Python

The script checks the theorem, the shortcuts, the standard-error fix, fixed effects as demeaning, and the partial-$R^2$ identity.

```python
import numpy as np
import statsmodels.api as sm

rng = np.random.default_rng(0)
n = 1_000
beta = rng.normal(size=n)                          # control: each stock's market-beta score
signal = 0.8 * beta + 0.6 * rng.normal(size=n)     # our signal, correlated 0.8 with beta
ret = 0.5 + 1.0 * beta + 0.3 * signal + rng.normal(scale=2.0, size=n)

C = sm.add_constant(beta)                          # the controls X1: intercept + beta
full = sm.OLS(ret, np.column_stack([C, signal])).fit()

def resid(v, Z):
    """The part of v that the columns of Z can't explain (M_Z v)."""
    return v - Z @ np.linalg.lstsq(Z, v, rcond=None)[0]

s_res, r_res = resid(signal, C), resid(ret, C)
fwl = sm.OLS(r_res, s_res).fit()                   # no constant needed: both have mean zero

# 1) FWL: same coefficient, identical residuals
assert np.isclose(fwl.params[0], full.params[2])
assert np.allclose(fwl.resid, full.resid)
print(f"multiple regression, coef on signal : {full.params[2]:.4f}")
print(f"FWL, residual on residual           : {fwl.params[0]:.4f}")

# 2) Which shortcuts work?
x_only = (s_res @ ret) / (s_res @ s_res)           # residualise the signal only
y_only = sm.OLS(r_res, sm.add_constant(signal)).fit().params[1]   # residualise returns only
r2 = sm.OLS(signal, C).fit().rsquared              # share of the signal that beta explains
ignore = sm.OLS(ret, sm.add_constant(signal)).fit().params[1]
print(f"residualise signal only             : {x_only:.4f}  (same)")
print(f"residualise returns only            : {y_only:.4f}  = {full.params[2]:.4f} x (1 - {r2:.2f})")
print(f"ignore beta entirely                : {ignore:.4f}")

# 3) Robust (HC0) SEs agree exactly; classical SEs need a df fix (shown in part 4)
hc0_full = full.get_robustcov_results("HC0").bse[2]
hc0_fwl = fwl.get_robustcov_results("HC0").bse[0]
assert np.isclose(hc0_full, hc0_fwl)
print(f"HC0 robust SE, full vs FWL          : {hc0_full:.4f} vs {hc0_fwl:.4f}")

# 4) Fixed effects: 100 stock dummies = demeaning within each stock (short panel: 3 obs per stock)
G, T = 100, 3
g = np.repeat(np.arange(G), T)
alpha = rng.normal(scale=2.0, size=G)              # each stock's own average return
sig2 = 0.5 * alpha[g] + rng.normal(size=G * T)     # signal is higher for high-alpha stocks
ret2 = alpha[g] + 0.3 * sig2 + rng.normal(size=G * T)
D = (g[:, None] == np.arange(G)).astype(float)     # one dummy per stock, no intercept
lsdv = sm.OLS(ret2, np.column_stack([D, sig2])).fit()
demean = lambda v: v - (np.bincount(g, v) / np.bincount(g))[g]
within = sm.OLS(demean(ret2), demean(sig2)).fit()
assert np.isclose(lsdv.params[-1], within.params[0])
N = G * T
print(f"\nstock dummies: {lsdv.params[-1]:.4f}   within-stock demeaning: {within.params[0]:.4f}"
      f"   pooled, no FE: {sm.OLS(ret2, sm.add_constant(sig2)).fit().params[1]:.4f}")
fix = np.sqrt((N - 1) / (N - G - 1))
print(f"SE with dummies {lsdv.bse[-1]:.4f} | naive within {within.bse[0]:.4f} | "
      f"naive x sqrt((N-1)/(N-G-1)) = {within.bse[0] * fix:.4f}")
assert np.isclose(within.bse[0] * fix, lsdv.bse[-1])

# 5) Partial R^2 of the signal = t^2 / (t^2 + n - k)
t, k = full.tvalues[2], 3
partial_r2 = 1 - full.ssr / (r_res @ r_res)
assert np.isclose(partial_r2, t**2 / (t**2 + n - k))
print(f"\npartial R^2 = {partial_r2:.4f} = t^2/(t^2 + n - k), t = {t:.2f}")
```

Expected output (the last digits may vary with your numpy version; the pattern won't):
```
multiple regression, coef on signal : 0.3245
FWL, residual on residual           : 0.3245
residualise signal only             : 0.3245  (same)
residualise returns only            : 0.1167  = 0.3245 x (1 - 0.64)
ignore beta entirely                : 0.9938
HC0 robust SE, full vs FWL          : 0.1005 vs 0.1005

stock dummies: 0.3706   within-stock demeaning: 0.3706   pooled, no FE: 1.4129
SE with dummies 0.0592 | naive within 0.0483 | naive x sqrt((N-1)/(N-G-1)) = 0.0592

partial R^2 = 0.0102 = t^2/(t^2 + n - k), t = 3.20
```

What it shows:
- Residual-on-residual reproduces the multiple-regression coefficient and residuals to machine precision.
- Cleaning only the signal is fine for the coefficient. Cleaning only the returns shrinks it by $1 - R^2 = 0.36$. Ignoring beta triples it (true value 0.3).
- 100 stock dummies and per-stock demeaning give the same coefficient. Ignoring the stock effects gives 1.41, because the signal is higher for stocks that simply have higher average returns.
- The naive within-regression SE is 18% too small in this short panel. Multiplying by $\sqrt{(N-1)/(N-G-1)}$ fixes it exactly. HC0 robust SEs need no fix.
- A $t$-stat of 3.2 corresponds to a partial $R^2$ of about 1%.

## Why a Quant Cares

- **Neutralising signals.** Neutralising a signal against industry, beta and size, then regressing returns on it, gives the same coefficient as the regression with controls. The signal is the part that must be cleaned. Clean the returns as well if you want the right residuals, $R^2$ and SEs. But never clean only the returns ([[Beta and Sector Neutralization]]).
- **Is my new signal really new?** Regress the new signal on the signals already in the book (value, momentum, size…), cross-sectionally on each date. The residual is the new information. Its coefficient on returns equals the new signal's coefficient in a joint regression. If the residual has no predictive power, the "new" signal is a repackaging of what you already trade ([[Signal Combination and Alpha Blending]], [[Information Ratio and Information Coefficient]]).
- **Cross-sectional regression coefficients are portfolio returns.** Take a daily regression of returns on a signal plus controls. The signal's coefficient is the return of the portfolio $w = \tilde x/(\tilde x^\top\tilde x)$. This portfolio has unit exposure to the signal and zero in-sample exposure to every control. So [[Fama-MacBeth Regressions]] slopes are returns on tradable long-short portfolios. The same is true for the factor returns of [[Fundamental Factor Models]].
- **Panels with fixed effects.** Stock fixed effects demean each stock over time. So the signal is judged only on how it varies *within* a stock. Date fixed effects demean each day across stocks. So you study who beat the day's average, which removes the equal-weighted market move. Choose deliberately. A persistent signal such as size barely varies within a stock. So stock fixed effects leave almost nothing to learn from ([[Panel Regressions and Fixed Effects]]).
- **Look-ahead.** FWL is in-sample algebra. Suppose you neutralise against betas estimated with future data. Or suppose you residualise a time series with full-sample coefficients. Then the backtest uses information it couldn't have had ([[Look-Ahead Bias]]). Neutralise date by date, using exposures known on that date.
- **Prediction markets: do prices add anything beyond the polls?** Regress resolved outcomes (1 if the event happened, 0 if not) on the market's implied probability and a polling model's probability. By FWL, the market's coefficient is learned only from the part of the price that the polls can't explain. If the market only repeated the polls, that part would be noise, and its coefficient would be near zero. The same design asks whether Kalshi CPI contracts add anything to the economists' consensus. Caveats specific to this setting:
  - The sample is small: there are only so many elections or CPI releases.
  - Outcomes on the same night are correlated, so cluster by event date ([[Clustered Standard Errors]]).
  - Take prices at a fixed time before resolution.
  - A linear model of a 0/1 outcome can predict outside $[0, 1]$. A [[Logistic Regression]] avoids that, but FWL doesn't hold there.
  
  See [[Election Forecasting Models]] and [[Interpreting Prediction Market Prices]].

## Interview Questions

> [!question]- State the Frisch-Waugh-Lovell theorem in plain words, and say why it's true.
> Take $y = X_1\beta_1 + X_2\beta_2 + \varepsilon$. First compute the residual of $y$ on $X_1$ and the residual of $X_2$ on $X_1$. Regress the first residual on the second. Its coefficient equals the OLS coefficient on $X_2$ in the full regression, and the residuals are identical. Why: write the full fit $y = X_1\hat\beta_1 + X_2\hat\beta_2 + e$ and multiply by $M_1$. The $X_1$ term vanishes and $e$ is unchanged, because it's already orthogonal to $X_1$. That leaves $M_1y = M_1X_2\hat\beta_2 + e$ with $e \perp M_1X_2$. This is exactly the OLS fit of $M_1y$ on $M_1X_2$. Meaning: "holding $X_1$ fixed" means the coefficient is learned only from the variation in $X_2$ that $X_1$ can't explain.

> [!question]- Why does a regression with an intercept give the same slope as regressing demeaned $y$ on demeaned $x$ with no intercept?
> It is FWL with $X_1 = \mathbf 1$. Regressing anything on a constant fits its mean, so the residual-maker $M_1$ demeans. The slope is then $\sum(x_i - \bar x)(y_i - \bar y)/\sum(x_i - \bar x)^2$, the familiar covariance-over-variance formula. Fixed effects generalise this: group dummies mean group-wise demeaning.

> [!question]- You add a control that is exactly uncorrelated with your signal in the sample. What happens to the signal's coefficient and its standard error?
> The coefficient doesn't change. The signal's residual on the controls is the same as before, because the new control explains none of it. Equivalently, $\hat\Delta = 0$ in the short-versus-long identity. The SE can change. If the control explains returns, the residual variance falls and the SE falls. The control absorbs noise. If it explains nothing, you lose one degree of freedom and the SE rises very slightly. So controls that explain $y$ but are unrelated to $x$ make inference more precise without bias. Industry effects on returns are an example.

> [!question]- What breaks if you residualise returns on the market and then regress residual returns on your raw signal?
> The coefficient is attenuated. The cleaned returns respond only to the part of the signal the market can't explain. But you divide by the variance of the whole signal. With one signal, you get $\hat\beta(1 - R^2)$. Here $R^2$ is the share of the signal's variance explained by the controls (here, the stock's market beta). If the signal is 80% correlated with beta, you recover only 36% of the true effect. The fix is to residualise the signal too, or include beta as a regressor. This is a common bug in practice. People "beta-adjust" returns and then test signals on them.

> [!question]- You run the three FWL steps by hand and read the standard error off statsmodels in step 3. Is it right?
> The coefficient and residuals are right, but the classical SE isn't. Step 3 divides the residual sum of squares by $n - k_2$ instead of $n - k$. It doesn't know that steps 1–2 used up $k_1$ degrees of freedom. Multiply by $\sqrt{(n-k_2)/(n-k)}$. This is negligible with a few controls and large $n$, but it matters with fixed effects. In a short panel with one dummy per stock, the naive SE can be 20% or more too small. HC0 robust SEs match exactly. HC1 and clustered small-sample factors must be recomputed with the full $k$.

> [!question]- You have 3,000 stocks × 250 days and want stock fixed effects. How do you compute it, and how does it change the question you are asking?
> Don't build 3,000 dummies. Demean every variable within each stock and run OLS (the within estimator). FWL guarantees the same coefficient. Adjust the degrees of freedom for the 3,000 absorbed means, or use clustered SEs. The question changes. The old question is "do stocks with high signals earn more than other stocks?". The new question is "when a stock's signal is above its *own* average, are its returns above its *own* average?". The cross-sectional variation is thrown away. A persistent signal such as size or a slow-moving valuation ratio has little within-stock variation left. So its SE becomes very large. There is one more caveat. With a lagged dependent variable as a regressor and a short time dimension, the fixed-effects estimator is also biased. The bias is a term of order $1/T$ (Nickell, 1981).

> [!question]- Each day you regress stock returns on industry dummies and a signal (no separate intercept). Interpret the signal's coefficient as a portfolio return. What portfolio is it?
> By FWL, $\hat f = \tilde s^\top r/(\tilde s^\top\tilde s)$, where $\tilde s$ is the signal demeaned within each industry. So $\hat f = w^\top r$ with $w = \tilde s/(\tilde s^\top\tilde s)$. It has three properties.
> 1. $w^\top s = 1$: unit exposure to the signal.
> 2. $\sum_{i \in g} w_i = 0$ for every industry $g$. So the portfolio is dollar-neutral within each industry, and therefore overall.
> 3. Stocks are held in proportion to how far their signal is above or below their industry average.
>
> The daily coefficients are therefore returns on a tradable, industry-neutral long-short portfolio. That is why you can compute a Sharpe ratio for a time series of Fama-MacBeth slopes.

> [!question]- Show that a coefficient's partial $R^2$ equals $t^2/(t^2 + n - k)$. What does it imply for a $t$-stat of 3 on 250,000 stock-day observations?
> By FWL, the residual from the controls-only regression is $\tilde y = \tilde x\hat\beta + e$ with $\tilde x \perp e$, so $\mathrm{SSR}_r = \hat\beta^2\tilde x^\top\tilde x + \mathrm{SSR}$. Then the partial $R^2$ is $(\mathrm{SSR}_r - \mathrm{SSR})/\mathrm{SSR}_r = \hat\beta^2\tilde x^\top\tilde x/(\hat\beta^2\tilde x^\top\tilde x + \mathrm{SSR})$. Divide by $s^2 = \mathrm{SSR}/(n-k)$ and use $t^2 = \hat\beta^2\tilde x^\top\tilde x/s^2$ to get $t^2/(t^2 + n - k)$. With $t = 3$ and $n = 250{,}000$, the partial $R^2$ is about $9/250{,}000 \approx 0.004\%$. A statistically convincing signal can explain almost none of the return variance. That's normal in return prediction. What matters is whether the tiny predictable part is economically large after costs. Also, stock-day observations are dependent. So the $t$ itself should come from clustered or Fama-MacBeth SEs.

## Flashcards
#flashcards/statistics

The Frisch-Waugh-Lovell theorem in one sentence::Regress ($y$ cleaned of the other inputs) on ($x_2$ cleaned of the other inputs). The slope equals the coefficient on $x_2$ in the multiple regression, and the residuals are identical

What does "holding the other inputs fixed" mean mechanically in OLS?::The coefficient is learned only from the part of the input that the other inputs can't explain (its residual on them)

You residualise returns on beta but not the signal, then regress. What coefficient do you get?::The true one shrunk toward zero by $1 - R^2$, where $R^2$ is the share of the signal's variance explained by beta

You residualise the signal on the controls but regress raw returns on it. Is the coefficient right?::Yes, exactly. But the residuals still contain the controls' effect, so the SE and $R^2$ are wrong

Why does a regression with an intercept give the same slope as demeaned data without one?::Demeaning is partialling out the column of 1s (FWL with $X_1 = \mathbf 1$)

Fixed effects through FWL::A dummy for each group is the same as subtracting each group's mean from every variable (the within transformation)

How do you correct the classical SE from a hand-run FWL step 3?::Multiply by $\sqrt{(n-k_2)/(n-k)}$. The controls used $k_1$ degrees of freedom that step 3 doesn't know about. HC0 robust SEs match without a fix

Partial $R^2$ of a coefficient in terms of its $t$-stat::$t^2/(t^2 + n - k)$

Short versus long regression identity::$\tilde\beta_1 = \hat\beta_1 + \hat\Delta\hat\beta_2$, where $\hat\Delta$ holds the slopes of the omitted inputs on the included ones

Adding a control exactly uncorrelated with $x$: what happens to $\hat\beta_x$ and its SE?::The coefficient is unchanged. The SE falls if the control explains $y$ (less residual noise)

## Related

- [[OLS Regression]]: the estimator this theorem dissects
- [[Geometry of OLS]], [[Projections and Orthogonality]]: the projection picture
- [[Gram-Schmidt and QR Decomposition]]: regression by successive orthogonalisation
- [[Multicollinearity]], [[Omitted Variable Bias]]: precision and bias, both read off FWL
- [[R-squared and Adjusted R-squared]]
- [[Panel Regressions and Fixed Effects]], [[Clustered Standard Errors]], [[Heteroskedasticity and Robust Standard Errors]], [[Weighted and Generalized Least Squares]]
- [[Beta and Sector Neutralization]], [[Signal Combination and Alpha Blending]], [[Information Ratio and Information Coefficient]]
- [[Fama-MacBeth Regressions]], [[Fundamental Factor Models]]
- [[Look-Ahead Bias]]
- [[Ridge Regression]], [[Lasso and Elastic Net]], [[Logistic Regression]]
- [[Election Forecasting Models]], [[Interpreting Prediction Market Prices]]
- [[Regression Interview Puzzles]]

## Sources

- [[Introductory Econometrics]]: Wooldridge, chapter 3 (the "partialling out" interpretation of multiple regression) and chapter 14 (fixed effects and the within transformation).
- [[The Elements of Statistical Learning]]: chapter 3, the section "Multiple Regression from Simple Univariate Regressions" (regression by successive orthogonalisation).
- Frisch & Waugh (1933), "Partial Time Regressions as Compared with Individual Trends", *Econometrica*: the original result, about detrending.
- Lovell (1963), "Seasonal Adjustment of Economic Time Series and Multiple Regression Analysis", *Journal of the American Statistical Association*: the general version.
- Robinson (1988), "Root-N-Consistent Semiparametric Regression", *Econometrica*: residual-on-residual estimation in the partially linear model.
- Chernozhukov, Chetverikov, Demirer, Duflo, Hansen, Newey & Robins (2018), "Double/Debiased Machine Learning for Treatment and Structural Parameters", *The Econometrics Journal*.
- Nickell (1981), "Biases in Dynamic Models with Fixed Effects", *Econometrica*.

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
