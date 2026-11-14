---
type: topic
subject: machine-learning
phase: 3
order: 8
sprint: 5
sprint_order: 59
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
prerequisites: ["[[OLS Regression]]", "[[Bias-Variance Tradeoff]]", "[[Multicollinearity]]", "[[Cross-Validation]]"]
aliases: ["L2 Regularization", "Ridge", "L2 Penalty", "Tikhonov Regularization", "Weight Decay", "Shrinkage Regression"]
---
# Ridge Regression

> [!summary] TL;DR
> **Ridge regression** is ordinary least squares with one extra rule: large coefficients cost something. It minimises the squared errors plus $\lambda$ times the sum of the squared coefficients. The result is $\hat\beta = (X^\top X + \lambda I)^{-1} X^\top y$. Every coefficient is pulled toward zero. The pull is strongest where the data say the least: small samples, and directions in which the predictors hardly vary. This adds a little bias and removes a lot of variance. So ridge predicts better than OLS when there are many predictors, correlated predictors or a weak signal. All three are normal in finance. You choose $\lambda$ with cross-validation.

## Intuition

**The big idea.** Ordinary regression believes the data completely. With little data or noisy data, it gives coefficients that are too large and that change from sample to sample. Ridge regression is cautious. It pulls every coefficient toward zero, and it pulls hardest on the coefficients that the data support the least.

**Why it matters.** A model is useful only if it predicts new data. Coefficients that fit the noise of one sample predict badly. In finance the signal is weak and the predictors are many and correlated. There, plain regression can predict worse than "always predict zero". Ridge is the simplest repair, and it is the default starting point.

**A real-life analogy.** A new restaurant has two reviews, both five stars. An old restaurant has 800 reviews with an average of 4.7. Which one is better? Most people do not trust the perfect score. They pull it toward the typical rating, because two reviews are mostly luck. They leave the 4.7 almost alone. Ridge does the same with regression coefficients. An estimate that rests on little information moves a lot toward zero. An estimate that rests on much information hardly moves.

## Simple Example

You test a signal. Does today's signal predict tomorrow's return? With one predictor and no intercept, the usual regression slope is

> slope = (sum of signal × return) ÷ (sum of signal squared).

Ridge changes one thing. It adds a fixed number, the penalty, to the bottom of the fraction.

> ridge slope = (sum of signal × return) ÷ (sum of signal squared + penalty).

Take a penalty of 4. Now compare two tests of the same signal.

**Test 1: only 4 days.** The signal is +1 or −1 each day, so the sum of signal squared is 4. The sum of signal × return is 2.
- Usual slope: $2 / 4 = 0.50$.
- Ridge slope: $2 / (4 + 4) = 0.25$. The slope is cut in half.

**Test 2: 400 days.** The sum of signal squared is 400. The sum of signal × return is 200.
- Usual slope: $200 / 400 = 0.50$.
- Ridge slope: $200 / (400 + 4) = 0.495$. Almost nothing changes.

Both tests gave the same usual slope of 0.50. Ridge trusts the 400-day result and doubts the 4-day result. This is the restaurant logic in numbers. The penalty acts like 4 extra days of data on which the signal did nothing.

## Building Blocks

Six simple ideas are enough.

**1. Regression and coefficients.** A regression predicts an outcome as a weighted sum of predictors. The weights are the **coefficients**. **Ordinary least squares** (OLS) picks the coefficients that make the sum of squared prediction errors as small as possible. Example: return = 0.5 × signal. See [[OLS Regression]].

**2. Overfitting.** A model **overfits** when it fits the noise of its own sample. It then looks good on old data and does badly on new data. Example: with 40 predictors and 60 observations, OLS always finds some pattern, even in pure noise. See [[Overfitting and Generalization]].

**3. Bias and variance.** An estimate is wrong for two reasons. **Bias** is a systematic miss: on average it is off target. **Variance** is instability: it changes a lot from sample to sample. Example: a clock that is always 2 minutes late has bias. A clock that jumps around the right time has variance. See [[Bias-Variance Tradeoff]].

**4. Correlated predictors.** When two predictors move together, the data cannot tell which one deserves the credit. This is **multicollinearity**. Example: last month's return and last 3 weeks' return are almost the same number. See [[Multicollinearity]].

**5. A penalty.** A **penalty** is a cost that you add to the thing you minimise. It discourages solutions that you do not want. Example: "squared errors plus 4 × slope squared". A big slope must now earn its place.

**6. Testing on data you did not use.** To judge a model honestly, fit it on one part of the data and test it on another part. **Cross-validation** repeats this with different parts. Example: fit on four fifths, test on the last fifth, rotate five times. See [[Cross-Validation]].

## How It Works

### The problem: OLS is too sure of itself
OLS has no notion of "this coefficient is implausibly large". It reports whatever fits the sample best. Three situations make that dangerous.
- **Many predictors, few observations.** There is a lot of room to fit noise.
- **Correlated predictors.** The data fix the combined effect well, but not the split between the predictors. OLS often gives a large positive coefficient to one and a large negative coefficient to the other.
- **A weak signal.** If the true effects are tiny, most of what OLS finds is noise.

The figure shows the second case. Two predictors are near-copies of each other, and both truly have a coefficient of 1. The experiment is repeated 400 times with new noise.

