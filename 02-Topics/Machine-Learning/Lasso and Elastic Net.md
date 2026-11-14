---
type: topic
subject: machine-learning
phase: 3
order: 9
sprint: 5
sprint_order: 60
status: learning
confidence: 0
priority: high
origin: curriculum
verified: false
created: 2026-11-02
last_reviewed:
next_review: 2026-11-14
review_count: 0
gap_count: 0
last_asked:
mistake_count: 0
prerequisites: ["[[Ridge Regression]]", "[[OLS Regression]]", "[[Cross-Validation]]", "[[Bias-Variance Tradeoff]]"]
aliases: ["L1 Regularization", "Lasso", "Elastic Net", "LASSO", "L1 Penalty", "Soft-Thresholding", "Sparse Regression"]
---
# Lasso and Elastic Net

> [!summary] TL;DR
> The **lasso** is least squares with a penalty on the sum of the *absolute values* of the coefficients. This penalty has a special effect: it sets some coefficients to exactly zero. So the lasso shrinks and selects predictors in one step. With unrelated predictors, each coefficient moves toward zero by a fixed amount $\lambda$ and stops at zero. This rule is called **soft-thresholding**. The lasso works well when a few predictors matter and most do not. It is weak with correlated predictors, where it picks one almost at random. The **elastic net** adds a ridge penalty to fix that. In finance, with many weak and correlated signals, ridge or the elastic net often predict better than the pure lasso.

## Intuition

**The big idea.** Ridge regression makes every coefficient smaller, but it keeps all predictors. The lasso goes one step further. It removes the weak predictors completely and shrinks the rest. You get a short list of predictors and their coefficients in one fit.

**Why it matters.** With 200 candidate signals, you often believe that only a few are real. A model with a few predictors is easier to understand, cheaper to maintain and less likely to fit noise. The lasso is the standard tool for that job. You must also know where it fails, because finance is one of those places.

**A real-life analogy.** You pack for a flight, and the airline charges for luggage. There are two price lists.
- **Ridge price list.** The first gram of each item is almost free. The price per gram rises as the item gets heavier. You take a little of everything.
- **Lasso price list.** Every gram costs the same, from the first gram on. An item that is not worth that price stays at home. You take fewer items.

The lasso price never fades, even for a tiny amount. That is why weak predictors are dropped and not only made small.

## Simple Example

You have four signals. They are unrelated to each other and on the same scale. Ordinary regression gives these coefficients:

| Signal | A | B | C | D |
|---|---|---|---|---|
| Ordinary coefficient | 0.50 | 0.30 | 0.08 | −0.05 |

**Ridge** multiplies every coefficient by the same factor. Take a factor of 0.8.

| Signal | A | B | C | D |
|---|---|---|---|---|
| Ridge | 0.40 | 0.24 | 0.064 | −0.04 |

**Lasso** moves every coefficient toward zero by the same amount. Take an amount of 0.10. A coefficient that is smaller than 0.10 in size stops at zero.

| Signal | A | B | C | D |
|---|---|---|---|---|
| Lasso | $0.50 - 0.10 = 0.40$ | $0.30 - 0.10 = 0.20$ | 0 | 0 |

Both methods cut signal A to 0.40. But they treat the small signals differently. Ridge keeps C and D with tiny coefficients. The lasso removes them. Your model now uses two signals, not four.

Note one more thing. The lasso took the same 0.10 from the strong signal A as from the weak signal C. So the lasso also makes the good coefficients too small. This is the price of the method.

## Building Blocks

Five simple ideas are enough.

**1. Least squares.** A regression predicts an outcome as a weighted sum of predictors. Ordinary least squares (OLS) picks the weights with the smallest sum of squared errors. Example: return = 0.5 × signal A + 0.3 × signal B. See [[OLS Regression]].

**2. A penalty on size.** To stop overfitting, you add a cost for large coefficients to the squared errors. **Ridge** uses the sum of the *squared* coefficients. Example: coefficients 3 and −4 cost $9 + 16 = 25$. See [[Ridge Regression]].

**3. Absolute value.** The **absolute value** $|b|$ is the size of a number without its sign. Example: $|-4| = 4$. The **lasso** uses the sum of the absolute values. Coefficients 3 and −4 cost $3 + 4 = 7$.

**4. Sparse.** A model is **sparse** when most of its coefficients are exactly zero. Example: 100 candidate signals, of which the model uses 6.

**5. Marginal cost.** The **marginal cost** is the cost of one more small unit. For the squared penalty it is tiny near zero and grows with the coefficient. For the absolute-value penalty it is the same everywhere. Example: going from 0 to 0.01 costs 0.0001 under ridge and 0.01 under the lasso, with a penalty strength of 1.

## How It Works

### The problem: too many candidates
You have many candidate predictors and you suspect that most are useless. Three older answers exist.
- **Use all of them with OLS.** The model fits noise.
- **Try every subset.** With 50 predictors there are about $10^{15}$ subsets. It is impossible, and it overfits too.
- **Use ridge.** It predicts well, but it keeps every predictor.

The lasso gives a fourth answer. It keeps the fitting problem easy for a computer, and it still drops predictors.

### The lasso: a constant price per unit of coefficient

> minimise: (sum of squared errors) + λ × (sum of the absolute values of the coefficients)

The number $\lambda$ is the penalty strength.
- $\lambda = 0$: the lasso is OLS.
- A larger $\lambda$: more coefficients are exactly zero, and the others are smaller.
- A very large $\lambda$: all coefficients are zero.

### Why exact zeros appear: the price does not fade
Think of one predictor that starts at zero. Should it enter the model?
- **The gain** from a small step away from zero is its co-movement with what the model has not yet explained.
- **The cost under ridge** of that first small step is almost zero. So a tiny step always pays. Every predictor enters, a little.
- **The cost under the lasso** of that first small step is $\lambda$ per unit, the same as for any later step. So a predictor enters only if its gain is above $\lambda$.

For predictors that are unrelated to each other, this gives a simple rule. Take the OLS coefficient. Move it toward zero by $\lambda$. If it reaches zero, stop there. This rule is **soft-thresholding**. It is what the Simple Example did.

Move the sliders. With the mix at 1 you see the pure lasso. With the mix at 0 you see pure ridge. In between you see the elastic net, explained below.

