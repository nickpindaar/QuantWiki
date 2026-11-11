---
type: topic
subject: optimization
phase: 2
order: 6
sprint: 5
sprint_order: 55
status: learning
confidence: 0
priority: high
origin: curriculum
verified: false
created: 2026-11-02
last_reviewed:
next_review: 2026-11-10
review_count: 0
gap_count: 0
last_asked:
mistake_count: 0
prerequisites: ["[[Convex Sets and Functions]]", "[[Lagrange Multipliers]]", "[[Positive Definite Matrices]]"]
aliases: ["QP", "Quadratic Program", "Convex QP"]
---
# Quadratic Programming

> [!summary] TL;DR
> A **quadratic program (QP)** minimises a quadratic "bowl" subject to straight-line rules (linear equalities and inequalities). Almost every equity portfolio-construction problem is one. The objective is expected alpha minus a risk penalty. The rules are budget, neutrality, position and turnover limits. If the bowl's matrix is positive semidefinite, the problem is convex. Then solvers find the true optimum fast. The answer is the bottom of the bowl when the rules don't bind. Otherwise it is a point on the rules where the lowest contour touches them. That is why optimised portfolios have many weights sitting exactly at zero or at a limit.

## Intuition

**The big idea.** A portfolio manager wants as much expected return as possible, with not too much risk, inside a set of limits. A **quadratic program (QP)** is the standard way to write that wish as one math problem. A computer can then solve it fast and give the one best answer.

**Why it matters.** Reward grows in a straight line with position size. Risk grows with the square of position size. Limits such as "no position above 3%" are straight lines. A problem with exactly these three parts is a QP. So almost every daily portfolio rebalance at a systematic fund is a QP.

**A real-life analogy.** Put a marble in a salad bowl. It rolls to the bottom. Now put a ruler across the bowl as a fence, and say the marble must stay on one side.
- If the bottom of the bowl is on the allowed side, the fence changes nothing. The marble rests at the bottom.
- If the bottom is on the wrong side, the marble rolls until it hits the fence. It then rests against the fence, at the lowest point of the fence.

The bowl is the objective. The fences are the limits. The resting place of the marble is the best portfolio.

## Simple Example

You can invest in one stock.
- You expect it to earn 5% a year.
- Its **volatility** (the usual size of its yearly moves) is 20%. Its variance is $0.20^2 = 0.04$.
- You hold a fraction $w$ of your capital in it.

Your score is reward minus a risk penalty. The reward is $0.05 \times w$. The risk penalty is $0.05 \times w^2$. (The 0.05 in the penalty is half your risk aversion of 2.5, times the variance 0.04.)

| Position $w$ | Reward $0.05w$ | Risk penalty $0.05w^2$ | Score |
|---|---|---|---|
| 0.25 | 0.0125 | 0.0031 | 0.0094 |
| 0.30 | 0.0150 | 0.0045 | 0.0105 |
| 0.50 | 0.0250 | 0.0125 | 0.0125 |
| 0.75 | 0.0375 | 0.0281 | 0.0094 |
| 1.00 | 0.0500 | 0.0500 | 0.0000 |

- **No limit:** the best position is $w = 0.5$. Above 0.5, the risk penalty grows faster than the reward.
- **Limit "at most 0.8":** the best position is still 0.5. The limit is not in the way.
- **Limit "at most 0.3":** you cannot reach 0.5. The best allowed position is exactly 0.3, on the limit. The score falls from 0.0125 to 0.0105.

These are the two cases of every QP. Either the limits do not matter, or the answer sits exactly on a limit.

## Building Blocks

**1. A one-variable quadratic and its bottom.** $f(x) = \tfrac12 a x^2 - b x$ with $a > 0$ is a U-shaped curve. Its slope $ax - b$ is zero at $x^* = b/a$.
- Example: one stock with expected return $\mu = 5\%$ and vol $\sigma = 20\%$, and risk aversion $\gamma = 2.5$. Mean-variance utility is $\mu w - \tfrac{\gamma}{2}\sigma^2 w^2$. The reward grows in a straight line. The risk penalty grows with the square. The best position is $w^* = \mu/(\gamma\sigma^2) = 0.05/(2.5 \times 0.04) = 0.5$. So put half your capital in it.

**2. A many-variable quadratic.** $f(x) = \tfrac12 x^\top Q x + q^\top x$. The symmetric matrix $Q$ plays the role of $a$ (the curvature). The vector $q$ plays the role of $-b$ (a tilt).
- Example: $Q = \begin{pmatrix}2 & 0\\0 & 8\end{pmatrix}$, $q = (-2, -8)$. Setting the gradient $Qx + q$ to zero gives $x^* = (1, 1)$.
- It is a bowl, i.e. convex, exactly when $Q$ is **positive semidefinite** (PSD). PSD means $x^\top Qx \ge 0$ for every $x$, so the surface never curves down. For a portfolio, $Q = \gamma\Sigma$, a scaled covariance matrix ([[Positive Definite Matrices]], [[Convex Sets and Functions]]).

**3. Linear constraints: straight fences.**
- **Equalities** $Ax = b$ are flat surfaces you must stay on. Examples are a budget ($\sum_i w_i = 1$) and beta neutrality ($\sum_i\beta_iw_i = 0$).
- **Inequalities** $Gx \le h$ are half-spaces you must stay inside. Examples are long-only ($w_i \ge 0$), position caps ($|w_i| \le 3\%$) and sector bounds.
- Example: with two assets, "$w_A \ge 0$ and $w_B \ge 0$" allows the top-right quarter of the plane.

**4. Lagrange multipliers for equality rules.** At the best point on a rule, the objective's gradient is a combination of the rules' gradients. For a quadratic objective this is a *linear* system. You can solve it in one step ([[Lagrange Multipliers]]).

**5. Inequality rules bind or don't.** At the optimum each inequality is in one of two states. It is **binding** if you're pressed against it. Then it acts like an equality. It is **slack** if you're not touching it. Then it plays no role. The [[KKT Conditions]] formalise this.

## How It Works

