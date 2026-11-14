---
type: topic
subject: portfolio-risk
phase: 4
order: 7
sprint: 8
sprint_order: 92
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
prerequisites: ["[[Expectation and Variance]]", "[[Covariance and Correlation]]", "[[Lagrange Multipliers]]", "[[Quadratic Programming]]"]
aliases: ["Markowitz", "MVO", "Mean-Variance", "Markowitz Portfolio", "Modern Portfolio Theory"]
---
# Mean-Variance Optimization

> [!summary] TL;DR
> **Mean-variance optimisation** (MVO) picks portfolio weights that give the best trade-off between expected return and risk. Risk is measured by variance. The key insight is **diversification**: assets that do not move together cancel part of each other's risk. With no constraints the best weights are $\Sigma^{-1}\mu/\gamma$: expected returns, adjusted by the inverse covariance matrix and scaled by risk aversion. The method is exact for the inputs that you give it. Its weak point is the inputs. Expected returns are estimated with large errors, and the optimiser magnifies them. In practice people shrink the inputs, add constraints and use a factor risk model.

## Intuition

**The big idea.** You want a high return and a low risk. A single asset forces you to accept its risk. A mix of assets that do not move together has less risk than its parts. Mean-variance optimisation finds the mix with the most expected return for each level of risk.

**Why it matters.** This is the standard language of portfolio construction. The Sharpe ratio, risk models and every portfolio optimiser grow from it. In an interview you must be able to set up the problem, solve the simple cases and say what goes wrong.

**A real-life analogy.** A beach stall can sell ice cream or umbrellas. Ice cream earns well on sunny days and nothing on rainy days. Umbrellas do the opposite. Each product alone is a gamble on the weather. A stall that sells both has a steadier income. How much of each should it stock? That depends on two things: what each product earns on average, and how much a bad day hurts the owner. Mean-variance optimisation answers exactly this question for assets.

## Simple Example

You can split your money between two funds. Assume that the two funds move independently of each other.

| Fund | Expected return | Risk (typical yearly swing) |
|---|---|---|
| Stock fund | 8% | 20% |
| Bond fund | 4% | 10% |

**The return of a mix** is the weighted average. A 50/50 mix expects $0.5 \times 8 + 0.5 \times 4 = 6\%$.

**The risk of a mix** is less than the weighted average. For independent funds, square each "weight × risk", add the squares, and take the square root.
- 50/50: $\sqrt{(0.5 \times 20)^2 + (0.5 \times 10)^2} = \sqrt{100 + 25} = 11.2\%$. The weighted average of the two risks is 15%.
- 20/80: $\sqrt{(0.2 \times 20)^2 + (0.8 \times 10)^2} = \sqrt{16 + 64} = 8.9\%$.

Look at the 20/80 mix. It expects 4.8% with a risk of 8.9%. The bond fund alone expects 4% with a risk of 10%. The mix has more return *and* less risk. That is diversification.

**Which mix is best?** It depends on how much you dislike risk. Give each mix a score: expected return minus 2 times the risk squared, with all numbers as decimals.

| Mix (stocks / bonds) | Expected return | Risk | Score |
|---|---|---|---|
| 100 / 0 | 8.0% | 20.0% | $0.080 - 2 \times 0.0400 = 0.000$ |
| 50 / 50 | 6.0% | 11.2% | $0.060 - 2 \times 0.0125 = 0.035$ |
| **40 / 60** | **5.6%** | **10.0%** | $0.056 - 2 \times 0.0100 = \mathbf{0.036}$ |
| 20 / 80 | 4.8% | 8.9% | $0.048 - 2 \times 0.0080 = 0.032$ |
| 0 / 100 | 4.0% | 10.0% | $0.040 - 2 \times 0.0100 = 0.020$ |

The 40/60 mix wins. It has the same risk as the bond fund alone, with a return of 5.6% in place of 4%. A person who dislikes risk more uses a larger penalty than 2. That person ends up closer to 20/80.

## Building Blocks

Six simple ideas are enough.

**1. Expected return.** The **expected return** is the average return over many possible futures. Example: a fund that gains 20% in half of the cases and loses 4% in the other half expects $0.5 \times 20 - 0.5 \times 4 = 8\%$. See [[Expectation and Variance]].

**2. Variance and volatility.** The **variance** measures how far returns spread around their average. The **volatility** is its square root, and it has the same units as the return. Example: a volatility of 20% a year means that a swing of 20% is typical.

**3. Covariance and correlation.** The **correlation** says how much two assets move together, from −1 to +1. The **covariance** is the correlation times the two volatilities. Example: two funds with volatilities of 20% and 10% and a correlation of 0.3 have a covariance of $0.3 \times 0.20 \times 0.10 = 0.006$. See [[Covariance and Correlation]].

**4. Portfolio weights.** A **weight** is the share of your money in one asset. The return of a portfolio is the weighted average of the asset returns. Example: 40% in a fund that returns 10% and 60% in a fund that returns 0% gives 4%.

**5. Compact notation.** With many assets we write lists as vectors. $\mathbf{w}$ holds the weights, $\boldsymbol{\mu}$ the expected returns, and the matrix $\Sigma$ holds all variances and covariances. Then $\mathbf{w}^\top\boldsymbol{\mu}$ means "multiply each weight by its expected return and add up". $\mathbf{w}^\top\Sigma\,\mathbf{w}$ is the portfolio variance. See [[Vectors and Matrix Operations]] and [[Covariance Matrix Properties]].

**6. Optimisation with a trade-off.** To choose the best option, you write one score that rewards what you like and penalises what you dislike. Then you find the choice with the highest score. Example: the score in the Simple Example. See [[Lagrange Multipliers]] and [[Quadratic Programming]].

## How It Works

### Every portfolio is two numbers
Mean-variance analysis describes a portfolio by two numbers only: its expected return and its variance. It ignores everything else about the returns. This is a strong simplification. It makes the problem easy to solve, and it is also one of its limits.

### Why mixing helps
The risk of a mix depends on how the assets move together.
- **Correlation +1.** The assets move in step. The risk of the mix is the weighted average of the risks. Mixing does not help.
- **Correlation below +1.** Some moves cancel. The risk of the mix is *below* the weighted average. This is **diversification**.
- **Correlation −1.** The assets move exactly against each other. One special mix has no risk at all.

The return of the mix is always the plain weighted average. So diversification lowers risk and costs no return. That is why people call it the only free lunch in finance.

Move the sliders. The first one bends the curve of all mixes. The second one moves the best mix along the curve.