```dataviewjs
// Try it: six unrelated signals. Change the penalty and the mix between ridge and lasso.
const dark = document.body.classList.contains("theme-dark");
const C = dark
  ? { kept: "#3987e5", drop: "#d95926", ink: "#f0efec", ink2: "#c3c2b7", grid: "#2c2c2a",
      surface: "#1a1a19", ring: "rgba(255,255,255,0.10)" }
  : { kept: "#2a78d6", drop: "#eb6834", ink: "#0b0b0b", ink2: "#52514e", grid: "#e1e0d9",
      surface: "#fcfcfb", ring: "rgba(11,11,11,0.10)" };
const root = dv.container.createDiv();
root.style.cssText = `position:relative;max-width:580px;padding:12px 14px;border-radius:8px;background:${C.surface};` +
  `border:1px solid ${C.ring};color:${C.ink};font:13px system-ui,-apple-system,"Segoe UI",sans-serif`;

const controls = root.createDiv();
controls.style.cssText = "display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:6px 18px";
const slider = (label, min, max, step, value) => {
  const wrap = controls.createEl("label");
  wrap.style.cssText = `display:flex;gap:6px;align-items:center;color:${C.ink2}`;
  wrap.createSpan({ text: label }).style.cssText = "flex:0 0 9em";
  const input = wrap.createEl("input", { type: "range" });
  Object.assign(input, { min, max, step, value });
  input.style.cssText = "flex:1;min-width:60px";
  const out = wrap.createSpan();
  out.style.cssText = `min-width:2.8em;text-align:right;color:${C.ink};font-variant-numeric:tabular-nums`;
  return { input, out };
};
const sLam = slider("Penalty λ", 0, 1, 0.01, 0.1);
const sMix = slider("Mix (0 ridge, 1 lasso)", 0, 1, 0.05, 1);

const legend = root.createDiv();
legend.style.cssText = `display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 2px;color:${C.ink2};font-size:12px`;
[["none", C.ink2, "OLS coefficient (outline)"], [C.kept, C.kept, "coefficient after the penalty"], [C.drop, C.drop, "dropped: exactly zero"]].forEach(([fill, stroke, text]) => {
  const s = legend.createSpan();
  s.innerHTML = `<svg width="14" height="12"><rect x="1" y="1" width="12" height="10" rx="2" fill="${fill}" stroke="${stroke}" stroke-width="1.5"/></svg> `;
  s.appendText(text);
});

const OLS = [["A", 0.50], ["B", 0.30], ["C", 0.15], ["D", 0.08], ["E", -0.05], ["F", -0.25]];
const NS = "http://www.w3.org/2000/svg", W = 540, rowH = 28, top = 6, H = top + OLS.length * rowH + 26, x0 = 34, x1 = 440, LIM = 0.6;
const sx = v => x0 + (x1 - x0) * (v + LIM) / (2 * LIM);
const svg = document.createElementNS(NS, "svg");
svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
svg.style.cssText = "width:100%;height:auto;display:block";
root.appendChild(svg);
const mk = (tag, attrs, parent = svg) => {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  parent.appendChild(e);
  return e;
};
for (let v = -0.6; v <= 0.601; v += 0.2) {
  const zero = Math.abs(v) < 1e-9;
  mk("line", { x1: sx(v), x2: sx(v), y1: top, y2: top + OLS.length * rowH, stroke: zero ? C.ink2 : C.grid, "stroke-width": zero ? 1.5 : 1 });
  mk("text", { x: sx(v), y: top + OLS.length * rowH + 16, "text-anchor": "middle", fill: C.ink2, "font-size": 11 }).textContent = v.toFixed(1);
}
OLS.forEach(([n], i) => mk("text", { x: 10, y: top + i * rowH + rowH / 2 + 4, fill: C.ink, "font-size": 13, "font-weight": 600 }).textContent = n);
const marks = mk("g", {});
const tip = root.createDiv();
tip.style.cssText = `position:absolute;pointer-events:none;display:none;padding:6px 8px;border-radius:6px;` +
  `background:${C.surface};border:1px solid ${C.ring};box-shadow:0 2px 8px rgba(0,0,0,.15);color:${C.ink};` +
  `font-size:12px;line-height:1.4;white-space:nowrap`;
const readout = root.createDiv();
readout.style.cssText = `margin-top:4px;color:${C.ink2};line-height:1.55`;

function draw() {
  const lam = Number(sLam.input.value), mix = Number(sMix.input.value);
  sLam.out.textContent = lam.toFixed(2); sMix.out.textContent = mix.toFixed(2);
  const cut = lam * mix, factor = 1 / (1 + lam * (1 - mix));            // lasso part, then ridge part
  const fit = z => Math.sign(z) * Math.max(Math.abs(z) - cut, 0) * factor;
  marks.replaceChildren();
  const dropped = [];
  OLS.forEach(([name, z], i) => {
    const y = top + i * rowH, b = fit(z), gone = b === 0 && lam > 0;
    if (gone) dropped.push(name);
    mk("rect", { x: Math.min(sx(0), sx(z)), y: y + 4, width: Math.abs(sx(z) - sx(0)), height: rowH - 8, fill: "none", stroke: C.ink2, "stroke-width": 1.5 }, marks);
    if (b !== 0) mk("rect", { x: Math.min(sx(0), sx(b)), y: y + 7, width: Math.abs(sx(b) - sx(0)), height: rowH - 14, fill: C.kept }, marks);
    mk("text", { x: x1 + 10, y: y + rowH / 2 + 4, fill: gone ? C.drop : C.ink, "font-size": 12, "font-weight": gone ? 600 : 400 }, marks)
      .textContent = gone ? "0  dropped" : b.toFixed(3);
    const hit = mk("rect", { x: 0, y, width: W, height: rowH, fill: "transparent" }, marks);
    hit.addEventListener("mouseenter", () => {
      tip.innerHTML = `<b>Signal ${name}</b><br>OLS ${z.toFixed(2)}<br>after the penalty ${b.toFixed(3)}`;
      const box = svg.getBoundingClientRect(), rbox = root.getBoundingClientRect(), k = box.width / W;
      tip.style.left = `${box.left - rbox.left + (x0 + 30) * k}px`;
      tip.style.top = `${box.top - rbox.top + (y + rowH) * k}px`;
      tip.style.display = "block";
    });
    hit.addEventListener("mouseleave", () => { tip.style.display = "none"; });
  });
  readout.replaceChildren();
  const line = (text, strong) => {
    const d = readout.createDiv({ text });
    if (strong) d.style.cssText = `color:${C.ink};font-weight:600`;
  };
  line(`Kept ${OLS.length - dropped.length} of ${OLS.length} signals.` + (dropped.length ? ` Dropped: ${dropped.join(", ")}.` : ""), true);
  line(`Each coefficient first moves ${cut.toFixed(3)} toward zero (the lasso part). Then it is multiplied by ${factor.toFixed(2)} (the ridge part).`);
  line(lam === 0 ? "With no penalty, every coefficient is the OLS coefficient."
    : mix === 1 ? "Pure lasso: a fixed cut. Small coefficients vanish. Large ones lose the same amount."
    : mix === 0 ? "Pure ridge: a fixed share is cut. No coefficient reaches exactly zero."
    : "Elastic net: a smaller cut than the lasso, and then a share. It still drops the weakest signals.");
}
[sLam, sMix].forEach(s => s.input.addEventListener("input", draw));
draw();
```