### The problem
Every day a systematic equity book turns forecasts into positions. The portfolio manager has a wish list: "as much alpha as possible, not too much risk, dollar- and beta-neutral, no position above 3%, don't trade too much". (**Alpha** is the forecast return of a stock beyond what the market explains.) The whole list is a single QP:
$$\max_w\ \underbrace{\alpha^\top w}_{\text{expected alpha}} \;-\; \underbrace{\tfrac{\gamma}{2}\,w^\top\Sigma w}_{\text{risk penalty}} \;-\; \underbrace{\tfrac{\kappa}{2}\lVert w - w_0\rVert^2}_{\text{trading penalty}}\quad\text{s.t.}\quad \mathbf 1^\top w = 0,\ \ \beta^\top w = 0,\ \ |w_i| \le 3\%.$$
- **$w$:** the vector of position weights, one per stock. This is what you choose.
- **$\alpha^\top w$:** the forecast return of the book. $\alpha$ is the vector of alpha forecasts. This term is linear: double every position and you double it.
- **$\tfrac{\gamma}{2}w^\top\Sigma w$:** the risk penalty. $\Sigma$ is the covariance matrix of the stock returns, so $w^\top\Sigma w$ is the variance of the book. Risk grows with the *square* of position sizes. So small positions are almost free and large ones are expensive. That is what stops the optimiser from betting everything on the best idea.
- **$\gamma$:** risk aversion. It sets the exchange rate between alpha and variance.
- **$\tfrac{\kappa}{2}\lVert w - w_0\rVert^2$:** a stand-in for trading costs. $w_0$ is yesterday's book. The term grows with the square of each trade away from $w_0$. $\kappa$ sets the size of the cost.
- **$\mathbf 1^\top w = 0$:** dollar neutrality. The longs and the shorts have the same size.
- **$\beta^\top w = 0$:** beta neutrality. $\beta$ is the vector of market betas, so the book has no market exposure.
- **$|w_i| \le 3\%$:** the position cap on each stock.
- **The constraints:** all linear, so all straight fences.

In words: choose the weights with the most forecast return after charges for risk and for trading, inside the limits.

Writing it as a QP matters because QPs with a positive semidefinite matrix are convex. Solvers return the global optimum in milliseconds for thousands of stocks. The same inputs always give the same book.

### The shape: a bowl with straight fences
Picture the objective (negative utility) as a bowl over the space of weights. The fences mark the allowed region. Two things can happen:
- **The bottom of the bowl is inside the fences.** Then the fences don't matter. The answer is the unconstrained formula, which is $w = \Sigma^{-1}\alpha/\gamma$ for mean-variance.
- **The bottom is outside.** Then the answer sits on the boundary. It is the point where the lowest reachable contour of the bowl just touches the fence. (A **contour** joins all points at the same height of the bowl.) There, the fence is binding and behaves like an equality constraint.

![[Attachments/Quadratic Programming/bowl-and-fences.svg]]
*Two assets with 20% vol each and correlation 0.5, risk aversion 2, long-only fences (blue). Left: B's alpha is 4%. The bottom of the bowl, (0.67, 0.17), is inside the allowed region. So the long-only answer and the unconstrained answer are the same. Right: B's alpha is 2%. The bottom, (0.83, −0.17), wants to short B. The long-only answer slides to the fence $w_B = 0$, at (0.75, 0), where the lowest reachable contour (orange) touches it.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
> from matplotlib.lines import Line2D
>
> S = np.array([[0.04, 0.02], [0.02, 0.04]])     # both vols 20%, correlation 0.5
> gamma = 2.0
> g = np.linspace(-0.4, 1.3, 400)
> W1, W2 = np.meshgrid(g, g)
>
> def panel(ax, mu, title, w_star, note):
>     U = mu[0] * W1 + mu[1] * W2 - gamma / 2 * (S[0, 0] * W1**2 + 2 * S[0, 1] * W1 * W2 + S[1, 1] * W2**2)
>     w_free = np.linalg.solve(S, mu) / gamma
>     u_star = mu @ w_star - gamma / 2 * w_star @ S @ w_star
>     u_top = mu @ w_free - gamma / 2 * w_free @ S @ w_free
>     ax.fill_between([0, 1.3], 0, 1.3, color=BLUE, alpha=0.10, linewidth=0)          # long-only region
>     ax.axhline(0, color=BLUE, linewidth=2); ax.axvline(0, color=BLUE, linewidth=2)    # the fences
>     levels = sorted({u_top - d for d in (0.002, 0.006, 0.012, 0.02)} | {u_star})
>     ax.contour(W1, W2, U, levels=levels, colors=[MUTED], linewidths=1)
>     ax.contour(W1, W2, U, levels=[u_star - 1e-9], colors=[ORANGE], linewidths=2)
>     dots(ax, [w_free[0]], [w_free[1]], color=INK, zorder=5)
>     dots(ax, [w_star[0]], [w_star[1]], color=ORANGE, zorder=6)
>     ax.text(0.03, 0.97, note, transform=ax.transAxes, va="top", fontsize=10, color=INK2,
>             bbox=dict(facecolor=SURFACE, edgecolor="none", pad=2))
>     ax.set_title(title); ax.set_xlim(-0.4, 1.3); ax.set_ylim(-0.4, 1.3); ax.set_aspect("equal")
>     ax.set_xlabel("Weight in A (alpha 6%)")
>
> fig, axes = plt.subplots(1, 2, figsize=(10, 5.2), sharey=True)
> panel(axes[0], np.array([0.06, 0.04]), "B's alpha 4%: bottom inside the fences",
>       np.array([2 / 3, 1 / 6]), "unconstrained answer is allowed:\nthe fences don't matter")
> panel(axes[1], np.array([0.06, 0.02]), "B's alpha 2%: bottom outside",
>       np.array([0.75, 0.0]), "the answer slides to the fence\n$w_B = 0$, where the lowest\ncontour touches it")
> axes[0].set_ylabel("Weight in B")
> handles = [Line2D([], [], color=BLUE, linewidth=2, label="fences: $w_A \\geq 0$, $w_B \\geq 0$ (allowed region shaded)"),
>            Line2D([], [], color=MUTED, linewidth=1, label="contours of equal utility"),
>            Line2D([], [], marker="o", color=INK, linestyle="none", label="bottom of the bowl (unconstrained)"),
>            Line2D([], [], marker="o", color=ORANGE, linestyle="none", label="long-only answer, with its contour")]
> fig.legend(handles=handles, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.07), fontsize=9.5)
> save(fig, "Quadratic Programming", "bowl-and-fences")
> ```

### Why weights pile up at zero: hinges
Look at the right panel again. Unconstrained, B gets a *negative* weight even though its expected return is positive. B has a correlation of 0.5 with A, and A has much better alpha. A small short in B hedges some of A's risk. That hedge is worth more than the alpha it gives up. Nothing is wrong. Mean-variance values an asset for what it adds to the *portfolio*, not on its own.

Now slide B's alpha up and down. Unconstrained, B's weight moves along a straight line. With a long-only fence it follows the same line while positive. Below the point where it would turn negative, it sticks at exactly zero. The solution is **piecewise linear** in the inputs: it is made of straight pieces. There is a kink each time a fence starts or stops binding.

![[Attachments/Quadratic Programming/weight-hinge.svg]]
*B's optimal weight as its alpha varies (A's alpha fixed at 6%). Unconstrained (blue), the weight is a straight line and turns negative below 3%. Long-only (orange), it follows the same line above 3% and sits exactly at zero below. This hinge explains a fact about large universes. A long-only optimiser holds far fewer names than have positive alpha.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> S = np.array([[0.04, 0.02], [0.02, 0.04]]); gamma = 2.0
> muB = np.linspace(-0.02, 0.06, 161)
> free = np.array([np.linalg.solve(S, [0.06, m]) / gamma for m in muB])
> # Long-only: if the unconstrained B weight is negative, B sits at 0 and A gets mu_A / (gamma sigma_A^2)
> longonly = np.where(free[:, 1:] >= 0, free, np.column_stack([np.full_like(muB, 0.06 / (gamma * 0.04)), 0 * muB]))
>
> fig, ax = plt.subplots(figsize=(8, 4.4))
> ax.axhline(0, color=AXIS, linewidth=1, zorder=1)
> ax.plot(100 * muB, free[:, 1], color=BLUE, linewidth=4, zorder=2, label="weight in B, unconstrained")
> ax.plot(100 * muB, longonly[:, 1], color=ORANGE, zorder=3, label="weight in B, long-only")
> ax.text(4.6, 0.38, "above 3% the two agree", fontsize=10, color=INK2, ha="right")
> dots(ax, [3.0], [0.0], color=INK, zorder=5)
> ax.annotate("kink at 3%: below this, B's alpha doesn't pay\nfor the risk it adds next to A", xy=(3.0, 0.0),
>             xytext=(-1.8, 0.45), fontsize=10, color=INK2, arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=1))
> ax.annotate("positive alpha, yet shorted\n(B is used as a hedge for A)", xy=(1.5, -0.25), xytext=(2.4, -0.55),
>             fontsize=10, color=INK2, arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=1))
> ax.set_xlabel("B's expected return (alpha), %   (A's alpha fixed at 6%)")
> ax.set_ylabel("Optimal weight in B")
> ax.set_title("A fence turns a straight line into a hinge")
> ax.legend(loc="lower right")
> save(fig, "Quadratic Programming", "weight-hinge")
> ```