![[Attachments/Ridge Regression/twin-predictors.svg]]
*What to notice: the blue OLS estimates lie on a long diagonal streak. The sum of the two coefficients is always close to 2. But the split is wild: (4, −2) in one sample and (−2, 4) in the next. The orange ridge estimates stay in a small cloud near the truth. They sit slightly inside it, toward zero. That small shift is the bias.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> rng = np.random.default_rng(5)
> n, rho, lam, trials = 50, 0.95, 10.0, 400            # sample size, correlation of the two predictors, penalty
> true_beta = np.array([1.0, 1.0])
> ols, ridge = [], []
> for _ in range(trials):
>     z = rng.normal(size=(n, 2))
>     x1 = z[:, 0]
>     x2 = rho * z[:, 0] + np.sqrt(1 - rho ** 2) * z[:, 1]          # x2 is almost a copy of x1
>     X = np.column_stack([x1, x2])
>     y = X @ true_beta + rng.normal(0, 3, n)                       # noisy outcome
>     ols.append(np.linalg.solve(X.T @ X, X.T @ y))
>     ridge.append(np.linalg.solve(X.T @ X + lam * np.eye(2), X.T @ y))
> ols, ridge = np.array(ols), np.array(ridge)
>
> fig, ax = plt.subplots(figsize=(6.6, 5.4))
> ax.scatter(ols[:, 0], ols[:, 1], s=14, color=BLUE, alpha=0.45, linewidths=0, label="OLS estimates (one dot per sample)")
> ax.scatter(ridge[:, 0], ridge[:, 1], s=14, color=ORANGE, alpha=0.55, linewidths=0, label="Ridge estimates, same samples")
> dots(ax, [1], [1], INK, size=9)
> ax.annotate("truth (1, 1)", xy=(1, 1), xytext=(2.6, 2.9), color=INK, fontsize=10.5,
>             arrowprops=dict(arrowstyle="-", color=INK2, lw=1, relpos=(0, 0), shrinkB=5))
> ax.axhline(0, color=AXIS, lw=1); ax.axvline(0, color=AXIS, lw=1)
> ax.set_xlim(-4.5, 6.5); ax.set_ylim(-4.5, 6.5); ax.set_aspect("equal")
> ax.set_xlabel("Estimated coefficient of predictor 1"); ax.set_ylabel("Estimated coefficient of predictor 2")
> ax.set_title("Two near-copies as predictors: OLS cannot split the credit")
> ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=1)
> save(fig, "Ridge Regression", "twin-predictors")
> ```

### The fix: make large coefficients cost something
Ridge changes the question. OLS asks: "which coefficients fit best?" Ridge asks: "which coefficients fit well *and* are not large?"

> minimise: (sum of squared errors) + λ × (sum of squared coefficients)

The number $\lambda$ (lambda) is the **penalty strength**. You choose it.
- $\lambda = 0$: no penalty. Ridge is OLS.
- A small $\lambda$: coefficients shrink a little.
- A very large $\lambda$: all coefficients go to zero. The model predicts the average.

Squaring matters. A coefficient of 4 costs 16 and a coefficient of 1 costs 1. So ridge dislikes one huge coefficient much more than several medium ones. For the two near-copies, the pair (4, −2) costs $16 + 4 = 20$. The pair (1, 1) costs 2 and fits almost as well. Ridge picks something close to (1, 1).

### Ridge shrinks most where the data say least
This is the key property. Ridge does not shrink everything by the same amount.

In the Simple Example, 4 days of data lost half of the slope. 400 days lost 1%. The same holds for *directions* in the data. Take the two near-copies again.
- **Their sum** varies a lot across the sample. The data measure its effect well. Ridge keeps it.
- **Their difference** hardly varies, because the two are almost equal. The data say almost nothing about its effect. Ridge removes most of it.

So ridge keeps what the data know and drops what they guess.

Move the sliders. The blue dot is OLS and the orange dot is ridge. Raise the correlation and watch OLS run away from the truth. Then raise the penalty and watch ridge come back along the blue path.

```dataviewjs
// Try it: two correlated predictors, true coefficients (1, 1), one fixed noisy sample of 4 points.
const dark = document.body.classList.contains("theme-dark");
const C = dark
  ? { ols: "#3987e5", ridge: "#d95926", ink: "#f0efec", ink2: "#c3c2b7", grid: "#2c2c2a",
      surface: "#1a1a19", ring: "rgba(255,255,255,0.10)" }
  : { ols: "#2a78d6", ridge: "#eb6834", ink: "#0b0b0b", ink2: "#52514e", grid: "#e1e0d9",
      surface: "#fcfcfb", ring: "rgba(11,11,11,0.10)" };
const root = dv.container.createDiv();
root.style.cssText = `position:relative;max-width:520px;padding:12px 14px;border-radius:8px;background:${C.surface};` +
  `border:1px solid ${C.ring};color:${C.ink};font:13px system-ui,-apple-system,"Segoe UI",sans-serif`;

const controls = root.createDiv();
controls.style.cssText = "display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:6px 18px";
const slider = (label, min, max, step, value) => {
  const wrap = controls.createEl("label");
  wrap.style.cssText = `display:flex;gap:6px;align-items:center;color:${C.ink2}`;
  wrap.createSpan({ text: label }).style.cssText = "flex:0 0 6em";
  const input = wrap.createEl("input", { type: "range" });
  Object.assign(input, { min, max, step, value });
  input.style.cssText = "flex:1;min-width:60px";
  const out = wrap.createSpan();
  out.style.cssText = `min-width:2.6em;text-align:right;color:${C.ink};font-variant-numeric:tabular-nums`;
  return { input, out };
};
const sRho = slider("Correlation", 0, 0.98, 0.02, 0.9);
const sLam = slider("Penalty λ", 0, 5, 0.1, 1);

const legend = root.createDiv();
legend.style.cssText = `display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 2px;color:${C.ink2};font-size:12px`;
[[C.ols, "OLS estimate", "dot"], [C.ridge, "ridge estimate", "dot"], [C.ink, "truth (1, 1)", "dot"], [C.ols, "path of ridge as λ grows", "line"],
  [C.ink2, "thin curves: equal fit (oval) and equal size (circle)", "line"]].forEach(([color, text, kind]) => {
  const s = legend.createSpan();
  s.innerHTML = `<svg width="18" height="12">` + (kind === "line" ? `<line x1="0" y1="6" x2="18" y2="6" stroke="${color}" stroke-width="2"/>`
    : `<circle cx="9" cy="6" r="5" fill="${color}"/>`) + `</svg> `;
  s.appendText(text);
});

const NS = "http://www.w3.org/2000/svg", W = 480, H = 440, pad = { l: 40, r: 10, t: 10, b: 38 }, LO = -5.5, HI = 7.5;
const sx = v => pad.l + (W - pad.l - pad.r) * (v - LO) / (HI - LO), sy = v => pad.t + (H - pad.t - pad.b) * (1 - (v - LO) / (HI - LO));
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
const clipId = "rrclip" + Math.random().toString(36).slice(2, 8);
mk("rect", { x: sx(LO), y: sy(HI), width: sx(HI) - sx(LO), height: sy(LO) - sy(HI) }, mk("clipPath", { id: clipId }, mk("defs", {})));
for (let v = -4; v <= 6; v += 2) {
  mk("line", { x1: sx(v), x2: sx(v), y1: sy(LO), y2: sy(HI), stroke: v === 0 ? C.ink2 : C.grid, "stroke-width": 1 });
  mk("line", { x1: sx(LO), x2: sx(HI), y1: sy(v), y2: sy(v), stroke: v === 0 ? C.ink2 : C.grid, "stroke-width": 1 });
  mk("text", { x: sx(v), y: sy(LO) + 15, "text-anchor": "middle", fill: C.ink2, "font-size": 11 }).textContent = v;
  mk("text", { x: sx(LO) - 6, y: sy(v) + 4, "text-anchor": "end", fill: C.ink2, "font-size": 11 }).textContent = v;
}
mk("text", { x: sx(1), y: H - 4, "text-anchor": "middle", fill: C.ink2, "font-size": 12 }).textContent = "coefficient 1  ·  vertical: coefficient 2";
const marks = mk("g", { "clip-path": `url(#${clipId})` });
const tip = root.createDiv();
tip.style.cssText = `position:absolute;pointer-events:none;display:none;padding:6px 8px;border-radius:6px;` +
  `background:${C.surface};border:1px solid ${C.ring};box-shadow:0 2px 8px rgba(0,0,0,.15);color:${C.ink};` +
  `font-size:12px;line-height:1.4;white-space:nowrap`;