### The picture: a diamond has corners
There is a second way to see the zeros. A penalty is the same as a budget. "Minimise errors plus $\lambda$ times the size" has the same solutions as "minimise errors, with the size at most $t$".
- For ridge, "size" is the sum of squares. The allowed coefficients form a **circle**.
- For the lasso, "size" is the sum of absolute values. The allowed coefficients form a **diamond**.

![[Attachments/Lasso and Elastic Net/diamond-vs-circle.svg]]
*What to notice: the ovals are points with an equal fit, and OLS is at their centre. The solution is where the smallest oval touches the budget. The diamond has corners on the axes. An oval that comes from the side usually touches a corner first. At a corner, one coefficient is exactly zero. The circle has no corners, so its touching point has two non-zero coefficients.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> A = np.array([[1.0, 0.5], [0.5, 1.0]])               # X'X for two correlated predictors
> b_ols = np.array([2.4, 0.5])                         # the OLS answer
> loss = lambda b: (b - b_ols) @ A @ (b - b_ols)       # extra squared error against OLS
>
> theta = np.linspace(0, 2 * np.pi, 20001)
> def best_on(boundary):                               # the point of a boundary with the lowest squared error
>     vals = np.einsum("ij,jk,ik->i", boundary - b_ols, A, boundary - b_ols)
>     return boundary[vals.argmin()]
>
> t = 1.5                                              # the budget
> diamond = t * np.column_stack([np.cos(theta), np.sin(theta)]) / (np.abs(np.cos(theta)) + np.abs(np.sin(theta)))[:, None]
> circle = 1.2 * np.column_stack([np.cos(theta), np.sin(theta)])
> sol_lasso, sol_ridge = best_on(diamond), best_on(circle)
>
> vals, vecs = np.linalg.eigh(A)
> def contour(level):                                  # all points with the same squared error
>     pts = np.column_stack([np.cos(theta), np.sin(theta)]) * np.sqrt(level / vals)
>     return b_ols + pts @ vecs.T
>
> fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.9))
> for ax, region, sol, name in ((axes[0], diamond, sol_lasso, "Lasso: the budget is a diamond"), (axes[1], circle, sol_ridge, "Ridge: the budget is a circle")):
>     ax.fill(region[:, 0], region[:, 1], color=BLUE, alpha=0.18, lw=0)
>     ax.plot(region[:, 0], region[:, 1], color=BLUE, lw=2, label="Allowed coefficients (the budget)")
>     for k, lev in enumerate((0.25 * loss(sol), loss(sol), 2.2 * loss(sol))):
>         c = contour(lev)
>         ax.plot(c[:, 0], c[:, 1], color=ORANGE, lw=2 if k == 1 else 1.2, alpha=1 if k == 1 else 0.6,
>                 label="Equal fit (smaller oval = better fit)" if k == 1 else None)
>     dots(ax, [b_ols[0]], [b_ols[1]], ORANGE, size=8)
>     ax.text(b_ols[0] + 0.12, b_ols[1] + 0.12, "OLS", color=INK, fontsize=10.5)
>     dots(ax, [sol[0]], [sol[1]], INK, size=9)
>     ax.axhline(0, color=AXIS, lw=1); ax.axvline(0, color=AXIS, lw=1)
>     ax.set_xlim(-2.1, 3.9); ax.set_ylim(-2.4, 2.9); ax.set_aspect("equal")
>     ax.set_xlabel("Coefficient 1"); ax.set_title(name)
> axes[0].set_ylabel("Coefficient 2")
> axes[0].annotate(f"solution ({sol_lasso[0]:.1f}, {abs(sol_lasso[1]):.0f}):\na corner, so coefficient 2\nis exactly zero", xy=sol_lasso, xytext=(-1.9, -2.2), color=INK, fontsize=10,
>                  arrowprops=dict(arrowstyle="-", color=INK2, lw=1, relpos=(0.8, 1), shrinkB=6))
> axes[1].annotate(f"solution ({sol_ridge[0]:.2f}, {sol_ridge[1]:.2f}):\nboth coefficients are\nsmall but not zero", xy=sol_ridge, xytext=(-1.9, -2.2), color=INK, fontsize=10,
>                  arrowprops=dict(arrowstyle="-", color=INK2, lw=1, relpos=(0.8, 1), shrinkB=6))
> fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.05))
> fig.tight_layout(w_pad=2)
> save(fig, "Lasso and Elastic Net", "diamond-vs-circle")
> ```

With more predictors the diamond has more corners and edges. Each one means "some coefficients are zero". So exact zeros become even more likely.

### What happens as the penalty changes
Start with a very strong penalty, so that all coefficients are zero. Then weaken it slowly. The predictors switch on one at a time. The first one to enter is the predictor that moves most closely with the outcome.

![[Attachments/Lasso and Elastic Net/coefficient-paths.svg]]
*What to notice. Left: under the lasso, each line stays flat at zero and then leaves at a sharp point. The three predictors that truly matter enter first. The five useless ones enter late, when the penalty is weak. Right: under ridge, all eight lines move from the start, and none is ever exactly zero.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
> from sklearn.linear_model import lasso_path
>
> rng = np.random.default_rng(3)
> n, p = 100, 8
> X = rng.normal(size=(n, p))
> X = (X - X.mean(0)) / X.std(0)                       # standardised predictors
> beta = np.array([3.0, -2.0, 1.5, 0, 0, 0, 0, 0])     # only the first three predictors matter
> y = X @ beta + rng.normal(0, 3, n); y = y - y.mean()
>
> alphas, lasso_coefs, _ = lasso_path(X, y, alphas=np.logspace(0.7, -2, 60))
> lams = np.logspace(3.5, -1, 60)
> ridge_coefs = np.array([np.linalg.solve(X.T @ X + lam * np.eye(p), X.T @ y) for lam in lams]).T
>
> fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.3), sharey=True)
> for ax, grid, coefs, title in ((a, alphas, lasso_coefs, "Lasso: coefficients switch on one at a time"), (b, lams, ridge_coefs, "Ridge: all coefficients grow together")):
>     for j in range(p):
>         real = beta[j] != 0
>         ax.plot(grid, coefs[j], color=ORANGE if real else BLUE, lw=2 if real else 1.5,
>                 label=("Predictors that truly matter" if j == 0 else "Useless predictors" if j == 3 else None))
>     ax.axhline(0, color=AXIS, lw=1)
>     ax.set_xscale("log"); ax.invert_xaxis()
>     ax.set_xlabel("Penalty λ (log scale)   strong  →  weak"); ax.set_title(title)
> a.set_ylabel("Coefficient")
> fig.legend(*a.get_legend_handles_labels(), loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.07))
> fig.tight_layout(w_pad=2)
> save(fig, "Lasso and Elastic Net", "coefficient-paths")
> ```

