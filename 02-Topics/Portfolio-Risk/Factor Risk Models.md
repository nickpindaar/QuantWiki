---
type: topic
subject: portfolio-risk
phase: 4
order: 16
sprint: 8
sprint_order: 94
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
prerequisites: ["[[Covariance and Correlation]]", "[[OLS Regression]]", "[[Covariance Matrix Properties]]", "[[Mean-Variance Optimization]]"]
aliases: ["Risk Model", "Factor Model", "Multi-Factor Risk Model", "Factor Covariance Matrix", "Specific Risk"]
---
# Factor Risk Models

> [!summary] TL;DR
> A **factor risk model** explains how thousands of stocks move together with a small number of common drivers, the **factors**. Each stock's return is its exposures times the factor returns, plus a **specific return** of its own. This gives the covariance matrix a simple form: $\Sigma = B F B^\top + D$. The form needs thousands of estimated numbers, where a full matrix needs millions. The estimate is stable, and it has an inverse. It also tells you where a portfolio's risk comes from: market, sectors, styles or single stocks. Its weak point is what it leaves out. A common driver that is missing from the model looks like harmless stock-level risk.

## Intuition

**The big idea.** Thousands of stocks do not move in thousands of independent ways. A few common forces move most of them: the market, sectors, and styles such as momentum. A factor risk model names these forces. It measures how strongly each stock feels each force. What is left over is the stock's own risk.

**Why it matters.** To build a portfolio you must know how all pairs of stocks move together. For 3,000 stocks that is about 4.5 million numbers, and no data set can pin them down. With factors you need a few thousand numbers. You also learn what your portfolio is really betting on.

**A real-life analogy.** Think of the temperature in 3,000 towns. Most of the changes come from a few large weather systems. A town near the coast feels the sea wind strongly. A mountain town feels the cold front strongly. Each town also has a small local quirk. To predict how two towns move together, you do not study that pair. You only need each town's sensitivity to each weather system. The systems are the factors. The sensitivities are the exposures. The local quirk is the specific risk.

## Simple Example

Take a model with one factor: the market. The market's typical yearly swing is 15%. Each stock has two numbers.

| Stock | Sensitivity to the market (beta) | Own risk (not from the market) |
|---|---|---|
| A | 1.2 | 20% |
| B | 0.8 | 30% |

**The risk of one stock.** Stock A moves 1.2 times the market. So its market part is $1.2 \times 15 = 18\%$. Its own part is 20%. Independent risks add in squares: $\sqrt{18^2 + 20^2} = \sqrt{724} = 26.9\%$.

**Portfolio 1: half in A, half in B.**
- Market sensitivity: $0.5 \times 1.2 + 0.5 \times 0.8 = 1.0$. Market part: $1.0 \times 15 = 15\%$.
- Own part: $\sqrt{(0.5 \times 20)^2 + (0.5 \times 30)^2} = \sqrt{100 + 225} = 18.0\%$.
- Total: $\sqrt{225 + 325} = \sqrt{550} = 23.5\%$.

**Portfolio 2: +40% in A, −60% in B** (you own A and you are short B).
- Market sensitivity: $0.4 \times 1.2 - 0.6 \times 0.8 = 0.48 - 0.48 = 0$. Market part: 0%.
- Own part: $\sqrt{(0.4 \times 20)^2 + (0.6 \times 30)^2} = \sqrt{64 + 324} = 19.7\%$.
- Total: 19.7%.

Two things stand out. First, two numbers per stock were enough to get the risk of any portfolio. Second, the model splits the risk into a market part and an own part. Portfolio 2 has no market part. A market crash does not touch it, in theory.

## Building Blocks

Six simple ideas are enough.

**1. Volatility and variance.** **Volatility** is the typical size of a return, as a standard deviation. **Variance** is volatility squared. Example: a volatility of 20% is a variance of 0.04. See [[Expectation and Variance]].

**2. Covariance and correlation.** These say how much two returns move together. The **covariance matrix** is a table with one row and one column per stock. It holds every variance and every covariance. Example: two stocks need 3 numbers, and 3,000 stocks need 4,501,500. See [[Covariance and Correlation]] and [[Covariance Matrix Properties]].

**3. Sensitivity (beta).** A **beta** says how much a stock moves when a factor moves by 1%. You get it as the slope of a regression. Example: a beta of 1.2 means "the market is up 1%, the stock is up 1.2% on average". See [[OLS Regression]].

**4. Independent risks add in squares.** If two sources of risk are unrelated, their variances add. Example: 15% and 18% combine to $\sqrt{15^2 + 18^2} = 23.4\%$, not 33%.

**5. Exposures add up across a portfolio.** The exposure of a portfolio to a factor is the weighted sum of its stocks' exposures. Example: 50% in a stock with beta 1.2 and 50% in a stock with beta 0.8 gives a beta of 1.0.

**6. A regression across stocks.** A normal regression runs over time for one stock. A **cross-sectional regression** runs over all stocks on one day. It asks: "today, how did returns line up with each characteristic?" Example: today the high-momentum stocks beat the low-momentum stocks by 0.3%. Then today's momentum factor return is about 0.3%. See [[Fama-MacBeth Regressions]].

## How It Works

### The problem: too many numbers, too little data
A covariance matrix for $N$ stocks holds $N(N+1)/2$ different numbers. For 3,000 stocks that is about 4.5 million. Two years of daily data give 504 days. You cannot estimate 4.5 million numbers from that.

The failure has a specific shape. With fewer days than stocks, the estimated matrix says that some portfolios have exactly zero risk. They do not. An optimiser finds these portfolios and bets heavily on them. Even with a few more days than stocks, the estimate is far too optimistic for an optimised portfolio.

### The model: common drivers plus own risk
A factor model makes one assumption. Each stock's return has two parts.

> stock return = (its exposures × the factor returns) + its specific return

- A **factor return** is the same for all stocks on a given day. Example: "the momentum factor returned +0.3% today".
- An **exposure** (or **loading**) belongs to the stock. It says how strongly the stock feels the factor.
- The **specific return** is what the factors do not explain. The model assumes that the specific returns of two different stocks are unrelated.

```mermaid
flowchart LR
    M["Market"] --> A["Stock A"]
    M --> B["Stock B"]
    M --> C["Stock C"]
    T["Tech sector"] --> A
    T --> B
    Mo["Momentum"] --> B
    Mo --> C
    SA["A's specific return"] --> A
    SB["B's specific return"] --> B
    SC["C's specific return"] --> C
```

The last assumption carries the whole model. It says that two stocks move together **only** through the factors that they share. In the diagram, A and B share the market and the tech sector. A and C share only the market.

### From the model to the covariance matrix
Under this assumption the covariance matrix needs three ingredients.
- **$B$, the exposures:** one row per stock, one column per factor.
- **$F$, the factor covariance matrix:** how volatile each factor is and how the factors move together. With 70 factors it has 2,485 numbers.
- **$D$, the specific variances:** one number per stock.

