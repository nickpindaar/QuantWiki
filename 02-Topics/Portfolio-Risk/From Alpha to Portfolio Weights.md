---
type: topic
subject: portfolio-risk
phase: 4
order: 21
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
prerequisites: ["[[Signal Normalization and Ranking]]", "[[Information Ratio and Information Coefficient]]", "[[Mean-Variance Optimization]]", "[[Residual Returns]]"]
aliases: ["Signal to Weights", "Signal to Portfolio", "Alpha Scaling", "Grinold Rule"]
---
# From Alpha to Portfolio Weights

> [!summary] TL;DR
> A signal gives an opinion on each stock. A portfolio needs a number of dollars in each stock. The path between them has four steps. First, give the score units: **alpha = IC × volatility × score**. Second, trade alpha against risk. If the stocks' own risks are unrelated, the best weight is in proportion to alpha divided by variance, which is score divided by volatility. Third, remove the bets that you did not mean to make (market, sector) and apply limits. Fourth, scale to the risk budget and trade toward the target with costs in mind. Simple rules get most of the way. An optimiser handles correlation and constraints, but it also magnifies errors in its inputs.

## Intuition

**The big idea.** A model gives opinions: "I like stock A more than stock B". A portfolio needs dollars: "put 2% in A and −1% in B". The step from opinions to dollars is **portfolio construction**. It asks three things. How strong is each opinion? How risky is each stock? Which bets overlap?

**Why it matters.** The same signal can make money or lose money, and this step decides which. A good signal with bad sizing puts most of the risk in a few wild stocks. It can also hide a large bet on the whole market that nobody chose.

**A real-life analogy.** A tipster gives you tips for ten horse races, and you have a fixed bankroll. You bet more on the strong tips. You bet less on races that are a lottery. You do not place five bets that all win or lose together. And you respect the bookmaker's limits and fees. These four habits are the four steps of this note.

## Simple Example

Your model scores four stocks. A score of +1 means "I like it". A score of −1 means "I dislike it". You also know how much each stock moves in a typical year.

| Stock | Score | Typical yearly move |
|---|---|---|
| A | +1 | 20% |
| B | +1 | 40% |
| C | −1 | 20% |
| D | −1 | 40% |

**Step 1: turn each score into an expected return.** Your model is right only a little more often than chance. So use a cautious rule: expected return = 0.05 × typical move × score.
- A: $0.05 \times 20\% \times 1 = 1\%$. B: $0.05 \times 40\% \times 1 = 2\%$.
- C: $-1\%$. D: $-2\%$.

Stock B gets a larger expected return than A, because B moves more.

**Step 2: divide by risk.** Bet more where the expected return is high and the risk is low. Divide each expected return by the square of the typical move.
- A: $1 / 20^2 = 0.0025$. B: $2 / 40^2 = 0.00125$.
- C: $-0.0025$. D: $-0.00125$.

**Step 3: rescale.** The four numbers add up to 0.0075 in absolute size. Divide each by 0.0075.
- A: +33.3%. B: +16.7%. C: −33.3%. D: −16.7%.

**Check the risk.** A position's risk is its weight times the stock's typical move.
- A: $33.3\% \times 20\% = 6.7\%$. B: $16.7\% \times 40\% = 6.7\%$.

The two risks are equal. That is the main result. Stocks with the same score get the same **risk**, not the same dollars. The wild stock B gets half the dollars of the calm stock A.

## Building Blocks

Six simple ideas are enough.

**1. Weights, long and short.** A **weight** is the share of your capital in one stock. A positive weight is a **long** position: you own the stock. A negative weight is a **short** position: you sold borrowed stock and gain if it falls. A **dollar-neutral** portfolio has weights that add up to zero. Example: +50% in A and −50% in C. See [[Leverage and Gross vs Net Exposure]].

**2. Score and z-score.** A **score** is the model's opinion as a number. A **z-score** rescales the scores of all stocks on one day, so that the average is 0 and the spread is 1. Example: scores 10, 20 and 30 become −1.22, 0 and +1.22. See [[Signal Normalization and Ranking]].

**3. Alpha.** **Alpha** is the return that you expect from a stock beyond what the market and other common factors explain. It has units, such as "1% a year". A score has no units. Example: "A will beat similar stocks by 1% this year". See [[Residual Returns]].

**4. Volatility and variance.** **Volatility** is the typical size of a stock's return, as a standard deviation. **Variance** is volatility squared. The risk of one position is its weight times the stock's volatility. Example: 10% of capital in a stock with 30% volatility is a 3% risk. See [[Expectation and Variance]].

**5. Correlation.** **Correlation** says how much two stocks move together, from −1 to +1. Unrelated risks partly cancel: their variances add up, not their volatilities. Example: two unrelated 3% risks give $\sqrt{3^2 + 3^2} = 4.2\%$, not 6%. See [[Covariance and Correlation]].

**6. The information coefficient.** The **information coefficient** (IC) is the correlation between your scores and the returns that follow. It measures skill. For one signal on stocks it is small, often a few percent. Example: an IC of 0.05 is already a good signal. See [[Information Ratio and Information Coefficient]].

## How It Works

```mermaid
flowchart LR
    S["Raw signal"] --> Z["Clean it and<br>standardise it<br>(z-score)"]
    Z --> A["Alpha =<br>IC × volatility × score"]
    A --> O["Trade alpha<br>against risk<br>(rule or optimiser)"]
    R["Risk model"] --> O
    O --> N["Neutralise and<br>apply limits"]
    N --> T["Scale to the<br>risk target"]
    T --> X["Trade toward<br>the target,<br>costs included"]
```

### Step 1: give the score units
An optimiser compares expected return with risk and with trading cost. Risk and cost are in return units. So the forecast must be in return units too. A raw score of "+1.3" means nothing next to a cost of "5 basis points".

The standard rule comes from Grinold:

> alpha = IC × volatility × score

Each term has a job.
- **Score.** The strength of the opinion, as a z-score.
- **Volatility.** The stock's own typical move. The same opinion means more return on a wild stock than on a calm one.
- **IC.** The skill. It shrinks the forecast toward zero. With no skill (IC = 0), every alpha is zero and you hold nothing.

Alphas from this rule are small. Take an IC of 0.05, a volatility of 30% a year and a score of +1. The alpha is $0.05 \times 30\% \times 1 = 1.5\%$ a year. *Small numbers are honest numbers here.*

### Step 2: three simple rules
You can build a portfolio with no optimiser at all.

| Rule | How | Good | Bad |
|---|---|---|---|
| **Top and bottom groups** | Buy the best 10%, short the worst 10%, equal dollars | Simple and robust to bad scores | Ignores the middle 80% and the size of each score |
| **Weight = score** | Dollars in proportion to the z-score | Uses every stock and every score | Volatile stocks dominate the risk |
| **Weight = score / volatility** | Risk in proportion to the z-score | Every opinion gets its fair share of risk | Needs a volatility estimate for each stock |

The second and third rules differ in one thing: who carries the risk. The figure shows six stocks. The model likes or dislikes each of them equally.