```dataviewjs
// Try it: a stock fund (8% return, 20% risk) and a bond fund (4% return, 10% risk).
const dark = document.body.classList.contains("theme-dark");
const C = dark
  ? { curve: "#3987e5", best: "#d95926", ink: "#f0efec", ink2: "#c3c2b7", grid: "#2c2c2a",
      surface: "#1a1a19", ring: "rgba(255,255,255,0.10)" }
  : { curve: "#2a78d6", best: "#eb6834", ink: "#0b0b0b", ink2: "#52514e", grid: "#e1e0d9",
      surface: "#fcfcfb", ring: "rgba(11,11,11,0.10)" };
const root = dv.container.createDiv();
root.style.cssText = `position:relative;max-width:580px;padding:12px 14px;border-radius:8px;background:${C.surface};` +
  `border:1px solid ${C.ring};color:${C.ink};font:13px system-ui,-apple-system,"Segoe UI",sans-serif`;

const controls = root.createDiv();
controls.style.cssText = "display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:6px 18px";
const slider = (label, min, max, step, value, fmt) => {
  const wrap = controls.createEl("label");
  wrap.style.cssText = `display:flex;gap:6px;align-items:center;color:${C.ink2}`;
  wrap.createSpan({ text: label }).style.cssText = "flex:0 0 7em";
  const input = wrap.createEl("input", { type: "range" });
  Object.assign(input, { min, max, step, value });
  input.style.cssText = "flex:1;min-width:60px";
  const out = wrap.createSpan();
  out.style.cssText = `min-width:2.8em;text-align:right;color:${C.ink};font-variant-numeric:tabular-nums`;
  return { input, out, fmt };
};
const sRho = slider("Correlation", -0.9, 0.9, 0.05, 0.3, v => v.toFixed(2));
const sGam = slider("Risk aversion", 1, 20, 0.5, 4, v => v.toFixed(1));

const legend = root.createDiv();
legend.style.cssText = `display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 2px;color:${C.ink2};font-size:12px`;
[[C.curve, "all mixes of the two funds", "line"], [C.curve, "minimum-variance mix", "dot"], [C.best, "best mix for your risk aversion", "dot"]].forEach(([color, text, kind]) => {
  const s = legend.createSpan();
  s.innerHTML = `<svg width="20" height="12">` + (kind === "line" ? `<line x1="0" y1="6" x2="20" y2="6" stroke="${color}" stroke-width="2"/>`
    : `<circle cx="10" cy="6" r="5" fill="${color}"/>`) + `</svg> `;
  s.appendText(text);
});

const MU = [0.08, 0.04], VOL = [0.20, 0.10];
const NS = "http://www.w3.org/2000/svg", W = 540, H = 290, pad = { l: 44, r: 12, t: 10, b: 40 }, XMAX = 25, Y0 = 2, Y1 = 10;
const sx = v => pad.l + (W - pad.l - pad.r) * v / XMAX, sy = v => pad.t + (H - pad.t - pad.b) * (1 - (v - Y0) / (Y1 - Y0));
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
const clipId = "mvclip" + Math.random().toString(36).slice(2, 8);
mk("rect", { x: sx(0), y: sy(Y1), width: sx(XMAX) - sx(0), height: sy(Y0) - sy(Y1) }, mk("clipPath", { id: clipId }, mk("defs", {})));
for (let v = 0; v <= XMAX; v += 5) {
  mk("line", { x1: sx(v), x2: sx(v), y1: sy(Y0), y2: sy(Y1), stroke: C.grid, "stroke-width": 1 });
  mk("text", { x: sx(v), y: sy(Y0) + 16, "text-anchor": "middle", fill: C.ink2, "font-size": 11 }).textContent = `${v}%`;
}
for (let v = Y0; v <= Y1; v += 2) {
  mk("line", { x1: sx(0), x2: sx(XMAX), y1: sy(v), y2: sy(v), stroke: C.grid, "stroke-width": 1 });
  mk("text", { x: sx(0) - 6, y: sy(v) + 4, "text-anchor": "end", fill: C.ink2, "font-size": 11 }).textContent = `${v}%`;
}
mk("text", { x: sx(XMAX / 2), y: H - 4, "text-anchor": "middle", fill: C.ink2, "font-size": 12 }).textContent = "Risk (volatility)  ·  vertical: expected return";
const marks = mk("g", { "clip-path": `url(#${clipId})` });
const tip = root.createDiv();
tip.style.cssText = `position:absolute;pointer-events:none;display:none;padding:6px 8px;border-radius:6px;` +
  `background:${C.surface};border:1px solid ${C.ring};box-shadow:0 2px 8px rgba(0,0,0,.15);color:${C.ink};` +
  `font-size:12px;line-height:1.4;white-space:nowrap`;
const readout = root.createDiv();
readout.style.cssText = `margin-top:6px;color:${C.ink2};line-height:1.55`;

function draw() {
  const rho = Number(sRho.input.value), gam = Number(sGam.input.value);
  sRho.out.textContent = sRho.fmt(rho); sGam.out.textContent = sGam.fmt(gam);
  const cov = rho * VOL[0] * VOL[1], d = VOL[0] ** 2 + VOL[1] ** 2 - 2 * cov;
  const at = w => [100 * Math.sqrt(w * w * VOL[0] ** 2 + (1 - w) ** 2 * VOL[1] ** 2 + 2 * w * (1 - w) * cov), 100 * (w * MU[0] + (1 - w) * MU[1])];
  const wMin = (VOL[1] ** 2 - cov) / d, wBest = wMin + (MU[0] - MU[1]) / (gam * d);
  marks.replaceChildren();
  const path = (a, b, width, opacity) => {
    const pts = [];
    for (let i = 0; i <= 60; i++) { const [x, y] = at(a + (b - a) * i / 60); pts.push(`${sx(x)},${sy(y)}`); }
    mk("polyline", { points: pts.join(" "), fill: "none", stroke: C.curve, "stroke-width": width, opacity, "stroke-linejoin": "round" }, marks);
  };
  path(-0.5, 1.6, 1.5, 0.45); path(0, 1, 2.5, 1);
  const point = (w, color, name, r) => {
    const [x, y] = at(w);
    mk("circle", { cx: sx(x), cy: sy(y), r, fill: color, stroke: C.surface, "stroke-width": 2 }, marks);
    const hit = mk("circle", { cx: sx(x), cy: sy(y), r: 13, fill: "transparent" }, marks);
    hit.addEventListener("mouseenter", () => {
      tip.innerHTML = `<b>${name}</b><br>${(100 * w).toFixed(0)}% stocks, ${(100 - 100 * w).toFixed(0)}% bonds<br>return ${y.toFixed(1)}%, risk ${x.toFixed(1)}%`;
      const box = svg.getBoundingClientRect(), rbox = root.getBoundingClientRect(), k = box.width / W;
      tip.style.left = `${box.left - rbox.left + Math.min(sx(x), W - 190) * k + 12}px`;
      tip.style.top = `${box.top - rbox.top + sy(y) * k - 12}px`;
      tip.style.display = "block";
    });
    hit.addEventListener("mouseleave", () => { tip.style.display = "none"; });
    return [x, y];
  };
  point(1, C.ink, "Stock fund alone", 5); point(0, C.ink, "Bond fund alone", 5);
  mk("text", { x: sx(20) + 8, y: sy(8) + 4, fill: C.ink, "font-size": 12 }, marks).textContent = "stocks";
  mk("text", { x: sx(10) + 8, y: sy(4) + 14, fill: C.ink, "font-size": 12 }, marks).textContent = "bonds";
  const [xm] = point(wMin, C.curve, "Minimum-variance mix", 6);
  const [xb, yb] = point(wBest, C.best, "Best mix for your risk aversion", 7);

  readout.replaceChildren();
  const line = (text, strong) => {
    const dv2 = readout.createDiv({ text });
    if (strong) dv2.style.cssText = `color:${C.ink};font-weight:600`;
  };
  const pc = v => `${(100 * v).toFixed(0)}%`;
  line(`Best mix: ${pc(wBest)} stocks, ${pc(1 - wBest)} bonds. Expected return ${yb.toFixed(1)}%, risk ${xb.toFixed(1)}%.`, true);
  line(`Minimum-variance mix: ${pc(wMin)} stocks, risk ${xm.toFixed(1)}%. The bond fund alone has a risk of 10.0%.`);
  line(`Best mix = minimum-variance mix + a tilt of ${(100 * (wBest - wMin)).toFixed(0)} points toward stocks. More risk aversion means a smaller tilt.`);
  line(xb > XMAX || yb > Y1 ? "The best mix is off the chart: with so little risk aversion you borrow to buy more stocks."
    : wBest > 1 ? "The best mix holds more than 100% stocks. You short the bond fund to pay for them."
    : wMin < 0 ? "At this correlation, any positive amount of stocks adds risk. The lowest-risk mix is short stocks."
    : "The curve bends to the left, so some mixes have less risk than the bond fund alone.");
}
[sRho, sGam].forEach(s => s.input.addEventListener("input", draw));
draw();
```

### The efficient frontier
With many assets, every possible mix is a point in the risk-return picture.

![[Attachments/Mean-Variance Optimization/efficient-frontier.svg]]
*What to notice: each blue dot is a random mix of four assets. No dot lies above the orange line. A mix below the line is a waste: another mix has the same risk and more return. Three of the four single assets (black dots) lie below the line. Only the asset with the highest return is on it.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
> from scipy.optimize import minimize
>
> mu = np.array([0.04, 0.06, 0.08, 0.10])              # expected returns of four assets
> vol = np.array([0.08, 0.14, 0.20, 0.28])             # their volatilities
> corr = np.full((4, 4), 0.25); np.fill_diagonal(corr, 1.0)
> Sigma = corr * np.outer(vol, vol)
> rf = 0.02                                            # return on cash
> risk = lambda w: np.sqrt(w @ Sigma @ w)
>
> rng = np.random.default_rng(8)
> W = rng.dirichlet(np.ones(4) * 0.8, size=4000)       # random long-only portfolios
> cloud_risk, cloud_ret = np.sqrt(np.einsum("ij,jk,ik->i", W, Sigma, W)), W @ mu
>
> def lowest_risk(target):                             # long-only portfolio with the least risk for a target return
>     cons = [{"type": "eq", "fun": lambda w: w.sum() - 1}, {"type": "eq", "fun": lambda w: w @ mu - target}]
>     return minimize(lambda w: w @ Sigma @ w, np.ones(4) / 4, bounds=[(0, 1)] * 4, constraints=cons).x
>
> targets = np.linspace(mu.min(), mu.max(), 60)
> front = np.array([lowest_risk(m) for m in targets])
> f_risk, f_ret = np.array([risk(w) for w in front]), front @ mu
> i_min = f_risk.argmin()                              # the minimum-variance portfolio
> i_tan = ((f_ret - rf) / f_risk).argmax()             # the portfolio with the highest Sharpe ratio
>
> fig, ax = plt.subplots(figsize=(8.2, 4.8))
> ax.scatter(100 * cloud_risk, 100 * cloud_ret, s=7, color=BLUE, alpha=0.22, linewidths=0, label="Random mixes of the four assets")
> ax.plot(100 * f_risk[i_min:], 100 * f_ret[i_min:], color=ORANGE, lw=2.5, label="Efficient frontier")
> x_line = np.array([0, 24])
> ax.plot(x_line, 100 * rf + (f_ret[i_tan] - rf) / f_risk[i_tan] * x_line, color=AQUA)
> dots(ax, 100 * vol, 100 * mu, INK, size=7)
> for k, (v, m) in enumerate(zip(vol, mu)):
>     ax.text(100 * v + 0.5, 100 * m - 0.45, f"asset {k + 1}", color=INK, fontsize=10)
> dots(ax, [100 * f_risk[i_min]], [100 * f_ret[i_min]], ORANGE, size=9)
> ax.annotate("minimum-variance\nportfolio", xy=(100 * f_risk[i_min], 100 * f_ret[i_min]), xytext=(1.2, 5.1), color=INK, fontsize=10,
>             arrowprops=dict(arrowstyle="-", color=INK2, lw=1, relpos=(1, 0.5), shrinkB=6))
> dots(ax, [100 * f_risk[i_tan]], [100 * f_ret[i_tan]], AQUA, size=9)
> ax.annotate("green line: cash mixed with the portfolio\nthat has the highest Sharpe ratio", xy=(100 * f_risk[i_tan], 100 * f_ret[i_tan]),
>             xytext=(0.8, 8.6), color=INK, fontsize=10, arrowprops=dict(arrowstyle="-", color=INK2, lw=1, relpos=(0.6, 0), shrinkB=6))
> ax.set_xlim(0, 30); ax.set_ylim(1.5, 11)
> ax.set_xlabel("Risk (volatility, % a year)"); ax.set_ylabel("Expected return (% a year)")
> ax.set_title("Every mix is a point. The best ones lie on the upper-left edge.")
> ax.legend(loc="lower right")
> save(fig, "Mean-Variance Optimization", "efficient-frontier")
> ```

The upper-left edge is the **efficient frontier**. It holds the portfolios with the highest expected return for each level of risk. Its left tip is the **minimum-variance portfolio**. A sensible investor picks a point on the frontier and never a point below it. See [[Efficient Frontier and Tangency Portfolio]] and [[Minimum Variance Portfolio]].

### Picking one point: three questions with one answer
You can ask the question in three ways.
1. "Give me the most return for a risk of at most 10%."
2. "Give me the least risk for a return of at least 6%."
3. "Maximise expected return minus a penalty for variance."

All three trace out the same frontier. The third form is the easiest to solve. The size of the penalty is the **risk aversion**, written $\gamma$. A large $\gamma$ gives a cautious portfolio near the minimum-variance tip. A small $\gamma$ gives a bold portfolio far up the frontier.

### The solution, and what the inverse covariance matrix does
With no constraints, the best weights have a short formula: $\Sigma^{-1}\boldsymbol{\mu}/\gamma$. Read it in three steps.

- **If the assets are uncorrelated,** each weight is the expected return divided by the variance, divided by $\gamma$. High return raises the weight. High variance lowers it, and it does so strongly, because variance is volatility squared.
- **If the assets are correlated,** the inverse covariance matrix corrects for the overlap. Two similar assets share one bet. An asset that hedges the others gets more weight than its own return deserves. An asset can even get a negative weight with a positive expected return, if it is a good hedge for a better asset.
- **$\gamma$ only sets the size.** Halve $\gamma$ and every weight doubles. The mix between the risky assets does not change.

There is a second way to read the result. At the best portfolio, each asset's expected return is in proportion to the risk that it adds to the portfolio. If one asset offered more return per unit of added risk, you would buy more of it. So at the optimum the ratio is the same for all assets.

### With cash: one risky mix for everybody
Add a risk-free asset, such as cash. Now you can draw a straight line from cash through any risky portfolio. The steepest line touches the frontier at one point. This is the **tangency portfolio**. It has the highest **Sharpe ratio**, which is the expected return above cash divided by the volatility ([[Sharpe Ratio]]).

Every investor then holds the same risky mix. A cautious investor adds a lot of cash. A bold investor borrows to hold more. Only the amount differs, and $\gamma$ sets it. This is the green line in the figure above.

### Real portfolios have constraints
Real portfolios have rules: no short positions, position limits, a fixed total, neutral sector exposure. With rules there is no short formula. The problem is a **quadratic program**, and a solver handles it quickly ([[Quadratic Programming]]).

### The weak point: the inputs
The optimiser needs expected returns and a covariance matrix. Nobody knows them. You estimate them from data, and the estimates contain errors.

**Expected returns are very hard to estimate.** Take an asset with a volatility of 20% a year and 10 years of data. The standard error of its average return is $20\% / \sqrt{10} = 6.3\%$ a year. Real differences between assets are a few percent. So the noise is larger than the signal. More frequent data do not help: the precision of a mean depends on the number of years, not on the number of observations.

**The optimiser magnifies the errors.** It looks for assets with a high return, a low risk and a low correlation with the rest. Assets whose *estimates* look best are often the ones with the largest errors. The optimiser puts the largest weights exactly there. This is called **error maximisation**.

![[Attachments/Mean-Variance Optimization/estimation-noise.svg]]
*What to notice. Left: for each asset, the blue bar covers the weights that you get from different 10-year samples. Each bar runs from clearly negative to clearly positive, so the data do not even fix the sign. Right: the formula with estimated inputs has a much lower true Sharpe ratio than plain equal weights.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> n, years, sims = 8, 10, 2000
> beta = np.linspace(0.6, 1.4, n)                          # sensitivity of each asset to the market
> own_vol = np.linspace(0.25, 0.10, n)                     # each asset's own volatility
> mu = 0.05 * beta + np.random.default_rng(3).normal(0, 0.01, n)   # true expected excess returns
> Sigma = 0.15 ** 2 * np.outer(beta, beta) + np.diag(own_vol ** 2) # true covariance matrix
> sharpe = lambda w: w @ mu / np.sqrt(w @ Sigma @ w)       # the TRUE Sharpe ratio of any weights
> gross1 = lambda w: w / np.abs(w).sum()
>
> rng = np.random.default_rng(1)
> chol = np.linalg.cholesky(Sigma / 12)
> plug_w, result = [], {"Mean-variance with\nestimated inputs": [], "Minimum variance\n(estimated risk only)": [], "Equal weights": []}
> for _ in range(sims):
>     r = mu / 12 + rng.normal(size=(12 * years, n)) @ chol.T      # 10 years of monthly returns
>     m_hat, S_hat = 12 * r.mean(axis=0), 12 * np.cov(r.T)
>     w = np.linalg.solve(S_hat, m_hat)                            # plug the estimates into the formula
>     plug_w.append(gross1(w))
>     result["Mean-variance with\nestimated inputs"].append(sharpe(w))
>     result["Minimum variance\n(estimated risk only)"].append(sharpe(np.linalg.solve(S_hat, np.ones(n))))
>     result["Equal weights"].append(sharpe(np.ones(n)))
> plug_w = 100 * np.array(plug_w)
> true_w = 100 * gross1(np.linalg.solve(Sigma, mu))
>
> fig, (a, b) = plt.subplots(1, 2, figsize=(10.6, 4.3), gridspec_kw={"width_ratios": [1.25, 1]})
> x = np.arange(n)
> lo, hi = np.percentile(plug_w, 5, axis=0), np.percentile(plug_w, 95, axis=0)
> a.bar(x, hi - lo, 0.5, bottom=lo, color=BLUE, alpha=0.55, label="Weights from 10 years of data (5% to 95% range)")
> dots(a, x, true_w, ORANGE, size=9, label="True best weight")
> a.axhline(0, color=AXIS, lw=1)
> a.set_xticks(x); a.set_xticklabels([f"{k + 1}" for k in x]); a.set_xlabel("Asset"); a.set_ylabel("Weight, % of gross")
> a.set_title("The estimated weights are mostly noise"); a.grid(axis="x", visible=False); a.set_ylim(-38, 44)
> a.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=1)
>
> names = ["True best weights\n(unknowable)"] + list(result)
> values = [sharpe(true_w)] + [np.mean(v) for v in result.values()]
> y = np.arange(len(names))[::-1]
> b.barh(y, values, 0.6, color=[ORANGE, BLUE, BLUE, BLUE])
> for yi, v in zip(y, values):
>     b.text(v - 0.008, yi, f"{v:.2f}", va="center", ha="right", color="white", fontweight="bold", fontsize=10.5)
> b.set_yticks(y); b.set_yticklabels(names); b.set_xlim(0, 0.38)
> b.set_xlabel("True Sharpe ratio (average of 2,000 trials)"); b.grid(axis="y", visible=False)
> b.set_title("Noise costs performance")
> fig.tight_layout(w_pad=2.5)
> save(fig, "Mean-Variance Optimization", "estimation-noise")
> ```

**The standard repairs** all reduce the optimiser's trust in the inputs.
- **Do not use past average returns.** Use a forecast with a realistic, small scale ([[From Alpha to Portfolio Weights]]), or returns implied by a benchmark ([[Black-Litterman Model]]).
- **Shrink the covariance matrix,** or build it from a factor model ([[Covariance Estimation and Shrinkage]], [[Factor Risk Models]]).
- **Add constraints.** Position limits stop the extreme weights.
- **Drop the returns altogether.** Minimum variance and risk parity use only risk estimates ([[Risk Parity]]).
- **Compare with equal weights.** If your optimised portfolio cannot beat the equal-weight portfolio out of sample, the inputs are not good enough.

See [[Estimation Error in Optimization]] for the full treatment.

### Two examples
- **Equity.** A systematic equity fund does not optimise total returns. It optimises alpha against the risk from a factor model, with neutrality constraints and trading costs. The mathematics is the same mean-variance problem. The inputs are a signal-based alpha and a structured covariance matrix.
- **Prediction market.** You hold contracts on several events. The expected profit of each is your probability minus the price. The variance is about $p(1-p)$. Two contracts on linked events are correlated, for example "party X wins the presidency" and "party X wins the Senate". Mean-variance logic then cuts the combined size. *Research caveat: you estimate the correlation from very few past events. Binary payoffs are also far from a bell shape, so variance understates the risk of losing everything* ([[Kelly Criterion and Bet Sizing]]).

> [!tip] Explain it back (about 30 seconds)
> "Mean-variance optimisation chooses portfolio weights by trading expected return against risk, where risk is the variance of the portfolio. The key fact is diversification. The return of a mix is the weighted average of the returns. The risk is less than the weighted average of the risks, as long as the assets are not perfectly correlated. So for every level of risk there is a best mix, and these best mixes form the efficient frontier. To pick one point I maximise expected return minus a penalty on variance. With no constraints, the answer is the inverse covariance matrix times the expected returns, divided by risk aversion. For uncorrelated assets that is expected return over variance. The method is only as good as its inputs. Expected returns are estimated with huge errors, and the optimiser bets hardest on the errors. So in practice I shrink the inputs, use a factor risk model and add position limits."

## Definition and Key Results

Notation: there are $N$ assets. $\mathbf{w}$ is the vector of weights. $\boldsymbol{\mu}$ is the vector of expected returns. $\Sigma$ is the $N \times N$ covariance matrix. $\mathbf{1}$ is a vector of ones.

**1. Portfolio mean and variance.**
$$\mu_p = \mathbf{w}^\top \boldsymbol{\mu} = \sum_i w_i \mu_i \qquad\qquad \sigma_p^2 = \mathbf{w}^\top \Sigma\, \mathbf{w} = \sum_i \sum_j w_i w_j \sigma_{ij}$$
- **$\mu_p$:** the expected return of the portfolio.
- **$\sigma_p^2$:** the variance of the portfolio.
- **$w_i$, $\mu_i$:** the weight and the expected return of asset $i$.
- **$\sigma_{ij}$:** the covariance of assets $i$ and $j$. For $i = j$ it is the variance of asset $i$.

In words: the expected return is a weighted average. The variance adds one term for every pair of assets.

For two assets the variance is
$$\sigma_p^2 = w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2\, w_1 w_2\, \rho\, \sigma_1 \sigma_2$$
- **$\sigma_1$, $\sigma_2$:** the two volatilities.
- **$\rho$:** the correlation of the two assets.

In words: each asset's own risk, plus a term for how they move together. A lower correlation makes the last term smaller, so the portfolio is less risky.

**2. The problem.**
$$\max_{\mathbf{w}} \;\; \mathbf{w}^\top \boldsymbol{\mu} - \frac{\gamma}{2}\, \mathbf{w}^\top \Sigma\, \mathbf{w}$$
- **$\mathbf{w}^\top\boldsymbol{\mu}$:** the expected return, which you want to be high.
- **$\mathbf{w}^\top\Sigma\,\mathbf{w}$:** the variance, which you want to be low.
- **$\gamma$:** the risk aversion, the price that you put on variance.

In words: find the weights with the best expected return after a charge for risk.

Here $\boldsymbol{\mu}$ holds returns above the cash rate, and money not in the risky assets sits in cash. The factor $\tfrac12$ only makes the answer tidy.

**3. The solution with no constraints.**
$$\mathbf{w}^* = \frac{1}{\gamma}\, \Sigma^{-1} \boldsymbol{\mu}$$
- **$\Sigma^{-1}$:** the inverse of the covariance matrix.
- **$\mathbf{w}^*$:** the best weights.

In words: adjust the expected returns for risk and overlap, then scale by how much risk you accept.

For uncorrelated assets this is $w_i^* = \mu_i / (\gamma \sigma_i^2)$. At the extremes: as $\gamma$ grows, all weights go to zero and you hold cash. As $\gamma$ falls to zero, the weights grow without limit.

**4. The condition at the optimum.**
$$\boldsymbol{\mu} = \gamma\, \Sigma\, \mathbf{w}^*$$
- **$\Sigma\,\mathbf{w}^*$:** the covariance of each asset with the best portfolio.

In words: at the best portfolio, each asset's expected return is in proportion to the risk that it adds.

Read from right to left, this gives the returns that make a given portfolio the best one. They are called **implied returns**.

**5. The highest Sharpe ratio.**
$$\mathbf{w}_{\text{tan}} = \frac{\Sigma^{-1}\boldsymbol{\mu}}{\mathbf{1}^\top \Sigma^{-1}\boldsymbol{\mu}} \qquad\qquad \text{SR}_{\max} = \sqrt{\boldsymbol{\mu}^\top \Sigma^{-1} \boldsymbol{\mu}}$$
- **$\mathbf{w}_{\text{tan}}$:** the tangency portfolio, with weights that add up to 1.
- **$\boldsymbol{\mu}$:** the expected returns above the cash rate.
- **$\text{SR}_{\max}$:** the highest Sharpe ratio that any portfolio can reach.

In words: the best risky mix has the same shape as the solution in result 3. Risk aversion changes its size and not its Sharpe ratio.

**6. The minimum-variance portfolio.**
$$\mathbf{w}_{\text{mv}} = \frac{\Sigma^{-1}\mathbf{1}}{\mathbf{1}^\top \Sigma^{-1} \mathbf{1}}$$
- **$\mathbf{w}_{\text{mv}}$:** the fully invested portfolio with the lowest variance.

In words: it is the mean-variance answer when all expected returns are equal. It needs no return forecast.

**7. Fully invested: minimum variance plus a tilt.** For two assets with weights $w$ and $1 - w$:
$$w^* = w_{\text{mv}} + \frac{\mu_1 - \mu_2}{\gamma\, D} \qquad \text{with} \qquad w_{\text{mv}} = \frac{\sigma_2^2 - \rho\,\sigma_1\sigma_2}{D}, \quad D = \sigma_1^2 + \sigma_2^2 - 2\rho\,\sigma_1\sigma_2$$
- **$w^*$:** the best weight of asset 1.
- **$w_{\text{mv}}$:** the weight of asset 1 in the minimum-variance mix.
- **$\mu_1 - \mu_2$:** the extra expected return of asset 1.
- **$D$:** the variance of the difference between the two returns.

In words: start from the lowest-risk mix. Then tilt toward the asset with the higher return. The tilt is larger when the reward is larger, and smaller when you dislike risk more or when the switch is risky.

The same structure holds for $N$ assets. The best fully invested portfolio is the minimum-variance portfolio plus a tilt that costs no money.

**8. Why the inputs are noisy.**
$$\text{SE}(\hat\mu) = \frac{\sigma}{\sqrt{T}}$$
- **$\hat\mu$:** the average return in the sample, per year.
- **$\sigma$:** the volatility per year.
- **$T$:** the length of the sample in years.

In words: the error of an average return shrinks only with the number of years of data.

With $\sigma = 20\%$ and $T = 10$ the standard error is 6.3% a year. See [[Sampling Distributions and Standard Errors]].

> [!note]- Advanced: when the method is justified, and finer points
> - **When is "mean and variance only" enough?** In two cases. Either returns follow a normal (or other elliptical) distribution, so that mean and variance describe everything. Or the investor has quadratic utility. Otherwise the method ignores skew and fat tails ([[Heavy-Tailed Distributions]], [[Value at Risk and Expected Shortfall]]).
> - **The shape of the frontier.** With volatility on the horizontal axis, the frontier without a risk-free asset is a hyperbola. With variance on the axis it is a parabola.
> - **Two-fund separation.** Every frontier portfolio is a mix of any two frontier portfolios. With cash, the two funds are cash and the tangency portfolio.
> - **Link to the CAPM.** If all investors hold the tangency portfolio, it must be the market portfolio. Result 4 then says that each asset's expected excess return is in proportion to its covariance with the market. That is the [[CAPM]].
> - **Link to Kelly.** Maximising expected log wealth gives, to second order, the mean-variance problem with $\gamma = 1$. So $\Sigma^{-1}\boldsymbol{\mu}$ is the growth-optimal portfolio, and a higher $\gamma$ is a fraction of it.
> - **More assets than observations.** With $N > T$ the sample covariance matrix has no inverse. Some portfolios appear to have zero risk. Shrinkage or a factor model fixes this ([[Positive Definite Matrices]], [[Condition Number and Numerical Stability]]).
> - **One period.** The basic problem looks one period ahead. Trading costs and changing forecasts need a multi-period view ([[Transaction-Cost-Aware Optimization]]).

## Derivation

**Why the variance of a mix has a cross term.** The portfolio return is a sum of weighted asset returns. The variance of a sum is the sum of all covariances between its parts. Each asset with itself gives its variance. Each pair gives a covariance, counted twice.

**Why the solution is $\Sigma^{-1}\boldsymbol{\mu}/\gamma$.** At the best point, a small change in any weight must not improve the score. The gain from a little more of asset $i$ is its expected return $\mu_i$. The cost is $\gamma$ times the covariance of asset $i$ with the current portfolio. Setting gain equal to cost for every asset gives $\boldsymbol{\mu} = \gamma\Sigma\mathbf{w}$. Solve for $\mathbf{w}$.

**Why the best fully invested mix is "minimum variance plus a tilt".** A budget rule adds one price, the Lagrange multiplier. The multiplier removes the same amount from every expected return. What is left decides the tilt. If all returns are equal, nothing is left, and you get the minimum-variance portfolio.

> [!note]- Full derivation (unconstrained optimum, budget constraint, tangency, two assets)
> **Unconstrained.** Let $U(\mathbf{w}) = \mathbf{w}^\top\boldsymbol{\mu} - \frac{\gamma}{2}\mathbf{w}^\top\Sigma\mathbf{w}$. The gradient is $\boldsymbol{\mu} - \gamma\Sigma\mathbf{w}$, because the gradient of $\mathbf{w}^\top\Sigma\mathbf{w}$ is $2\Sigma\mathbf{w}$ for a symmetric $\Sigma$ ([[Matrix Calculus]]). The second derivative is $-\gamma\Sigma$, which is negative definite when $\Sigma$ is positive definite. So the point with zero gradient is the unique maximum:
> $$\boldsymbol{\mu} - \gamma\Sigma\mathbf{w} = 0 \quad\Longrightarrow\quad \mathbf{w}^* = \frac{1}{\gamma}\Sigma^{-1}\boldsymbol{\mu}.$$
>
> **Sharpe ratio of the solution.** The expected return is $\boldsymbol{\mu}^\top\Sigma^{-1}\boldsymbol{\mu}/\gamma$. The variance is $\boldsymbol{\mu}^\top\Sigma^{-1}\Sigma\Sigma^{-1}\boldsymbol{\mu}/\gamma^2 = \boldsymbol{\mu}^\top\Sigma^{-1}\boldsymbol{\mu}/\gamma^2$. The ratio of return to volatility is $\sqrt{\boldsymbol{\mu}^\top\Sigma^{-1}\boldsymbol{\mu}}$, and $\gamma$ has cancelled. No portfolio has a higher Sharpe ratio. This follows from the Cauchy-Schwarz inequality: $(\mathbf{w}^\top\boldsymbol{\mu})^2 \le (\mathbf{w}^\top\Sigma\mathbf{w})(\boldsymbol{\mu}^\top\Sigma^{-1}\boldsymbol{\mu})$.
>
> **Minimum variance.** Minimise $\frac12\mathbf{w}^\top\Sigma\mathbf{w}$ subject to $\mathbf{1}^\top\mathbf{w} = 1$. The Lagrangian is $\frac12\mathbf{w}^\top\Sigma\mathbf{w} - \lambda(\mathbf{1}^\top\mathbf{w} - 1)$. Its gradient gives $\Sigma\mathbf{w} = \lambda\mathbf{1}$, so $\mathbf{w} = \lambda\Sigma^{-1}\mathbf{1}$. The budget rule fixes $\lambda = 1/(\mathbf{1}^\top\Sigma^{-1}\mathbf{1})$.
>
> **Fully invested with returns.** Maximise $U(\mathbf{w})$ subject to $\mathbf{1}^\top\mathbf{w} = 1$. The gradient condition is $\boldsymbol{\mu} - \gamma\Sigma\mathbf{w} - \lambda\mathbf{1} = 0$, so $\mathbf{w} = \Sigma^{-1}(\boldsymbol{\mu} - \lambda\mathbf{1})/\gamma$. Put this into the budget rule to get $\lambda = (\mathbf{1}^\top\Sigma^{-1}\boldsymbol{\mu} - \gamma)/(\mathbf{1}^\top\Sigma^{-1}\mathbf{1})$. Substitute back and collect terms:
> $$\mathbf{w}^* = \mathbf{w}_{\text{mv}} + \frac{1}{\gamma}\left(\Sigma^{-1}\boldsymbol{\mu} - (\mathbf{1}^\top\Sigma^{-1}\boldsymbol{\mu})\,\mathbf{w}_{\text{mv}}\right).$$
> The term in brackets has weights that add up to zero. It is the tilt.
>
> **Two assets.** Put $w_1 = w$ and $w_2 = 1 - w$ into the score:
> $$U(w) = w\mu_1 + (1 - w)\mu_2 - \frac{\gamma}{2}\left(w^2\sigma_1^2 + (1 - w)^2\sigma_2^2 + 2w(1 - w)\rho\sigma_1\sigma_2\right).$$
> The derivative with respect to $w$ is
> $$(\mu_1 - \mu_2) - \gamma\left(w\sigma_1^2 - (1 - w)\sigma_2^2 + (1 - 2w)\rho\sigma_1\sigma_2\right).$$
> Set it to zero and collect the terms in $w$: $\gamma\, w\,(\sigma_1^2 + \sigma_2^2 - 2\rho\sigma_1\sigma_2) = (\mu_1 - \mu_2) + \gamma(\sigma_2^2 - \rho\sigma_1\sigma_2)$. Divide by $\gamma D$ to get result 7.

## Worked Example

All parts use the stock fund (8%, 20%) and the bond fund (4%, 10%).

**Part 1: a correlation of 0.3.** The covariance is $0.3 \times 0.20 \times 0.10 = 0.006$.
- 50/50 mix: the variance is $0.25 \times 0.04 + 0.25 \times 0.01 + 2 \times 0.25 \times 0.006 = 0.0155$. The risk is $\sqrt{0.0155} = 12.4\%$. With independent funds it was 11.2%.
- $D = 0.04 + 0.01 - 2 \times 0.006 = 0.038$.
- Minimum-variance mix: $w_{\text{mv}} = (0.01 - 0.006)/0.038 = 10.5\%$ in stocks.
- Best mix for $\gamma = 4$: $w^* = 0.105 + 0.04/(4 \times 0.038) = 0.105 + 0.263 = 36.8\%$ in stocks.

A higher correlation leaves less to gain from mixing. So both numbers are lower than in the Simple Example (20% and 40%).

**Part 2: the highest Sharpe ratio.** Cash pays 2%. The excess returns are 6% and 2%. The correlation is 0.3.
- $\Sigma^{-1}\boldsymbol{\mu}$: the determinant of $\Sigma$ is $0.04 \times 0.01 - 0.006^2 = 0.000364$.
- First entry: $(0.01 \times 0.06 - 0.006 \times 0.02)/0.000364 = 1.319$.
- Second entry: $(0.04 \times 0.02 - 0.006 \times 0.06)/0.000364 = 1.209$.
- Tangency weights: $1.319/2.528 = 52.2\%$ stocks and $47.8\%$ bonds.
- Highest Sharpe ratio: $\sqrt{0.06 \times 1.319 + 0.02 \times 1.209} = \sqrt{0.1033} = 0.32$.

The stock fund alone has a Sharpe ratio of $6/20 = 0.30$. The bond fund alone has $2/10 = 0.20$. The mix beats both.

With $\gamma = 4$ you hold $1.319/4 = 33\%$ in stocks and $1.209/4 = 30\%$ in bonds. The other 37% stays in cash.

**Part 3: implied returns.** Suppose you hold 60% stocks and 40% bonds, and your risk aversion is 3. Which returns justify that?
- $\Sigma\mathbf{w}$: stocks $0.04 \times 0.6 + 0.006 \times 0.4 = 0.0264$. Bonds $0.006 \times 0.6 + 0.01 \times 0.4 = 0.0076$.
- Implied excess returns: $3 \times 0.0264 = 7.9\%$ and $3 \times 0.0076 = 2.3\%$.

If you believe in less than 7.9% for stocks, you hold too many of them.

**Part 4: three uncorrelated assets.** The excess returns are 6%, 3% and 2%. The volatilities are 20%, 10% and 5%.
- Return over variance: $0.06/0.04 = 1.5$, $0.03/0.01 = 3$ and $0.02/0.0025 = 8$.
- As shares of the total 12.5: 12%, 24% and 64%.

The asset with the lowest return gets the largest weight, because its variance is so small.

**Part 5: how noisy is an average return?** A volatility of 20% and 10 years of data give $20\%/\sqrt{10} = 6.3\%$. A range of two standard errors around an average of 8% runs from −4.6% to 20.6%. The data cannot tell a great asset from a bad one.

## Common Mistakes

The three most common mistakes come first.

- **Treating the output as the truth.** The weights are exact only for the inputs. With noisy inputs they are mostly noise, and the largest weights sit on the largest errors.
- **Using past average returns as expected returns.** They have standard errors of several percent a year. This single choice ruins most naive optimisations.
- **Thinking that diversification needs negative correlation.** Any correlation below +1 lowers risk. A negative correlation only makes the effect stronger.
- **Mixing units.** Yearly returns with a daily covariance matrix give nonsense. So do total returns where the formula expects returns above cash.
- **Mixing up the three special portfolios.** Minimum variance ignores returns. The tangency portfolio has the highest Sharpe ratio. The utility optimum is the tangency portfolio at a size set by $\gamma$.
- **Running it with no constraints.** The plain formula often gives very large long and short positions. Real portfolios need limits.
- **"A higher expected return means a higher weight."** Not with correlation. An asset with a positive return can get a negative weight if it hedges a better asset.
- **Believing that variance is all of risk.** Variance treats gains and losses alike, and it misses fat tails.
- **Inverting a bad matrix.** With more assets than observations, the sample covariance matrix has no inverse. A nearly singular matrix gives extreme weights.

## Python

```python
import numpy as np