const readout = root.createDiv();
readout.style.cssText = `margin-top:6px;color:${C.ink2};line-height:1.55`;

function draw() {
  const rho = Number(sRho.input.value), lam = Number(sLam.input.value);
  sRho.out.textContent = rho.toFixed(2); sLam.out.textContent = lam.toFixed(1);
  const del = 2 * Math.sqrt((1 - rho) / (1 + rho));           // size of the difference between the predictors
  const fit = l => [16 / (16 + 2 * l), 4 * del / (4 * del * del + 2 * l)];   // effect of the sum, effect of the difference
  const toB = ([a, b]) => [a + b, a - b];                     // back to the two coefficients
  const [aO, bO] = fit(0), [aR, bR] = fit(lam), ols = toB([aO, bO]), rdg = toB([aR, bR]);
  marks.replaceChildren();
  const poly = (pts, color, width) => mk("polyline", { points: pts.map(([x, y]) => `${sx(x)},${sy(y)}`).join(" "), fill: "none",
    stroke: color, "stroke-width": width, "stroke-linejoin": "round" }, marks);
  const ring = Math.hypot(rdg[0], rdg[1]), c = Math.sqrt(16 * (aR - aO) ** 2 + 4 * del * del * (bR - bO) ** 2), circle = [], oval = [], path = [];
  for (let i = 0; i <= 72; i++) {
    const t = 2 * Math.PI * i / 72;
    circle.push([ring * Math.cos(t), ring * Math.sin(t)]);
    oval.push(toB([aO + c / 4 * Math.cos(t), bO + c / (2 * del) * Math.sin(t)]));
  }
  for (let i = 0; i <= 80; i++) path.push(toB(fit(Math.pow(10, -3 + 6 * i / 80))));
  poly(circle, C.ink2, 1); poly(oval, C.ink2, 1); poly([ols, ...path], C.ols, 2);
  const point = ([x, y], color, name, r) => {
    mk("circle", { cx: sx(x), cy: sy(y), r, fill: color, stroke: C.surface, "stroke-width": 2 }, marks);
    const hit = mk("circle", { cx: sx(x), cy: sy(y), r: 13, fill: "transparent" }, marks);
    hit.addEventListener("mouseenter", () => {
      tip.innerHTML = `<b>${name}</b><br>coefficient 1 = ${x.toFixed(2)}<br>coefficient 2 = ${y.toFixed(2)}`;
      const box = svg.getBoundingClientRect(), rbox = root.getBoundingClientRect(), k = box.width / W;
      tip.style.left = `${box.left - rbox.left + Math.min(sx(x), W - 170) * k + 12}px`;
      tip.style.top = `${box.top - rbox.top + sy(y) * k - 12}px`;
      tip.style.display = "block";
    });
    hit.addEventListener("mouseleave", () => { tip.style.display = "none"; });
  };
  point([1, 1], C.ink, "Truth", 5); point(ols, C.ols, "OLS estimate", 6); point(rdg, C.ridge, "Ridge estimate", 7);

  readout.replaceChildren();
  const line = (text, strong) => {
    const d = readout.createDiv({ text });
    if (strong) d.style.cssText = `color:${C.ink};font-weight:600`;
  };
  const f2 = v => v.toFixed(2), keepS = 16 / (16 + 2 * lam), keepD = 4 * del * del / (4 * del * del + 2 * lam);
  line(`OLS (${f2(ols[0])}, ${f2(ols[1])}).  Ridge (${f2(rdg[0])}, ${f2(rdg[1])}).  Truth (1, 1).`, true);
  line(`Sum of the two coefficients: OLS ${f2(2 * aO)}, ridge ${f2(2 * aR)}. Ridge keeps ${(100 * keepS).toFixed(0)}% of it.`);
  line(`Difference of the two: OLS ${f2(2 * bO)}, ridge ${f2(2 * bR)}. Ridge keeps ${(100 * keepD).toFixed(0)}% of it.`);
  line(lam === 0 ? "With no penalty, ridge is the same as OLS."
    : rho < 0.3 ? "The predictors are almost unrelated. The data measure both directions well, so ridge shrinks them about equally."
    : "The data measure the sum well, so ridge keeps most of it. They say little about the difference, so ridge removes most of it.");
}
[sRho, sLam].forEach(s => s.input.addEventListener("input", draw));
draw();
```

The thin curves show a second way to read ridge. Among all coefficient pairs of the same size (the circle), ridge takes the one with the best fit. The best fit is where the oval of equal fit just touches the circle. See [[Regularization as Constrained Optimization]].

### The trade: a little bias for much less variance
Ridge estimates are biased. On average they are too small. In return they are far more stable. The total prediction error is bias squared plus variance. If the variance falls by more than the bias squared rises, you win.

![[Attachments/Ridge Regression/bias-variance.svg]]
*What to notice: on the left, near OLS, the error is all variance, and it is large. As the penalty grows, the variance falls fast and the bias rises slowly. The total error has a clear minimum. On the far right the model predicts zero. Even that beats OLS here: 0.8 against 2.1.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> rng = np.random.default_rng(2)
> n, p, noise_sd, trials = 60, 40, 1.0, 300            # few observations, many predictors, a weak signal
> beta = rng.normal(0, 0.15, p)                        # true coefficients: all small
> lams = np.logspace(-2, 3.5, 34)
> X_test = rng.normal(size=(2000, p)); f_test = X_test @ beta      # the true signal on new data
>
> preds = np.empty((trials, len(lams), len(f_test))); train_err = np.zeros(len(lams))
> for s in range(trials):
>     X = rng.normal(size=(n, p)); y = X @ beta + rng.normal(0, noise_sd, n)
>     for j, lam in enumerate(lams):
>         b = np.linalg.solve(X.T @ X + lam * np.eye(p), X.T @ y)
>         preds[s, j] = X_test @ b
>         train_err[j] += np.mean((y - X @ b) ** 2) / trials
> bias2 = ((preds.mean(axis=0) - f_test) ** 2).mean(axis=1)        # error of the average prediction
> var = preds.var(axis=0).mean(axis=1)                             # how much predictions change from sample to sample
> total = bias2 + var
> best = total.argmin()
>
> fig, ax = plt.subplots(figsize=(8.2, 4.4))
> ax.plot(lams, var, color=BLUE, label="Variance: the fit changes from sample to sample")
> ax.plot(lams, bias2, color=ORANGE, label="Bias squared: the fit is pulled away from the truth")
> ax.plot(lams, total, color=AQUA, lw=2.5)
> ax.text(lams[5], total[5] + 0.08, "total error on new data", color=INK, fontsize=10)
> dots(ax, [lams[best]], [total[best]], AQUA, size=10)
> ax.annotate(f"best penalty, about {lams[best]:.0f}", xy=(lams[best], total[best]), xytext=(lams[best] * 0.9, 0.95), color=INK, fontsize=10, ha="center",
>             arrowprops=dict(arrowstyle="-", color=INK2, lw=1, shrinkB=6))
> ax.set_xscale("log"); ax.set_ylim(0, 2.2); ax.set_xlim(lams[0], lams[-1])
> ax.set_xlabel("Penalty λ (log scale)   ←  close to OLS            close to 'predict zero'  →")
> ax.set_ylabel("Prediction error beyond the noise")
> ax.set_title("A little bias buys a large cut in variance")
> ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=1)
> save(fig, "Ridge Regression", "bias-variance")
> ```