You choose the penalty with cross-validation, as for ridge ([[Cross-Validation]]). For time series, the folds must respect time ([[Purged and Embargoed Cross-Validation]]). One fact is good to know. The penalty that predicts best usually keeps too many predictors. Some useless ones get in. If you want a clean list, use a somewhat stronger penalty than the best one.

### Three weak points of the lasso
- **Correlated predictors.** Take two near-copies of one signal. Any split of the weight between them fits equally well and costs the same. The lasso often keeps one and drops the other, and a small change in the data flips the choice. So the selected list is unstable.
- **Bias on the large coefficients.** The lasso takes $\lambda$ from every coefficient that it keeps, also from the strong ones. A common repair is to run OLS again on the selected predictors only. This is called a **post-lasso** or **relaxed lasso** fit.
- **Many weak signals.** The lasso bets that the truth is sparse. If there are many small effects, it throws most of them away, and ridge predicts better.

### The elastic net: lasso and ridge together
The **elastic net** uses both penalties.

> minimise: (squared errors) + λ × [ mix × (sum of absolute values) + (1 − mix) × ½ (sum of squares) ]

- **mix = 1** is the lasso. **mix = 0** is ridge.
- The lasso part still gives exact zeros.
- The ridge part makes correlated predictors share the weight. Near-copies enter or leave together. This is called the **grouping effect**.

So the elastic net selects *groups* of related predictors. You now have two numbers to choose: the strength and the mix. Both come from cross-validation.

### Which one when?

| Situation | Good first choice |
|---|---|
| A few strong predictors among many useless ones | Lasso |
| Many small effects, all plausible | Ridge |
| Groups of correlated predictors, some of them useless | Elastic net |
| You need a short list that people can read | Lasso or elastic net, then check the stability |

### Two examples
- **Equity.** You screen 150 published return predictors. Many are near-copies, such as ten versions of value. A pure lasso keeps one version this month and another the next. The elastic net keeps or drops the family as a whole. Many studies of return prediction find that dense methods such as ridge predict at least as well as sparse ones. So do not assume sparsity; test it ([[Factor Zoo and Anomaly Replication]], [[Low Signal-to-Noise Learning]]).
- **Prediction market.** You predict contract outcomes from 30 features, with 150 resolved contracts. A lasso penalty in a [[Logistic Regression]] gives a short model. *Research caveat: with so few events, the selected features change from sample to sample. Refit on many resamples and report how often each feature is selected. Trust only the features that are selected almost every time.*

> [!tip] Explain it back (about 30 seconds)
> "The lasso is least squares plus a penalty on the sum of the absolute values of the coefficients. Like ridge, it shrinks coefficients to reduce overfitting. Unlike ridge, it sets some of them to exactly zero, so it also selects predictors. The reason is the price of the first small step away from zero. Under ridge that step is almost free, so every predictor gets a small coefficient. Under the lasso it costs lambda per unit, so a predictor enters only if it helps the fit by more than lambda. For unrelated predictors the solution is soft-thresholding: move each OLS coefficient toward zero by lambda and stop at zero. The lasso is good when few predictors matter. It is unstable with correlated predictors, and it shrinks the strong coefficients too. The elastic net adds a ridge penalty, so that correlated predictors share the weight. I choose the penalties by cross-validation."

## Definition and Key Results

Notation: $y$ is the vector of $n$ outcomes. $X$ is the $n \times p$ matrix of standardised predictors, with columns $\mathbf{x}_j$. $\beta$ holds the $p$ coefficients.

**1. The lasso problem.**
$$\hat\beta^{\text{lasso}} = \arg\min_{\beta} \; \frac{1}{2} \sum_{i=1}^{n} \left(y_i - x_i^\top \beta\right)^2 + \lambda \sum_{j=1}^{p} |\beta_j|$$
- **$\frac12\sum_i(\cdot)^2$:** half the sum of squared errors. The half only makes later formulas tidy.
- **$\lambda$:** the penalty strength.
- **$\sum_j |\beta_j|$:** the sum of the absolute values of the coefficients, also called the L1 norm.

In words: fit the data well, and pay a constant price for every unit of coefficient size.

Software scales this in different ways. Scikit-learn divides the squared errors by $2n$, so its `alpha` is $\lambda / n$ in this notation.

**2. Soft-thresholding.**
$$S(z, \lambda) = \text{sign}(z)\, \max\left(|z| - \lambda,\ 0\right)$$
- **$z$:** the number to shrink.
- **$\lambda$:** the amount to cut.
- **$\text{sign}(z)$:** $+1$ for a positive number and $-1$ for a negative one.

In words: move $z$ toward zero by $\lambda$, and stop at zero if you get there.

**3. The lasso for one predictor.**
$$\hat\beta^{\text{lasso}} = \frac{S\left(\sum_i x_i y_i,\ \lambda\right)}{\sum_i x_i^2}$$
- **$\sum_i x_i y_i$:** how the predictor moves with the outcome.
- **$\sum_i x_i^2$:** how much the predictor varies.

In words: cut the co-movement by $\lambda$ first, then divide as in OLS.

If the predictors are unrelated and scaled so that $\sum_i x_{ij}^2 = 1$, each lasso coefficient is $S(\hat\beta_j^{\text{OLS}}, \lambda)$.

**4. Three ways to shrink one OLS coefficient $z$** (unrelated predictors, unit scale):
$$\text{ridge: } \frac{z}{1 + \lambda} \qquad\quad \text{lasso: } S(z, \lambda) \qquad\quad \text{best subset: } z \text{ if } |z| > c, \text{ else } 0$$
- **Ridge:** cuts a fixed share. Never zero.
- **Lasso:** cuts a fixed amount. Zero for small $z$.
- **Best subset:** keeps or drops, with no shrinkage. $c$ is its cut-off.

In words: ridge scales, the lasso shifts, and best subset chooses.

**5. The condition at the solution.** Let $\mathbf{r} = y - X\hat\beta$ be the residual.
$$\mathbf{x}_j^\top \mathbf{r} = \lambda \, \text{sign}(\hat\beta_j) \ \text{ if } \hat\beta_j \ne 0 \qquad\qquad \left|\mathbf{x}_j^\top \mathbf{r}\right| \le \lambda \ \text{ if } \hat\beta_j = 0$$
- **$\mathbf{x}_j^\top \mathbf{r}$:** the co-movement of predictor $j$ with the part of the outcome that is still unexplained.