![[Attachments/From Alpha to Portfolio Weights/risk-scaling.svg]]
*What to notice: with weight = score, every stock gets the same dollars. But stock F, the wildest one, carries 49% of the risk. With weight = score / volatility, the dollars differ and every stock carries the same 16.7% of the risk. Also note the left panel: the orange weights do not add up to zero. Step 4 fixes that.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> names = ["A", "B", "C", "D", "E", "F"]
> vol = np.array([15, 20, 25, 30, 40, 60.0])          # volatility of each stock, % a year
> score = np.array([1, -1, 1, -1, 1, -1.0])           # the model likes A, C, E and dislikes B, D, F equally
>
> def to_weights(raw):
>     return 100 * raw / np.abs(raw).sum()            # scale to 100% gross
>
> w_equal, w_risk = to_weights(score), to_weights(score / vol)
> share = lambda w: 100 * (w * vol) ** 2 / ((w * vol) ** 2).sum()     # share of portfolio variance
>
> fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.2))
> x, h = np.arange(6), 0.38
> labels = [f"{n}\n{v:.0f}% vol" for n, v in zip(names, vol)]
> a.bar(x - h / 2, w_equal, h, color=BLUE, label="Weight in proportion to score")
> a.bar(x + h / 2, w_risk, h, color=ORANGE, label="Weight in proportion to score / volatility")
> a.axhline(0, color=AXIS, lw=1)
> a.set_xticks(x); a.set_xticklabels(labels); a.set_ylabel("Weight, % of gross"); a.grid(axis="x", visible=False)
> a.set_title("The weights"); a.set_ylim(-34, 34)
>
> b.bar(x - h / 2, share(w_equal), h, color=BLUE)
> b.bar(x + h / 2, share(w_risk), h, color=ORANGE)
> b.set_xticks(x); b.set_xticklabels(labels); b.set_ylabel("Share of portfolio variance, %"); b.grid(axis="x", visible=False)
> b.set_title("Where the risk sits"); b.set_ylim(0, 56)
> b.annotate(f"stock F carries {share(w_equal)[5]:.0f}%\nof the risk", xy=(5 - h / 2, share(w_equal)[5]), xytext=(2.3, 44),
>            color=INK, fontsize=10, arrowprops=dict(arrowstyle="-", color=INK2, lw=1, relpos=(1, 0.5)))
> b.text(0.2, 20.5, "score / volatility:\n16.7% each", color=INK, fontsize=10)
> fig.legend(*a.get_legend_handles_labels(), loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.06))
> fig.tight_layout(w_pad=3)
> save(fig, "From Alpha to Portfolio Weights", "risk-scaling")
> ```

### Step 3: what an optimiser adds
An optimiser looks for the weights with the best trade-off between expected alpha and risk. This is **mean-variance optimisation** ([[Mean-Variance Optimization]]). With no constraints the answer has a simple form: multiply the alphas by the inverse of the covariance matrix.

**If the stocks' own risks are unrelated,** the answer is simple. Each weight is the alpha divided by the variance. Put the Step 1 rule into it. The weight becomes IC × score / volatility. *So the third simple rule is the optimiser's answer in the uncorrelated case.* That is why the Simple Example divided by the square of the typical move.

**If the risks are correlated,** the optimiser does more.
- Two stocks move together and have similar alphas. They are almost one bet. The optimiser shares one position between them.
- Two stocks move together and have different alphas. The optimiser buys the better one and shorts the other. The pair has little risk, so the positions are large.

The second case is where an optimiser earns its keep. It is also where it is dangerous. The large positions rest on two estimates: the correlation and the small difference in alpha. If either is wrong, the bet is wrong at large size. This is called **error maximisation**. See [[Estimation Error in Optimization]].

Move the sliders. Push the correlation up to 0.9 and watch the weights. The outlined bars show the weights if alpha B is only 0.5 points higher.

```dataviewjs
// Try it: two stocks with 20% volatility each. Change the alphas and the correlation.
const dark = document.body.classList.contains("theme-dark");
const C = dark
  ? { a: "#3987e5", b: "#d95926", ink: "#f0efec", ink2: "#c3c2b7", grid: "#2c2c2a",
      surface: "#1a1a19", ring: "rgba(255,255,255,0.10)" }
  : { a: "#2a78d6", b: "#eb6834", ink: "#0b0b0b", ink2: "#52514e", grid: "#e1e0d9",
      surface: "#fcfcfb", ring: "rgba(11,11,11,0.10)" };
const root = dv.container.createDiv();
root.style.cssText = `position:relative;max-width:580px;padding:12px 14px;border-radius:8px;background:${C.surface};` +
  `border:1px solid ${C.ring};color:${C.ink};font:13px system-ui,-apple-system,"Segoe UI",sans-serif`;

const controls = root.createDiv();
controls.style.cssText = "display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:6px 18px";
const slider = (label, min, max, step, value, fmt) => {
  const wrap = controls.createEl("label");
  wrap.style.cssText = `display:flex;gap:6px;align-items:center;color:${C.ink2}`;
  wrap.createSpan({ text: label }).style.cssText = "flex:0 0 6.5em";
  const input = wrap.createEl("input", { type: "range" });
  Object.assign(input, { min, max, step, value });
  input.style.cssText = "flex:1;min-width:60px";
  const out = wrap.createSpan();
  out.style.cssText = `min-width:3.4em;text-align:right;color:${C.ink};font-variant-numeric:tabular-nums`;
  return { input, out, fmt };
};
const pct = v => `${v > 0 ? "+" : ""}${v.toFixed(1)}%`;
const sA = slider("Alpha A", -4, 4, 0.5, 2, pct);
const sB = slider("Alpha B", -4, 4, 0.5, 1, pct);
const sR = slider("Correlation", -0.9, 0.95, 0.05, 0.3, v => v.toFixed(2));

const legend = root.createDiv();
legend.style.cssText = `display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 2px;color:${C.ink2};font-size:12px`;
[[C.a, "weight of A", true], [C.b, "weight of B", true], [C.ink2, "outline: weights if alpha B is 0.5 points higher", false]].forEach(([color, text, fill]) => {
  const s = legend.createSpan();
  s.innerHTML = `<svg width="14" height="12"><rect x="1" y="1" width="12" height="10" rx="2" fill="${fill ? color : "none"}" stroke="${color}" stroke-width="1.5"/></svg> `;
  s.appendText(text);
});