The covariance of two stocks is "exposures of the first × $F$ × exposures of the second". The variance of one stock adds its specific variance. For 3,000 stocks and 70 factors you estimate $2{,}485 + 3{,}000 = 5{,}485$ numbers. The full matrix needs 4.5 million.

The figure shows what this buys. It uses 200 simulated stocks and 250 days of data. For each estimate, an optimiser builds the portfolio with the lowest predicted risk.

![[Attachments/Factor Risk Models/sample-vs-factor.svg]]
*What to notice: the plain sample estimate promises a risk of 7.4%. The true risk of that portfolio is 35.5%, almost five times more. The optimiser found the errors in the estimate and bet on them. The factor model predicts 15.7% for its portfolio, and the truth is 16.2%.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> rng = np.random.default_rng(0)
> n, t, k = 200, 250, 5                                  # stocks, days of history, factors
> B = np.column_stack([np.ones(n), rng.normal(size=(n, k - 1))])            # known exposures
> factor_vol = np.array([0.16, 0.05, 0.05, 0.08, 0.06]) / np.sqrt(252)      # daily factor volatility
> spec_vol = rng.uniform(0.15, 0.45, n) / np.sqrt(252)                      # daily specific volatility
> Sigma_true = B @ np.diag(factor_vol ** 2) @ B.T + np.diag(spec_vol ** 2)
> r = (rng.normal(size=(t, k)) * factor_vol) @ B.T + rng.normal(size=(t, n)) * spec_vol
>
> f_hat = r @ B @ np.linalg.inv(B.T @ B)                 # one regression across stocks per day
> resid = r - f_hat @ B.T
> Sigma_factor = B @ np.cov(f_hat.T) @ B.T + np.diag(resid.var(axis=0, ddof=k))
> Sigma_sample = np.cov(r.T)
>
> ann = lambda var: 100 * np.sqrt(252 * var)
> pred, true = [], []
> for S in (Sigma_sample, Sigma_factor):
>     w = np.linalg.solve(S, np.ones(n)); w /= w.sum()   # minimum-variance portfolio from this estimate
>     pred.append(ann(w @ S @ w)); true.append(ann(w @ Sigma_true @ w))
>
> fig, ax = plt.subplots(figsize=(7.6, 4.2))
> x, h = np.arange(2), 0.34
> ax.bar(x - h / 2, pred, h, color=BLUE, label="Risk that the estimate predicts")
> ax.bar(x + h / 2, true, h, color=ORANGE, label="True risk of the same portfolio")
> for xi, p, tr in zip(x, pred, true):
>     ax.text(xi - h / 2, p + 0.7, f"{p:.1f}%", ha="center", color=INK, fontsize=10.5)
>     ax.text(xi + h / 2, tr + 0.7, f"{tr:.1f}%", ha="center", color=INK, fontsize=10.5)
> ax.set_xticks(x); ax.set_xticklabels(["Sample covariance matrix\n(20,100 numbers to estimate)", "Factor model\n(215 numbers to estimate)"])
> ax.set_ylabel("Risk of the minimum-variance portfolio, % a year"); ax.set_ylim(0, 42)
> ax.grid(axis="x", visible=False)
> ax.set_title("200 stocks, 250 days of data: which estimate can you trust?")
> ax.legend(loc="upper right")
> save(fig, "Factor Risk Models", "sample-vs-factor")
> ```

### Three ways to choose the factors

| Type | What you know | What you estimate | Good | Bad |
|---|---|---|---|---|
| **Macroeconomic** (time-series) | Factor returns: the market, oil, interest rates | Each stock's betas, with a regression over time | Easy to explain | Betas are noisy and change slowly |
| **Fundamental** (cross-sectional) | Exposures: industry, size, value, momentum and other characteristics | Factor returns, with a regression across stocks each day | Exposures are current and easy to read. The standard for equities. | You must pick the right characteristics |
| **Statistical** | Nothing in advance | Factors and exposures, from the returns alone (PCA) | Finds drivers that you did not think of | Factors are hard to read and unstable over time |

Most equity funds use a fundamental model, from a vendor or built in house. See [[Fundamental Factor Models]] and [[Statistical Factor Models]].

### How a fundamental model is built
1. **Set the exposures.** Every stock gets a 1 for the market, a 1 for its own industry and a z-score for each style. A **style** is a characteristic such as size, value, momentum or volatility. A z-score of +1 means "one standard deviation above the average stock".
2. **Run one regression across stocks per day.** Regress the day's stock returns on the exposures. The slopes are that day's **factor returns**. The residuals are that day's specific returns.
3. **Estimate $F$.** Take the history of the factor returns and compute their covariance matrix. Recent days usually get more weight.
4. **Estimate $D$.** Take each stock's history of specific returns and compute its variance.

Each factor return from step 2 is the return of a real portfolio. This portfolio has an exposure of 1 to its own factor and 0 to every other factor. It is called a **pure factor portfolio**. So "the momentum factor returned 0.3%" is a statement about something you could hold.

### What you do with the model
- **Predict risk.** For any portfolio: compute its factor exposures, apply $F$, and add the specific part.
- **Decompose risk.** See how much of the variance comes from each factor and how much is specific.
- **Find hidden bets.** A portfolio of "stock picks" can carry a large exposure that nobody chose.
- **Hedge or neutralise.** Set the unwanted exposures to zero ([[Beta and Sector Neutralization]]).
- **Optimise.** The matrix has a stable inverse, so a mean-variance optimiser can use it ([[Mean-Variance Optimization]]).
- **Define alpha.** The specific return is what a stock-picking signal should forecast ([[Residual Returns]]).

The next figure decomposes a long-short portfolio. Its signal leans on momentum, and the signal's owner did not know it.

![[Attachments/Factor Risk Models/risk-decomposition.svg]]
*What to notice: 67% of the raw portfolio's variance comes from one factor, momentum. Only 30% comes from the stock picks. The factor-neutral version keeps most of the stock-level risk and drops the rest. Its total risk is half as large.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> rng = np.random.default_rng(0)
> n, k = 200, 5
> names = ["Market", "Size", "Value", "Momentum", "Volatility"]
> B = np.column_stack([np.ones(n), rng.normal(size=(n, k - 1))])            # exposures of each stock
> F = np.diag((np.array([0.16, 0.05, 0.05, 0.08, 0.06])) ** 2)              # factor covariance, yearly
> d = rng.uniform(0.15, 0.45, n) ** 2                                       # specific variances, yearly
>
> score = rng.normal(size=n) + 0.4 * B[:, 3]             # a signal that leans on momentum without saying so
> raw = score / np.abs(score).sum()                      # long-short portfolio, 100% gross
> A = B / d[:, None]
> neutral = raw - A @ np.linalg.inv(B.T @ A) @ B.T @ raw # remove every factor exposure at the lowest cost in risk
>
> def parts(w):
>     x = B.T @ w                                        # factor exposures of the portfolio
>     return np.append(x * (F @ x), w ** 2 @ d)          # variance from each factor, then specific variance
>
> p_raw, p_neu = parts(raw), parts(neutral)
> scale = 100 / p_raw.sum()                              # show everything as % of the raw portfolio's variance
>
> fig, ax = plt.subplots(figsize=(8.6, 4.2))
> x, h = np.arange(k + 1), 0.38
> ax.bar(x - h / 2, scale * p_raw, h, color=BLUE, label=f"Raw portfolio (risk {100 * np.sqrt(p_raw.sum()):.1f}% a year)")
> ax.bar(x + h / 2, scale * p_neu, h, color=ORANGE, label=f"Factor-neutral portfolio (risk {100 * np.sqrt(p_neu.sum()):.1f}% a year)")
> ax.axhline(0, color=AXIS, lw=1)
> ax.text(3 - h / 2, scale * p_raw[3] + 1.5, f"{scale * p_raw[3]:.0f}%", ha="center", color=INK, fontsize=10.5)
> ax.text(5 - h / 2, scale * p_raw[5] + 1.5, f"{scale * p_raw[5]:.0f}%", ha="center", color=INK, fontsize=10.5)
> ax.text(5 + h / 2, scale * p_neu[5] + 1.5, f"{scale * p_neu[5]:.0f}%", ha="center", color=INK, fontsize=10.5)
> ax.set_xticks(x); ax.set_xticklabels(names + ["Specific\n(stock-level)"])
> ax.set_ylabel("Share of the raw portfolio's variance, %"); ax.set_ylim(-3, 75)
> ax.grid(axis="x", visible=False)
> ax.set_title("Where the risk of a long-short portfolio comes from")
> ax.legend(loc="upper left")
> save(fig, "Factor Risk Models", "risk-decomposition")
> ```