The figure has 40 predictors, 60 observations and a weak signal. That is close to return prediction. In this setting plain OLS is worse than no model at all. Ridge at the best penalty cuts the error to about a fifth of the OLS error.

One result is worth remembering. If the true coefficients are not all zero and there is noise, then some penalty above zero always beats OLS on expected squared error. You do not know that penalty in advance. But OLS is never the best member of the ridge family.

### How to choose λ
You cannot choose $\lambda$ on the data that you fit, because the best fit is always at $\lambda = 0$. Use cross-validation.
1. Pick a grid of penalties on a log scale, such as 0.01, 0.1, 1, 10, 100, 1,000.
2. For each penalty, fit on one part of the data and measure the error on the other part. Rotate the parts.
3. Take the penalty with the lowest average error.

With financial data, the parts must respect time. Returns that overlap in time leak information from the test part into the fit. Use blocks of time with a gap between them. See [[Purged and Embargoed Cross-Validation]] and [[Hyperparameter Tuning]].

### Two rules before you fit
- **Standardise the predictors.** The penalty treats all coefficients alike. A predictor measured in dollars has a tiny coefficient, and the same predictor in millions of dollars has a huge one. So the units decide who gets penalised. Rescale every predictor to mean 0 and standard deviation 1 first.
- **Do not penalise the intercept.** The intercept only sets the level. In practice you centre the outcome and the predictors, and then fit with no intercept.

### Two more ways to see ridge
- **As a prior belief.** Suppose you believe, before you see data, that each coefficient is probably small. Ridge is the estimate that combines this belief with the data. A strong belief in small effects is a large $\lambda$. Noisy data also mean a large $\lambda$. In return prediction both apply, so the penalties are large. See [[Bayesian Inference Basics]].
- **As extra data.** Ridge gives the same answer as OLS on a larger data set. Add one fake observation per predictor, in which that predictor equals $\sqrt{\lambda}$, the others are 0 and the outcome is 0. Each fake observation says "this predictor did nothing". That is the "4 extra days" of the Simple Example.

### Ridge and lasso
The **lasso** penalises the sum of the absolute values of the coefficients, not the squares.
- **Ridge** keeps every predictor and shrinks all of them. Correlated predictors share the weight.
- **Lasso** sets some coefficients to exactly zero. It selects predictors. From a group of correlated predictors it tends to keep one and drop the rest.

Use ridge when you expect many small effects. Use lasso when you expect a few real effects among many useless predictors. The **elastic net** mixes the two. See [[Lasso and Elastic Net]].

### Two examples
- **Equity.** You combine 50 signals into one return forecast. Many of them are variants of each other, such as momentum over 3, 6 and 12 months. OLS gives large offsetting weights that do not survive out of sample. Ridge gives similar weights to similar signals. It also makes the forecasts smaller, which is honest when the predictive power is low ([[Signal Combination and Alpha Blending]], [[Low Signal-to-Noise Learning]]).
- **Prediction market.** You predict if a contract resolves YES from 20 features, and you have 150 resolved contracts. That is very little data, and contracts on one event are not independent. Use [[Logistic Regression]] with a ridge penalty. A useful variant shrinks toward the market and not toward zero. Start from the market price, and let the features explain only the difference. With a large penalty, the model then says "the market is right". *Research caveat: choose the penalty with folds made of whole events, or the test folds leak.*

> [!tip] Explain it back (about 30 seconds)
> "Ridge regression is least squares with a penalty on the size of the coefficients. I minimise the squared errors plus lambda times the sum of squared coefficients. The effect is that every coefficient shrinks toward zero. It shrinks most where the data are least informative. That means few observations, or directions where the predictors hardly vary, such as the difference between two correlated predictors. The estimates become biased but much more stable. Because prediction error is bias squared plus variance, a small bias for a large cut in variance is a good trade. That matters when I have many predictors, correlated predictors or a weak signal, which is the usual case in finance. I standardise the predictors first, I do not penalise the intercept, and I choose lambda by cross-validation that respects time. Unlike the lasso, ridge keeps all predictors and never sets a coefficient exactly to zero."

## Definition and Key Results

Notation: $y$ is the vector of $n$ outcomes. $X$ is the $n \times p$ matrix of standardised predictors. $\beta$ is the vector of $p$ coefficients.

**1. The problem.**
$$\hat\beta^{\text{ridge}} = \arg\min_{\beta} \; \sum_{i=1}^{n} \left(y_i - x_i^\top \beta\right)^2 + \lambda \sum_{j=1}^{p} \beta_j^2$$
- **$y_i$:** the outcome of observation $i$.
- **$x_i^\top\beta$:** the prediction for observation $i$.
- **$\sum_i (\cdot)^2$:** the sum of squared errors, as in OLS.
- **$\lambda$:** the penalty strength, zero or positive.
- **$\sum_j \beta_j^2$:** the sum of the squared coefficients.

In words: fit the data well, and pay for every bit of coefficient size.

**2. The solution.**
$$\hat\beta^{\text{ridge}} = \left(X^\top X + \lambda I\right)^{-1} X^\top y$$
- **$X^\top X$:** the matrix that holds how much each predictor varies and how the predictors move together.
- **$I$:** the identity matrix, with ones on the diagonal.
- **$X^\top y$:** how each predictor moves with the outcome.

In words: it is the OLS formula with $\lambda$ added to the diagonal of $X^\top X$.

For any $\lambda > 0$ the matrix $X^\top X + \lambda I$ has an inverse. So ridge has a unique answer even when OLS has none, for example with more predictors than observations.