### How a solver thinks: guess which fences bind
The **active set** is the set of inequality constraints that bind at the optimum. If someone told you the active set, the problem would be easy. You would treat those constraints as equalities and ignore the rest. Then you would solve one linear system with Lagrange multipliers. The difficulty is purely combinatorial. With 1,000 stocks and two-sided position limits there are $3^{1000}$ possible patterns.

Solvers attack this in different ways:
- **Active-set methods** guess an active set, solve the linear system, then check. A fence may be "pulled" rather than "pushed" (a multiplier with the wrong sign). Then the method drops it. If the step would cross a fence, the method adds it. This is how the two-asset example below is solved by hand. Markowitz's critical line algorithm is an active-set method that traces the whole efficient frontier.
- **Interior-point methods** stay strictly inside the fences. They replace each fence with a smooth "barrier" that becomes steeper as you approach it. They shrink the barrier step by step. They are robust and are the default in many commercial solvers.
- **First-order splitting methods** such as ADMM (the OSQP solver) take many cheap steps. They are fast for large, sparse problems. They can be warm-started from yesterday's portfolio, which suits daily rebalancing.

You rarely write these yourself. You state the problem in a modelling tool and pick a solver ([[Using cvxpy]], [[SciPy Optimize in Practice]]).

```mermaid
flowchart TD
    A["Quadratic objective + linear constraints"] --> B{"Is Q positive semidefinite?"}
    B -- "No" --> N["Non-convex QP: NP-hard in general.<br/>Local solutions only; fix the model<br/>(e.g. repair the covariance matrix)"]
    B -- "Yes" --> C{"Integer or cardinality rules?"}
    C -- "Yes" --> M["Mixed-integer QP: commercial MIQP solver,<br/>or relax (L1 penalty, rounding heuristics)"]
    C -- "No" --> D{"Which constraints?"}
    D -- "None" --> E["Solve Qx = -q<br/>(e.g. w = Σ⁻¹α/γ via Cholesky)"]
    D -- "Equalities only" --> F["One linear solve of the KKT system"]
    D -- "Inequalities too" --> G["Convex QP solver<br/>(active-set, interior-point or OSQP via cvxpy)"]
```

### Why fences help when the inputs are noisy
The unconstrained answer $w = \Sigma^{-1}\alpha/\gamma$ multiplies the alpha forecasts by $\Sigma^{-1}$. In some directions the estimated covariance matrix has a tiny variance. This is often spurious and comes from estimation noise. The inverse magnifies those directions enormously. So the optimiser bets big on noise. This is "error maximisation" ([[Estimation Error in Optimization]]). Position caps, neutrality constraints and long-only limits cut off those extreme bets. Jagannathan and Ma (2003) studied a no-short-sale constraint on the minimum-variance portfolio. They showed that it works like shrinking the covariance matrix. So constraints are a form of **regularisation** (a way to make an estimate more stable), not just a business rule.

### Which problems are QPs?
| Problem | Objective | Constraints | QP? |
|---|---|---|---|
| Mean-variance | $-\alpha^\top w + \tfrac\gamma2 w^\top\Sigma w$ | budget, neutrality, bounds | Yes |
| Minimum variance, long-only | $w^\top\Sigma w$ | $\mathbf 1^\top w = 1$, $w \ge 0$ | Yes |
| Tracking an index | $(w - b)^\top\Sigma(w - b)$ | budget, bounds | Yes |
| Linear (spread) costs | $+\,c\sum_i\lvert w_i - w_{0,i}\rvert$ | split trades into buys and sells | Yes, after the split |
| Quadratic impact costs | $+\,\tfrac\kappa2\sum_i(w_i - w_{0,i})^2$ | | Yes |
| $3/2$-power impact costs | $+\,k\sum_i\lvert w_i - w_{0,i}\rvert^{3/2}$ | | Convex, but not a QP (a cone program) |
| Risk cap | | $w^\top\Sigma w \le \sigma^2_{\max}$ | Convex, but a quadratic *constraint* (a cone program) |
| Least squares, ridge | $\lVert y - Xb\rVert^2 + \lambda\lVert b\rVert^2$ | none | Yes, with a closed form |
| Lasso, non-negative least squares | $\lVert y - Xb\rVert^2 + \lambda\lVert b\rVert_1$, or $b \ge 0$ | | Yes |
| Support vector machine | $\tfrac12\lVert w\rVert^2$ | $y_i(w^\top x_i + b) \ge 1$ | Yes |
| At most $k$ names | | count of nonzeros $\le k$ | No: mixed-integer |