Move the sliders. Start with the two stocks from the Simple Example. Then set A to +40% and B to −60%, and change the market's volatility.

```dataviewjs
// Try it: stock A has beta 1.2 and 20% own risk. Stock B has beta 0.8 and 30% own risk.
const dark = document.body.classList.contains("theme-dark");
const C = dark
  ? { fac: "#3987e5", spec: "#d95926", tot: "#898781", ink: "#f0efec", ink2: "#c3c2b7", grid: "#2c2c2a",
      surface: "#1a1a19", ring: "rgba(255,255,255,0.10)" }
  : { fac: "#2a78d6", spec: "#eb6834", tot: "#898781", ink: "#0b0b0b", ink2: "#52514e", grid: "#e1e0d9",
      surface: "#fcfcfb", ring: "rgba(11,11,11,0.10)" };
const root = dv.container.createDiv();
root.style.cssText = `position:relative;max-width:580px;padding:12px 14px;border-radius:8px;background:${C.surface};` +
  `border:1px solid ${C.ring};color:${C.ink};font:13px system-ui,-apple-system,"Segoe UI",sans-serif`;

const controls = root.createDiv();
controls.style.cssText = "display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:6px 18px";
const slider = (label, min, max, step, value, fmt) => {
  const wrap = controls.createEl("label");
  wrap.style.cssText = `display:flex;gap:6px;align-items:center;color:${C.ink2}`;
  wrap.createSpan({ text: label }).style.cssText = "flex:0 0 8.5em";
  const input = wrap.createEl("input", { type: "range" });
  Object.assign(input, { min, max, step, value });
  input.style.cssText = "flex:1;min-width:60px";
  const out = wrap.createSpan();
  out.style.cssText = `min-width:3.2em;text-align:right;color:${C.ink};font-variant-numeric:tabular-nums`;
  return { input, out, fmt };
};
const signed = v => `${v > 0 ? "+" : ""}${v}%`;
const sA = slider("Weight of A", -100, 100, 5, 50, signed);
const sB = slider("Weight of B", -100, 100, 5, 50, signed);
const sM = slider("Market volatility", 5, 40, 1, 15, v => `${v}%`);

const legend = root.createDiv();
legend.style.cssText = `display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 2px;color:${C.ink2};font-size:12px`;
[[C.fac, "factor risk (market)"], [C.spec, "specific risk"], [C.tot, "total risk"]].forEach(([color, text]) => {
  const s = legend.createSpan();
  s.innerHTML = `<svg width="12" height="12"><rect width="12" height="12" rx="2" fill="${color}"/></svg> `;
  s.appendText(text);
});

const NS = "http://www.w3.org/2000/svg", W = 540, rowH = 30, top = 8, H = top + 3 * rowH + 26, x0 = 70, x1 = 520, XMAX = 90;
const sx = v => x0 + (x1 - x0) * Math.min(v, XMAX) / XMAX;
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
for (let v = 0; v <= XMAX; v += 15) {
  mk("line", { x1: sx(v), x2: sx(v), y1: top, y2: top + 3 * rowH, stroke: C.grid, "stroke-width": 1 });
  mk("text", { x: sx(v), y: top + 3 * rowH + 16, "text-anchor": "middle", fill: C.ink2, "font-size": 11 }).textContent = `${v}%`;
}
["Factor", "Specific", "Total"].forEach((n, i) => mk("text", { x: x0 - 8, y: top + i * rowH + rowH / 2 + 4, "text-anchor": "end", fill: C.ink2, "font-size": 12 }).textContent = n);
const marks = mk("g", {});
const tip = root.createDiv();
tip.style.cssText = `position:absolute;pointer-events:none;display:none;padding:6px 8px;border-radius:6px;` +
  `background:${C.surface};border:1px solid ${C.ring};box-shadow:0 2px 8px rgba(0,0,0,.15);color:${C.ink};` +
  `font-size:12px;line-height:1.4;white-space:nowrap`;
const readout = root.createDiv();
readout.style.cssText = `margin-top:4px;color:${C.ink2};line-height:1.55`;

function draw() {
  const a = Number(sA.input.value), b = Number(sB.input.value), m = Number(sM.input.value);
  [[sA, a], [sB, b], [sM, m]].forEach(([s, v]) => { s.out.textContent = s.fmt(v); });
  const beta = (a * 1.2 + b * 0.8) / 100, fac = Math.abs(beta) * m;
  const spec = Math.sqrt((a * 0.20) ** 2 + (b * 0.30) ** 2), tot = Math.sqrt(fac * fac + spec * spec);
  const share = tot > 0 ? 100 * fac * fac / (tot * tot) : 0;
  marks.replaceChildren();
  [["Factor risk", fac, C.fac, "beta x market volatility"], ["Specific risk", spec, C.spec, "the two stocks' own risks, added in squares"],
    ["Total risk", tot, C.tot, "square root of (factor squared + specific squared)"]].forEach(([name, v, color, how], i) => {
    const y = top + i * rowH;
    if (v > 0) mk("rect", { x: x0, y: y + 5, width: sx(v) - x0, height: rowH - 10, fill: color }, marks);
    mk("text", { x: sx(v) + 6, y: y + rowH / 2 + 4, fill: C.ink, "font-size": 12 }, marks).textContent = `${v.toFixed(1)}%${v > XMAX ? " (off the chart)" : ""}`;
    const hit = mk("rect", { x: 0, y, width: W, height: rowH, fill: "transparent" }, marks);
    hit.addEventListener("mouseenter", () => {
      tip.innerHTML = `<b>${name}: ${v.toFixed(1)}% a year</b><br>${how}`;
      const box = svg.getBoundingClientRect(), rbox = root.getBoundingClientRect(), k = box.width / W;
      tip.style.left = `${box.left - rbox.left + (x0 + 40) * k}px`;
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
  if (tot === 0) { line("The portfolio is empty.", true); return; }
  line(`Market exposure (beta) ${beta.toFixed(2)}. Total risk ${tot.toFixed(1)}% a year.`, true);
  line(`Factor ${fac.toFixed(1)}% and specific ${spec.toFixed(1)}% give ${tot.toFixed(1)}%. The variances add up, not the volatilities.`);
  line(`Share of the variance that comes from the market: ${share.toFixed(0)}%.`);
  line(Math.abs(beta) < 0.005 ? "The portfolio is beta-neutral. In this model, the market's volatility does not change its risk."
    : share > 50 ? "Most of the risk comes from the market. If the market's volatility doubles, this risk almost doubles."
    : "Most of the risk is specific to the two stocks. More stocks would spread it. The market part would stay.");
}
[sA, sB, sM].forEach(s => s.input.addEventListener("input", draw));
draw();
```