const NS = "http://www.w3.org/2000/svg", W = 540, H = 118, x0 = 40, x1 = 524, top = 12, bh = 26, gap = 12, LIM = 200;
const sx = v => x0 + (x1 - x0) * (Math.max(-LIM, Math.min(LIM, v)) + LIM) / (2 * LIM);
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
for (let v = -LIM; v <= LIM; v += 100) {
  mk("line", { x1: sx(v), x2: sx(v), y1: top - 4, y2: top + 2 * bh + gap + 4, stroke: v === 0 ? C.ink2 : C.grid, "stroke-width": v === 0 ? 1.5 : 1 });
  mk("text", { x: sx(v), y: top + 2 * bh + gap + 20, "text-anchor": "middle", fill: C.ink2, "font-size": 11 }).textContent = `${v}%`;
}
["A", "B"].forEach((n, i) => mk("text", { x: 8, y: top + i * (bh + gap) + bh / 2 + 4, fill: C.ink, "font-size": 13, "font-weight": 600 }).textContent = n);
const marks = mk("g", {});
const tip = root.createDiv();
tip.style.cssText = `position:absolute;pointer-events:none;display:none;padding:6px 8px;border-radius:6px;` +
  `background:${C.surface};border:1px solid ${C.ring};box-shadow:0 2px 8px rgba(0,0,0,.15);color:${C.ink};` +
  `font-size:12px;line-height:1.4;white-space:nowrap`;
const readout = root.createDiv();
readout.style.cssText = `margin-top:4px;color:${C.ink2};line-height:1.55`;

const solve = (a1, a2, rho) => {          // best weights (in %) at 10% portfolio risk, both vols 20%
  const det = 0.04 * (1 - rho * rho), y1 = (a1 - rho * a2) / det, y2 = (a2 - rho * a1) / det;
  const q = a1 * y1 + a2 * y2;            // squared information ratio
  return q <= 0 ? [0, 0, 0] : [10 * y1 / Math.sqrt(q), 10 * y2 / Math.sqrt(q), Math.sqrt(q)];
};
function draw() {
  const a1 = Number(sA.input.value), a2 = Number(sB.input.value), rho = Number(sR.input.value);
  [[sA, a1], [sB, a2], [sR, rho]].forEach(([s, v]) => { s.out.textContent = s.fmt(v); });
  const [w1, w2, ir] = solve(a1 / 100, a2 / 100, rho), [g1, g2] = solve(a1 / 100, (a2 + 0.5) / 100, rho);
  marks.replaceChildren();
  [["A", w1, g1, C.a], ["B", w2, g2, C.b]].forEach(([name, w, g, color], i) => {
    const y = top + i * (bh + gap);
    mk("rect", { x: Math.min(sx(0), sx(w)), y, width: Math.abs(sx(w) - sx(0)), height: bh, fill: color }, marks);
    mk("rect", { x: Math.min(sx(0), sx(g)), y: y + 3, width: Math.abs(sx(g) - sx(0)), height: bh - 6, fill: "none", stroke: C.ink2, "stroke-width": 1.5 }, marks);
    const hit = mk("rect", { x: x0, y: y - 5, width: x1 - x0, height: bh + 10, fill: "transparent" }, marks);
    hit.addEventListener("mouseenter", () => {
      tip.innerHTML = `<b>Stock ${name}</b><br>weight ${w.toFixed(0)}%<br>if alpha B is 0.5 points higher: ${g.toFixed(0)}%`;
      const box = svg.getBoundingClientRect(), rbox = root.getBoundingClientRect(), k = box.width / W;
      tip.style.left = `${box.left - rbox.left + (x0 + 10) * k}px`;
      tip.style.top = `${box.top - rbox.top + (y + bh + 4) * k}px`;
      tip.style.display = "block";
    });
    hit.addEventListener("mouseleave", () => { tip.style.display = "none"; });
  });
  readout.replaceChildren();
  const line = (text, strong) => {
    const d = readout.createDiv({ text });
    if (strong) d.style.cssText = `color:${C.ink};font-weight:600`;
  };
  if (ir === 0) { line("Both alphas are zero, so the best portfolio is empty.", true); return; }
  line(`Weights at 10% risk: A ${w1.toFixed(0)}%, B ${w2.toFixed(0)}%. Gross ${(Math.abs(w1) + Math.abs(w2)).toFixed(0)}%, net ${(w1 + w2).toFixed(0)}%.`, true);
  line(`Expected return ${(10 * ir).toFixed(2)}% a year. Information ratio ${ir.toFixed(2)}.`);
  line(`If alpha B is 0.5 points higher: A ${g1.toFixed(0)}%, B ${g2.toFixed(0)}%. The weight of B moves by ${Math.abs(g2 - w2).toFixed(0)} percentage points.`);
  line(rho >= 0.7 && w1 * w2 < 0 ? "The stocks move together and the alphas differ. So the optimiser buys one and shorts the other. The pair has little risk, so the positions are large."
    : rho >= 0.7 ? "The stocks move together, so they are almost one bet. The optimiser shares one position between them."
    : rho <= -0.5 ? "The stocks move against each other. Holding both cancels risk, so the optimiser can hold more of each."
    : Math.abs(rho) < 0.2 ? "Almost no correlation: each weight is close to its own alpha divided by its variance."
    : "Some correlation: the optimiser shifts weight toward the stock with the better alpha.");
}
[sA, sB, sR].forEach(s => s.input.addEventListener("input", draw));
draw();
```

### Step 4: remove the bets you did not mean to make
A portfolio built from scores can carry hidden bets. Suppose your signal happens to like stocks that move a lot with the market. Then your "stock-picking" portfolio is also a bet that the market rises. In a bad month the market bet can swamp the stock picks.

The fix is to **neutralise**. You force chosen exposures to zero.
- **Dollar-neutral.** The weights add up to zero.
- **Beta-neutral.** The weights times the betas add up to zero. A stock's **beta** is its sensitivity to the market.
- **Sector-neutral.** The weights inside each sector add up to zero.

There is a simple way to see what this does. Regress the alphas on the exposures and keep the residual. The residual is the part of your opinion that the exposures do not explain. You then build the portfolio from the residual. See [[Beta and Sector Neutralization]] and [[Factor Risk Models]].

Real portfolios also have hard limits. Typical limits are a cap on each position and a cap on the share of a stock's daily volume. Another is a cap on **gross exposure** (longs plus shorts). With limits, the problem is a quadratic program ([[Quadratic Programming]]).

Limits cost performance, because they stop you from holding the best portfolio. The **transfer coefficient** measures how much of the signal survives. It is 1 with no limits and falls as limits bind.

### Step 5: scale to the risk budget
The steps so far fix the *shape* of the portfolio: the ratio of each weight to the others. The last choice is the *size*. Most funds set a risk target, such as 10% volatility a year. You multiply all weights by one number so that the predicted volatility equals the target. See [[Volatility Targeting]].

### Step 6: trade toward the target
The target weights change every day as the scores change. Trading has a cost. So you do not jump to the new target. A common rule is to trade a fixed fraction of the gap each day. A fast signal needs a large fraction, and it pays more in costs. A slow signal can trade patiently.

Costs also make the alpha scale matter. Without costs, doubling every alpha only changes the size, and Step 5 undoes it. With costs, the optimiser compares each alpha with a real cost in basis points. Alphas that are twice too large make it trade too much. See [[Transaction-Cost-Aware Optimization]] and [[Turnover and Holding Period]].

### What each step is worth
The next figure builds four portfolios from the same simulated scores. The scores have real skill. They also lean slightly toward high-beta stocks, which is not skill.

![[Attachments/From Alpha to Portfolio Weights/four-rules.svg]]
*What to notice: each step adds performance with no change in the signal. Using all scores beats the top-and-bottom groups. Neutralising removes the market noise. Risk scaling brings the result close to the limit that theory allows. The level of the numbers is not realistic, because the simulation has no costs.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> rng = np.random.default_rng(0)
> n, t, ic = 500, 4000, 0.02                     # stocks, days, skill of the signal
> vol = 0.02 * np.exp(rng.normal(0, 0.6, n))     # each stock's own volatility per day
> beta = rng.normal(1.0, 0.3, n)
> market = rng.normal(0.0003, 0.01, t)
> shock = rng.normal(size=(t, n))
> resid = vol * shock
> pure_score = ic * shock + np.sqrt(1 - ic ** 2) * rng.normal(size=(t, n))
> score = pure_score + 0.2 * (beta - 1.0) / 0.3   # the score also likes high-beta stocks (not skill)
> score = (score - score.mean(axis=1, keepdims=True)) / score.std(axis=1, keepdims=True)
> ret = beta * market[:, None] + resid
>
> X = np.column_stack([np.ones(n), beta])
> def neutralise(w, risk):
>     A = X / risk[:, None]
>     return w - w @ X @ np.linalg.inv(A.T @ X) @ A.T
>
> rank = score.argsort(axis=1).argsort(axis=1)
> rules = {
>     "Top and bottom 10%,\nequal dollars": (rank >= 0.9 * n).astype(float) - (rank < 0.1 * n),
>     "Weight = score": score,
>     "Weight = score,\nbeta- and dollar-neutral": neutralise(score, np.ones(n)),
>     "Weight = score / volatility,\nbeta- and dollar-neutral": neutralise(score / vol, vol ** 2),
> }
> sharpe = []
> for w in rules.values():
>     w = w / np.abs(w).sum(axis=1, keepdims=True)
>     pnl = (w * ret).sum(axis=1)
>     sharpe.append(np.sqrt(252) * pnl.mean() / pnl.std())
> limit = ic * np.sqrt(n * 252)
>
> fig, ax = plt.subplots(figsize=(8.4, 3.9))
> y = np.arange(len(rules))[::-1]
> ax.barh(y, sharpe, 0.6, color=BLUE)
> for yi, s in zip(y, sharpe):
>     ax.text(s - 0.1, yi, f"{s:.1f}", va="center", ha="right", color="white", fontweight="bold", fontsize=10.5)
> ax.axvline(limit, color=MUTED, lw=1.5)
> ax.text(limit - 0.08, 3.42, f"limit from theory {limit:.1f}", color=INK2, fontsize=10, ha="right")
> ax.set_yticks(y); ax.set_yticklabels(list(rules))
> ax.set_xlim(0, 8); ax.set_ylim(-0.5, 3.7)
> ax.set_xlabel("Sharpe ratio before costs (simulated, 500 stocks)")
> ax.grid(axis="y", visible=False)
> ax.set_title("The same scores, four ways to build the portfolio")
> save(fig, "From Alpha to Portfolio Weights", "four-rules")
> ```