### Prediction-market corner: the nearest coherent probabilities
A four-way market quotes YES prices $0.60, 0.30, 0.12, 0.04$. These sum to 1.06, so they can't all be probabilities. The 6% excess is the **overround**. It comes from spreads, fees or mispricing. Which probabilities $q$ are "closest" to the quotes, sum to 1 and stay non-negative?
$$\min_q\ \tfrac12\lVert q - p\rVert^2\quad\text{s.t.}\quad \sum_i q_i = 1,\ \ q_i \ge 0.$$
- **$p$:** the vector of quoted prices.
- **$q$:** the vector of probabilities you look for.
- **$\lVert q - p\rVert^2$:** the squared distance between the two, $\sum_i (q_i - p_i)^2$.
- **$\sum_i q_i = 1$ and $q_i \ge 0$:** the rules that make $q$ a valid set of probabilities.

In words: find the valid probabilities with the smallest squared distance to the quotes.

This is a QP. It is called a projection onto the **probability simplex**, the set of all valid probability vectors. Its KKT solution is: **subtract the same amount $\tau$ from every price, and clip at zero.** Here $\tau = 0.06/4 = 0.015$ and $q = (0.585, 0.285, 0.105, 0.025)$.

You can rescale proportionally instead ($p_i/1.06$). That gives $(0.566, 0.283, 0.113, 0.038)$. It is the answer if you measure closeness by KL divergence rather than squared distance. The two conventions treat the longshot differently. Subtracting a constant takes 37% off the 4% outcome. Rescaling takes only 6% off. Which is right depends on where the overround really sits. That is an empirical question tied to the [[Favorite-Longshot Bias]].

The same idea scales up to **linked markets**. The price of "candidate wins the state" must be at least the price of "candidate wins the state by 5+ points". A party's chance of the presidency is the sum over its candidates. These are linear rules, so "the nearest coherent set of prices" is again a QP. A large distance flags a possible arbitrage. Check it net of fees, capital lockup and resolution risk ([[Prediction Market Arbitrage]]).

> [!tip] Explain it back (about 30 seconds)
> "A quadratic program minimises a bowl-shaped quadratic function subject to straight-line constraints. Portfolio construction is the textbook case. Expected alpha is linear in the weights. Risk is quadratic. Budget, neutrality and position limits are linear. If the covariance matrix is positive semidefinite, the bowl is convex, so a solver finds the global optimum fast. There are two cases. In the first, the bottom of the bowl satisfies all the constraints. Then you get the unconstrained answer, Sigma-inverse alpha over gamma. In the second, it doesn't. Then the answer sits on the constraints where the lowest contour touches them. Those binding constraints act like equalities. That is why optimised portfolios have lots of weights exactly at zero or at their caps. The solver's real job is to find which constraints bind."

## Definition and Key Results

**Standard form.**
$$\min_x\ \tfrac12 x^\top Q x + q^\top x\qquad\text{subject to}\qquad Ax = b,\quad Gx \le h.$$
- **$x$:** the vector of $n$ variables you choose. For a portfolio, the weights.
- **$Q$** (symmetric, $n \times n$): the curvature. For a portfolio, $\gamma\Sigma$ plus any quadratic cost terms.
- **$q$:** the linear tilt. For a portfolio, $-\alpha$, because you minimise negative utility.
- **$Ax = b$:** the equality constraints. Each row of $A$ is one rule and $b$ holds the targets.
- **$Gx \le h$:** the inequality constraints. Each row of $G$ is one rule and $h$ holds the limits.

In words: minimise a quadratic function over the points that obey all the linear rules.

- **Convex QP:** $Q \succeq 0$ ($Q$ is positive semidefinite).
- **Strictly convex QP:** $Q \succ 0$ ($Q$ is positive definite). This gives a unique solution whenever the constraints can be met.

**Unconstrained solution.** If $Q \succ 0$:
$$x^* = -Q^{-1}q,\qquad\text{so for mean-variance}\qquad w^* = \frac{1}{\gamma}\,\Sigma^{-1}\alpha.$$
- **$x^*$:** the bottom of the bowl.
- **$Q^{-1}$:** the inverse of the curvature matrix.
- **$w^*$:** the best weights when there are no constraints.
- **$\Sigma^{-1}\alpha$:** the alpha forecasts, "de-correlated and de-risked" by the inverse covariance matrix.
- **$1/\gamma$:** the scaling by risk aversion.

In words: take the alpha forecasts, adjust them for risk and correlation, then scale them down by risk aversion.

With one asset this is $\alpha/(\gamma\sigma^2)$. The position grows with the edge and shrinks with the variance. One caveat: suppose $Q$ is only semidefinite, and $q$ has a component in a direction where $Q$ is flat. Then the objective is unbounded below. This means infinite leverage in a "free" direction.

**Equality constraints: one linear solve.** The optimum and multipliers $\nu$ solve the **KKT system**
$$\begin{pmatrix} Q & A^\top \\ A & 0\end{pmatrix}\begin{pmatrix} x^* \\ \nu\end{pmatrix} = \begin{pmatrix} -q \\ b\end{pmatrix}.$$
- **$x^*$:** the optimum.
- **$\nu$:** the vector of Lagrange multipliers, one per equality constraint.
- **$Q$, $q$, $A$, $b$:** as in the standard form.

In words: the optimum and the multipliers come from one linear solve. The first row says "gradient of the objective plus a combination of constraint gradients is zero". The second row says "the constraints hold".

**Inequality constraints: KKT conditions.** $x^*$ is optimal for a convex QP if and only if there are $\nu$ and $\lambda$ with
$$Qx^* + q + A^\top\nu + G^\top\lambda = 0,\qquad Ax^* = b,\qquad Gx^* \le h,\qquad \lambda \ge 0,\qquad \lambda_i\,(Gx^* - h)_i = 0.$$
- **$\nu$:** the multipliers of the equality constraints.
- **$\lambda$:** the multipliers of the inequality constraints, one per fence.
- **$Qx^* + q$:** the gradient of the objective at the optimum.
- **$Qx^* + q + A^\top\nu + G^\top\lambda = 0$ (stationarity):** the gradient of the objective is balanced by the constraint gradients.
- **$Ax^* = b$ and $Gx^* \le h$ (feasibility):** the optimum obeys every rule.
- **$\lambda \ge 0$:** a fence can only push you back, never pull you towards it.
- **$\lambda_i(Gx^* - h)_i = 0$ (complementary slackness):** for each fence, either you're not touching it ($\lambda_i = 0$) or you're pressed against it ($(Gx^*-h)_i = 0$).