### How to check a risk model
A risk model makes forecasts, so you can test it. Take a portfolio and record two things each day: the predicted volatility and the return that followed. Divide the return by the predicted volatility. If the model is right, these ratios have a standard deviation of about 1. This number is the **bias statistic**.
- Above 1: the model predicts too little risk.
- Below 1: the model predicts too much risk.

Test many kinds of portfolios: single stocks, sectors, random long-short baskets and optimised portfolios. Optimised portfolios are the hardest test. An optimiser prefers the directions where the model sees little risk. Some of those directions only look quiet because of estimation error. So risk models usually predict too little risk for optimised portfolios.

### Where risk models fail
- **A missing factor.** Suppose many of your stocks share a driver that the model does not have. The model then files that risk under "specific" and assumes that it diversifies away. It does not. The portfolio looks safe and is not.
- **Alpha outside the model.** If your signal is not one of the model's factors, the optimiser sees part of it as almost free of risk. It loads up on that part ([[From Alpha to Portfolio Weights]]).
- **Regime changes.** In a crisis, factor volatilities jump and correlations rise. A model built on calm data reacts with a delay ([[Regime Changes and Non-Stationarity]]).
- **Crowding.** If many funds hold the same positions and sell together, stocks move together for a reason that no fundamental factor shows. August 2007 is the standard example ([[Factor Crowding]]).
- **Events.** Specific risk jumps around earnings days. An average over history misses that.
- **Horizon.** A model built on daily returns can misjudge risk over a month, because daily returns are not independent.

### Risk factors and alpha factors are different things
- A **risk factor** explains why stocks move together. It needs a volatile return. It does not need a positive average return.
- An **alpha factor** predicts returns. It needs a positive average return after costs.

Some factors are both, such as momentum. The usual rule for a stock-picking fund has two parts. Stay neutral to the risk factors that you do not forecast. Take your risk in the specific part. Multi-manager funds usually require that most of a team's risk is specific.

*QIS note: on the sell side, "factor" often means a risk premium that an index harvests. In a risk model, "factor" means a source of common movement. The words are the same, and the purpose is different.*

### Two examples
- **Equity.** A long-short portfolio is dollar-neutral, and its manager calls it "market-neutral". The risk model shows a beta of 0.15 and a momentum exposure of 0.5. In a month when momentum falls 8%, the portfolio loses about 4% from that exposure alone. The stock picks did not cause that loss.
- **Prediction market.** Take contracts on 20 state elections. They look like 20 separate bets. But one national swing moves every state in the same direction. Model each state's margin as "loading × national swing + state-specific error". Then 20 positions on the same side are close to one large bet on the national swing. *Research caveat: you estimate the loadings from a handful of past elections. Binary payoffs also turn a small swing into a jump from 0 to 1. So simulate the swing and count the outcomes; do not trust a covariance matrix of payoffs* ([[Election Forecasting Models]]).

> [!tip] Explain it back (about 30 seconds)
> "A factor risk model says that stocks move together because of a few common drivers: the market, industries, and styles like size or momentum. Each stock's return is its exposures times the factor returns, plus a specific return of its own. Specific returns of different stocks are assumed to be unrelated. So two stocks covary only through the factors they share. That gives the covariance matrix the form B F B-transpose plus D. I need the exposures, a small factor covariance matrix, and one specific variance per stock. That is thousands of numbers, where a full matrix needs millions, so the estimate is stable and I can use it in an optimiser. For any portfolio I get its factor exposures and split its risk into factor risk and specific risk. The danger is a missing factor. Its risk hides in the specific part, where the model wrongly assumes that it diversifies away."

## Definition and Key Results

Notation: there are $N$ stocks and $K$ factors, with $K$ much smaller than $N$.

**1. The model.**
$$r_i = \sum_{k=1}^{K} B_{ik}\, f_k + \varepsilon_i \qquad\text{or, for all stocks at once,}\qquad \mathbf{r} = B\,\mathbf{f} + \boldsymbol{\varepsilon}$$
- **$r_i$:** the return of stock $i$ in one period, above the cash rate.
- **$f_k$:** the return of factor $k$ in that period.
- **$B_{ik}$:** the exposure of stock $i$ to factor $k$.
- **$\varepsilon_i$:** the specific return of stock $i$.
- **$B$:** the $N \times K$ table of all exposures.

In words: each stock's return is what the factors give it through its exposures, plus a part of its own.

The model assumes that specific returns are unrelated to the factors and to each other.

**2. The covariance matrix.**
$$\Sigma = B\, F\, B^\top + D$$
- **$\Sigma$:** the $N \times N$ covariance matrix of the stock returns.
- **$F$:** the $K \times K$ covariance matrix of the factor returns.
- **$D$:** a diagonal matrix with the specific variances $d_1, \dots, d_N$.
- **$B\,F\,B^\top$:** the part of the covariance that comes from the factors.

In words: stocks covary through shared factors only, and each stock adds its own variance on the diagonal.

For two different stocks, $\text{Cov}(r_i, r_j) = \mathbf{b}_i^\top F\, \mathbf{b}_j$, where $\mathbf{b}_i$ is the row of exposures of stock $i$.