### Simple rules or an optimiser?
- **Simple rules** are robust. They need few inputs, and they cannot build extreme positions. They ignore correlation and cannot handle many limits at once.
- **An optimiser** handles correlation, limits and costs in one step. It needs a good risk model and correctly scaled alphas. With noisy inputs it builds positions that look clever and are fragile.

In practice most systematic equity funds use an optimiser with a factor risk model and firm limits. The weights it gives are usually close to "score / volatility, neutralised". When they are far from it, find out why before you trust them.

### Two examples
- **Equity.** A QIS index rule is a simple version of this note. "Rank the stocks, buy the top fifth, weight by inverse volatility, target 5% volatility, rebalance monthly." Each phrase is one of the steps. A buy-side process replaces the fixed rules with a risk model and an optimiser.
- **Prediction market.** Your model gives a probability $q$ for a contract priced at $p$. The alpha per contract is the edge $q - p$. The variance of the payoff is about $p(1-p)$. So the rule "alpha / variance" gives $(q - p)/(p(1 - p))$ contracts per dollar of wealth. In dollars that is $(q - p)/(1 - p)$, which is the Kelly stake ([[Kelly Criterion and Bet Sizing]]). *Research caveat: your $q$ is an estimate, and contracts on one event move together. Use a fraction of this size, and do not treat linked contracts as separate bets* ([[Interpreting Prediction Market Prices]]).

> [!tip] Explain it back (about 30 seconds)
> "My model gives a score for each stock, and I need a dollar weight for each stock. First I give the score units. Alpha is IC times volatility times score, so a weak signal gives small alphas. Then I trade alpha against risk. If the stocks' own risks are unrelated, the best weight is alpha divided by variance. With that alpha rule, this is score divided by volatility, so equal opinions get equal risk, not equal dollars. If stocks are correlated, an optimiser uses the covariance matrix. That helps, but it can build large offsetting positions from small input errors. Next I remove bets that I did not choose, like market and sector exposure, and I apply position limits. Then I scale everything to my risk target. Last, I trade toward the target gradually, because trading costs money."

## Definition and Key Results

Notation: there are $N$ stocks. Stock $i$ has score $z_i$, alpha $\alpha_i$, residual volatility $\sigma_i$ and weight $w_i$. Bold letters are vectors that hold one number per stock.