**3. One predictor.**
$$\hat\beta^{\text{ridge}} = \frac{\sum_i x_i y_i}{\sum_i x_i^2 + \lambda} = \hat\beta^{\text{OLS}} \times \frac{\sum_i x_i^2}{\sum_i x_i^2 + \lambda}$$
- **$\sum_i x_i y_i$:** how the predictor moves with the outcome.
- **$\sum_i x_i^2$:** how much information the sample has about the slope.
- **The last fraction:** the **shrink factor**, between 0 and 1.

In words: the ridge slope is the OLS slope times a factor. The factor is close to 1 with much information and close to 0 with little.

**4. Many predictors: shrinking by direction.** Write the singular value decomposition $X = U D V^\top$, with singular values $d_1 \ge d_2 \ge \dots \ge d_p$. Then the fitted values are
$$X \hat\beta^{\text{ridge}} = \sum_{j=1}^{p} \mathbf{u}_j \, \frac{d_j^2}{d_j^2 + \lambda} \, \mathbf{u}_j^\top y$$
- **$\mathbf{u}_j$:** the $j$-th direction of variation in the data (a principal component, scaled to length 1).
- **$d_j^2$:** how much the predictors vary along direction $j$.
- **$\mathbf{u}_j^\top y$:** how much of the outcome lies along direction $j$.
- **$d_j^2/(d_j^2 + \lambda)$:** the shrink factor of direction $j$.

In words: split the data into independent directions. Ridge keeps most of the fit along directions with a lot of variation, and little along directions with hardly any.

OLS is the same sum with every factor equal to 1. See [[Singular Value Decomposition]] and [[Principal Component Analysis]].

**5. The effective number of parameters.**
$$\text{df}(\lambda) = \sum_{j=1}^{p} \frac{d_j^2}{d_j^2 + \lambda}$$
- **$\text{df}(\lambda)$:** the effective degrees of freedom of the ridge fit.

In words: add up the shrink factors. The total says how many "full" coefficients the model really uses.

At the extremes: $\lambda = 0$ gives $p$. A very large $\lambda$ gives 0.

**6. Bias and variance.**
$$E\big[\hat\beta^{\text{ridge}}\big] = \left(X^\top X + \lambda I\right)^{-1} X^\top X \,\beta \qquad\quad \text{Var}\big(\hat\beta^{\text{ridge}}\big) = \sigma^2 \left(X^\top X + \lambda I\right)^{-1} X^\top X \left(X^\top X + \lambda I\right)^{-1}$$
- **$\beta$:** the true coefficients.
- **$\sigma^2$:** the variance of the noise in the outcome.

In words: on average the ridge estimate is a shrunk version of the truth, so it is biased. Its variance is smaller than the OLS variance for every $\lambda > 0$.

**7. The Bayesian reading.**
$$\beta_j \sim N(0, \tau^2), \quad \text{noise} \sim N(0, \sigma^2) \qquad\Longrightarrow\qquad \lambda = \frac{\sigma^2}{\tau^2}$$
- **$\tau^2$:** the variance of your prior belief about each coefficient. A small value means "I expect small effects".
- **$\sigma^2$:** the noise variance.

In words: ridge is the best guess of a person who believes that coefficients are small. The penalty is the noise variance divided by the variance of that belief.

**8. The constraint form.**
$$\min_{\beta} \sum_{i=1}^{n} \left(y_i - x_i^\top\beta\right)^2 \quad \text{subject to} \quad \sum_{j=1}^{p} \beta_j^2 \le t$$
- **$t$:** the budget for the size of the coefficients.

In words: find the best fit among all coefficient vectors inside a ball of a given size.

Each $\lambda$ matches one budget $t$. A larger $\lambda$ is a smaller ball. The penalty $\lambda$ is the Lagrange multiplier of the constraint ([[Lagrange Multipliers]]).

> [!note]- Advanced: more forms and connections
> - **Existence of a better penalty.** Hoerl and Kennard (1970) show that some $\lambda > 0$ gives a lower mean squared error than OLS. The size of the best $\lambda$ depends on the unknown $\beta$ and $\sigma^2$.
> - **The dual form.** $\hat\beta = X^\top (X X^\top + \lambda I)^{-1} y$. It inverts an $n \times n$ matrix, which is cheaper when $p > n$. It is also the door to kernel ridge regression ([[Kernel Methods and SVM]]).
> - **Soft against hard.** Principal components regression keeps the top directions fully and drops the rest. Ridge is the smooth version: it scales every direction by $d_j^2/(d_j^2 + \lambda)$.
> - **Shrinking toward a target.** The penalty $\lambda \sum_j (\beta_j - \beta_{0j})^2$ shrinks toward a prior guess $\beta_0$ and not toward zero. The solution is $\beta_0 + (X^\top X + \lambda I)^{-1} X^\top (y - X\beta_0)$.
> - **The same idea elsewhere.** Stopping gradient descent early acts like a ridge penalty ([[Gradient Descent and Variants]]). In neural networks the penalty is called weight decay ([[Neural Network Fundamentals]]). The James-Stein estimator shrinks a vector of means in the same spirit ([[Shrinkage and the James-Stein Estimator]]).
> - **Portfolios.** Adding $\lambda I$ to a covariance matrix before inverting it is ridge for portfolio weights: $(\Sigma + \lambda I)^{-1}\mu$. It is the same as a penalty on the sum of squared weights ([[Covariance Estimation and Shrinkage]], [[Mean-Variance Optimization]]).
> - **Leave-one-out shortcut.** For ridge, the leave-one-out error has a closed form from one fit: the residual of observation $i$ divided by $1 - H_{ii}$, where $H = X(X^\top X + \lambda I)^{-1}X^\top$.
> - **Very many predictors.** Kelly, Malamud and Zhou (2024) argue that return-prediction models with far more parameters than observations can work well, if they are shrunk with ridge. The claim is debated.

## Derivation

**Why the solution has $\lambda$ on the diagonal.** At the minimum, a small change in any coefficient must not lower the total cost. The squared-error part pushes the coefficient toward the OLS value. The penalty part pushes it toward zero, with a force in proportion to the coefficient itself. Balancing the two forces gives the OLS equations with an extra $\lambda\beta$ term.

**Why adding $\lambda$ always gives an inverse.** The matrix $X^\top X$ can never make a vector "negative": its eigenvalues are zero or positive. A zero eigenvalue is what blocks the inverse. Adding $\lambda I$ raises every eigenvalue by $\lambda$. So all of them are positive, and the inverse exists ([[Positive Definite Matrices]]).

**Why weak directions are shrunk most.** In the direction of an eigenvector, OLS divides by the eigenvalue $d_j^2$, and ridge divides by $d_j^2 + \lambda$. If $d_j^2$ is large, adding $\lambda$ changes little. If $d_j^2$ is tiny, adding $\lambda$ changes almost everything.