**3. The one-factor case.**
$$\text{Var}(r_i) = \beta_i^2 \sigma_m^2 + d_i \qquad\qquad \text{Cov}(r_i, r_j) = \beta_i\, \beta_j\, \sigma_m^2$$
- **$\beta_i$:** the exposure of stock $i$ to the single factor, the market.
- **$\sigma_m^2$:** the variance of the market return.
- **$d_i$:** the specific variance of stock $i$.

In words: a stock's variance is its market part plus its own part. Two stocks covary by the product of their betas times the market variance.

**4. The risk of a portfolio.**
$$\mathbf{x} = B^\top \mathbf{w} \qquad\qquad \sigma_p^2 = \mathbf{x}^\top F\, \mathbf{x} + \sum_{i=1}^{N} w_i^2\, d_i$$
- **$\mathbf{w}$:** the portfolio weights.
- **$\mathbf{x}$:** the portfolio's exposures, one number per factor.
- **$\mathbf{x}^\top F\,\mathbf{x}$:** the factor variance of the portfolio.
- **$\sum_i w_i^2 d_i$:** the specific variance of the portfolio.

In words: first find what the portfolio is exposed to. Its variance is the variance of those exposures plus the stock-level variance.

**5. How many numbers.**
$$\underbrace{\frac{N(N+1)}{2}}_{\text{full matrix}} \qquad\text{against}\qquad \underbrace{\frac{K(K+1)}{2} + N}_{\text{factor model}}$$
- **$N(N+1)/2$:** the number of different entries of a full covariance matrix.
- **$K(K+1)/2$:** the number of different entries of $F$.
- **$N$:** the number of specific variances.

In words: the factor model replaces a count that grows with $N^2$ by a count that grows with $N$.

For $N = 3{,}000$ and $K = 70$: 4,501,500 against 5,485. In a fundamental model the exposures are observed, so they are not in the count.

**6. Diversification has a floor.** For $N$ stocks with equal weights:
$$\sigma_p^2 = \bar\beta^{\,2} \sigma_m^2 + \frac{\bar d}{N}$$
- **$\bar\beta$:** the average beta of the stocks.
- **$\bar d$:** the average specific variance.
- **$N$:** the number of stocks.

In words: more stocks shrink the specific part toward zero. The factor part stays.

At the extremes: with one stock, specific risk usually dominates. With thousands of stocks in a long-only portfolio, almost all risk is factor risk.

**7. Factor returns from a cross-sectional regression.**
$$\hat{\mathbf{f}}_t = (B^\top W B)^{-1} B^\top W\, \mathbf{r}_t$$
- **$\mathbf{r}_t$:** the returns of all stocks on day $t$.
- **$W$:** a diagonal matrix of regression weights. Large and quiet stocks get more weight.
- **$\hat{\mathbf{f}}_t$:** the estimated factor returns on day $t$.

In words: on each day, find the factor returns that best explain that day's stock returns, given the exposures.

Each row of $(B^\top W B)^{-1} B^\top W$ is a set of portfolio weights. That portfolio is the pure factor portfolio of one factor.

**8. Risk by source.**
$$\sigma_p^2 = \sum_{k=1}^{K} x_k\, (F\mathbf{x})_k + \sum_{i=1}^{N} w_i^2\, d_i$$
- **$x_k$:** the portfolio's exposure to factor $k$.
- **$(F\mathbf{x})_k$:** the covariance of factor $k$ with the portfolio's whole factor return.
- **$x_k (F\mathbf{x})_k$:** the contribution of factor $k$ to the variance.

In words: the variance splits into one piece per factor and one specific piece. The pieces add up to the total.

A piece can be negative, when a factor exposure hedges the others. See [[Risk Decomposition and Marginal Contribution]].

**9. The bias statistic.**
$$z_t = \frac{r_{p,t}}{\hat\sigma_{p,t}} \qquad\qquad \text{bias statistic} = \text{standard deviation of } z_t$$
- **$r_{p,t}$:** the return of the portfolio in period $t$.
- **$\hat\sigma_{p,t}$:** the volatility that the model predicted for that period, before it started.
- **$z_t$:** the return in units of predicted risk.

In words: if the forecasts are right, the scaled returns have a standard deviation of 1.

With $T$ periods, sampling noise alone gives a range of about $1 \pm \sqrt{2/T}$.

> [!note]- Advanced: estimation details and links to theory
> - **A fast inverse.** The Woodbury identity gives $\Sigma^{-1} = D^{-1} - D^{-1} B\,(F^{-1} + B^\top D^{-1} B)^{-1} B^\top D^{-1}$. You invert a $K \times K$ matrix and a diagonal one, not an $N \times N$ matrix ([[Woodbury Identity]]).
> - **Weights in the regression.** The specific variances differ across stocks, so the regression in result 7 is a weighted least squares problem. Vendors often weight by the square root of market value ([[Weighted and Generalized Least Squares]]).
> - **Recent data count more.** $F$ and $D$ are usually exponentially weighted averages. Volatilities get a short half-life and correlations a longer one. Factor returns can be autocorrelated, so the estimate is corrected for that ([[Newey-West Standard Errors]]).
> - **Industry flags and the market.** A market factor plus a full set of industry flags is collinear, because the flags add up to the market column. Models add one restriction, for example that the industry factor returns average to zero ([[Multicollinearity]]).
> - **Statistical factors.** PCA takes the top eigenvectors of the sample covariance matrix as factors. The other eigenvalues are mostly noise ([[Principal Component Analysis]], [[Eigenvalues and Eigenvectors]]).
> - **Shrinkage as an alternative.** Ledoit and Wolf shrink the sample matrix toward a simple target. A one-factor model is a common target ([[Covariance Estimation and Shrinkage]]).
> - **Theory.** The same linear structure appears in asset pricing. There the question is which exposures earn a return premium ([[Arbitrage Pricing Theory]], [[Fama-French Factor Models]]).
> - **Noise in the factor returns.** A factor return from a regression contains a little specific noise. Its variance is about the true factor variance plus the average specific variance divided by $N$.

## Derivation

**Why $\Sigma = BFB^\top + D$.** Write each return as its factor part plus its specific part. The covariance of two returns then has four pieces. Two of them pair a factor part with a specific part, and these are zero by assumption. One pairs the two factor parts, which gives $BFB^\top$. One pairs the two specific parts. That is zero for different stocks and $d_i$ for a stock with itself.

**Why diversification has a floor.** In an equal-weight portfolio each weight is $1/N$. The specific variance is the sum of $N$ terms, each of size $d_i/N^2$. So it shrinks like $1/N$. The factor part depends on the average exposure, and an average does not shrink.

**Why a regression slope is a portfolio.** The slope estimates are a fixed table of numbers times the day's stock returns. Any "numbers times returns" is the return of a portfolio with those numbers as weights.