In words: at the optimum, the only downhill directions left point out through the fences you are pressed against.

Each $\lambda_i$ is a shadow price. It says how much the objective would improve if fence $i$ moved out by one unit.

**Parametric behaviour.** For a strictly convex QP, the solution is a continuous, piecewise-linear function of $q$ (the alphas) and of $b$ and $h$ (the limits). Kinks occur where a constraint enters or leaves the active set.

**Complexity.** Convex QPs are solvable in polynomial time. Non-convex QPs ($Q$ indefinite) are NP-hard in general.

> [!note]- Advanced: the KKT matrix, degeneracy and duality
> - **When the KKT matrix is invertible.** It is nonsingular if and only if two things hold. First, $A$ has full row rank. Second, $Q$ is positive definite on the null space of $A$ ($d^\top Qd > 0$ whenever $Ad = 0$, $d \ne 0$). So $Q$ itself may be singular. One example is a pure-factor risk model with no specific risk. This is fine as long as the constraints remove the flat directions.
> - **Degeneracy.** A constraint may bind with a zero multiplier. Or more constraints may bind than there are free variables. In both cases active-set methods can cycle or stall. Interior-point methods are less sensitive to this.
> - **Dual QP.** For $Q \succ 0$, the dual of $\min\{\tfrac12x^\top Qx + q^\top x : Gx \le h\}$ is $\max_{\lambda\ge0} -\tfrac12(q + G^\top\lambda)^\top Q^{-1}(q + G^\top\lambda) - h^\top\lambda$, itself a QP with only sign constraints. The SVM is usually solved in this dual form ([[Duality]], [[Kernel Methods and SVM]]).
> - **Cone programs.** Quadratic constraints ($w^\top\Sigma w \le \sigma^2$) and $3/2$-power costs move you from QPs to second-order or power-cone programs. These are still convex and still fast, and modelling tools handle them the same way.

## Derivation

**Why the unconstrained answer is $\Sigma^{-1}\alpha/\gamma$, in words.** At the bottom of the bowl the gradient is zero. The gradient of utility is "alpha minus the marginal risk cost", $\alpha - \gamma\Sigma w$. Setting it to zero gives a rule. Hold each asset until its marginal alpha equals its marginal risk cost. Solving the linear equation gives the formula.

**Why the long-only answer is on a fence, in words.** Suppose the bowl's bottom violates a fence. Then from any allowed point, the direction towards the bottom points out through that fence. You go as far as the fence allows. Then you slide along it to where the bowl is lowest on the fence. At that point the only remaining downhill direction points out through the fence. A positive multiplier on that fence records exactly this.

> [!note]- Full derivations (reference)
> ### 1. Unconstrained mean-variance
> Utility $U(w) = \alpha^\top w - \tfrac\gamma2 w^\top\Sigma w$ has gradient $\alpha - \gamma\Sigma w$ and Hessian $-\gamma\Sigma \preceq 0$, so it is concave. Setting the gradient to zero: $w^* = \Sigma^{-1}\alpha/\gamma$. The optimal utility is $U^* = \alpha^\top\Sigma^{-1}\alpha/(2\gamma)$. The portfolio's variance is $\alpha^\top\Sigma^{-1}\alpha/\gamma^2$. Its Sharpe ratio is $\sqrt{\alpha^\top\Sigma^{-1}\alpha}$, which does not depend on $\gamma$.
>
> ### 2. The equality-constrained KKT system
> $\mathcal L(x, \nu) = \tfrac12x^\top Qx + q^\top x + \nu^\top(Ax - b)$. Stationarity in $x$: $Qx + q + A^\top\nu = 0$. Stationarity in $\nu$: $Ax = b$. Stack the two.
>
> ### 3. The two-asset example
> $\Sigma = \begin{pmatrix}0.04 & 0.02\\0.02 & 0.04\end{pmatrix}$, $\det\Sigma = 0.0012$, $\Sigma^{-1} = \tfrac{1}{0.0012}\begin{pmatrix}0.04 & -0.02\\-0.02 & 0.04\end{pmatrix}$. With $\alpha = (0.06, 0.02)$: $\Sigma^{-1}\alpha = \tfrac{1}{0.0012}(0.0024 - 0.0004,\ -0.0012 + 0.0008) = (1.667, -0.333)$, and with $\gamma = 2$, $w^* = (0.833, -0.167)$. B's weight is $\tfrac{1}{0.0012\gamma}(0.04\alpha_B - 0.02\alpha_A)$. It is negative exactly when $\alpha_B < \tfrac12\alpha_A = 3\%$. So B must earn at least its beta to A times A's alpha ($0.5 \times 6\%$) to deserve a long position.
>
> ### 4. Linear costs via splitting
> To include $c\sum_i|t_i|$ with trades $t = w - w_0$, introduce $t = u - v$ with $u, v \ge 0$ and replace $|t_i|$ by $u_i + v_i$. The problem stays a QP. At the optimum $u_i v_i = 0$. If both were positive, you could lower both by $\min(u_i, v_i)$. That keeps $t_i$ and saves $2c\min(u_i, v_i)$. So $u_i + v_i = |t_i|$ exactly.
>
> ### 5. Projection onto the probability simplex
> $\mathcal L = \tfrac12\lVert q - p\rVert^2 + \nu(\mathbf 1^\top q - 1) - \lambda^\top q$ with $\lambda \ge 0$. Stationarity: $q_i = p_i - \nu + \lambda_i$. If $q_i > 0$ then $\lambda_i = 0$ and $q_i = p_i - \nu$. If $q_i = 0$ then $\lambda_i = \nu - p_i \ge 0$, i.e. $p_i \le \nu$. Both cases are $q_i = \max(p_i - \nu, 0)$, with $\nu$ (called $\tau$ above) set by $\sum_i\max(p_i - \nu, 0) = 1$. Sorting $p$ finds $\nu$ in $O(n\log n)$.
>
> ### 6. KL projection gives proportional rescaling
> $\min_q\sum_i q_i\log(q_i/p_i)$ s.t. $\sum_i q_i = 1$: stationarity $\log(q_i/p_i) + 1 + \nu = 0$, so $q_i \propto p_i$, i.e. $q_i = p_i/\sum_j p_j$. Non-negativity never binds.

## Worked Example

**1. One asset.** $\alpha = 5\%$, $\sigma = 20\%$, $\gamma = 2.5$: $w^* = 0.05/(2.5 \times 0.04) = 0.5$. Double the alpha and the position doubles. Double the vol and the position falls by a factor of four.