> [!note]- Full derivation (the solution, the SVD form, the Bayesian form, the data-augmentation form)
> **The solution.** Write the cost as $J(\beta) = (y - X\beta)^\top (y - X\beta) + \lambda \beta^\top \beta$. Its gradient is
> $$\nabla J = -2 X^\top (y - X\beta) + 2\lambda\beta.$$
> Set it to zero: $X^\top X \beta + \lambda\beta = X^\top y$, so $(X^\top X + \lambda I)\beta = X^\top y$. The second derivative is $2(X^\top X + \lambda I)$, which is positive definite for $\lambda > 0$. So the solution is the unique minimum.
>
> **The SVD form.** With $X = U D V^\top$: $X^\top X = V D^2 V^\top$ and $X^\top X + \lambda I = V (D^2 + \lambda I) V^\top$, because $V V^\top = I$. Then
> $$\hat\beta = V (D^2 + \lambda I)^{-1} V^\top V D\, U^\top y = V (D^2 + \lambda I)^{-1} D\, U^\top y,$$
> $$X\hat\beta = U D\, (D^2 + \lambda I)^{-1} D\, U^\top y = \sum_j \mathbf{u}_j \frac{d_j^2}{d_j^2 + \lambda} \mathbf{u}_j^\top y.$$
> The trace of the matrix that maps $y$ to $X\hat\beta$ is $\sum_j d_j^2/(d_j^2 + \lambda)$. That is the effective number of parameters.
>
> **The Bayesian form.** With $y \mid \beta \sim N(X\beta, \sigma^2 I)$ and $\beta \sim N(0, \tau^2 I)$, the log of the posterior density is, up to a constant,
> $$-\frac{1}{2\sigma^2}(y - X\beta)^\top (y - X\beta) - \frac{1}{2\tau^2}\beta^\top\beta.$$
> Multiply by $-2\sigma^2$. Maximising the posterior is the same as minimising $(y - X\beta)^\top (y - X\beta) + \frac{\sigma^2}{\tau^2}\beta^\top\beta$. That is the ridge cost with $\lambda = \sigma^2/\tau^2$. The posterior is normal, so its mode is also its mean.
>
> **The data-augmentation form.** Stack $\sqrt{\lambda}\, I$ under $X$ and $p$ zeros under $y$. For the stacked data, $\tilde X^\top \tilde X = X^\top X + \lambda I$ and $\tilde X^\top \tilde y = X^\top y$. So OLS on the stacked data gives the ridge estimate.

## Worked Example

**Part 1: one predictor, with the formula.** $\sum x_i y_i = 2$ and $\sum x_i^2 = 4$. The OLS slope is 0.5.

| Penalty $\lambda$ | Shrink factor $4/(4 + \lambda)$ | Ridge slope |
|---|---|---|
| 0 | 1.00 | 0.50 |
| 1 | 0.80 | 0.40 |
| 4 | 0.50 | 0.25 |
| 36 | 0.10 | 0.05 |

**Part 2: two near-copies, by hand.** Four observations. Let $s$ be the sum of the two predictors and $d$ their difference.

| Observation | $s$ | $d$ | Outcome $y$ |
|---|---|---|---|
| 1 | 2 | 0.2 | 3.5 |
| 2 | −2 | 0.2 | −1.5 |
| 3 | 2 | −0.2 | 0.5 |
| 4 | −2 | −0.2 | −2.5 |

The truth is $y = s + \text{noise}$, so both predictors have a true coefficient of 1. The two columns $s$ and $d$ are unrelated in this sample, so you can fit them one at a time.
- Effect of the sum: $\sum s y / \sum s^2 = (7 + 3 + 1 + 5)/16 = 1.0$.
- Effect of the difference: $\sum d y / \sum d^2 = (0.7 - 0.3 - 0.1 + 0.5)/0.16 = 0.8/0.16 = 5.0$.
- OLS coefficients: sum effect plus and minus difference effect, so $1 + 5 = 6$ and $1 - 5 = -4$.

The noise happened to line up with the tiny difference. OLS divides by 0.16 and gets a huge number. Now ridge with $\lambda = 2$. In these coordinates the penalty adds $2\lambda = 4$ to each denominator.
- Effect of the sum: $16 / (16 + 4) = 0.80$.
- Effect of the difference: $0.8 / (0.16 + 4) = 0.19$.
- Ridge coefficients: $0.80 + 0.19 = 0.99$ and $0.80 - 0.19 = 0.61$.

OLS says $(6, -4)$. Ridge says $(0.99, 0.61)$. The truth is $(1, 1)$. Ridge kept 80% of the well-measured sum and 4% of the badly measured difference.

**Part 3: how large should λ be?** Use the Bayesian reading. For daily stock returns the noise is about 2% a day. Suppose a plausible coefficient is about 0.1% of return per unit of standardised signal. Then $\lambda = \sigma^2/\tau^2 = (2 / 0.1)^2 = 400$. A weak signal in loud noise calls for a large penalty.

**Part 4: the effective number of parameters.** Three directions have $d_j^2 = 100$, 10 and 1. With $\lambda = 10$ the shrink factors are $100/110 = 0.91$, $10/20 = 0.50$ and $1/11 = 0.09$. The sum is 1.5. The model has three coefficients, and it behaves like a model with one and a half.

**Part 5: why units matter.** A predictor is a company's size in dollars. Its coefficient is 0.000000002. The same predictor in billions of dollars has the coefficient 2. The fit is the same. But the ridge penalty is $4 \times 10^{-18}$ in the first case and 4 in the second. Standardising removes this arbitrary choice.

## Common Mistakes

The three most common mistakes come first.

- **Not standardising the predictors.** Then the units decide which coefficients are penalised. Always rescale to mean 0 and standard deviation 1, with the scale taken from the training data only.
- **Choosing λ on the training data, or with leaky folds.** The training error always prefers $\lambda = 0$. With time series, shuffled folds leak the future into the past. Use time blocks with a gap.
- **Expecting variable selection.** Ridge never sets a coefficient to exactly zero. If you need a short list of predictors, use the lasso.
- **Reading ridge coefficients as OLS coefficients.** They are biased toward zero on purpose. Standard errors and t-statistics from OLS do not apply.
- **Penalising the intercept.** That pulls the average prediction toward zero for no reason.
- **Using one λ forever.** The best penalty depends on the sample size and the noise. Choose it again when the data change.
- **Thinking that ridge fixes bad predictors.** It reduces variance. It does not create signal, and it does not correct a biased design such as look-ahead in the predictors.
- **Forgetting that forecasts shrink too.** Ridge forecasts are smaller than OLS forecasts. If a later step, such as a cost-aware optimiser, needs forecasts in true return units, check the scale.