> [!note]- Full derivation (covariance matrix, portfolio variance, pure factor portfolios, the Woodbury inverse)
> **Covariance matrix.** With $\mathbf{r} = B\mathbf{f} + \boldsymbol{\varepsilon}$ and mean-zero terms for simplicity,
> $$\Sigma = E[\mathbf{r}\mathbf{r}^\top] = B\,E[\mathbf{f}\mathbf{f}^\top]\,B^\top + B\,E[\mathbf{f}\boldsymbol{\varepsilon}^\top] + E[\boldsymbol{\varepsilon}\mathbf{f}^\top]\,B^\top + E[\boldsymbol{\varepsilon}\boldsymbol{\varepsilon}^\top].$$
> The two middle terms are zero, because factors and specific returns are uncorrelated. The first is $BFB^\top$. The last is $D$, which is diagonal because specific returns of different stocks are uncorrelated.
>
> **Portfolio variance.** $\sigma_p^2 = \mathbf{w}^\top\Sigma\mathbf{w} = \mathbf{w}^\top B F B^\top \mathbf{w} + \mathbf{w}^\top D \mathbf{w} = \mathbf{x}^\top F \mathbf{x} + \sum_i w_i^2 d_i$, with $\mathbf{x} = B^\top\mathbf{w}$. The factor term is $\mathbf{x}^\top(F\mathbf{x}) = \sum_k x_k (F\mathbf{x})_k$, which is result 8.
>
> **Equal weights, one factor.** With $w_i = 1/N$: $x = \frac{1}{N}\sum_i \beta_i = \bar\beta$ and $\sum_i w_i^2 d_i = \frac{1}{N^2}\sum_i d_i = \bar d/N$.
>
> **Pure factor portfolios.** Let $P = (B^\top W B)^{-1} B^\top W$, a $K \times N$ matrix. Then $\hat{\mathbf{f}} = P\,\mathbf{r}$, so row $k$ of $P$ holds the weights of a portfolio whose return is $\hat f_k$. The exposures of these portfolios are $P B = (B^\top W B)^{-1} B^\top W B = I$. So portfolio $k$ has an exposure of 1 to factor $k$ and 0 to all other factors.
>
> **Woodbury inverse.** Multiply the claimed inverse by $\Sigma = D + BFB^\top$ and write $M = F^{-1} + B^\top D^{-1} B$:
> $$\left(D^{-1} - D^{-1}BM^{-1}B^\top D^{-1}\right)\left(D + BFB^\top\right) = I + D^{-1}BFB^\top - D^{-1}BM^{-1}B^\top - D^{-1}BM^{-1}B^\top D^{-1}BFB^\top.$$
> Factor the last two terms: $-D^{-1}BM^{-1}\left(F^{-1} + B^\top D^{-1}B\right)FB^\top = -D^{-1}BM^{-1}MFB^\top = -D^{-1}BFB^\top$. This cancels the second term, and the product is $I$.

## Worked Example

**Part 1: the two stocks, with the formulas.** $\sigma_m = 15\%$. A: $\beta = 1.2$, specific volatility 20%. B: $\beta = 0.8$, specific volatility 30%. Work in percent squared.
- $\text{Var}(A) = 1.2^2 \times 225 + 400 = 324 + 400 = 724$, so 26.9%.
- $\text{Var}(B) = 0.8^2 \times 225 + 900 = 144 + 900 = 1{,}044$, so 32.3%.
- $\text{Cov}(A, B) = 1.2 \times 0.8 \times 225 = 216$.
- Correlation: $216 / (26.9 \times 32.3) = 0.25$.

The model gives the correlation of the pair with no data on the pair itself.

**Part 2: the hedge.** You are long \$100 of A. How much B must you short to be beta-neutral? You need $1.2 \times 100 = 0.8 \times h$, so $h = \$150$. In weights that is 40% and −60%, as in the Simple Example.

**Part 3: two factors.** A portfolio has a market exposure of 0.1 and a momentum exposure of 0.8. The market's volatility is 15% and momentum's is 8%. Their correlation is −0.2. The portfolio's specific risk is 4%.
- Factor variance: $0.1^2 \times 15^2 + 0.8^2 \times 8^2 + 2 \times 0.1 \times 0.8 \times (-0.2) \times 15 \times 8 = 2.25 + 40.96 - 3.84 = 39.37$.
- Specific variance: $4^2 = 16$.
- Total: $\sqrt{39.37 + 16} = 7.4\%$.
- Momentum's piece: $40.96 - 1.92 = 39.04$, which is 70.5% of the total variance.
- Market's piece: $2.25 - 1.92 = 0.33$, which is 0.6%.
- Specific piece: 16, which is 28.9%.

The owner thinks of this as a stock-picking portfolio. Seventy percent of its risk is one style bet.

**Part 4: diversification.** Each stock has a beta of 1 and a specific volatility of 30%. The market's volatility is 15%.

| Stocks, equal weights | Specific risk | Factor risk | Total risk |
|---|---|---|---|
| 1 | 30.0% | 15% | 33.5% |
| 10 | 9.5% | 15% | 17.8% |
| 100 | 3.0% | 15% | 15.3% |
| 1,000 | 0.9% | 15% | 15.03% |

After 100 stocks, more names hardly help. The 15% of market risk stays.

**Part 5: the count.** For 3,000 stocks and 70 factors: $F$ has $70 \times 71 / 2 = 2{,}485$ numbers and $D$ has 3,000. The total is 5,485. The full matrix has $3{,}000 \times 3{,}001 / 2 = 4{,}501{,}500$.

**Part 6: a bias statistic.** Over 250 days, the scaled returns of a portfolio have a standard deviation of 1.30. The noise range is $1 \pm \sqrt{2/250} = 1 \pm 0.09$. So 1.30 is well outside. The model predicts about 30% too little risk for this portfolio.

## Common Mistakes

The three most common mistakes come first.

- **Trusting the risk number for an optimised portfolio.** The optimiser picks the directions where the model sees little risk. Part of that is estimation error. Expect the real risk to be higher.
- **Treating specific risk as safe.** "It diversifies away" is true only if it is really unrelated across stocks. A missing factor breaks that. For a concentrated long-short book, specific risk is also most of the total.
- **Mixing up risk factors and alpha factors.** A risk factor needs volatility, not a return premium. A factor in the risk model is not a recommendation to hold it.
- **"Beta-neutral" read as "factor-neutral".** A portfolio with zero market beta can still carry large sector, size or momentum exposures.
- **"Dollar-neutral" read as "beta-neutral".** Equal dollars long and short give zero beta only if both sides have the same beta.
- **Exposures that look ahead.** Exposures must use only data that were known on the day. A book value that was published later creates a false backtest ([[Point-in-Time Data]]).
- **Wrong universe or horizon.** A model built for large US stocks and daily returns is not a model for small caps or monthly holding periods.
- **Inverting a sample covariance matrix with many stocks.** With fewer days than stocks it has no inverse. With a few more, the result is badly wrong.
- **Neutralising everything.** If your alpha lives in a factor, a full neutralisation removes the alpha too.

## Python