# 1. Two assets: a stock fund and a bond fund, correlation 0.3
mu = np.array([0.08, 0.04])                     # expected returns
vol = np.array([0.20, 0.10])                    # volatilities
rho = 0.3
Sigma = np.array([[vol[0] ** 2, rho * vol[0] * vol[1]],
                  [rho * vol[0] * vol[1], vol[1] ** 2]])

def stats(w):
    return w @ mu, np.sqrt(w @ Sigma @ w)

for w_stock in (1.0, 0.5, 0.0):
    r, s = stats(np.array([w_stock, 1 - w_stock]))
    print(f"{w_stock:4.0%} stocks: expected return {r:.1%}, risk {s:.1%}")

d = vol[0] ** 2 + vol[1] ** 2 - 2 * rho * vol[0] * vol[1]       # variance of (stock return - bond return)
w_minvar = (vol[1] ** 2 - rho * vol[0] * vol[1]) / d
gamma = 4.0
w_best = w_minvar + (mu[0] - mu[1]) / (gamma * d)
print(f"minimum-variance mix: {w_minvar:.1%} stocks.  Best mix for risk aversion {gamma:.0f}: {w_best:.1%} stocks")

# Check the formula with a brute-force search over all mixes
grid = np.linspace(-1, 2, 300_001)
utility = (grid * mu[0] + (1 - grid) * mu[1]) - gamma / 2 * (
    grid ** 2 * Sigma[0, 0] + (1 - grid) ** 2 * Sigma[1, 1] + 2 * grid * (1 - grid) * Sigma[0, 1])