**1. From score to alpha (Grinold's rule).**
$$\alpha_i = \text{IC} \times \sigma_i \times z_i$$
- **$\alpha_i$:** the expected residual return of stock $i$.
- **$\text{IC}$:** the information coefficient, the correlation between scores and later residual returns.
- **$\sigma_i$:** the residual volatility of stock $i$, over the same horizon as the alpha.
- **$z_i$:** the score, as a z-score with mean 0 and standard deviation 1.

In words: the expected return is the opinion, scaled by how much the stock moves and by how much skill you have.

At the extremes: with IC = 0 all alphas are zero. A stock with a score of zero gets no alpha, whatever its volatility.

**2. The optimiser's problem and its answer.**
$$\max_{\mathbf{w}} \ \mathbf{w}^\top \boldsymbol{\alpha} - \frac{\gamma}{2}\, \mathbf{w}^\top \Sigma \, \mathbf{w} \qquad\Longrightarrow\qquad \mathbf{w}^* = \frac{1}{\gamma}\, \Sigma^{-1} \boldsymbol{\alpha}$$
- **$\mathbf{w}$:** the vector of weights.
- **$\boldsymbol{\alpha}$:** the vector of alphas.
- **$\mathbf{w}^\top \boldsymbol{\alpha}$:** the expected alpha of the portfolio.
- **$\Sigma$:** the covariance matrix of the returns.
- **$\mathbf{w}^\top \Sigma\, \mathbf{w}$:** the variance of the portfolio.
- **$\gamma$:** the risk aversion. A larger value gives a smaller portfolio.

In words: take the alphas, adjust them for risk and overlap with the inverse covariance matrix, and scale the result by your appetite for risk.

**3. The uncorrelated case.**
$$w_i^* = \frac{\alpha_i}{\gamma\, \sigma_i^2} = \frac{\text{IC}}{\gamma} \times \frac{z_i}{\sigma_i}$$
- **$\sigma_i^2$:** the residual variance of stock $i$.
- **$z_i / \sigma_i$:** the score divided by the volatility.

In words: with unrelated risks, each weight is alpha divided by variance. With Grinold's alphas, that is the score divided by the volatility.

The risk of each position is then $w_i \sigma_i = \text{IC}\, z_i / \gamma$. It depends only on the score.

**4. The best possible information ratio.**
$$\text{IR}^* = \sqrt{\boldsymbol{\alpha}^\top \Sigma^{-1} \boldsymbol{\alpha}} \;\approx\; \text{IC} \times \sqrt{N}$$
- **$\text{IR}^*$:** expected alpha divided by risk, for the best portfolio with no limits.
- **$N$:** the number of independent bets.

In words: skill per bet times the square root of the number of bets. This is the fundamental law of active management ([[Fundamental Law of Active Management]]).

The second form holds for unrelated risks and Grinold's alphas.

**5. Scaling to a risk target.**
$$\mathbf{w} = \sigma_{\text{target}} \times \frac{\Sigma^{-1} \boldsymbol{\alpha}}{\sqrt{\boldsymbol{\alpha}^\top \Sigma^{-1} \boldsymbol{\alpha}}}$$
- **$\sigma_{\text{target}}$:** the portfolio volatility that you want.
- **The fraction:** the best portfolio, rescaled to a volatility of 1.

In words: keep the shape of the best portfolio and set its size by the risk target.

**6. Neutral portfolios.**
$$\mathbf{w}^* = \frac{1}{\gamma}\, \Sigma^{-1} \left( \boldsymbol{\alpha} - B \boldsymbol{\lambda} \right) \qquad \text{with} \qquad \boldsymbol{\lambda} = (B^\top \Sigma^{-1} B)^{-1} B^\top \Sigma^{-1} \boldsymbol{\alpha}$$
- **$B$:** a table with one row per stock and one column per exposure to remove. Typical columns are a column of ones for dollars, the betas and sector flags.
- **$B^\top \mathbf{w} = 0$:** the constraint that the portfolio has none of these exposures.
- **$\boldsymbol{\lambda}$:** the regression coefficients of the alphas on the exposures, weighted by risk.
- **$\boldsymbol{\alpha} - B\boldsymbol{\lambda}$:** the part of the alphas that the exposures do not explain.

In words: remove from each alpha what the exposures explain, then optimise as before.

**7. The transfer coefficient.**
$$\text{IR} = \text{TC} \times \text{IC} \times \sqrt{N}$$
- **$\text{TC}$:** the transfer coefficient, between 0 and 1. It is the correlation between the positions you hold and the positions you want, both adjusted for risk.
- **$\text{IC} \times \sqrt{N}$:** the information ratio with no limits.

In words: limits pass only a part of your skill into the portfolio.

**8. Trading toward the target.**
$$\mathbf{w}_{t} = \mathbf{w}_{t-1} + \tau \left( \mathbf{w}^{\text{target}}_{t} - \mathbf{w}_{t-1} \right)$$
- **$\mathbf{w}_{t-1}$:** the weights that you hold now.
- **$\mathbf{w}^{\text{target}}_{t}$:** the weights that you want today.
- **$\tau$:** the trading rate, between 0 and 1.

In words: each day, close a fixed fraction of the gap to the target.

At the extremes: $\tau = 1$ jumps to the target and pays full costs. A small $\tau$ saves costs and follows the signal with a delay.

> [!note]- Advanced: factor models, alignment, Kelly and dynamic trading
> - **Factor form of the covariance.** Risk models write $\Sigma = B F B^\top + D$. $B$ holds factor exposures, $F$ is the factor covariance and $D$ is a diagonal matrix of residual variances. This makes $\Sigma^{-1}$ stable and fast to compute. See [[Factor Risk Models]].
> - **Alpha and risk model must agree.** Suppose a part of your alpha lies in a direction that the risk model does not see. The optimiser thinks that this part is almost free of risk, and it loads up on it. The realised risk is then above the predicted risk. A common fix is to add the alpha as a factor in the risk model, or to penalise that direction.
> - **Shrinking the alphas.** Grinold's rule is a regression forecast, so it already shrinks. The [[Black-Litterman Model]] shrinks further, toward the alphas that the market portfolio implies. Winsorising the scores at about ±3 limits the effect of outliers.
> - **Kelly.** With $\gamma = 1$ and returns per period, $\Sigma^{-1}\boldsymbol{\alpha}$ is the growth-optimal (Kelly) portfolio. Practitioners use a fraction of it, because the alphas are estimates.
> - **Dynamic trading.** Gârleanu and Pedersen (2013) solve the problem with quadratic costs. The best policy trades partway toward an "aim" portfolio. The aim gives more weight to signals that decay slowly. For readers who know control theory: this is a linear-quadratic regulator, and result 8 is its feedback law.
> - **Combining several signals.** Convert each signal to an alpha first, then add the alphas with weights that reflect their ICs and correlations. See [[Signal Combination and Alpha Blending]].

## Derivation

**Why alpha = IC × volatility × score.** It is the best straight-line forecast of a return from a score. A regression slope is the correlation times the ratio of the two standard deviations. The correlation is the IC. The standard deviation of the return is $\sigma_i$. The standard deviation of the z-score is 1.

**Why the optimiser multiplies by the inverse covariance.** At the best portfolio, a small change in any weight must not help. The gain from a bit more of stock $i$ is its alpha. The cost is the extra risk that it adds, which depends on its covariance with everything you hold. Setting gain equal to cost for every stock gives a set of linear equations. Their solution is $\Sigma^{-1}\boldsymbol{\alpha}/\gamma$.

**Why neutralising is a regression.** A constraint adds a price for each exposure ([[Lagrange Multipliers]]). The optimiser subtracts "price × exposure" from each alpha. The prices that make the exposures exactly zero are regression coefficients. This is the same idea as partialling out a variable ([[Frisch-Waugh-Lovell Theorem]]).

> [!note]- Full derivation (Grinold's rule, the optimum, the information ratio, the neutral optimum)
> **Grinold's rule.** Let $\theta_i$ be the residual return of stock $i$, with mean 0 and standard deviation $\sigma_i$. Let $z_i$ be the score, with mean 0 and standard deviation 1, and let $\text{Corr}(\theta_i, z_i) = \text{IC}$. The best linear forecast is
> $$E[\theta_i \mid z_i] = \frac{\text{Cov}(\theta_i, z_i)}{\text{Var}(z_i)}\, z_i = \frac{\text{IC}\cdot \sigma_i \cdot 1}{1}\, z_i = \text{IC}\, \sigma_i\, z_i.$$
>
> **The optimum.** The objective $U(\mathbf{w}) = \mathbf{w}^\top\boldsymbol{\alpha} - \frac{\gamma}{2}\mathbf{w}^\top\Sigma\mathbf{w}$ has the gradient $\boldsymbol{\alpha} - \gamma\Sigma\mathbf{w}$. It is concave, because $\Sigma$ is positive semidefinite. Set the gradient to zero: $\mathbf{w}^* = \Sigma^{-1}\boldsymbol{\alpha}/\gamma$. If $\Sigma$ is diagonal with entries $\sigma_i^2$, then $w_i^* = \alpha_i/(\gamma\sigma_i^2)$.
>
> **The information ratio.** The expected alpha of $\mathbf{w}^*$ is $\boldsymbol{\alpha}^\top\Sigma^{-1}\boldsymbol{\alpha}/\gamma$. Its variance is $\boldsymbol{\alpha}^\top\Sigma^{-1}\Sigma\Sigma^{-1}\boldsymbol{\alpha}/\gamma^2 = \boldsymbol{\alpha}^\top\Sigma^{-1}\boldsymbol{\alpha}/\gamma^2$. The ratio of alpha to volatility is $\sqrt{\boldsymbol{\alpha}^\top\Sigma^{-1}\boldsymbol{\alpha}}$, and $\gamma$ cancels. In the diagonal case with Grinold's alphas,
> $$\boldsymbol{\alpha}^\top\Sigma^{-1}\boldsymbol{\alpha} = \sum_i \frac{\text{IC}^2 \sigma_i^2 z_i^2}{\sigma_i^2} = \text{IC}^2 \sum_i z_i^2 \approx \text{IC}^2 N,$$
> because the z-scores have an average square of 1.
>
> **The neutral optimum.** Add the constraint $B^\top\mathbf{w} = 0$ with multipliers $\boldsymbol{\lambda}$. The Lagrangian is $\mathbf{w}^\top\boldsymbol{\alpha} - \frac{\gamma}{2}\mathbf{w}^\top\Sigma\mathbf{w} - \boldsymbol{\lambda}^\top B^\top \mathbf{w}$. Its gradient in $\mathbf{w}$ is $\boldsymbol{\alpha} - \gamma\Sigma\mathbf{w} - B\boldsymbol{\lambda}$. Setting it to zero gives $\mathbf{w} = \Sigma^{-1}(\boldsymbol{\alpha} - B\boldsymbol{\lambda})/\gamma$. Put this into the constraint:
> $$B^\top\Sigma^{-1}\boldsymbol{\alpha} = B^\top\Sigma^{-1}B\,\boldsymbol{\lambda} \quad\Longrightarrow\quad \boldsymbol{\lambda} = (B^\top\Sigma^{-1}B)^{-1}B^\top\Sigma^{-1}\boldsymbol{\alpha}.$$
> This is the coefficient of a generalised least squares regression of $\boldsymbol{\alpha}$ on $B$. If all stocks have the same variance and no correlation, it is the ordinary regression coefficient.
>
> **Prediction-market contracts.** A YES contract bought at $p$ has the expected profit $q - p$. Its payoff variance is $q(1 - q)$, close to $p(1 - p)$ when the edge is small. With $\gamma = 1$, the number of contracts per dollar of wealth is $(q - p)/(p(1 - p))$. Each costs $p$, so the stake is $(q - p)/(1 - p)$ of wealth. That is the Kelly fraction.

## Worked Example

**Part 1: the four stocks, with the formulas.** IC = 0.05. Scores $+1, +1, -1, -1$. Volatilities 20%, 40%, 20%, 40%.
- Alphas: $0.05 \times 20\% \times 1 = 1\%$, then 2%, −1% and −2%.
- Weights in proportion to $z_i/\sigma_i$: $1/20$, $1/40$, $-1/20$, $-1/40$. Scaled to 100% gross: +33.3%, +16.7%, −33.3%, −16.7%.
- Expected alpha: $0.333 \times 1 + 0.167 \times 2 + 0.333 \times 1 + 0.167 \times 2 = 1.33\%$.
- Risk, with unrelated stocks: each position has a risk of 6.67%. Four of them give $\sqrt{4 \times 6.67^2} = 13.3\%$.
- Information ratio: $1.33 / 13.3 = 0.10$. Check with result 4: $\text{IC} \times \sqrt{N} = 0.05 \times 2 = 0.10$.

Compare with equal dollars (25% each). The expected alpha is $0.25 \times (1 + 2 + 1 + 2) = 1.5\%$. The risk is $\sqrt{2 \times 5^2 + 2 \times 10^2} = 15.8\%$. The ratio is 0.095. It is lower, and B and D carry 80% of the variance.

**Part 2: two correlated stocks.** Alphas 2% and 1%. Both volatilities are 20%. The risk target is 10%.
- Correlation 0: the weights are 44.7% and 22.4%. The information ratio is 0.112.
- Correlation 0.9: the weights are +106.6% and −77.6%. The information ratio is 0.136.

With a correlation of 0.9, the optimiser shorts a stock that has a *positive* alpha. It uses that stock as a hedge for the better one. Now suppose alpha B is really 1.5%, not 1%. The best weights become +80.9% and −37.3%. A change of half a point in one alpha moves a weight by 40 points.

**Part 3: neutralising.** Three stocks have equal volatility. The alphas are 2%, 1% and −1%. The betas are 1.5, 1.0 and 0.5.
- Regress the alphas on the betas (no intercept). The slope is $\dfrac{2 \times 1.5 + 1 \times 1.0 - 1 \times 0.5}{1.5^2 + 1.0^2 + 0.5^2} = \dfrac{3.5}{3.5} = 1$.
- Residual alphas: $2 - 1.5 = 0.5$, $1 - 1.0 = 0$ and $-1 - 0.5 = -1.5$.
- Weights in proportion to the residuals: $+0.5$, $0$, $-1.5$.
- Check the beta: $0.5 \times 1.5 + 0 \times 1.0 - 1.5 \times 0.5 = 0$.

The raw alphas said "buy the first two stocks". Most of that opinion was only "buy high beta". After the regression, the real opinion is mainly "short the third stock".

**Part 4: scaling.** A portfolio has a predicted volatility of 4% a year. The target is 10%. Multiply every weight by $10 / 4 = 2.5$. A gross exposure of 100% becomes 250%.

**Part 5: trading.** You hold +10%, −5% and 0%. The target is +4%, −8% and +6%. With a trading rate of one half, the trades are −3%, −1.5% and +3%. The new weights are +7%, −6.5% and +3%. You trade 7.5% of capital today. A jump to the target would trade 15%.

**Part 6: three event contracts.** The prices are 50, 20 and 90 cents. Your probabilities are 55%, 25% and 93%. The contracts are on unrelated events.

| Contract | Edge $q - p$ | Variance $p(1-p)$ | Contracts per \$1 of wealth | Dollars per \$1 of wealth |
|---|---|---|---|---|
| 50¢ | 0.05 | 0.25 | 0.20 | 0.100 |
| 20¢ | 0.05 | 0.16 | 0.31 | 0.063 |
| 90¢ | 0.03 | 0.09 | 0.33 | 0.300 |

The 90-cent contract has the smallest edge and the largest stake, because its payoff has the least variance. The dollar column equals the Kelly stake $(q - p)/(1 - p)$. The total is 46% of wealth, which is aggressive. Half of it is a common choice.

## Common Mistakes

The three most common mistakes come first.

- **Feeding raw scores to an optimiser.** A score has no units. The optimiser compares it with risk and with costs in return units. Convert to alpha first, with a realistic IC.
- **Equal dollars for every stock.** Equal dollars mean unequal risk. A few volatile stocks then decide the result.
- **Leaving unintended bets in.** A long-short portfolio can still carry market, sector or size exposure. Measure the exposures and neutralise the ones that you did not choose.
- **Trusting the optimiser's large offsetting positions.** They come from small differences in alpha and from estimated correlations. Use a factor risk model, shrinkage and position limits ([[Covariance Estimation and Shrinkage]]).
- **Scaling by volatility twice.** If the score is already divided by volatility, the rule changes. Check what the score is before you apply "IC × volatility × score".
- **Mixing horizons.** A daily alpha next to a yearly covariance matrix gives a nonsense trade-off. Put both on the same horizon.
- **Dollar-neutral is not beta-neutral.** Long calm stocks and short wild stocks in equal dollars is a net short bet on the market.
- **Too many limits.** With many binding constraints, the limits build the portfolio and the signal does not. Check the transfer coefficient.
- **Ignoring costs in the alpha scale.** Alphas that are too large make a cost-aware optimiser trade too much.

## Python

```python
import numpy as np

rng = np.random.default_rng(0)
n, t, ic = 500, 4000, 0.02                     # stocks, periods (days), skill of the signal

vol = 0.02 * np.exp(rng.normal(0, 0.6, n))     # each stock's own (residual) volatility per day
beta = rng.normal(1.0, 0.3, n)                 # each stock's sensitivity to the market
market = rng.normal(0.0003, 0.01, t)           # market return per day

# Residual returns, and a score that is correlated with them (correlation = ic)
shock = rng.normal(size=(t, n))
resid = vol * shock
pure_score = ic * shock + np.sqrt(1 - ic ** 2) * rng.normal(size=(t, n))
score = pure_score + 0.2 * (beta - 1.0) / 0.3   # the score also likes high-beta stocks (this is not skill)
score = (score - score.mean(axis=1, keepdims=True)) / score.std(axis=1, keepdims=True)
ret = beta * market[:, None] + resid           # total stock returns

# 1. Check the scaling rule: on average, residual return = IC x volatility x score
slope = np.sum(resid * vol * pure_score) / np.sum((vol * pure_score) ** 2)
print(f"slope of residual return on (volatility x score): {slope:.3f}   (the IC is {ic})")

# 2. Four ways to turn the same scores into weights
X = np.column_stack([np.ones(n), beta])        # the two exposures to remove: dollars and beta

def neutralise(w, risk):
    """Set the dollar and beta exposure of each row to zero with the smallest change in risk."""
    A = X / risk[:, None]                      # trades in low-risk stocks are the cheap way to adjust
    return w - w @ X @ np.linalg.inv(A.T @ X) @ A.T

rank = score.argsort(axis=1).argsort(axis=1)   # rank of each stock on each day
rules = {
    "top and bottom 10%, equal dollars":    (rank >= 0.9 * n).astype(float) - (rank < 0.1 * n),
    "weight = score":                       score,
    "weight = score, neutral":              neutralise(score, np.ones(n)),
    "weight = score / volatility, neutral": neutralise(score / vol, vol ** 2),
}
sharpes = {}
for name, w in rules.items():
    w = w / np.abs(w).sum(axis=1, keepdims=True)                 # scale to 100% gross
    pnl = (w * ret).sum(axis=1)
    sharpes[name] = np.sqrt(252) * pnl.mean() / pnl.std()
    print(f"{name:<38} Sharpe {sharpes[name]:5.2f}   average net beta {(w * beta).sum(axis=1).mean():+.2f}")
print(f"upper limit from theory, IC x sqrt(N) x sqrt(252): {ic * np.sqrt(n) * np.sqrt(252):.2f}")

s = list(sharpes.values())
assert s[0] < s[1] < s[2] < s[3] < ic * np.sqrt(n * 252)
```

Expected output:
```
slope of residual return on (volatility x score): 0.020   (the IC is 0.02)
top and bottom 10%, equal dollars      Sharpe  4.30   average net beta +0.09
weight = score                         Sharpe  5.58   average net beta +0.07
weight = score, neutral                Sharpe  5.92   average net beta -0.00
weight = score / volatility, neutral   Sharpe  6.88   average net beta +0.00
upper limit from theory, IC x sqrt(N) x sqrt(252): 7.10
```
What it shows:
- **Part 1.** A regression of residual returns on volatility × score gives back the IC of 0.02. So the scaling rule is the right forecast.
- **Part 2.** The same scores give Sharpe ratios from 4.3 to 6.9, depending only on how the portfolio is built. The neutral portfolios have a net beta of zero. The risk-scaled neutral portfolio comes close to the limit of 7.1.
- **A caution.** The level is far above real life. The simulation has no costs, a constant IC and 500 independent stocks.

## Why a Quant Cares

- **It is where a signal becomes money.** Research finds a signal. Construction decides how much of it reaches the P&L. The transfer coefficient is the measure.
- **It shapes how you test signals.** A backtest with top-and-bottom groups and a backtest with an optimiser can rank two signals differently. State the construction with every result ([[Backtest Engine Design]]).
- **Risk control starts here.** Neutralising and limits are the first line of defence against factor crashes and crowded trades ([[Factor Crowding]], [[Risk Decomposition and Marginal Contribution]]).
- **Costs and capacity enter here.** Turnover, trading rate and position limits decide how much capital a signal can carry ([[Capacity Estimation]]).
- **A QIS background helps.** Index rules are fixed versions of these steps. The buy-side difference is the risk model, the optimiser and the cost model.
- **Prediction markets use the same logic.** Edge over variance gives the Kelly stake. Linked contracts need a covariance view.
- **Interviews.** Expect "you have a signal, now build the portfolio". Expect follow-ups on alpha scaling, risk weighting, neutralisation and what the optimiser can get wrong.

## Interview Questions

> [!question]- You have a score for each of 1,000 stocks. Explain from the basics how you build a portfolio.
> First I clean the scores and turn them into z-scores. Then I give them units: alpha is IC times volatility times score. Next I trade alpha against risk. With a risk model and an optimiser I maximise alpha minus a risk penalty. With no optimiser I set weights in proportion to score over volatility, which is the same answer when residual risks are unrelated. Then I neutralise the exposures that I do not want, such as market beta and sectors, and I apply position and liquidity limits. I scale the portfolio to my risk target. Each day I trade partway toward the new target, because of costs.

> [!question]- What does "alpha = IC × volatility × score" mean? Why is each term there?
> It is the regression forecast of a stock's residual return from its score. The score is the opinion, as a z-score. The volatility converts it into return units, because the same opinion means a bigger move on a volatile stock. The IC is the correlation between scores and later returns. It shrinks the forecast to match the real skill. With an IC of 0.05, a volatility of 30% and a score of 1, the alpha is 1.5% a year. With no skill the alphas are zero, and the best portfolio is empty.

> [!question]- Residual returns are uncorrelated. What are the best weights? Why not equal dollars?
> The best weight is alpha divided by residual variance. With Grinold's alphas that is IC times score over volatility. So the risk of each position, weight times volatility, is in proportion to its score. Equal opinions get equal risk. With equal dollars, a stock with twice the volatility carries four times the variance. The portfolio's result then depends on a few volatile stocks, and its information ratio is lower.

> [!question]- Two stocks have a correlation of 0.9 and alphas of 2% and 1%. What does a mean-variance optimiser do? What is the danger?
> It buys the first stock and shorts the second, even if the second alpha is positive. The second stock is a cheap hedge for the first. At 20% volatility each and a 10% risk target, the weights are about +107% and −78%. The danger is error maximisation. The position rests on a 1-point difference in alpha and on the correlation estimate. If the second alpha is 1.5%, not 1%, the best weights are +81% and −37%. I would limit position sizes, use a factor risk model, and shrink the alphas.

> [!question]- Your long-short portfolio from a momentum signal has a beta of 0.3. Why? What do you do?
> After the market has risen, the past winners are mostly high-beta stocks. So a momentum score is correlated with beta, and the long side has a higher beta than the short side. Dollar neutrality does not fix this. I would neutralise beta in the construction. In practice I add a constraint: the weights times the betas add up to zero. Or I regress the alphas on beta and use the residual. I would do the same for sectors. Then I would check the realised beta, because estimated betas contain errors.

> [!question]- What breaks if you give z-scores directly to an optimiser that has a trading-cost term?
> The scale of the forecast becomes arbitrary. A z-score of 1 is read as an expected return of 100%, which is far above any cost. So the optimiser trades at every small change of the score, and costs eat the profit. If the scores are scaled too low, it hardly trades at all. Without costs the scale would only change the size of the portfolio. With costs, the alphas must be in true return units over the right horizon.

> [!question]- When does an optimiser add value over "weight = score / volatility", and when does it hurt?
> It adds value when correlations matter, when many limits apply together, and when costs must be traded off against alpha. A factor risk model lets it avoid hidden common bets. It hurts when its inputs are noisy. A noisy covariance matrix or mis-scaled alphas produce extreme and unstable weights, with high turnover. I would compare the two portfolios in a backtest with costs. I would also check the correlation between their weights. A low value needs an explanation.

> [!question]- What is the transfer coefficient?
> It measures how much of the signal survives the constraints. Formally it is the correlation between the risk-adjusted weights that I hold and the ones that I would hold with no limits. The information ratio is the transfer coefficient times IC times the square root of breadth. With no limits it is 1. A long-only rule, tight position caps and turnover limits all reduce it. A low value means that the limits, not the signal, decide the portfolio.

## Flashcards
#flashcards/portfolio-risk

Grinold's rule for turning a score into an alpha::$\alpha_i = \text{IC} \times \sigma_i \times z_i$: skill times residual volatility times the z-score.

Why must a score be converted to an alpha before optimisation?::A score has no units. The optimiser compares the forecast with risk and trading costs, which are in return units.

Unconstrained mean-variance weights::$\mathbf{w}^* = \Sigma^{-1}\boldsymbol{\alpha}/\gamma$.

Best weights when residual risks are uncorrelated::$w_i = \alpha_i/(\gamma\sigma_i^2)$. With Grinold's alphas this is in proportion to $z_i/\sigma_i$: equal scores get equal risk.

Why are equal dollar weights a poor default?::Equal dollars mean unequal risk. A stock with twice the volatility carries four times the variance, so a few volatile names dominate.

What does neutralising do, in regression terms?::It regresses the alphas on the unwanted exposures (ones, betas, sector flags) and builds the portfolio from the residual.

What is error maximisation?::An optimiser puts the largest positions where the inputs look best. Those are often the places with the largest estimation errors, such as small alpha differences between highly correlated stocks.

Best information ratio with no limits::$\sqrt{\boldsymbol{\alpha}^\top\Sigma^{-1}\boldsymbol{\alpha}} \approx \text{IC}\sqrt{N}$.

What is the transfer coefficient?::The correlation between the risk-adjusted weights held and the unconstrained best ones. $\text{IR} = \text{TC} \times \text{IC} \times \sqrt{N}$.

Why does the scale of alpha matter once costs are included?::Without costs it only sets the size of the portfolio. With costs, the optimiser weighs alpha against real costs, so alphas that are too large cause too much trading.

Dollar-neutral against beta-neutral::Dollar-neutral: the weights add up to zero. Beta-neutral: the weights times the betas add up to zero. One does not imply the other.

How does "alpha over variance" size a prediction-market bet?::Edge $q - p$ over variance $p(1-p)$ gives the contracts per dollar of wealth. In dollars this is $(q - p)/(1 - p)$, the Kelly stake.

## Related
- [[Signal Normalization and Ranking]]: how the z-scores are made.
- [[Information Ratio and Information Coefficient]]: the IC that scales the alphas.
- [[Signal Combination and Alpha Blending]]: several signals into one alpha.
- [[Mean-Variance Optimization]] and [[Quadratic Programming]]: the optimiser behind Step 3 and Step 4.
- [[Estimation Error in Optimization]] and [[Covariance Estimation and Shrinkage]]: why the optimiser's inputs need care.
- [[Factor Risk Models]] and [[Residual Returns]]: the risk model and the returns that alpha forecasts.
- [[Beta and Sector Neutralization]]: Step 4 in detail.
- [[Fundamental Law of Active Management]]: IC, breadth and the transfer coefficient.
- [[Volatility Targeting]] and [[Leverage and Gross vs Net Exposure]]: the size of the portfolio.
- [[Transaction-Cost-Aware Optimization]] and [[Turnover and Holding Period]]: Step 6 in detail.
- [[Kelly Criterion and Bet Sizing]]: the same logic for single bets.
- [[Lagrange Multipliers]] and [[Frisch-Waugh-Lovell Theorem]]: the mathematics of neutralising.
- [[Black-Litterman Model]]: another way to turn views into weights.

## Sources
- [[Active Portfolio Management]]: Grinold and Kahn. The source of the alpha scaling rule and of the alpha-against-risk view of portfolio construction.
- [[Quantitative Portfolio Management]]: Isichenko. A practitioner's view of forecasts, risk and portfolio construction.
- [[The Elements of Quantitative Investing]]: Paleologo. Factor models and portfolio construction for a modern equity process.
- R. Grinold, "Alpha is Volatility Times IC Times Score", *Journal of Portfolio Management* (1994).
- R. Clarke, H. de Silva and S. Thorley, "Portfolio Constraints and the Fundamental Law of Active Management", *Financial Analysts Journal* (2002): the transfer coefficient.
- R. Michaud, "The Markowitz Optimization Enigma: Is 'Optimized' Optimal?", *Financial Analysts Journal* (1989): error maximisation.
- N. Gârleanu and L. Pedersen, "Dynamic Trading with Predictable Returns and Transaction Costs", *Journal of Finance* (2013): trading partway toward an aim portfolio.

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