```python
import numpy as np

rng = np.random.default_rng(0)
n, t = 200, 250                                   # stocks, days of history
names = ["market", "size", "value", "momentum", "volatility"]
k = len(names)

# The true world: every stock has known exposures to five factors, plus its own risk
B = np.column_stack([np.ones(n), rng.normal(size=(n, k - 1))])    # exposures: 1 to the market, z-scores to the styles
factor_vol = np.array([0.16, 0.05, 0.05, 0.08, 0.06]) / np.sqrt(252)   # daily volatility of each factor
F_true = np.diag(factor_vol ** 2)
spec_vol = rng.uniform(0.15, 0.45, n) / np.sqrt(252)              # daily specific volatility of each stock
Sigma_true = B @ F_true @ B.T + np.diag(spec_vol ** 2)

f = rng.normal(size=(t, k)) * factor_vol                          # factor returns, day by day
r = f @ B.T + rng.normal(size=(t, n)) * spec_vol                  # stock returns

# 1. Build the model: one regression across stocks per day gives that day's factor returns
f_hat = r @ B @ np.linalg.inv(B.T @ B)                            # all days at once
resid = r - f_hat @ B.T
F_hat = np.cov(f_hat.T)
D_hat = resid.var(axis=0, ddof=k)
Sigma_factor = B @ F_hat @ B.T + np.diag(D_hat)
Sigma_sample = np.cov(r.T)
print("factor volatility, % a year (true -> estimated)")
for i, name in enumerate(names):
    print(f"  {name:<10} {100 * factor_vol[i] * np.sqrt(252):5.1f} -> {100 * np.sqrt(252 * F_hat[i, i]):5.1f}")
print(f"numbers to estimate: sample covariance {n * (n + 1) // 2:,}, factor model {k * (k + 1) // 2 + n:,}")

# 2. The test: build a minimum-variance portfolio from each estimate, then look at its TRUE risk
ann = lambda var: 100 * np.sqrt(252 * var)
for label, S in (("sample covariance", Sigma_sample), ("factor model", Sigma_factor)):
    w = np.linalg.solve(S, np.ones(n)); w /= w.sum()
    print(f"min-variance portfolio from the {label:<18} predicted risk {ann(w @ S @ w):4.1f}%, true risk {ann(w @ Sigma_true @ w):4.1f}%")

# 3. Use the model: where does the risk of a long-short portfolio come from?
score = rng.normal(size=n) + 0.4 * B[:, 3]                        # a signal that leans on momentum
w = score / np.abs(score).sum()                                   # 100% gross, long-short
x = B.T @ w                                                       # factor exposures of the portfolio
factor_part = x * (F_hat @ x)                                     # contribution of each factor to the variance
spec_part = w ** 2 @ D_hat
total = factor_part.sum() + spec_part
print(f"long-short portfolio: predicted risk {ann(total):.1f}% a year")
for i, name in enumerate(names):
    print(f"  {name:<10} exposure {x[i]:+.2f}, share of variance {100 * factor_part[i] / total:5.1f}%")
print(f"  {'specific':<10}                share of variance {100 * spec_part / total:5.1f}%")

assert abs(total - w @ Sigma_factor @ w) < 1e-12
```

Expected output:
```
factor volatility, % a year (true -> estimated)
  market      16.0 ->  15.7
  size         5.0 ->   5.6
  value        5.0 ->   5.6
  momentum     8.0 ->   8.5
  volatility   6.0 ->   6.6
numbers to estimate: sample covariance 20,100, factor model 215
min-variance portfolio from the sample covariance  predicted risk  7.4%, true risk 35.5%
min-variance portfolio from the factor model       predicted risk 15.7%, true risk 16.2%
long-short portfolio: predicted risk 4.8% a year
  market     exposure -0.06, share of variance   2.6%
  size       exposure +0.00, share of variance   0.0%
  value      exposure -0.02, share of variance   0.1%
  momentum   exposure +0.46, share of variance  62.6%
  volatility exposure +0.05, share of variance   0.1%
  specific                  share of variance  34.6%
```
What it shows:
- **Part 1.** One regression across stocks per day recovers the factor volatilities. The small factors read a little high, because each factor return carries some specific noise. The factor model needs 215 estimated numbers, against 20,100.
- **Part 2.** The portfolio built from the sample covariance matrix promises 7.4% and really has 35.5%. The portfolio built from the factor model promises 15.7% and has 16.2%.
- **Part 3.** A long-short portfolio from a signal with a hidden momentum lean gets 63% of its variance from momentum and 35% from stock-level risk.

## Why a Quant Cares

- **It is the risk input of every equity optimiser.** Mean-variance optimisation needs a covariance matrix that is stable and has an inverse ([[Mean-Variance Optimization]]).
- **It defines what alpha is.** Stock-picking signals are tested on specific returns, after the factors are removed ([[Residual Returns]]).
- **It is the language of risk limits.** Limits are set on factor exposures and on the share of specific risk.
- **It explains P&L.** Attribution splits each day's result into factor returns and stock selection ([[Performance Attribution]]).
- **It protects research from false discoveries.** A "new" signal is often an old factor in disguise. Regress it on the model's exposures first ([[Factor Zoo and Anomaly Replication]]).
- **It shows crowding and regime risk.** Large common exposures across funds are a risk that single-stock analysis cannot see.
- **Interviews.** Expect "why not the sample covariance matrix?", the formula $BFB^\top + D$, the three model types, and "what if a factor is missing?".

## Interview Questions

> [!question]- Explain a factor risk model from the basics. Why not use the sample covariance matrix?
> Stocks move together because of a few common drivers: the market, industries and styles. A factor model writes each stock's return as its exposures times the factor returns, plus a specific return. Specific returns of different stocks are assumed to be unrelated. Then the covariance matrix is $BFB^\top + D$. The sample covariance matrix of 3,000 stocks has 4.5 million entries, and I have a few hundred days of data. With fewer days than stocks it is singular, and in any case it is very noisy. An optimiser bets on that noise. The factor model needs a few thousand numbers, so it is stable and can be inverted.

> [!question]- Write the covariance matrix under a factor model. What are the assumptions?
> $\Sigma = BFB^\top + D$. $B$ is the $N \times K$ matrix of exposures. $F$ is the $K \times K$ covariance matrix of the factor returns. $D$ is diagonal and holds the specific variances. There are two assumptions. Specific returns are uncorrelated with the factor returns. Specific returns of different stocks are uncorrelated with each other. The second one is the strong one. It says that all common movement goes through the factors.

> [!question]- Market volatility is 15%. Stock A has beta 1.2 and specific volatility 20%. Stock B has beta 0.8 and specific volatility 30%. What is their correlation? How do you hedge a long position in A with B?
> $\text{Var}(A) = 1.44 \times 225 + 400 = 724$, so 26.9%. $\text{Var}(B) = 0.64 \times 225 + 900 = 1{,}044$, so 32.3%. The covariance is $1.2 \times 0.8 \times 225 = 216$. The correlation is $216/(26.9 \times 32.3) = 0.25$. To remove the market exposure of \$100 of A, I short $1.2/0.8 \times 100 = \$150$ of B. The hedged position has no factor risk in this model. But it has a lot of specific risk, because B's specific volatility is high and I hold a large amount of it.