assert abs(grid[utility.argmax()] - w_best) < 1e-4

# 2. With cash at 2%: the mix with the highest Sharpe ratio is proportional to inverse(Sigma) x excess returns
excess = mu - 0.02
raw = np.linalg.solve(Sigma, excess)
w_tan = raw / raw.sum()
print(f"highest-Sharpe mix: {w_tan[0]:.1%} stocks, {w_tan[1]:.1%} bonds, Sharpe {np.sqrt(excess @ raw):.3f} "
      f"(stocks alone {excess[0] / vol[0]:.2f}, bonds alone {excess[1] / vol[1]:.2f})")

# 3. The weak point: the inputs are estimates. Eight assets, 10 years of monthly data, 1,000 trials.
n, months, trials = 8, 120, 1000
beta = np.linspace(0.6, 1.4, n)
own_vol = np.linspace(0.25, 0.10, n)
mu8 = 0.05 * beta + np.random.default_rng(3).normal(0, 0.01, n)       # true expected excess returns
Sigma8 = 0.15 ** 2 * np.outer(beta, beta) + np.diag(own_vol ** 2)     # true covariance matrix
true_sharpe = lambda w: w @ mu8 / np.sqrt(w @ Sigma8 @ w)

rng = np.random.default_rng(1)
chol = np.linalg.cholesky(Sigma8 / 12)
plug_in, min_var = [], []
for _ in range(trials):
    r = mu8 / 12 + rng.normal(size=(months, n)) @ chol.T
    m_hat, S_hat = 12 * r.mean(axis=0), 12 * np.cov(r.T)
    plug_in.append(true_sharpe(np.linalg.solve(S_hat, m_hat)))        # estimated means and covariance
    min_var.append(true_sharpe(np.linalg.solve(S_hat, np.ones(n))))   # estimated covariance only