## Python

```python
import numpy as np
from sklearn.linear_model import Ridge
from sklearn.model_selection import KFold

rng = np.random.default_rng(0)

def ridge(X, y, lam):
    """Closed form: (X'X + lam I)^-1 X'y. No intercept, so centre X and y first."""
    return np.linalg.solve(X.T @ X + lam * np.eye(X.shape[1]), X.T @ y)

# 1. One predictor: the same OLS slope, shrunk a lot with 4 points and hardly at all with 400
for n_points in (4, 400):
    sxx, sxy = float(n_points), 0.5 * n_points            # sum of x^2 and sum of x*y; the OLS slope is 0.5
    print(f"{n_points:>3} points: OLS slope {sxy / sxx:.3f}, ridge slope with penalty 4: {sxy / (sxx + 4):.3f}")

# 2. Many weak predictors, few observations: the typical case in return prediction
n, p = 60, 40
beta = rng.normal(0, 0.15, p)                             # true coefficients, all small
X = rng.normal(size=(n, p)); y = X @ beta + rng.normal(size=n)
X_new = rng.normal(size=(20_000, p)); y_new = X_new @ beta + rng.normal(size=20_000)
mse_new = lambda b: np.mean((y_new - X_new @ b) ** 2)

# Choose the penalty with 5-fold cross-validation on the 60 training points only
lams = np.logspace(-1, 3, 25)
cv = np.zeros(len(lams))
for train, test in KFold(5, shuffle=True, random_state=0).split(X):
    for j, lam in enumerate(lams):
        cv[j] += np.mean((y[test] - X[test] @ ridge(X[train], y[train], lam)) ** 2) / 5
lam_cv = lams[cv.argmin()]
print(f"penalty chosen by cross-validation: {lam_cv:.0f}")
print(f"error on new data: predict zero {np.mean(y_new ** 2):.2f}, OLS {mse_new(ridge(X, y, 0)):.2f}, ridge {mse_new(ridge(X, y, lam_cv)):.2f}")

# 3. The closed form agrees with scikit-learn
sk = Ridge(alpha=lam_cv, fit_intercept=False).fit(X, y)
assert np.allclose(sk.coef_, ridge(X, y, lam_cv))

# 4. The SVD view: each direction of the data is shrunk by d^2 / (d^2 + lam)
d = np.linalg.svd(X, compute_uv=False)
shrink = d ** 2 / (d ** 2 + lam_cv)
print(f"shrink factors: strongest direction {shrink[0]:.2f}, weakest direction {shrink[-1]:.2f}; "
      f"effective number of parameters {shrink.sum():.1f} of {p}")

# 5. More predictors than observations: OLS has no unique answer, ridge still works
X_wide = rng.normal(size=(30, 100)); y_wide = 3 * X_wide[:, 0] + rng.normal(size=30)   # only predictor 0 matters
print(f"rank of X'X with 100 predictors and 30 observations: {np.linalg.matrix_rank(X_wide.T @ X_wide)} (it has no inverse)")
print(f"ridge still gives {len(ridge(X_wide, y_wide, 10.0))} coefficients; the largest belongs to predictor "
      f"{np.abs(ridge(X_wide, y_wide, 10.0)).argmax()}")
```

Expected output:
```
  4 points: OLS slope 0.500, ridge slope with penalty 4: 0.250
400 points: OLS slope 0.500, ridge slope with penalty 4: 0.495
penalty chosen by cross-validation: 68
error on new data: predict zero 1.58, OLS 2.58, ridge 1.24
shrink factors: strongest direction 0.74, weakest direction 0.05; effective number of parameters 15.6 of 40
rank of X'X with 100 predictors and 30 observations: 30 (it has no inverse)
ridge still gives 100 coefficients; the largest belongs to predictor 0
```
What it shows:
- **Part 1.** The same OLS slope of 0.5 becomes 0.25 with 4 points and 0.495 with 400 points.
- **Part 2.** With 40 weak predictors and 60 observations, OLS has an error of 2.58 on new data. That is worse than predicting zero (1.58). Ridge with a cross-validated penalty reaches 1.24.
- **Part 3.** The closed form matches scikit-learn (the assert passes).
- **Part 4.** Ridge keeps 74% of the strongest direction and 5% of the weakest. The 40 coefficients act like about 16.
- **Part 5.** With 100 predictors and 30 observations, $X^\top X$ has rank 30 and no inverse. Ridge still gives an answer, and it finds the one predictor that matters.

## Why a Quant Cares

- **Return prediction has a weak signal.** With an R-squared well below 1%, most of an OLS fit is noise. Shrinkage is not optional ([[Low Signal-to-Noise Learning]]).
- **Signals are correlated.** Variants of momentum, value or sentiment are near-copies. Ridge shares the weight between them and avoids large offsetting bets ([[Signal Combination and Alpha Blending]]).
- **It is the base of machine learning in finance.** Penalised linear models are the benchmark that trees and neural networks must beat ([[Empirical Asset Pricing via Machine Learning]]).
- **The same idea protects portfolios.** Shrinking a covariance matrix toward the identity is ridge for portfolio weights ([[Covariance Estimation and Shrinkage]]).
- **It controls turnover.** Stable coefficients mean stable forecasts and less trading.
- **Cross-validation is where research goes wrong.** The choice of $\lambda$ is a small model-selection problem, with all the usual traps ([[Data Snooping and Backtest Overfitting]]).
- **Interviews.** Expect the closed form, "why is it always invertible?", ridge against lasso, the Bayesian reading and "how do you choose λ for time series?".

## Interview Questions

> [!question]- Explain ridge regression from the basics. Which problem does it solve?
> OLS picks the coefficients with the smallest squared errors on the sample. With many predictors, correlated predictors or a weak signal, those coefficients are large and unstable, and they predict new data badly. Ridge adds a penalty: lambda times the sum of squared coefficients. That pulls all coefficients toward zero, most strongly where the data are least informative. The estimates are a little biased and much less variable. Prediction error is bias squared plus variance, so the total error usually falls.

> [!question]- Derive the ridge solution. Why does it exist even when OLS fails?
> The cost is $(y - X\beta)^\top (y - X\beta) + \lambda\beta^\top\beta$. The gradient is $-2X^\top(y - X\beta) + 2\lambda\beta$. Setting it to zero gives $(X^\top X + \lambda I)\beta = X^\top y$, so $\hat\beta = (X^\top X + \lambda I)^{-1}X^\top y$. OLS fails when $X^\top X$ has a zero eigenvalue, for example with perfectly collinear predictors or with $p > n$. Adding $\lambda I$ adds $\lambda$ to every eigenvalue. All eigenvalues are then at least $\lambda > 0$, so the matrix has an inverse.