**2. Two assets, without and with a long-only fence.** A and B both have 20% vol and correlation 0.5, so $\Sigma = \begin{pmatrix}0.04 & 0.02\\0.02 & 0.04\end{pmatrix}$. Alphas are 6% and 2%, and $\gamma = 2$.
1. **Unconstrained:** $\Sigma^{-1} = \begin{pmatrix}33.3 & -16.7\\-16.7 & 33.3\end{pmatrix}$, so $\Sigma^{-1}\alpha = (33.3 \times 0.06 - 16.7 \times 0.02,\ -16.7 \times 0.06 + 33.3 \times 0.02) = (1.667, -0.333)$. Dividing by $\gamma$: $w = (0.833, -0.167)$. B is shorted despite its positive alpha.
2. **Add long-only.** The unconstrained answer breaks $w_B \ge 0$. So guess that this fence binds. Set $w_B = 0$ and optimise A alone. This gives $w_A = 0.06/(2 \times 0.04) = 0.75$.
3. **Check the guess (KKT).** B's marginal utility at $(0.75, 0)$ is $\alpha_B - \gamma(\Sigma w)_B = 0.02 - 2 \times (0.02 \times 0.75) = -0.01$. It is negative, so adding B would *lower* utility. The fence is pushing correctly, and its multiplier is 0.01. A's marginal utility is $0.06 - 2 \times 0.04 \times 0.75 = 0$. ✓ Optimal.
4. **What the fence cost.** Utility falls from $\alpha^\top\Sigma^{-1}\alpha/(2\gamma) = 0.0933/4 = 0.0233$ to $0.06 \times 0.75 - 1 \times 0.04 \times 0.5625 = 0.0225$.

**3. Coherent probabilities from inconsistent quotes.** Quotes $p = (0.60, 0.30, 0.12, 0.04)$, sum 1.06.
- Try "no clipping": $\tau = (1.06 - 1)/4 = 0.015$, so $q = (0.585, 0.285, 0.105, 0.025)$. All positive, so no clipping was needed, and the sum is 1. ✓
- Had one price been below $\tau$, you would set it to zero and recompute $\tau$ over the remaining outcomes.

## Common Mistakes

The three most common mistakes come first.

- **Sign conventions.** Solvers minimise. A mean-variance *maximisation* needs $q = -\alpha$ and $Q = +\gamma\Sigma$. Flip a sign and you are maximising risk, which is non-convex.
- **Treating the optimiser as an oracle.** It maximises *estimated* utility. So it concentrates in exactly the bets where your estimates are most wrong. Constraints, shrinkage and penalties are not cosmetic.
- **Reading a short position in a positive-alpha stock as a bug.** It is usually a hedge. Mean-variance values a stock for what it adds to the portfolio, not on its own.
- **Broken covariance matrices.** A non-PSD or near-singular $\Sigma$ gives unbounded or extreme portfolios. Check the smallest eigenvalue and the condition number before solving ([[Condition Number and Numerical Stability]]).
- **Unit mismatches.** Examples are daily alphas with annual covariances, or weights in % with returns in decimals. These silently change $\gamma$ by a factor of 252 or 100.
- **Infeasible constraint sets.** "Long-only, fully invested and beta-neutral" has no solution when every stock's beta is positive. Tight sector bounds plus position caps can also conflict. Solvers report "infeasible", and some return garbage silently. Always check the solver status.
- **Assuming every convex problem is a QP.** Risk caps and $3/2$-power impact costs are convex but need a cone solver. Integer rules (round lots, cardinality) need a mixed-integer solver or a heuristic.
- **Tolerances.** Interior-point and ADMM solutions sit near, not exactly on, the fences (e.g. $w_i = 10^{-9}$ instead of 0). Round tiny weights before trading, or you'll send dust orders.

## Python

The code has three parts. The first is the two-asset example with and without a fence. The second is a 60-stock dollar- and beta-neutral book with position caps, with a KKT check of which fences bind. The third is the prediction-market projection.

```python
import numpy as np
from scipy.optimize import minimize, LinearConstraint, Bounds

rng = np.random.default_rng(3)

# 1) Two assets: maximise mu'w - (gamma/2) w'Sw, without and with a long-only fence
mu = np.array([0.06, 0.02]); S = np.array([[0.04, 0.02], [0.02, 0.04]]); gamma = 2.0
w_free = np.linalg.solve(S, mu) / gamma                       # bottom of the bowl: Sigma^-1 mu / gamma
neg_u = lambda w: -(mu @ w - gamma / 2 * w @ S @ w)
w_long = minimize(neg_u, x0=[0.5, 0.5], bounds=[(0, None)] * 2).x
print("unconstrained:", w_free.round(3), " long-only:", w_long.round(3))
print("marginal utility mu - gamma*S w at the long-only answer:", (mu - gamma * S @ w_long).round(4))

# 2) A 60-stock long-short book: dollar- and beta-neutral, |w_i| <= 3%
n = 60
beta = rng.normal(1.0, 0.3, n)
S = 0.18**2 * np.outer(beta, beta) + np.diag(rng.uniform(0.2, 0.4, n) ** 2)   # one-factor risk model
alpha = 0.02 * rng.standard_normal(n)                         # annual alpha forecasts
gamma, cap = 5.0, 0.03
A = np.vstack([np.ones(n), beta])                             # sum w = 0 and beta'w = 0
res = minimize(lambda w: -(alpha @ w - gamma / 2 * w @ S @ w), np.zeros(n),
               jac=lambda w: -(alpha - gamma * S @ w), method="trust-constr",
               constraints=[LinearConstraint(A, 0, 0)], bounds=Bounds(-cap, cap),
               options={"gtol": 1e-10, "xtol": 1e-12, "maxiter": 5000})
w = res.x
at_cap = np.isclose(np.abs(w), cap, atol=1e-5)
print(f"\nnames at the +/-3% fence: {at_cap.sum()} of {n};  net {w.sum():+.1e}, beta {beta @ w:+.1e}, gross {np.abs(w).sum():.2f}")

# KKT check: off the fence, marginal utility is explained by the two equality multipliers alone;
# on the fence it 'pushes outward' (positive at +3%, negative at -3%)
g = alpha - gamma * S @ w
nu = np.linalg.lstsq(A[:, ~at_cap].T, g[~at_cap], rcond=None)[0]
r = g - A.T @ nu
print(f"interior names: max |leftover| = {np.abs(r[~at_cap]).max():.1e}")
print(f"names at +3%:   min leftover = {r[w > 0][at_cap[w > 0]].min():+.4f}  (>= 0)")
print(f"names at -3%:   max leftover = {r[w < 0][at_cap[w < 0]].max():+.4f}  (<= 0)")
w_free = np.linalg.solve(S, alpha) / gamma
print(f"without any fences: gross {np.abs(w_free).sum():.2f}, largest position {np.abs(w_free).max():.1%}")

# 3) Prediction market: nearest probabilities to inconsistent prices (a projection onto the simplex)
def project_simplex(p):
    """Euclidean projection onto {q >= 0, sum q = 1}: subtract a common tau, clip at zero."""
    s = -np.sort(-p)                                          # prices, largest first
    k = np.nonzero(s - (np.cumsum(s) - 1) / np.arange(1, len(p) + 1) > 0)[0][-1]
    tau = (np.cumsum(s)[k] - 1) / (k + 1)
    return np.maximum(p - tau, 0)

prices = np.array([0.60, 0.30, 0.12, 0.04])                   # sum 1.06: an overround
qp = minimize(lambda q: ((q - prices) ** 2).sum(), np.full(4, 0.25), bounds=[(0, 1)] * 4,
              constraints=[{"type": "eq", "fun": lambda q: q.sum() - 1}]).x
print("\nprojection (QP):", project_simplex(prices).round(4), " SLSQP:", qp.round(4))
print("proportional   :", (prices / prices.sum()).round(4))
```