In words: every predictor in the model has the same co-movement with the residual, exactly $\lambda$ in size. Every predictor outside the model has less.

One consequence: if $\lambda \ge \max_j |\mathbf{x}_j^\top y|$, all coefficients are zero. This is the largest penalty that you need to try.

**6. The budget form.**
$$\min_{\beta} \; \frac12 \sum_{i=1}^{n} \left(y_i - x_i^\top\beta\right)^2 \quad \text{subject to} \quad \sum_{j=1}^{p} |\beta_j| \le t$$
- **$t$:** the budget for the total size of the coefficients.

In words: find the best fit inside a diamond of a given size.

**7. How it is computed: one coefficient at a time.**
$$\hat\beta_j \leftarrow \frac{S\left(\mathbf{x}_j^\top \mathbf{r}_{(j)},\ \lambda\right)}{\mathbf{x}_j^\top \mathbf{x}_j} \qquad \text{with} \qquad \mathbf{r}_{(j)} = y - \sum_{k \ne j} \mathbf{x}_k \hat\beta_k$$
- **$\mathbf{r}_{(j)}$:** the residual when predictor $j$ is left out.

In words: hold all other coefficients fixed. Solve the one-predictor lasso for predictor $j$ on what the others have not explained. Repeat for every predictor, again and again, until nothing changes.

This method is **coordinate descent**. The lasso has no closed-form solution in general, but the problem is convex, so the method finds the minimum ([[Convex Sets and Functions]]).

**8. The elastic net.**
$$\hat\beta^{\text{enet}} = \arg\min_{\beta} \; \frac12 \sum_{i=1}^{n} \left(y_i - x_i^\top\beta\right)^2 + \lambda \left[ \alpha \sum_{j} |\beta_j| + \frac{1 - \alpha}{2} \sum_{j} \beta_j^2 \right]$$
- **$\alpha$:** the mix, between 0 and 1. $\alpha = 1$ is the lasso and $\alpha = 0$ is ridge.
- **$\lambda$:** the overall penalty strength.

In words: pay a constant price per unit of size, plus a price that grows with the square.

For unrelated predictors with unit scale, the solution is $S(z, \lambda\alpha)/(1 + \lambda(1 - \alpha))$. The cut comes first and the scaling second.

> [!note]- Advanced: theory and variants
> - **Bayesian reading.** The lasso is the most probable coefficient vector under a Laplace (double-exponential) prior. That prior has a sharp peak at zero. Ridge matches a normal prior ([[Bayesian Inference Basics]]).
> - **Degrees of freedom.** The number of non-zero coefficients is an unbiased estimate of the lasso's degrees of freedom (Zou, Hastie and Tibshirani 2007).
> - **More predictors than observations.** With $p > n$ the lasso selects at most $n$ predictors. The elastic net does not have this limit.
> - **When does the lasso find the true set?** It needs the useless predictors to be not too correlated with the real ones. This is the irrepresentable condition. In practice it often fails.
> - **Adaptive lasso.** Give each coefficient its own penalty, smaller for coefficients that look large in a first fit. This reduces the bias on the strong predictors.
> - **Stability selection.** Refit on many random halves of the data and keep the predictors that are selected most of the time (Meinshausen and Bühlmann 2010).
> - **One-standard-error rule.** Take the strongest penalty whose cross-validated error is within one standard error of the best. It gives a shorter list.
> - **Inference after selection.** OLS p-values on lasso-selected predictors are too small, because the same data chose the predictors. Valid methods exist under the name post-selection inference ([[Multiple Testing Corrections]]).
> - **Related penalties.** The group lasso drops whole groups of coefficients. The fused lasso penalises differences between neighbours.
> - **L1 in portfolios.** A linear trading cost is an L1 penalty on trades. It creates a no-trade band, which is soft-thresholding of the trade ([[Transaction-Cost-Aware Optimization]]). A cap on gross exposure is an L1 budget on the weights.

## Derivation

**Why the one-predictor solution is soft-thresholding.** Start at zero. A small step in the direction of the co-movement $z$ lowers the squared-error part by $|z|$ per unit. It raises the penalty by $\lambda$ per unit. If $|z| \le \lambda$, the step does not pay, and you stay at zero. If $|z| > \lambda$, you move. As you move, the gain per unit falls, because the fit has less left to explain. You stop when the gain per unit equals $\lambda$. That point is $\lambda$ short of the OLS answer.

**Why ridge never gives zero.** Under ridge the cost of a step from zero starts at zero and grows. So a small enough step always pays, unless the co-movement is exactly zero.

**Why near-copies are a problem.** For two identical predictors, only the sum of the two coefficients affects the fit. The lasso penalty for $(2, 0)$, $(1, 1)$ and $(0, 2)$ is the same, 2. So the lasso has no reason to prefer one split. The ridge penalty is 4, 2 and 4, so ridge prefers the equal split. The elastic net inherits that preference.

> [!note]- Full derivation (one predictor, the condition at the solution, the elastic net)
> **One predictor.** Minimise $f(\beta) = \frac12\sum_i (y_i - x_i\beta)^2 + \lambda|\beta|$. Write $z = \sum_i x_i y_i$ and $s = \sum_i x_i^2$. Then $f(\beta) = \text{const} - z\beta + \frac12 s\beta^2 + \lambda|\beta|$.
> - For $\beta > 0$ the derivative is $-z + s\beta + \lambda$. It is zero at $\beta = (z - \lambda)/s$, which is positive only if $z > \lambda$.
> - For $\beta < 0$ the derivative is $-z + s\beta - \lambda$. It is zero at $\beta = (z + \lambda)/s$, which is negative only if $z < -\lambda$.
> - If $|z| \le \lambda$, neither case applies. To the right of zero the slope is $-z + \lambda \ge 0$, and to the left it is $-z - \lambda \le 0$. So the function falls toward zero from both sides, and the minimum is at $\beta = 0$.
>
> Together: $\hat\beta = S(z, \lambda)/s$.
>
> **The condition at the solution.** The function $|\beta_j|$ has no derivative at zero. It has a set of slopes there, every number between $-1$ and $+1$. This set is the **subgradient**. A point is a minimum of a convex function if zero is among its subgradients. For the lasso this means, for each $j$: $-\mathbf{x}_j^\top(y - X\beta) + \lambda g_j = 0$, where $g_j = \text{sign}(\beta_j)$ if $\beta_j \ne 0$ and $g_j$ is some number in $[-1, 1]$ if $\beta_j = 0$. That is result 5.
>
> **Coordinate descent.** Fix all coefficients except $\beta_j$. The problem in $\beta_j$ alone is a one-predictor lasso with the outcome $\mathbf{r}_{(j)}$. Its solution is result 7. Each update lowers the total cost or leaves it the same. The cost is convex, and the non-smooth part is a sum of terms in single coefficients. Under these conditions the cycle converges to the minimum.
>
> **Elastic net, one predictor with $s = 1$.** Minimise $-z\beta + \frac12\beta^2 + \lambda\alpha|\beta| + \frac{\lambda(1 - \alpha)}{2}\beta^2$. Collect the squares: $-z\beta + \frac12\left(1 + \lambda(1 - \alpha)\right)\beta^2 + \lambda\alpha|\beta|$. This is the one-predictor lasso with $s = 1 + \lambda(1 - \alpha)$ and penalty $\lambda\alpha$. So $\hat\beta = S(z, \lambda\alpha)/(1 + \lambda(1 - \alpha))$.