print(f"true Sharpe of the true best weights:       {true_sharpe(np.linalg.solve(Sigma8, mu8)):.2f}")
print(f"mean-variance with estimated inputs:        {np.mean(plug_in):.2f}  (negative in {np.mean(np.array(plug_in) < 0):.0%} of trials)")
print(f"minimum variance (estimated risk only):     {np.mean(min_var):.2f}")
print(f"equal weights (no estimates at all):        {true_sharpe(np.ones(n)):.2f}")
print(f"standard error of a mean return, 20% vol, 10 years: {0.20 / np.sqrt(10):.1%} a year")
```

Expected output:
```
100% stocks: expected return 8.0%, risk 20.0%
 50% stocks: expected return 6.0%, risk 12.4%
  0% stocks: expected return 4.0%, risk 10.0%
minimum-variance mix: 10.5% stocks.  Best mix for risk aversion 4: 36.8% stocks
highest-Sharpe mix: 52.2% stocks, 47.8% bonds, Sharpe 0.321 (stocks alone 0.30, bonds alone 0.20)
true Sharpe of the true best weights:       0.34
mean-variance with estimated inputs:        0.11  (negative in 15% of trials)
minimum variance (estimated risk only):     0.23
equal weights (no estimates at all):        0.28
standard error of a mean return, 20% vol, 10 years: 6.3% a year
```
What it shows:
- **Part 1.** The 50/50 mix has a risk of 12.4%, below the average of 20% and 10%. The formula for the best mix (36.8% stocks) agrees with a brute-force search.
- **Part 2.** The tangency mix has a Sharpe ratio of 0.32, above both funds alone.
- **Part 3.** With true inputs the best Sharpe ratio is 0.34. With inputs estimated from 10 years of data, the same formula averages 0.11, and it is negative in 15% of the trials. Equal weights reach 0.28 with no estimates at all.

## Why a Quant Cares

- **It is the base of portfolio construction.** A production optimiser solves this problem with alphas, a factor risk model, constraints and costs ([[From Alpha to Portfolio Weights]]).
- **It defines the Sharpe ratio's limit.** The best possible Sharpe ratio is $\sqrt{\boldsymbol{\mu}^\top\Sigma^{-1}\boldsymbol{\mu}}$. For independent bets it grows with the square root of their number ([[Fundamental Law of Active Management]]).
- **It explains combining strategies.** Capital goes to a strategy in proportion to its return over its variance, corrected for correlation. A strategy with a low Sharpe ratio can still deserve capital if it is uncorrelated with the rest.
- **It teaches respect for estimation error.** The gap between the in-sample and the out-of-sample Sharpe ratio of an optimised portfolio is a form of overfitting ([[Data Snooping and Backtest Overfitting]]).
- **Implied returns are a sanity check.** Reverse the formula on any portfolio to see which views it expresses.
- **A QIS angle.** Many index rules avoid return forecasts and use inverse volatility, risk parity or minimum variance. Now you can say why: those rules drop the noisiest input.
- **Interviews.** Expect the two-asset variance formula, the minimum-variance weights, the derivation of $\Sigma^{-1}\boldsymbol{\mu}$ and "why does it fail in practice?".

## Interview Questions

> [!question]- Explain mean-variance optimisation from the basics.
> I describe each portfolio by two numbers: its expected return and its variance. The expected return of a mix is the weighted average of the asset returns. The variance is less than the weighted average of the variances when the assets are not perfectly correlated. That is diversification. So for each level of risk there is one best mix, and these mixes form the efficient frontier. To choose a point I maximise expected return minus a risk-aversion penalty on variance. With no constraints the answer is the inverse covariance matrix times the expected returns, divided by the risk aversion.

> [!question]- Two assets have volatilities of 20% and 10%. What is the risk of a 50/50 mix if the correlation is 1, 0 and −1? What do you learn?
> The variance is $0.25 \times 0.04 + 0.25 \times 0.01 + 2 \times 0.25 \times \rho \times 0.02 = 0.0125 + 0.01\rho$.
> - $\rho = 1$: variance 0.0225, risk 15%. That is the plain average of the two risks.
> - $\rho = 0$: variance 0.0125, risk 11.2%.
> - $\rho = -1$: variance 0.0025, risk 5%.
>
> Mixing never raises risk above the weighted average, and any correlation below 1 lowers it. With $\rho = -1$ a mix of one third and two thirds has no risk at all, because $\tfrac13 \times 20 = \tfrac23 \times 10$.

> [!question]- Derive the optimal weights with no constraints. Then derive the minimum-variance portfolio.
> Maximise $\mathbf{w}^\top\boldsymbol{\mu} - \frac{\gamma}{2}\mathbf{w}^\top\Sigma\mathbf{w}$. The gradient is $\boldsymbol{\mu} - \gamma\Sigma\mathbf{w}$. Setting it to zero gives $\mathbf{w}^* = \Sigma^{-1}\boldsymbol{\mu}/\gamma$. The problem is concave, because $\Sigma$ is positive definite, so this is the maximum.
>
> For minimum variance, minimise $\frac12\mathbf{w}^\top\Sigma\mathbf{w}$ subject to $\mathbf{1}^\top\mathbf{w} = 1$. The Lagrange condition is $\Sigma\mathbf{w} = \lambda\mathbf{1}$, so $\mathbf{w} = \lambda\Sigma^{-1}\mathbf{1}$. The budget rule gives $\mathbf{w}_{\text{mv}} = \Sigma^{-1}\mathbf{1}/(\mathbf{1}^\top\Sigma^{-1}\mathbf{1})$. For uncorrelated assets the weights are in proportion to $1/\sigma_i^2$.

> [!question]- Two uncorrelated assets: 8% excess return with 20% volatility, and 4% with 10%. Which has the higher Sharpe ratio? What is the best mix, and what is its Sharpe ratio?
> Both have a Sharpe ratio of 0.4. The best mix has weights in proportion to return over variance: $0.08/0.04 = 2$ and $0.04/0.01 = 4$. So one third goes to the first asset and two thirds to the second. Each position then has the same risk of 6.7%. The mix expects 5.33% with a volatility of 9.43%. The Sharpe ratio is 0.566, which is $0.4 \times \sqrt{2}$. Two independent bets of equal quality raise the Sharpe ratio by the square root of two.

> [!question]- Why are mean-variance weights unstable in practice? What do you do about it?
> The inputs are estimates. Expected returns have standard errors of several percent a year, which is larger than the true differences between assets. The optimiser gives the largest weights to assets whose estimates look best, and those are often the largest errors. Highly correlated assets make it worse, because small differences produce large offsetting positions. I would stop using past means, and use shrunk or model-based forecasts. I would shrink the covariance matrix or use a factor model. I would add position limits. And I would compare the result out of sample with equal weights and with minimum variance.

> [!question]- What breaks if you have more assets than return observations?
> The sample covariance matrix is singular. Its rank is at most the number of observations minus one. So some portfolios have an estimated variance of exactly zero, and the inverse does not exist. An optimiser would put unlimited size into those "riskless" portfolios. Even with slightly more observations than assets, the smallest eigenvalues are far too small, and the weights are extreme. The fix is structure: a factor model, shrinkage toward a simple target, or constraints.

> [!question]- An asset has a positive expected return, and the optimiser shorts it. How can that be right?
> The weight depends on the return that the asset adds *given the other assets*. Suppose asset B is highly correlated with asset A and has a lower return. A short position in B removes most of the risk of a long position in A. The cost is B's small return. So the pair "long A, short B" earns the return difference with little risk. The optimiser prefers that to holding both. It is right if the correlation and the return gap are right. Both are estimates, so I would be careful with the size.

> [!question]- Does risk aversion change the Sharpe ratio of the optimal portfolio?
> Not when cash is available and there are no constraints. The weights are $\Sigma^{-1}\boldsymbol{\mu}/\gamma$, so $\gamma$ only scales the position. The Sharpe ratio is $\sqrt{\boldsymbol{\mu}^\top\Sigma^{-1}\boldsymbol{\mu}}$ for every $\gamma$. With constraints it can change. A leverage limit or a rule against short positions binds for a bold investor and not for a cautious one. Then the bold investor must move along the frontier to riskier assets, and the Sharpe ratio falls.

## Flashcards
#flashcards/portfolio-risk

What does mean-variance optimisation maximise?::Expected return minus a penalty on variance: $\mathbf{w}^\top\boldsymbol{\mu} - \frac{\gamma}{2}\mathbf{w}^\top\Sigma\mathbf{w}$.

Variance of a two-asset portfolio::$w_1^2\sigma_1^2 + w_2^2\sigma_2^2 + 2w_1w_2\rho\sigma_1\sigma_2$.

Why does diversification work?::The return of a mix is the weighted average of returns. The risk is below the weighted average of risks whenever the correlation is below 1.

Unconstrained mean-variance weights::$\mathbf{w}^* = \Sigma^{-1}\boldsymbol{\mu}/\gamma$. For uncorrelated assets: $\mu_i/(\gamma\sigma_i^2)$.

What is the efficient frontier?::The set of portfolios with the highest expected return for each level of risk. Its left tip is the minimum-variance portfolio.

Minimum-variance portfolio weights::$\Sigma^{-1}\mathbf{1}/(\mathbf{1}^\top\Sigma^{-1}\mathbf{1})$. For uncorrelated assets, in proportion to $1/\sigma_i^2$.

Tangency portfolio and the highest Sharpe ratio::Weights in proportion to $\Sigma^{-1}\boldsymbol{\mu}$ with excess returns. The Sharpe ratio is $\sqrt{\boldsymbol{\mu}^\top\Sigma^{-1}\boldsymbol{\mu}}$.

What does risk aversion $\gamma$ change in the unconstrained solution?::Only the size of the positions. The mix of risky assets and the Sharpe ratio stay the same.

What is error maximisation?::The optimiser gives the largest weights to assets whose estimated inputs look best. Those are often the largest estimation errors.

Standard error of an average yearly return::$\sigma/\sqrt{T}$ with $T$ in years. For 20% volatility and 10 years it is 6.3%.

What are implied returns?::$\boldsymbol{\mu} = \gamma\Sigma\mathbf{w}$: the expected returns that make a given portfolio the mean-variance optimum.

Name four repairs for noisy inputs.
?
Shrunk or model-based return forecasts instead of past means. A shrunk or factor-based covariance matrix. Position limits and other constraints. Rules that drop return forecasts (minimum variance, risk parity).

## Related
- [[Efficient Frontier and Tangency Portfolio]]: the frontier and the tangency portfolio in detail.
- [[Minimum Variance Portfolio]]: the optimum that needs no return forecast.
- [[Estimation Error in Optimization]]: the weak point, in depth.
- [[Covariance Estimation and Shrinkage]] and [[Factor Risk Models]]: better covariance inputs.
- [[Black-Litterman Model]]: better return inputs.
- [[From Alpha to Portfolio Weights]]: how a systematic fund uses this problem.
- [[Sharpe Ratio]]: the measure that the tangency portfolio maximises.
- [[Risk Parity]]: a rule that uses risk estimates only.
- [[Kelly Criterion and Bet Sizing]]: the growth-optimal view, equal to mean-variance with $\gamma = 1$ to second order.
- [[CAPM]]: what follows if everybody is a mean-variance investor.
- [[Lagrange Multipliers]] and [[Quadratic Programming]]: the tools that solve the problem.
- [[Covariance Matrix Properties]] and [[Matrix Inverse and Linear Systems]]: the linear algebra behind $\Sigma^{-1}$.
- [[Risk Decomposition and Marginal Contribution]]: the "risk that each asset adds" from result 4.

## Sources
- H. Markowitz, "Portfolio Selection", *Journal of Finance* (1952): the original paper.
- [[Active Portfolio Management]]: mean-variance analysis applied to alpha and active risk.
- [[Convex Optimization]]: portfolio optimisation as a standard example of a quadratic program.
- [[Quantitative Portfolio Management]] and [[The Elements of Quantitative Investing]]: how practitioners set up the inputs and the constraints.
- [[Honey, I Shrunk the Sample Covariance Matrix]]: why and how to shrink the covariance matrix.
- R. Merton, "On Estimating the Expected Return on the Market", *Journal of Financial Economics* (1980): why mean returns are so hard to estimate.
- R. Michaud, "The Markowitz Optimization Enigma: Is 'Optimized' Optimal?", *Financial Analysts Journal* (1989): error maximisation.
- V. DeMiguel, L. Garlappi and R. Uppal, "Optimal Versus Naive Diversification: How Inefficient is the 1/N Portfolio Strategy?", *Review of Financial Studies* (2009): equal weights are hard to beat out of sample.
- R. Jagannathan and T. Ma, "Risk Reduction in Large Portfolios: Why Imposing the Wrong Constraints Helps", *Journal of Finance* (2003): constraints act like shrinkage.

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