Expected output (last digits may vary with your numpy/scipy versions):
```
unconstrained: [ 0.833 -0.167]  long-only: [0.75 0.  ]
marginal utility mu - gamma*S w at the long-only answer: [ 0.   -0.01]

names at the +/-3% fence: 30 of 60;  net +2.8e-17, beta +2.1e-17, gross 1.27
interior names: max |leftover| = 5.1e-07
names at +3%:   min leftover = +0.0005  (>= 0)
names at -3%:   max leftover = -0.0003  (<= 0)
without any fences: gross 2.21, largest position 14.7%

projection (QP): [0.585 0.285 0.105 0.025]  SLSQP: [0.5848 0.285  0.105  0.0251]
proportional   : [0.566  0.283  0.1132 0.0377]
```

What it shows:
- The long-only answer sits on the fence $w_B = 0$. B's marginal utility there is negative, so the fence is pushing. This matches the hand calculation.
- In the 60-stock book, half the names end up exactly at a $\pm 3\%$ cap. For the others, the leftover marginal utility (after the two neutrality multipliers) is zero. For names at $+3\%$ it is positive, because they would like more. For names at $-3\%$ it is negative. That is the KKT condition, seen in data.
- Without fences, the same alphas produce 2.2× gross leverage and a 15% single-name position. This is the error-maximising tendency of $\Sigma^{-1}\alpha$.
- The sort-based projection matches a general-purpose solver. It differs visibly from proportional rescaling for the longshot.

## Why a Quant Cares

- **It's the daily job.** Mid-frequency equity books are rebalanced by solving a QP (or a close convex cousin) every day. The alphas come from the research pipeline. The risk comes from a factor model. The costs come from a market-impact model. The constraints come from the risk manager ([[From Alpha to Portfolio Weights]], [[Mean-Variance Optimization]], [[Transaction-Cost-Aware Optimization]]).
- **Factor risk models make it fast.** Write $\Sigma = BFB^\top + D$. Here $B$ holds the factor loadings, $F$ is the factor covariance and $D$ is the diagonal specific risk. You add the factor exposures $y = B^\top w$ as extra variables. The objective becomes $y^\top F y + w^\top D w$. That is a small dense part plus a diagonal, and solvers exploit this structure ([[Factor Risk Models]]).
- **Constraints as regularisation.** Caps, neutrality and long-only limits tame estimation error in $\alpha$ and $\Sigma$. Their multipliers tell you which limits cost the most alpha ([[Estimation Error in Optimization]], [[Lagrange Multipliers]]).
- **Interview staple.** Expect "write this portfolio problem as a QP", "solve the two-asset case", "why is this weight negative?", "how do you add transaction costs?" and "what do the multipliers mean?".
- **ML and statistics.** Least squares, ridge, lasso, non-negative least squares and SVMs are all QPs ([[Ridge Regression]], [[Lasso and Elastic Net]], [[Kernel Methods and SVM]]).
- **Prediction markets.** Two tasks are projection QPs. One is cleaning quotes into coherent probabilities. The other is detecting inconsistencies across linked contracts ([[Interpreting Prediction Market Prices]], [[Prediction Market Arbitrage]]).

## Interview Questions

> [!question]- What is a quadratic program? Give three examples from finance.
> Minimise $\tfrac12x^\top Qx + q^\top x$ subject to linear equalities and inequalities. It is convex when $Q$ is PSD. Three examples:
> 1. Mean-variance portfolio optimisation with budget, neutrality and position limits.
> 2. Minimum tracking error to a benchmark with a long-only constraint.
> 3. A cross-sectional regression with sign or sum constraints on coefficients (or ridge/lasso).
>
> A fourth: projecting inconsistent prediction-market quotes onto valid probabilities.

> [!question]- Solve the unconstrained mean-variance problem. What does each piece of the answer do?
> Maximise $\alpha^\top w - \tfrac\gamma2w^\top\Sigma w$. The gradient $\alpha - \gamma\Sigma w = 0$ gives $w = \Sigma^{-1}\alpha/\gamma$. $\alpha$ is the raw forecast. $\Sigma^{-1}$ scales each bet down by its risk and adjusts for correlations. Two highly correlated assets with similar alphas don't both get full weight. With different alphas you get a long-short pair. $1/\gamma$ sets the overall size. The Sharpe ratio of this portfolio is $\sqrt{\alpha^\top\Sigma^{-1}\alpha}$, whatever $\gamma$ is.

> [!question]- Two assets have positive expected returns, but the optimiser shorts one. Bug or feature?
> Usually a feature. Mean-variance values an asset by its contribution to the portfolio. Suppose B is correlated with A and has lower alpha per unit of risk. Then a short B position hedges part of A's risk for less than it costs in alpha. With equal vols and correlation $\rho$, B gets a positive weight only if $\alpha_B > \rho\,\alpha_A$. So B must earn more than "its beta to A times A's alpha". If you don't want shorts, add $w \ge 0$, and the weight sticks at zero. It can also be a symptom of noisy inputs, since $\Sigma^{-1}$ amplifies small differences.