> [!question]- There is one predictor. What does ridge do to the slope? What happens as λ goes to 0 and to infinity?
> The ridge slope is $\sum x y / (\sum x^2 + \lambda)$. That is the OLS slope times $\sum x^2 / (\sum x^2 + \lambda)$. As $\lambda$ goes to 0, the factor goes to 1 and I get OLS. As $\lambda$ goes to infinity, the slope goes to 0 and the model predicts the mean. For a fixed $\lambda$, more data means a larger $\sum x^2$ and less shrinkage. So the penalty matters most in small samples.

> [!question]- Compare ridge and lasso. What does each do with two perfectly correlated predictors?
> Ridge penalises squared coefficients. It shrinks all of them and sets none to zero. Lasso penalises absolute values. It sets some coefficients to exactly zero, so it selects predictors. With two identical predictors, ridge splits the weight equally between them. Equal halves have the smallest sum of squares for a given total. Lasso has no unique answer there. Any split with the same total has the same penalty, and in practice it often keeps one and drops the other. I would use ridge for many small effects and lasso for a few real effects among many useless predictors.

> [!question]- Why must you standardise the predictors? Why is the intercept not penalised?
> The penalty adds up squared coefficients as if they were comparable. A coefficient's size depends on the units of its predictor. Without standardising, a predictor in small units gets a large coefficient and a heavy penalty for no real reason. After standardising, a coefficient means "effect of a one-standard-deviation move" for every predictor. The intercept only sets the average level of the prediction. A penalty on it would pull the average prediction toward zero, which has nothing to do with overfitting.

> [!question]- What is the Bayesian interpretation of ridge? What does λ mean?
> Ridge is the posterior mean of the coefficients under a normal prior centred at zero, with normal noise. The penalty is $\lambda = \sigma^2/\tau^2$: the noise variance divided by the prior variance of a coefficient. So $\lambda$ is large when the data are noisy or when I believe that the effects are small. Both hold in return prediction, which explains the large penalties there. The prior can also be centred on another value. Then ridge shrinks toward that value.

> [!question]- How do you choose λ for a model that predicts stock returns? What breaks if you use ordinary shuffled K-fold?
> I use cross-validation on a log-spaced grid of penalties. The folds must be blocks of time. With shuffled folds, test days sit between training days. Returns over overlapping windows and slowly moving predictors then leak information into the fit. The test error looks too good, and the chosen penalty is too small. So I split by time, leave a gap between training and test blocks, and prefer a walk-forward design. I also keep a final period that is never used for tuning.

> [!question]- What does ridge do in terms of principal components?
> It shrinks the fit along each principal direction of the predictors by the factor $d_j^2/(d_j^2 + \lambda)$. Directions with a large variance are kept almost fully. Directions with a small variance are almost removed. In those directions the predictors hardly move, so OLS divides by a tiny number and magnifies noise. Principal components regression makes the same choice with a hard cut: keep the top directions, drop the rest. Ridge is the smooth version of it.

## Flashcards
#flashcards/machine-learning

What does ridge regression minimise?::The sum of squared errors plus $\lambda$ times the sum of squared coefficients.

Closed-form ridge solution::$\hat\beta = (X^\top X + \lambda I)^{-1}X^\top y$.

Why does the ridge solution always exist for $\lambda > 0$?::Adding $\lambda I$ raises every eigenvalue of $X^\top X$ by $\lambda$, so all are positive and the matrix has an inverse.

Ridge slope with one predictor::$\sum xy/(\sum x^2 + \lambda)$: the OLS slope times the shrink factor $\sum x^2/(\sum x^2 + \lambda)$.

Which directions does ridge shrink most?::Directions in which the predictors vary little (small singular values). The shrink factor is $d_j^2/(d_j^2 + \lambda)$.

What trade does ridge make?::It accepts a small bias (coefficients too small on average) for a large cut in variance, which lowers prediction error.

Bayesian reading of ridge::The posterior mean under a normal prior $\beta_j \sim N(0, \tau^2)$ with noise variance $\sigma^2$. The penalty is $\lambda = \sigma^2/\tau^2$.

Ridge against lasso in one line each
?
Ridge: squared penalty, shrinks every coefficient, sets none to zero, shares weight among correlated predictors. Lasso: absolute-value penalty, sets some coefficients to exactly zero, selects predictors.

Two rules before you fit a ridge regression::Standardise the predictors (training-set scale). Do not penalise the intercept.

How do you choose $\lambda$?::By cross-validation on a log-spaced grid. For time series, use time blocks with a gap, not shuffled folds.

Effective degrees of freedom of ridge::$\sum_j d_j^2/(d_j^2 + \lambda)$: $p$ at $\lambda = 0$, falling to 0 as $\lambda$ grows.

Ridge as extra data::OLS on the data plus one fake observation per predictor (value $\sqrt{\lambda}$, outcome 0) gives the ridge estimate.

## Related
- [[OLS Regression]]: the method that ridge modifies.
- [[Bias-Variance Tradeoff]]: the reason why a biased estimate can predict better.
- [[Multicollinearity]]: the problem of correlated predictors.
- [[Lasso and Elastic Net]]: the absolute-value penalty and the mix of both.
- [[Cross-Validation]] and [[Purged and Embargoed Cross-Validation]]: how to choose the penalty honestly.
- [[Overfitting and Generalization]]: what the penalty protects against.
- [[Regularization as Constrained Optimization]]: the circle-and-oval picture.
- [[Shrinkage and the James-Stein Estimator]]: shrinkage as a general idea.
- [[Bayesian Inference Basics]]: priors and posteriors.
- [[Singular Value Decomposition]] and [[Principal Component Analysis]]: the directions that ridge shrinks.
- [[Logistic Regression]]: the same penalty for yes/no outcomes.
- [[Covariance Estimation and Shrinkage]]: the same idea for covariance matrices.
- [[Low Signal-to-Noise Learning]]: why finance needs heavy shrinkage.

## Sources
- [[The Elements of Statistical Learning]]: Chapter 3 covers ridge regression, the SVD view and the comparison with the lasso.
- [[An Introduction to Statistical Learning (Python Edition)]]: Chapter 6 gives a gentler treatment with worked examples.
- [[Empirical Asset Pricing via Machine Learning]]: Gu, Kelly and Xiu (2020). Penalised linear models as benchmarks for return prediction.
- A. Hoerl and R. Kennard, "Ridge Regression: Biased Estimation for Nonorthogonal Problems", *Technometrics* (1970): the original paper.
- B. Kelly, S. Malamud and K. Zhou, "The Virtue of Complexity in Return Prediction", *Journal of Finance* (2024): ridge with very many predictors.

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