## Worked Example

**Part 1: four unrelated signals, three methods.** OLS coefficients 0.50, 0.30, 0.08 and −0.05.

| Method | A | B | C | D |
|---|---|---|---|---|
| Ridge, $\lambda = 0.25$: divide by 1.25 | 0.40 | 0.24 | 0.064 | −0.04 |
| Lasso, $\lambda = 0.10$ | 0.40 | 0.20 | 0 | 0 |
| Elastic net, $\lambda = 0.10$, $\alpha = 0.5$: cut 0.05, divide by 1.05 | 0.429 | 0.238 | 0.029 | 0 |

The elastic net cuts less than the lasso, so signal C survives with a small coefficient.

**Part 2: one predictor.** $\sum x_i y_i = 2$ and $\sum x_i^2 = 4$. The OLS slope is 0.5.
- $\lambda = 1$: $S(2, 1)/4 = 1/4 = 0.25$.
- $\lambda = 2$: $S(2, 2)/4 = 0$. The predictor is dropped.
- Every $\lambda$ of 2 or more gives zero. Here $\max|\mathbf{x}^\top y| = 2$.

**Part 3: check the condition.** In Part 1 the lasso kept A and B. With unit scale, the co-movement of a kept predictor with the residual is its OLS coefficient minus its lasso coefficient.
- A: $0.50 - 0.40 = 0.10 = \lambda$.
- B: $0.30 - 0.20 = 0.10 = \lambda$.
- C: $0.08 \le 0.10$. D: $|-0.05| \le 0.10$.

The kept predictors sit exactly at $\lambda$. The dropped ones are below it.

**Part 4: two identical predictors.** The fit needs a total coefficient of 2.

| Split | Lasso cost $|\beta_1| + |\beta_2|$ | Ridge cost $\beta_1^2 + \beta_2^2$ |
|---|---|---|
| (2, 0) | 2 | 4 |
| (1, 1) | 2 | 2 |
| (3, −1) | 4 | 10 |

The lasso does not care between the first two rows. Ridge picks the equal split. Both dislike the offsetting pair in the last row.

**Part 5: the bias and its repair.** A predictor has a true coefficient of 2.0, and the OLS estimate is close to 2.0. The lasso with $\lambda = 0.5$ reports about 1.5. That is 25% too small. Run OLS again on the selected predictors, and you are back near 2.0.

**Part 6: a no-trade band.** Your target weight in a stock is 1.2% above your current weight. Trading costs make it not worth closing a gap smaller than 0.5%. The soft-threshold rule says: trade $1.2 - 0.5 = 0.7\%$. If the gap is only 0.3%, do not trade. A linear cost on trades is an L1 penalty, and this is its solution.

## Common Mistakes

The three most common mistakes come first.

- **Treating the selected predictors as "the true ones".** The list depends on the sample, most of all with correlated predictors or little data. Check how stable it is with resampling.
- **Reporting OLS p-values for lasso-selected predictors.** The data already chose these predictors because they looked good. The p-values are far too small.
- **Assuming that the world is sparse.** In return prediction there are usually many weak signals. Ridge or the elastic net can predict better. Compare them out of sample.
- **Not standardising the predictors.** As with ridge, the penalty then depends on units.
- **Forgetting the bias.** Lasso coefficients of strong predictors are too small by about $\lambda$. Do not read them as effect sizes.
- **Copying a penalty value between libraries.** The same symbol means different things. Scikit-learn's `alpha` is this note's $\lambda$ divided by $n$.
- **Cross-validation that leaks.** Shuffled folds on time series, or contracts of one event in different folds, make the chosen penalty too weak.
- **Using the lasso to study a cause.** It can drop a control variable that matters for the question. Selection for prediction is not selection for inference ([[Omitted Variable Bias]]).

## Python