> [!question]- How do you put linear transaction costs $c\sum_i|w_i - w_{0,i}|$ into a QP?
> Split each trade into buys and sells: $w - w_0 = u - v$ with $u, v \ge 0$, and replace $|w_i - w_{0,i}|$ by $u_i + v_i$. Everything is now linear or quadratic, so it's still a QP. At the optimum you never buy and sell the same name ($u_iv_i = 0$). Doing so would pay the cost twice for nothing. So $u_i + v_i$ equals the absolute trade. The cost creates a no-trade zone. A position moves only if its marginal utility changes by more than $c$.

> [!question]- What does a long-only constraint do to the optimal portfolio?
> Wherever the unconstrained solution wants a short, the weight is pushed to exactly zero, and the remaining weights re-optimise. The solution becomes piecewise linear in the alphas, with many zeros. So long-only portfolios hold fewer names than have positive alpha. In KKT terms, zero-weight names have a non-positive marginal utility at the optimum. They would be shorted if that were allowed. The multiplier on $w_i \ge 0$ is the alpha lost because you cannot short. Empirically, Jagannathan and Ma (2003) showed the constraint can *help* out of sample. The reason is that it acts like shrinkage on the covariance matrix.

> [!question]- How do you solve a QP with only equality constraints?
> Form the Lagrangian and set its gradient to zero. This gives the KKT linear system $\begin{pmatrix}Q & A^\top\\A & 0\end{pmatrix}\begin{pmatrix}x\\\nu\end{pmatrix} = \begin{pmatrix}-q\\b\end{pmatrix}$, which you solve in one step. It's nonsingular when two things hold. The constraints are independent (full row rank $A$). And $Q$ is positive definite on directions that keep $Ax$ fixed. Redundant constraints (the same neutrality imposed twice) make it singular. The optimum itself is still well defined.

> [!question]- What breaks if $Q$ is not positive semidefinite?
> The bowl has a downhill direction that never turns up. Without constraints the problem is unbounded, with infinite leverage along that direction. With constraints the optimum sits at some corner. There can be many local optima, and the problem is NP-hard in general. Convex QP solvers will refuse it or return nonsense. In practice it means one of two things. Your covariance matrix may be broken (pairwise estimation, hand-edited correlations, rounding). Or you've flipped a sign and are maximising a convex risk term. Repair $\Sigma$ (eigenvalue clipping, shrinkage, a factor model). Do not look for a non-convex solver.

> [!question]- A four-outcome market quotes 0.60, 0.30, 0.12 and 0.04. Find the nearest valid probabilities in squared distance, and compare with proportional rescaling.
> Minimise $\tfrac12\lVert q - p\rVert^2$ subject to $\sum_iq_i = 1$, $q \ge 0$. KKT gives $q_i = \max(p_i - \tau, 0)$ with $\tau$ set so the $q_i$ sum to 1. Here no clipping is needed: $\tau = 0.06/4 = 0.015$ and $q = (0.585, 0.285, 0.105, 0.025)$. Proportional rescaling (the KL projection) gives $(0.566, 0.283, 0.113, 0.038)$. The projection takes the same absolute amount from each outcome. So it hits longshots much harder in relative terms. That matches a favourite-longshot pattern if longshots are the overpriced ones. But which convention is better is an empirical question about where the overround sits.

## Flashcards
#flashcards/optimization

Standard form of a quadratic program::$\min_x \tfrac12x^\top Qx + q^\top x$ subject to $Ax = b$, $Gx \le h$

When is a QP convex?::When $Q$ is positive semidefinite; then any local optimum is global

Unconstrained mean-variance weights::$w = \Sigma^{-1}\alpha/\gamma$; one asset: $\alpha/(\gamma\sigma^2)$

How do you solve an equality-constrained QP?::One linear solve of the KKT system $\begin{pmatrix}Q & A^\top\\A & 0\end{pmatrix}\begin{pmatrix}x\\\nu\end{pmatrix} = \begin{pmatrix}-q\\b\end{pmatrix}$

Complementary slackness in a QP::For each inequality, either it is slack and its multiplier is 0, or it binds and its multiplier is $\ge 0$

Why do long-only optimised portfolios have many zero weights?::The weight is piecewise linear in alpha. It sticks at the $w_i \ge 0$ fence whenever the unconstrained answer would short it

Two equal-vol assets with correlation $\rho$: when does B get a positive mean-variance weight?::When $\alpha_B > \rho\,\alpha_A$; otherwise B is used as a hedge (shorted)

How to model linear trading costs in a QP::Split trades $w - w_0 = u - v$, $u, v \ge 0$, and charge $c\,\mathbf 1^\top(u + v)$

Euclidean projection of prices onto valid probabilities::$q_i = \max(p_i - \tau, 0)$, with $\tau$ chosen so that $\sum q_i = 1$

What is the "active set"?::The inequality constraints that bind at the optimum. Once you know it, the QP reduces to an equality-constrained linear solve

## Related

- [[Convex Sets and Functions]], [[Positive Definite Matrices]]: why a PSD $Q$ makes the problem easy
- [[Lagrange Multipliers]], [[KKT Conditions]], [[Duality]]: the optimality conditions and the meaning of multipliers
- [[Linear Programming]]: the $Q = 0$ special case
- [[Using cvxpy]], [[SciPy Optimize in Practice]]: solving QPs in Python
- [[Mean-Variance Optimization]], [[Minimum Variance Portfolio]], [[From Alpha to Portfolio Weights]], [[Transaction-Cost-Aware Optimization]]
- [[Factor Risk Models]], [[Estimation Error in Optimization]], [[Covariance Estimation and Shrinkage]]
- [[Ridge Regression]], [[Lasso and Elastic Net]], [[Kernel Methods and SVM]]
- [[Interpreting Prediction Market Prices]], [[Prediction Market Arbitrage]], [[Favorite-Longshot Bias]]

## Sources

- [[Convex Optimization]]: Boyd and Vandenberghe, chapter 4 (convex optimisation problems, including quadratic programs and a portfolio example) and chapter 5 (duality and KKT).
- [[Active Portfolio Management]]: Grinold and Kahn on turning alphas into portfolios with constraints and costs.
- [[Quantitative Portfolio Management]]: Isichenko on portfolio construction with costs for mid-frequency equity books.
- Markowitz (1956), "The Optimization of a Quadratic Function Subject to Linear Constraints", *Naval Research Logistics Quarterly*: the critical line algorithm.
- Jagannathan and Ma (2003), "Risk Reduction in Large Portfolios: Why Imposing the Wrong Constraints Helps", *Journal of Finance*.
- Stellato, Banjac, Goulart, Bemporad and Boyd (2020), "OSQP: An Operator Splitting Solver for Quadratic Programs", *Mathematical Programming Computation*.

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