> [!question]- What are the three types of factor models? Which would you use for an equity portfolio?
> Macroeconomic models take known factor returns, such as the market or oil, and estimate each stock's betas over time. Fundamental models take known exposures, such as industry and style characteristics, and estimate factor returns with a regression across stocks each day. Statistical models estimate both from the returns, usually with PCA. For an equity portfolio I would use a fundamental model. Its exposures are current, and I can explain every factor. I would check it with a statistical model, to find common risk that the fundamental factors miss.

> [!question]- In a fundamental model, how are factor returns estimated? What are they in economic terms?
> Each day I regress the returns of all stocks on their exposures. The slopes are the factor returns of that day. The regression is weighted, because stocks have different specific variances. Each slope is a fixed weighted sum of stock returns, so it is the return of a portfolio. That portfolio has an exposure of 1 to its own factor and 0 to all others. It is called a pure factor portfolio. So a factor return is the return of a tradable long-short portfolio.

> [!question]- What breaks if the model misses a factor that your portfolio is exposed to?
> The model treats the missing factor's risk as specific risk. It assumes that this risk is unrelated across stocks. So it predicts that the risk shrinks as I add names. In truth the stocks share that driver, and the risk does not shrink. My predicted risk is too low, and my "neutral" portfolio has a real common bet. An optimiser makes it worse, because it favours positions that look cheap in risk. I would look for the problem in the residuals. If they are correlated across my holdings, or if a principal component of the residuals is large, a factor is missing.

> [!question]- How do you test a risk model?
> Out of sample, with the bias statistic. For a test portfolio I divide each period's return by the volatility that the model predicted in advance. The standard deviation of these ratios should be about 1, within $\sqrt{2/T}$. Above 1 means that the model predicts too little risk. I test many portfolios: single stocks, industries, style portfolios, random long-short baskets and optimised portfolios. I also test over calm and stressed periods separately. A model can be right on average and wrong when it matters.

> [!question]- Your portfolio is beta-neutral, and it still lost money in a market sell-off. Give possible reasons.
> - **Other factors.** It may have had exposure to momentum, size, volatility or a sector, and those factors fell in the sell-off.
> - **Betas changed.** Betas are estimates from calm data. In a sell-off, the betas of the longs and shorts can move apart.
> - **Crowding.** If other funds held similar positions and cut them, my longs fell and my shorts rose for a reason outside the model.
> - **Liquidity.** Less liquid stocks fall more when everybody sells, whatever their beta.
> - **Plain specific losses.** Stock-level risk is still there.
>
> I would run the attribution: factor by factor first, then the specific part.

## Flashcards
#flashcards/portfolio-risk

What is a factor risk model, in one sentence?::A model that explains the co-movement of many stocks with a few common factor returns, plus an unrelated specific return for each stock.

Covariance matrix under a factor model::$\Sigma = BFB^\top + D$: exposures, factor covariance matrix and a diagonal matrix of specific variances.

What is the key assumption of a factor risk model?::Specific returns are uncorrelated across stocks (and with the factors), so stocks covary only through shared factors.

How many numbers for 3,000 stocks: full matrix against a 70-factor model?::4,501,500 against 5,485 ($K(K+1)/2 + N$).

Portfolio variance under a factor model::$\mathbf{x}^\top F\mathbf{x} + \sum_i w_i^2 d_i$ with exposures $\mathbf{x} = B^\top\mathbf{w}$: factor variance plus specific variance.

Name the three types of factor models.
?
Macroeconomic (known factor returns, estimated betas). Fundamental (known exposures, factor returns from a cross-sectional regression). Statistical (both estimated from returns, with PCA).

How are factor returns estimated in a fundamental model?::With one weighted regression across all stocks per day: stock returns on exposures. Each slope is the return of a pure factor portfolio.

What happens to specific and factor risk as you add stocks?::Specific variance shrinks like $1/N$. Factor risk does not shrink: it depends on the average exposure.

What goes wrong if a factor is missing from the model?::Its risk is counted as specific and assumed to diversify away. Predicted risk is too low, and "neutral" portfolios carry a hidden common bet.

What is the bias statistic?::The standard deviation of returns divided by predicted volatility. It should be about 1; above 1 means that the model predicts too little risk.

Risk factor against alpha factor::A risk factor explains co-movement and needs volatility. An alpha factor predicts returns and needs a positive average return.

One-factor model: covariance of two stocks::$\beta_i\,\beta_j\,\sigma_m^2$.

## Related
- [[Fundamental Factor Models]]: the cross-sectional model in detail.
- [[Statistical Factor Models]]: factors from PCA.
- [[Covariance Estimation and Shrinkage]]: the other standard way to tame a covariance matrix.
- [[Residual Returns]]: the specific returns that alpha signals forecast.
- [[Risk Decomposition and Marginal Contribution]]: splitting portfolio risk by source.
- [[Beta and Sector Neutralization]]: removing factor exposures from a portfolio.
- [[Mean-Variance Optimization]] and [[From Alpha to Portfolio Weights]]: where the risk model is used.
- [[Performance Attribution]]: explaining returns with the same factors.
- [[Fama-French Factor Models]] and [[Arbitrage Pricing Theory]]: the asset-pricing view of factors.
- [[Principal Component Analysis]] and [[Woodbury Identity]]: the linear algebra behind statistical factors and the fast inverse.
- [[Fama-MacBeth Regressions]]: cross-sectional regressions used to test factor premia.
- [[Factor Crowding]]: common risk that a model may not show.

## Sources
- [[Active Portfolio Management]]: Grinold and Kahn. The classic treatment of multiple-factor risk models for equity portfolios.
- [[The Elements of Quantitative Investing]]: Paleologo. A modern, detailed treatment of factor models and their estimation.
- [[Quantitative Portfolio Management]]: Isichenko. Risk models from a practitioner's view.
- [[Common Risk Factors in the Returns on Stocks and Bonds]]: Fama and French (1993), the best-known time-series factor model.
- [[Honey, I Shrunk the Sample Covariance Matrix]]: Ledoit and Wolf, the shrinkage alternative.
- B. Rosenberg, "Extra-Market Components of Covariance in Security Returns", *Journal of Financial and Quantitative Analysis* (1974): the origin of fundamental factor models.
- S. Ross, "The Arbitrage Theory of Capital Asset Pricing", *Journal of Economic Theory* (1976).
- G. Connor, "The Three Types of Factor Models: A Comparison of Their Explanatory Power", *Financial Analysts Journal* (1995).
- A. Khandani and A. Lo, "What Happened to the Quants in August 2007?", *Journal of Investment Management* (2007): crowding and common risk outside the models.

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