```python
import numpy as np
from sklearn.linear_model import Lasso, LassoCV, RidgeCV, ElasticNet, LinearRegression

rng = np.random.default_rng(0)

def soft(z, lam):
    """Soft-thresholding: move z toward zero by lam, and stop at zero."""
    return np.sign(z) * np.maximum(np.abs(z) - lam, 0.0)

# 1. Four unrelated signals: lasso cuts a fixed amount, ridge cuts a fixed share
ols = np.array([0.50, 0.30, 0.08, -0.05])
print("OLS  ", ols)
print("lasso", soft(ols, 0.10).round(3) + 0.0, " (threshold 0.10)")
print("ridge", (ols * 0.8).round(3), " (shrink factor 0.8)")

# 2. Lasso from scratch: update one coefficient at a time with soft-thresholding
def lasso_cd(X, y, lam, sweeps=200):
    """Minimise (1 / 2n) * sum of squared errors + lam * sum |b|  (the scaling that scikit-learn uses)."""
    n, p = X.shape
    b = np.zeros(p)
    for _ in range(sweeps):
        for j in range(p):
            r = y - X @ b + X[:, j] * b[j]                 # the error that is left if predictor j is removed
            b[j] = soft(X[:, j] @ r / n, lam) / (X[:, j] @ X[:, j] / n)
    return b

def make_data(n, p, beta, rho=0.0):
    common = rng.normal(size=(n, 1))
    X = np.sqrt(rho) * common + np.sqrt(1 - rho) * rng.normal(size=(n, p))
    return X, X @ beta + rng.normal(size=n)

p = 50
sparse = np.zeros(p); sparse[:5] = [1.0, -0.8, 0.6, 0.5, -0.4]     # 5 real signals, 45 useless predictors
X, y = make_data(200, p, sparse)
assert np.allclose(lasso_cd(X, y, 0.1), Lasso(alpha=0.1, fit_intercept=False).fit(X, y).coef_, atol=1e-5)

# 3. A few strong signals among many useless ones: the lasso finds them
X_new, y_new = make_data(20_000, p, sparse)
def report(name, model):
    model.fit(X, y)
    print(f"  {name:<12} error on new data {np.mean((y_new - model.predict(X_new)) ** 2):.3f}, non-zero coefficients {np.sum(model.coef_ != 0):>2}")
print("5 strong signals + 45 useless predictors, 200 observations (noise alone gives 1.000):")
report("OLS", LinearRegression(fit_intercept=False))
report("ridge", RidgeCV(alphas=np.logspace(-2, 3, 30), fit_intercept=False))
lasso = LassoCV(cv=5, fit_intercept=False, random_state=0)
report("lasso", lasso)
print(f"  the lasso kept {np.sum(lasso.coef_[:5] != 0)} of the 5 real signals and {np.sum(lasso.coef_[5:] != 0)} of the 45 useless ones")

# 4. Many weak signals (closer to return prediction): now ridge is the better choice
dense = rng.normal(0, 0.15, p)
X, y = make_data(200, p, dense); X_new, y_new = make_data(20_000, p, dense)
print("50 weak signals, 200 observations:")
report("ridge", RidgeCV(alphas=np.logspace(-2, 3, 30), fit_intercept=False))
report("lasso", LassoCV(cv=5, fit_intercept=False, random_state=0))

# 5. Two near-copies of one signal: which one does the lasso keep? Try 200 fresh samples.
picks = {"only the first": 0, "only the second": 0, "both": 0}
enet_both = 0
for _ in range(200):
    z = rng.normal(size=100)
    X2 = np.column_stack([z + 0.1 * rng.normal(size=100), z + 0.1 * rng.normal(size=100)])
    y2 = X2.sum(axis=1) + rng.normal(size=100)
    b = Lasso(alpha=1.0, fit_intercept=False).fit(X2, y2).coef_
    picks["both" if np.all(b != 0) else "only the first" if b[0] != 0 else "only the second"] += 1
    enet_both += np.all(ElasticNet(alpha=1.0, l1_ratio=0.5, fit_intercept=False).fit(X2, y2).coef_ != 0)
print("two near-copies, 200 samples. Lasso keeps:", picks, f"| elastic net keeps both in {enet_both} of 200")
```

Expected output:
```
OLS   [ 0.5   0.3   0.08 -0.05]
lasso [0.4 0.2 0.  0. ]  (threshold 0.10)
ridge [ 0.4    0.24   0.064 -0.04 ]  (shrink factor 0.8)
5 strong signals + 45 useless predictors, 200 observations (noise alone gives 1.000):
  OLS          error on new data 1.346, non-zero coefficients 50
  ridge        error on new data 1.251, non-zero coefficients 50
  lasso        error on new data 1.070, non-zero coefficients 22
  the lasso kept 5 of the 5 real signals and 17 of the 45 useless ones
50 weak signals, 200 observations:
  ridge        error on new data 1.274, non-zero coefficients 50
  lasso        error on new data 1.326, non-zero coefficients 32
two near-copies, 200 samples. Lasso keeps: {'only the first': 62, 'only the second': 64, 'both': 74} | elastic net keeps both in 200 of 200
```
What it shows:
- **Part 1.** The lasso cuts 0.10 from every coefficient and sets the two small ones to zero. Ridge keeps all four.
- **Part 2.** The home-made coordinate descent matches scikit-learn (the assert passes).
- **Part 3.** With 5 strong signals among 50 predictors, the lasso has the lowest error (1.07, against 1.25 for ridge and 1.35 for OLS). It keeps all 5 real signals. It also keeps 17 useless ones: the penalty that predicts best is too weak for clean selection.
- **Part 4.** With 50 weak signals, the order flips. Ridge (1.27) beats the lasso (1.33).
- **Part 5.** With two near-copies, the lasso keeps only the first in 62 samples, only the second in 64, and both in 74. The elastic net keeps both every time.

## Why a Quant Cares

- **Signal selection.** The lasso is the first tool for cutting a long list of candidate predictors, with the stability checks above ([[Feature Engineering for Financial Data]]).
- **The sparsity question is a research question.** "Few strong signals or many weak ones?" decides between the lasso and ridge. For returns, the evidence leans toward many weak ones ([[Low Signal-to-Noise Learning]]).
- **The elastic net is a standard benchmark.** It appears in most machine-learning studies of returns ([[Empirical Asset Pricing via Machine Learning]]).
- **L1 appears in portfolio construction.** Linear trading costs give no-trade bands. A gross-exposure limit is an L1 budget. A "hold few names" rule is often relaxed to an L1 penalty ([[Quadratic Programming]], [[Transaction-Cost-Aware Optimization]]).
- **Selection is a form of data snooping.** Picking 10 of 200 predictors on the same data that you then test is a multiple-testing problem ([[Data Snooping and Backtest Overfitting]], [[Multiple Testing Corrections]]).
- **Interviews.** Expect "why does L1 give zeros and L2 not?", the soft-threshold formula, correlated predictors, and "lasso or ridge for returns?".

## Interview Questions

> [!question]- Explain the lasso from the basics. How is it different from ridge?
> Both are least squares with a penalty on the size of the coefficients, to reduce overfitting. Ridge penalises the sum of squares. It shrinks every coefficient and never sets one to zero. The lasso penalises the sum of absolute values. It shrinks coefficients and sets some of them to exactly zero, so it also selects predictors. Ridge suits many small effects. The lasso suits a few real effects among many useless predictors.

> [!question]- Why does an L1 penalty give exact zeros, and an L2 penalty does not?
> There are two ways to see it. First, the marginal cost. The first small step away from zero is almost free under L2, because the cost is the square. So every predictor with any co-movement gets a non-zero coefficient. Under L1 the first step costs $\lambda$ per unit, like every later step. A predictor whose co-movement with the residual is below $\lambda$ is not worth that, so it stays at zero. Second, the geometry. The L1 budget region is a diamond with corners on the axes. The ovals of equal fit usually touch it at a corner, where some coefficients are zero. The L2 region is a ball with no corners.

> [!question]- Solve the lasso with one predictor.
> Minimise $\frac12\sum(y_i - x_i\beta)^2 + \lambda|\beta|$. With $z = \sum x_i y_i$ and $s = \sum x_i^2$, this is $-z\beta + \frac12 s\beta^2 + \lambda|\beta|$ plus a constant. For $\beta > 0$ the derivative is zero at $(z - \lambda)/s$, valid if $z > \lambda$. For $\beta < 0$ it is zero at $(z + \lambda)/s$, valid if $z < -\lambda$. If $|z| \le \lambda$, the function falls toward zero from both sides, so the minimum is at zero. The solution is $\text{sign}(z)\max(|z| - \lambda, 0)/s$. That is soft-thresholding.

> [!question]- Two predictors are highly correlated. What do the lasso, ridge and the elastic net do?
> The data fix the combined effect, but not the split. Ridge splits the weight about equally, because equal parts have the smallest sum of squares. The lasso is nearly indifferent between splits with the same total. It tends to keep one predictor and drop the other, and the choice can flip with a small change in the data. The elastic net adds a ridge term to the lasso. The ridge term restores the preference for sharing, so the two predictors enter or leave together.

> [!question]- How is the lasso computed? Why not plain gradient descent?
> The absolute value has no derivative at zero, and the solution sits at zero for many coefficients. Plain gradient descent does not handle that kink well and never lands exactly on zero. The standard method is coordinate descent. It updates one coefficient at a time. Each update is a one-predictor lasso on the partial residual, which has the soft-threshold solution in closed form. The problem is convex, so the cycle converges to the minimum. Proximal gradient methods are the other common choice. They take a gradient step on the squared error and then soft-threshold.

> [!question]- What breaks if you run OLS on the lasso-selected predictors and report the p-values?
> The p-values assume that the predictors were fixed before I saw the data. Here the data chose them, and they chose the ones with large sample co-movement. So the t-statistics are biased upward, and the p-values are too small. Among 100 pure-noise predictors the lasso will select a few, and OLS will then call them significant. The refit itself is fine for reducing the lasso's bias in a prediction model. For inference I need a sample split or a post-selection inference method.

> [!question]- You predict returns from 100 weak signals. Do you use the lasso or ridge?
> I would start with ridge or an elastic net with a low mix, and compare out of sample. The lasso assumes that most signals are useless. With 100 weak signals of similar size, it keeps a noisy subset and throws real information away. Its selection is also unstable when the signals are correlated, which they usually are. Ridge keeps all of them with small weights and averages the noise. If the comparison shows that a sparse model predicts as well, I would take it for simplicity.

> [!question]- Where does an L1 penalty appear in portfolio construction?
> In three places. First, linear trading costs are an L1 penalty on the trades. The solution has a no-trade band: I do not trade small gaps, and I trade large gaps only down to the edge of the band. Second, a limit on gross exposure is an L1 budget on the weights. It acts like shrinkage and stabilises optimised portfolios. Third, "hold at most $k$ names" is hard to optimise directly. An L1 penalty on the weights is the usual convex stand-in, and it gives portfolios with few positions.

## Flashcards
#flashcards/machine-learning

What does the lasso minimise?::Half the sum of squared errors plus $\lambda$ times the sum of the absolute values of the coefficients.

What is the key difference between the lasso and ridge?::The lasso sets some coefficients to exactly zero (it selects predictors). Ridge only shrinks them.

Soft-thresholding formula::$S(z, \lambda) = \text{sign}(z)\max(|z| - \lambda, 0)$: move $z$ toward zero by $\lambda$ and stop at zero.

Lasso solution for one predictor::$S(\sum x_i y_i, \lambda)/\sum x_i^2$.

Why does L1 give exact zeros and L2 not?
?
The marginal cost of the first step from zero is $\lambda$ under L1 and almost zero under L2. So under L1 a weak predictor is not worth entering. In the picture: the L1 budget is a diamond with corners on the axes.

Condition at the lasso solution::Predictors in the model have $|\mathbf{x}_j^\top\mathbf{r}| = \lambda$. Predictors with a zero coefficient have $|\mathbf{x}_j^\top\mathbf{r}| \le \lambda$.

How is the lasso computed?::Coordinate descent: update one coefficient at a time by soft-thresholding its co-movement with the partial residual.

What does the lasso do with two highly correlated predictors?::It tends to keep one and drop the other, and the choice is unstable. Ridge and the elastic net share the weight.

What is the elastic net?::Least squares with both penalties: $\lambda[\alpha\sum|\beta_j| + \frac{1-\alpha}{2}\sum\beta_j^2]$. It gives zeros and makes correlated predictors enter together (grouping effect).

Name three weak points of the lasso.
?
Unstable selection with correlated predictors. Bias: kept coefficients are too small by about $\lambda$. Poor prediction when there are many weak signals.

Why are OLS p-values wrong after lasso selection?::The same data chose the predictors for their large sample co-movement, so the t-statistics are biased upward.

Bayesian reading of the lasso::The most probable coefficients under a Laplace (double-exponential) prior, which has a sharp peak at zero.

## Related
- [[Ridge Regression]]: the squared penalty, and the method to compare with.
- [[OLS Regression]]: the unpenalised method.
- [[Bias-Variance Tradeoff]] and [[Overfitting and Generalization]]: why penalties help.
- [[Cross-Validation]] and [[Purged and Embargoed Cross-Validation]]: choosing the penalty.
- [[Regularization as Constrained Optimization]]: the diamond and the circle.
- [[Convex Sets and Functions]]: why the lasso is still an easy problem, and what a subgradient is.
- [[Gradient Descent and Variants]]: coordinate and proximal methods next to plain gradient descent.
- [[Multicollinearity]]: the source of unstable selection.
- [[Multiple Testing Corrections]]: selection as a multiple-testing problem.
- [[Logistic Regression]]: the same penalties for yes/no outcomes.
- [[Feature Engineering for Financial Data]] and [[Low Signal-to-Noise Learning]]: where selection is used and where it fails.
- [[Transaction-Cost-Aware Optimization]] and [[Quadratic Programming]]: L1 penalties in portfolio construction.

## Sources
- [[The Elements of Statistical Learning]]: Chapter 3 covers the lasso, its comparison with ridge and subset selection, and the elastic net.
- [[An Introduction to Statistical Learning (Python Edition)]]: Chapter 6 gives a gentler treatment.
- [[Empirical Asset Pricing via Machine Learning]]: Gu, Kelly and Xiu (2020). The elastic net as a benchmark for return prediction.
- R. Tibshirani, "Regression Shrinkage and Selection via the Lasso", *Journal of the Royal Statistical Society B* (1996): the original paper.
- H. Zou and T. Hastie, "Regularization and Variable Selection via the Elastic Net", *Journal of the Royal Statistical Society B* (2005).
- J. Friedman, T. Hastie and R. Tibshirani, "Regularization Paths for Generalized Linear Models via Coordinate Descent", *Journal of Statistical Software* (2010).
- D. Giannone, M. Lenza and G. Primiceri, "Economic Predictions with Big Data: The Illusion of Sparsity", *Econometrica* (2021): dense models often predict as well as sparse ones.
- G. Feng, S. Giglio and D. Xiu, "Taming the Factor Zoo: A Test of New Factors", *Journal of Finance* (2020): lasso-type selection applied to return factors.

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
