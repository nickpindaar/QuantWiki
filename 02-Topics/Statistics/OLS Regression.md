---
type: topic
subject: statistics
phase: 2
order: 13
sprint: 4
sprint_order: 40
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
> Linear regression draws the straight line (or, with several inputs, the flat surface) that best fits a cloud of points. "Best" means the squared vertical misses add up to the smallest possible total. The slope answers one question: when $x$ moves by 1, how much does $y$ tend to move? A stock's beta is exactly this number. You can always compute the line. Whether you can *trust* the slope and its error bars depends on a few assumptions about the noise. Most practical and interview questions are about what happens when one of them fails.

## Intuition

**The big idea.** You have many pairs of numbers, and you think one number moves with the other. **Linear regression** finds the one straight line that best summarises how they move together. The slope of that line answers a simple question: when the first number goes up by 1, how much does the second number usually change?

**Why it matters.** This one tool measures a stock's sensitivity to the market (its beta). It tests whether a trading signal predicts returns. It removes market and sector effects from a signal. Most of quantitative research starts with a regression.

**A real-life analogy.** Think of taxi fares. You have a list of past trips with the distance and the fare of each. The fares do not lie exactly on a line, because traffic and waiting time add noise. But you can find the rule "fixed fee plus a price per kilometre" that fits the past trips best. The price per kilometre is the slope. The fixed fee is the intercept. The traffic and the waiting time are the noise.

## Simple Example

Here are five months of returns, in %. $x$ is the market's return and $y$ is a stock's return.

| Month | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Market $x$ | −2 | −1 | 0 | 1 | 2 |
| Stock $y$ | −2 | 0 | 1 | 0 | 1 |

Try the rule "stock return = slope × market return" with three slopes. For each month, the **miss** is the stock's real return minus the return that the rule predicts. Square each miss and add the squares.

| Slope | Predictions | Misses | Squared misses | Total |
|---|---|---|---|---|
| 0.2 | −0.4, −0.2, 0, 0.2, 0.4 | −1.6, 0.2, 1, −0.2, 0.6 | 2.56, 0.04, 1, 0.04, 0.36 | 4.0 |
| 0.6 | −1.2, −0.6, 0, 0.6, 1.2 | −0.8, 0.6, 1, −0.6, −0.2 | 0.64, 0.36, 1, 0.36, 0.04 | 2.4 |
| 1.0 | −2, −1, 0, 1, 2 | 0, 1, 1, −1, −1 | 0, 1, 1, 1, 1 | 4.0 |

The slope 0.6 gives the smallest total, 2.4. No other line does better. So the best line says: when the market moves by 1%, this stock usually moves by 0.6%. That 0.6 is the stock's beta.

## Building Blocks

You only need four simple ideas. We use the same five numbers throughout: the market's returns $x = (-2, -1, 0, 1, 2)$ and the stock's returns $y = (-2, 0, 1, 0, 1)$, in %.

**1. Average (mean).** Add up the numbers and divide by how many there are. It's the "balance point" of the data. Here $\bar x = 0$ and $\bar y = 0$.

**2. Variance: how spread out one thing is.** Take each value's distance from the average and square it. The square makes distances above and below both count as positive. Then average the squares.
- For $x$: the squared distances are $4, 1, 0, 1, 4$, which average to $\mathrm{Var}(x) = 10/5 = 2$.
- The square root, $\sqrt2 \approx 1.41$, is the **standard deviation**. It is a "typical distance from the average", in the original units.
- Software often divides by $n-1$ instead of $n$. The reason is the same as the $n-k$ story further down.

See [[Expectation and Variance]].

**3. Covariance: do two things move together?** For each pair, multiply ($x$'s distance from its average) by ($y$'s distance from its average), then average.
- The product is positive when both are on the same side of their averages (both up or both down). It is negative when they are on opposite sides.
- Here the products are $4, 0, 0, 0, 2$, so $\mathrm{Cov}(x,y) = 6/5 = 1.2 > 0$. The stock tends to rise when the market rises.

**4. Correlation: covariance without units.** Divide the covariance by both standard deviations. The result always lies between $-1$ and $+1$. It says how closely the dots follow a straight line.
- Here $\mathrm{Var}(y) = 6/5 = 1.2$, so the standard deviation of $y$ is about $1.10$.
- The correlation is $1.2/(1.41 \times 1.10) \approx 0.77$.

See [[Covariance and Correlation]].

**Bonus: noise.** "Noise" means everything that moves $y$ and that we don't model, such as company news and random trades. We can't predict it, but we can estimate how big it typically is.

With these, the main result of this note is one line: **slope = covariance ÷ variance $= 1.2/2 = 0.6$**. The rest explains why that is the best line, and when you can trust it.

## How It Works

### The problem
You have pairs of numbers, say each month's market return $x$ and a stock's return $y$. Plotted, they form a cloud of dots. You want one simple rule, $\hat y = a + b\,x$, that summarises how $y$ tends to move with $x$. Here $\hat y$ is the predicted value, $a$ is the intercept and $b$ is the slope. Every candidate line misses each dot by some vertical distance. That distance is called the **residual**. OLS ("ordinary least squares") picks the line whose **squared misses add up to the smallest total**.

Why squares?
- **Sign:** a miss above the line and a miss below should both count as bad. So we need something that's always positive.
- **Big misses:** squaring punishes them much more than small ones. One miss of 4 costs as much as sixteen misses of 1. So the line works hard to avoid big errors.
- **A clean answer:** squares give an exact formula for the best line. You do not need a trial-and-error search.
- **The price:** a single extreme dot can pull the whole line toward it. That matters for stock returns, which have occasional huge days.

![[Attachments/OLS Regression/squared-misses.svg]]
*Each orange square is one month's miss, squared. Its side is the vertical gap between the dot and the line, so its area is the squared miss. OLS picks the line with the least total orange area. Tilting from slope 0.2 to 0.6 shrinks the total from 4.0 to 2.4. No other line does better.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
> from matplotlib.patches import Rectangle
>
> x = np.array([-2, -1, 0, 1, 2.0])    # market excess return, %
> y = np.array([-2, 0, 1, 0, 1.0])     # stock excess return, %
> xs = np.array([-2.8, 3.2])
>
> fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.6), sharey=True)
> for ax, b, title in [(axes[0], 0.2, "A worse line (slope 0.2)"), (axes[1], 0.6, "The OLS line (slope 0.6)")]:
>     fit = b * x
>     e = y - fit
>     for xi, yi, fi, ei in zip(x, y, fit, e):
>         # each miss drawn as a real square: side = |miss|, so its area is the squared miss
>         ax.add_patch(Rectangle((xi, min(yi, fi)), abs(ei), abs(ei), facecolor=ORANGE, alpha=0.22,
>                                edgecolor=ORANGE, linewidth=1.2, zorder=1))
>         ax.plot([xi, xi], [yi, fi], color=ORANGE, linewidth=2, zorder=2)
>     ax.plot(xs, b * xs, color=BLUE, zorder=3)
>     dots(ax, x, y, zorder=4)
>     ax.set_title(title)
>     ax.text(0.03, 0.96, f"Total squared miss = {np.sum(e**2):.1f}", transform=ax.transAxes,
>             va="top", fontsize=11, color=INK, fontweight="bold")
>     ax.set_aspect("equal")
>     ax.set_xlim(-2.8, 3.2); ax.set_ylim(-2.8, 2.6)
>     ax.set_xlabel("Market return $x$ (%)")
> axes[0].set_ylabel("Stock return $y$ (%)")
> axes[0].annotate("one month's miss,\nsquared", xy=(-1.2, -1.2), xytext=(0.6, -2.3), fontsize=10, color=INK2,
>                  arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=1))
> save(fig, "OLS Regression", "squared-misses")
> ```

### Try it: find the best line yourself
Move the sliders to tilt and shift the line. Watch the orange squares and the total underneath. Hover over a dot to see that month's numbers. Can you get the total down to 2.40 before pressing the button?

```dataviewjs
// Try it: move the line and watch the squared misses. The OLS line makes their total area as small as possible.
const X = [-2, -1, 0, 1, 2], Y = [-2, 0, 1, 0, 1];          // the worked example (%, five months)
const dark = document.body.classList.contains("theme-dark");
const C = dark
  ? { line: "#3987e5", miss: "#d95926", ink: "#f0efec", ink2: "#c3c2b7", muted: "#898781",
      grid: "#2c2c2a", surface: "#1a1a19", ring: "rgba(255,255,255,0.10)" }
  : { line: "#2a78d6", miss: "#eb6834", ink: "#0b0b0b", ink2: "#52514e", muted: "#898781",
      grid: "#e1e0d9", surface: "#fcfcfb", ring: "rgba(11,11,11,0.10)" };
const root = dv.container.createDiv();
root.style.cssText = `position:relative;max-width:560px;padding:12px 14px;border-radius:8px;background:${C.surface};` +
  `border:1px solid ${C.ring};color:${C.ink};font:13px system-ui,-apple-system,"Segoe UI",sans-serif`;

// Controls
const controls = root.createDiv();
controls.style.cssText = "display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center";
const slider = (label, min, max, step, value) => {
  const wrap = controls.createEl("label");
  wrap.style.cssText = `display:flex;gap:6px;align-items:center;color:${C.ink2}`;
  wrap.createSpan({ text: label });
  const input = wrap.createEl("input", { type: "range" });
  Object.assign(input, { min, max, step, value });
  const out = wrap.createSpan();
  out.style.cssText = `min-width:3.2em;color:${C.ink};font-variant-numeric:tabular-nums`;
  return { input, out };
};
const sb = slider("Slope b", -0.5, 1.5, 0.05, 0.2);
const sa = slider("Intercept a", -1, 1, 0.05, 0);
const btn = controls.createEl("button", { text: "Show the OLS line" });

// Legend (identity never by colour alone: each entry has a shape and a name)
const legend = root.createDiv();
legend.style.cssText = `display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 2px;color:${C.ink2};font-size:12px`;
const key = (html, text) => { const s = legend.createSpan(); s.innerHTML = html + " "; s.appendText(text); };
key(`<svg width="12" height="12"><circle cx="6" cy="6" r="5" fill="${C.line}"/></svg>`, "months");
key(`<svg width="18" height="12"><line x1="0" y1="6" x2="18" y2="6" stroke="${C.line}" stroke-width="2"/></svg>`, "your line");
key(`<svg width="12" height="12"><rect x="1" y="1" width="10" height="10" fill="${C.miss}" fill-opacity="0.25" stroke="${C.miss}"/></svg>`, "squared misses");
key(`<svg width="18" height="12"><line x1="0" y1="6" x2="18" y2="6" stroke="${C.muted}" stroke-width="2"/></svg>`, "OLS line");

// Plot: equal units on both axes, so the misses really are squares
const NS = "http://www.w3.org/2000/svg", u = 64, xr = [-2.8, 3.2], yr = [-3, 2.5];
const pad = { l: 34, r: 8, t: 8, b: 40 };
const W = pad.l + pad.r + u * (xr[1] - xr[0]), H = pad.t + pad.b + u * (yr[1] - yr[0]);
const sx = x => pad.l + (x - xr[0]) * u, sy = y => pad.t + (yr[1] - y) * u;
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
const clipId = "qw-ols-clip-" + Math.random().toString(36).slice(2, 8);
mk("rect", { x: sx(xr[0]), y: sy(yr[1]), width: u * (xr[1] - xr[0]), height: u * (yr[1] - yr[0]) },
   mk("clipPath", { id: clipId }, mk("defs", {})));
for (let g = -2; g <= 3; g++) {
  mk("line", { x1: sx(g), x2: sx(g), y1: sy(yr[0]), y2: sy(yr[1]), stroke: C.grid, "stroke-width": 1 });
  mk("text", { x: sx(g), y: sy(yr[0]) + 16, "text-anchor": "middle", fill: C.ink2, "font-size": 11 }).textContent = g;
}
for (let g = -3; g <= 2; g++) {
  mk("line", { x1: sx(xr[0]), x2: sx(xr[1]), y1: sy(g), y2: sy(g), stroke: C.grid, "stroke-width": 1 });
  mk("text", { x: sx(xr[0]) - 6, y: sy(g) + 4, "text-anchor": "end", fill: C.ink2, "font-size": 11 }).textContent = g;
}
mk("text", { x: sx(0.2), y: H - 6, "text-anchor": "middle", fill: C.ink2, "font-size": 12 }).textContent =
  "Market return x (%)  ·  vertical: stock return y (%)";
const squares = mk("g", { "clip-path": `url(#${clipId})` });
const lines = mk("g", { "clip-path": `url(#${clipId})` });
const ols = mk("line", { x1: sx(xr[0]), y1: sy(0.6 * xr[0]), x2: sx(xr[1]), y2: sy(0.6 * xr[1]),
                         stroke: C.muted, "stroke-width": 2, opacity: 0 }, lines);
const cand = mk("line", { stroke: C.line, "stroke-width": 2, "stroke-linecap": "round" }, lines);
X.forEach((x, i) => mk("circle", { cx: sx(x), cy: sy(Y[i]), r: 5, fill: C.line, stroke: C.surface, "stroke-width": 2 }));

// Hover: a tooltip per month, with a hit target larger than the dot
const tip = root.createDiv();
tip.style.cssText = `position:absolute;pointer-events:none;display:none;padding:6px 8px;border-radius:6px;` +
  `background:${C.surface};border:1px solid ${C.ring};box-shadow:0 2px 8px rgba(0,0,0,.15);color:${C.ink};` +
  `font-size:12px;line-height:1.4;white-space:nowrap`;
let a = 0, b = 0.2, show = false;
X.forEach((x, i) => {
  const hit = mk("circle", { cx: sx(x), cy: sy(Y[i]), r: 14, fill: "transparent", style: "cursor:default" });
  hit.addEventListener("mouseenter", () => {
    const f = a + b * x, e = Y[i] - f;
    tip.innerHTML = `<b>Month ${i + 1}</b><br>x = ${x}, y = ${Y[i]}<br>line says ${f.toFixed(2)}` +
                    `<br>miss ${e.toFixed(2)} → squared ${(e * e).toFixed(2)}`;
    const box = svg.getBoundingClientRect(), rbox = root.getBoundingClientRect(), k = box.width / W;
    tip.style.left = `${box.left - rbox.left + sx(x) * k + 12}px`;
    tip.style.top = `${box.top - rbox.top + sy(Y[i]) * k - 10}px`;
    tip.style.display = "block";
  });
  hit.addEventListener("mouseleave", () => { tip.style.display = "none"; });
});

const readout = root.createDiv();
readout.style.cssText = `margin-top:6px;color:${C.ink2}`;

function draw() {
  b = Number(sb.input.value); a = Number(sa.input.value);
  sb.out.textContent = b.toFixed(2); sa.out.textContent = a.toFixed(2);
  cand.setAttribute("x1", sx(xr[0])); cand.setAttribute("y1", sy(a + b * xr[0]));
  cand.setAttribute("x2", sx(xr[1])); cand.setAttribute("y2", sy(a + b * xr[1]));
  squares.replaceChildren();
  let total = 0;
  X.forEach((x, i) => {
    const f = a + b * x, e = Y[i] - f;
    total += e * e;
    mk("rect", { x: sx(x), y: sy(Math.max(f, Y[i])), width: Math.abs(e) * u, height: Math.abs(e) * u,
                 fill: C.miss, "fill-opacity": 0.22, stroke: C.miss, "stroke-width": 1.2 }, squares);
    mk("line", { x1: sx(x), x2: sx(x), y1: sy(f), y2: sy(Y[i]), stroke: C.miss, "stroke-width": 2 }, squares);
  });
  readout.replaceChildren();
  readout.createEl("strong", { text: `Total squared miss: ${total.toFixed(2)}` }).style.color = C.ink;
  readout.appendText(total < 2.405 ? "  ·  That's the minimum: you found the OLS line (a = 0, b = 0.6)."
                                   : `  ·  The best possible is 2.40. You're ${(total - 2.4).toFixed(2)} above it.`);
}
sb.input.addEventListener("input", draw);
sa.input.addEventListener("input", draw);
btn.addEventListener("click", () => {
  show = !show;
  ols.setAttribute("opacity", show ? 1 : 0);
  btn.textContent = show ? "Hide the OLS line" : "Show the OLS line";
});
draw();
```

### The slope is co-movement divided by own movement
With one input, the best slope is
$$\hat b = \frac{\mathrm{Cov}(x,y)}{\mathrm{Var}(x)}.$$
- **$\hat b$:** the best slope. The hat means "estimated from data".
- **$\mathrm{Cov}(x,y)$ (top):** the covariance, *how much $x$ and $y$ move together*.
- **$\mathrm{Var}(x)$ (bottom):** the variance of $x$, *how much $x$ moves on its own*.

In words: the slope is the co-movement of $x$ and $y$ per unit of $x$'s own movement. Its units are "units of $y$ per unit of $x$".

- If $y$ tends to be above its average when $x$ is above its average, the covariance is positive. Then the slope is positive too.
- Dividing by $\mathrm{Var}(x)$ turns co-movement into a rate per unit of $x$. Measure $x$ in basis points instead of percent and the slope shrinks 100-fold, as it should.
- You can write the same slope as $\hat b = \rho\,\dfrac{s_y}{s_x}$. Here $\rho$ is the correlation, and $s_y$ and $s_x$ are the standard deviations of $y$ and $x$. So the slope is the correlation, rescaled by how spread out $y$ is relative to $x$. A stock with correlation 0.5 to the market and twice the market's volatility has a beta of 1.
- The intercept just makes the line pass through the point of averages $(\bar x, \bar y)$.

### The leftovers tell you nothing more about $x$
Once the best line is drawn, the residuals average to zero and have **no straight-line relationship left with $x$**. Here is why. Suppose the leftovers still tended to rise with $x$. Then you could tilt the line a little steeper and shrink the misses. So it wasn't the best line. "Best fit" and "nothing linear left over" are the same statement. The formula $X^\top e = 0$ says exactly this. Almost every OLS identity follows from it. For the geometric picture, see [[Geometry of OLS]].

### Several inputs: "holding the others fixed"
Suppose there are several inputs. For example, you regress a stock's return on the market *and* its sector. Each coefficient answers: *how much does $y$ move when this input moves and the others don't?* OLS does this by using only the part of each input that the other inputs can't explain. So the sector coefficient comes from the part of sector moves that isn't just the market moving ([[Frisch-Waugh-Lovell Theorem]]). There is a consequence. If two inputs almost always move together, there is little independent movement left to learn from. Their separate coefficients then become very uncertain ([[Multicollinearity]]).

### How sure can we be about the slope?
The slope we compute is one draw from a noisy process. A different set of months would give a slightly different number. Its typical error is called the **standard error**. It behaves like
$$\mathrm{SE}(\hat b) \approx \frac{\text{size of the noise around the line}}{\sqrt{n}\times\text{spread of } x}.$$
- **$\mathrm{SE}(\hat b)$:** the standard error, the typical error of the estimated slope.
- **Size of the noise:** the typical vertical miss around the line.
- **$n$:** the number of data points.
- **Spread of $x$:** the standard deviation of $x$.

In words: the slope is more certain with less noise, more data and more spread in $x$.

- **More noise** around the line means less certainty.
- **More data** means more certainty, but only like $\sqrt n$. Four times the data halves the error.
- **More spread in $x$** means more certainty. Think of finding the tilt of a plank. If you measure its height at two points 1 cm apart, you learn almost nothing. If you measure at two points 1 m apart, you find the tilt accurately. For a beta, the months with big market moves are the ones that really identify it.

![[Attachments/OLS Regression/spread-pins-down-slope.svg]]
*Same true line (black), same noise, same 20 points per sample. Only the spread of $x$ differs (grey band). Each blue line is the OLS fit from a different sample. With inputs that are close together, the fitted slopes vary a lot. With spread-out inputs they stay close to the truth. That is the "spread of $x$" term in the standard error.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> rng = np.random.default_rng(7)
> n, true_b, noise = 20, 0.6, 1.0
> xs = np.array([-2.5, 2.5])
>
> fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.4), sharey=True)
> for ax, half, title in [(axes[0], 0.5, "Inputs bunched together"), (axes[1], 2.0, "Inputs spread out")]:
>     slopes = []
>     for k in range(30):  # 30 different samples of 20 months each
>         xx = rng.uniform(-half, half, n)
>         yy = true_b * xx + rng.normal(0, noise, n)
>         b, a = np.polyfit(xx, yy, 1)
>         slopes.append(b)
>         ax.plot(xs, a + b * xs, color=BLUE, alpha=0.28, linewidth=1.2,
>                 label="fitted line, one per sample" if k == 0 else None)
>     ax.plot(xs, true_b * xs, color=INK, linewidth=2, label="true line (slope 0.6)")
>     dots(ax, xx, yy, color=ORANGE, size=7, label="one sample's data")
>     ax.axvspan(-half, half, color=GRID, alpha=0.5, zorder=0)
>     ax.text(0, 3.55, "range of x", ha="center", fontsize=9, color=INK2,
>             bbox=dict(facecolor=SURFACE, edgecolor="none", pad=1.5))
>     ax.set_title(title)
>     ax.text(0.03, 0.04, f"fitted slopes typically off by ±{np.std(slopes):.2f}", transform=ax.transAxes,
>             fontsize=11, color=INK, fontweight="bold")
>     ax.set_xlim(*xs); ax.set_ylim(-4, 4)
>     ax.set_xlabel("Input $x$")
> axes[0].set_ylabel("Outcome $y$")
> fig.legend(*axes[1].get_legend_handles_labels(), loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.06))
> save(fig, "OLS Regression", "spread-pins-down-slope")
> ```

### Why we divide by $n-k$ when estimating the noise
To estimate how big the noise is, we look at the residuals. But the line was chosen to sit as close as possible to these same dots. So the residuals come out a bit *smaller* than the true noise. Each fitted parameter (intercept, slope, …) lets the line bend toward the data a little more. The extreme case is a line through 2 points, which has residuals of exactly zero. So we divide the squared residuals by $n-k$ (data points minus fitted parameters) instead of $n$. This exactly cancels the shrinkage on average. That correction is what "degrees of freedom" means.

### When can you trust it? Three assumptions in plain words
1. **The noise is unrelated to the inputs.** Suppose something left out of the regression drives both $x$ and $y$. Then the line gives $x$ credit for that thing's work. The slope is then wrong, however much data you have ([[Omitted Variable Bias]]). Classic example: ice-cream sales "predict" drownings because hot weather drives both.
2. **The noise is the same size everywhere and independent across observations.** Sometimes this fails. The noise may be bigger in volatile months, or the return windows may overlap. Then the slope is still right on average, but the *error bars* are wrong. Usually they are too small. That makes results look more significant than they are ([[Heteroskedasticity and Robust Standard Errors]]).
3. **The noise is bell-shaped (normal).** This is only needed for exact tests in small samples. With plenty of data, the bell shape appears anyway ([[Central Limit Theorem]]).

```mermaid
flowchart TD
    A["Fit OLS"] --> B{"Is anything left out that<br/>drives both x and y?"}
    B -- "Yes" --> B1["The slope is biased, even with lots of data<br/>Fix: include it, or use an instrument"]
    B -- "No" --> C{"Is the noise the same size everywhere<br/>and independent across rows?"}
    C -- "No" --> C1["The slope is fine but the error bars are wrong<br/>Fix: robust, Newey-West or clustered SEs"]
    C -- "Yes" --> D{"Small sample?"}
    D -- "Yes" --> D1["Exact t-tests also need normal noise"]
    D -- "No" --> E["Trust the slope and its error bars"]
```

### What the line means when the world isn't straight
Even if the true relationship is curved, OLS still gives the *best straight-line approximation* to it ([[Conditional Expectation]]). That is always a meaningful summary. Reading the slope as cause and effect ("if I push $x$ up by 1, $y$ goes up by $b$") is an extra claim. It needs assumption 1.

> [!tip] Explain it back (about 30 seconds)
> "I have pairs of numbers, like market and stock returns, and I want the line that best describes how one moves with the other. For any candidate line I measure the vertical miss at every point. I square the misses, so that signs don't cancel and big misses count more. Then I add them up. OLS picks the line with the smallest total. The slope comes out as covariance divided by variance. That is how much the two move together, per unit of the input's own movement. At the best line the leftovers have no straight-line pattern left, because otherwise I could tilt the line and do better. The slope is more trustworthy with less noise, more data and more spread in the input. It's right on average only if nothing left out of the regression drives both variables. Its error bars are right only if the noise is the same size everywhere and independent."

## Definition and Key Results

**The model.**
$$y = X\beta + \varepsilon$$
- **$y$:** the column of outcomes, one per observation.
- **$X$:** a table with one row per observation and one column per input. The first column is all 1s, which produces the intercept.
- **$\beta$:** the column of weights (coefficients) we want to learn, one per input.
- **$\varepsilon$:** the column of noise terms, one per observation.

In words: each observation's outcome equals a weighted sum of its inputs plus noise.

"Linear" means linear in the weights. So inputs like $x^2$ or $\log x$ are allowed.

**The OLS formula.**
$$\hat\beta = (X^\top X)^{-1}X^\top y$$
- **$\hat\beta$:** the estimated weights. The hat means "estimated from data".
- **$X^\top$:** the table $X$ with rows and columns swapped (the transpose).
- **$X^\top y$:** how each input moves with $y$.
- **$X^\top X$:** how the inputs move on their own and with each other.
- **$(X^\top X)^{-1}$:** the inverse of that matrix. Multiplying by it converts co-movement into per-unit effects. It also splits credit between overlapping inputs.

In words: this is the matrix version of "co-movement divided by own movement".

The formula only works if no input is an exact combination of the others. If one were, there would be no way to split the credit. The formula then breaks, because the inverse doesn't exist.

**With one input.**
$$\hat\beta_1 = \frac{\sum_i (x_i-\bar x)(y_i-\bar y)}{\sum_i (x_i-\bar x)^2},\qquad \hat\beta_0 = \bar y - \hat\beta_1\bar x,\qquad R^2 = \hat\rho_{xy}^2.$$
- **$\hat\beta_1$:** the slope. **$\hat\beta_0$:** the intercept.
- **$x_i$, $y_i$:** the values for observation $i$. **$\bar x$, $\bar y$:** their averages.
- **Top of the slope:** for each dot, multiply how far $x$ is from its average by how far $y$ is from its average. The product is positive when both are on the same side. Add these up.
- **Bottom of the slope:** the same calculation for $x$ with itself.
- **$R^2$:** the share of $y$'s ups and downs that the line explains. With one input it is simply the squared correlation $\hat\rho_{xy}^2$ ([[R-squared and Adjusted R-squared]]).

In words: the slope is co-movement divided by own movement, and the intercept makes the line pass through the point of averages.

**Residuals.** $e = y - X\hat\beta$ and $X^\top e = 0$. Here $e$ is the column of residuals: the real outcomes minus the fitted values $X\hat\beta$. In words: the leftovers are uncorrelated with every input. With an intercept they also sum to zero.

**Uncertainty of the coefficients.**
$$\operatorname{Var}(\hat\beta) = \sigma^2(X^\top X)^{-1},\qquad s^2 = \frac{\sum_i e_i^2}{n-k}.$$
- **$\operatorname{Var}(\hat\beta)$:** the variances (and covariances) of the estimated weights. Their square roots are the standard errors.
- **$\sigma^2$:** the variance of the noise. We do not know it.
- **$s^2$:** the estimate of $\sigma^2$ from the residuals $e_i$.
- **$n$:** the number of observations. **$k$:** the number of fitted weights.

In words: the variance of the estimate is the noise level times "how little the inputs move on their own".

For one coefficient among several:
$$\operatorname{Var}(\hat\beta_j) = \frac{\sigma^2}{\mathrm{SST}_j\,(1-R_j^2)}$$
- **$\hat\beta_j$:** the estimated weight of input $j$.
- **$\mathrm{SST}_j = \sum_i (x_{ij}-\bar x_j)^2$:** input $j$'s total spread. It grows with more data and with more variation in $x_j$.
- **$R_j^2$:** the $R^2$ from a regression of input $j$ on the other inputs.
- **$1-R_j^2$:** the share of input $j$'s movement that the *other* inputs can't explain. This is its independent movement.

In words: a coefficient is precise when the noise is small and the input has a lot of independent movement.

If 90% of $x_j$ is explained by the others, the variance is 10 times larger. That factor $1/(1-R_j^2)$ is the **variance inflation factor**.

**Testing.**
- **$t$-statistic:** $t = \hat\beta_j/\mathrm{SE}(\hat\beta_j)$. In words: it counts how many standard errors the estimate is away from zero. With plenty of data, $|t| > 2$ is roughly "significant at 5%" ([[Hypothesis Testing and p-values]]).
- **$F$-test:** it tests several coefficients at once. It asks how much worse the fit gets when you force them all to zero:
$$F = \frac{(\mathrm{SSR}_{\text{restricted}} - \mathrm{SSR}_{\text{full}})/q}{\mathrm{SSR}_{\text{full}}/(n-k)}$$
  - **$\mathrm{SSR}_{\text{full}}$:** the sum of squared residuals of the full regression.
  - **$\mathrm{SSR}_{\text{restricted}}$:** the same sum when the tested coefficients are forced to zero.
  - **$q$:** the number of coefficients you test.
  - **Top:** the extra misfit per coefficient you removed.
  - **Bottom:** the noise level.

  In words: a big ratio means those coefficients were doing real work.

**Which assumption buys what:**

| If you assume… | …you get |
|---|---|
| No input is an exact combination of the others | A unique best-fit line and the "nothing linear left over" property. Pure algebra, always true. |
| + the noise is unrelated to the inputs | The coefficients are right on average (**unbiased**) |
| + the noise is the same size everywhere and independent | The textbook error bars are right, and OLS is the most precise linear unbiased method (**Gauss–Markov**, see [[Gauss-Markov Assumptions]]) |
| + the noise is normal | Exact $t$ and $F$ tests, even in small samples |

> [!note]- Advanced: formal assumptions, large samples and the sandwich
> **Formal classical assumptions** (conditional on $X$):
>
> | | Assumption | Statement |
> |---|---|---|
> | A1 | Linearity | $y = X\beta + \varepsilon$ |
> | A2 | Full rank | $\operatorname{rank}(X) = k$ (no perfect multicollinearity) |
> | A3 | Strict exogeneity | $E[\varepsilon \mid X] = 0$ |
> | A4 | Spherical errors | $\operatorname{Var}(\varepsilon \mid X) = \sigma^2 I_n$ |
> | A5 | Normality | $\varepsilon \mid X \sim N(0, \sigma^2 I_n)$ |
>
> **Exact tests** (A1–A5): $t_j = (\hat\beta_j - \beta_j)/\widehat{\mathrm{SE}}(\hat\beta_j) \sim t_{n-k}$, and for $q$ restrictions $R\beta = r$ the statistic $F = (R\hat\beta - r)^\top [R(X^\top X)^{-1}R^\top]^{-1}(R\hat\beta - r)/(q\,s^2) \sim F_{q,\,n-k}$.
>
> **Large samples** (no normality needed, and only $E[x_i\varepsilon_i] = 0$ rather than A3). Assume i.i.d. data, $Q = E[x_ix_i^\top]$ invertible and finite fourth moments. Then
> $$\hat\beta \xrightarrow{p} \beta,\qquad \sqrt n(\hat\beta - \beta) \xrightarrow{d} N\!\left(0,\ Q^{-1}\Omega Q^{-1}\right),\qquad \Omega = E[\varepsilon_i^2 x_ix_i^\top].$$
> The "sandwich" $Q^{-1}\Omega Q^{-1}$ collapses to $\sigma^2 Q^{-1}$ under equal-size noise. Otherwise use White/HC standard errors ([[Heteroskedasticity and Robust Standard Errors]]). With serial correlation use [[Newey-West Standard Errors]]. With grouped data use [[Clustered Standard Errors]]. Stationary, ergodic time series work too.
>
> **Link to maximum likelihood:** with normal noise, OLS is the MLE of $\beta$. The MLE of $\sigma^2$ divides by $n$, so it is biased downward ([[Maximum Likelihood Estimation]]).
>
> **Projection matrices:** $\hat y = Hy$ with $H = X(X^\top X)^{-1}X^\top$, and $e = My$ with $M = I - H$. Both are symmetric and idempotent, $\operatorname{tr}(H) = k$ and $\operatorname{tr}(M) = n-k$.

## Derivation

**Why the formula is what it is, in words.** At the best line, nudging any coefficient slightly can't reduce the total squared miss. Nudging coefficient $j$ moves every fitted value in proportion to input $j$. So the total changes in proportion to $\sum_i x_{ij}e_i$. For no nudge to help, that sum must be zero for every input. That gives $X^\top e = 0$, i.e. $X^\top(y - X\hat\beta) = 0$. Solving this for $\hat\beta$ gives the formula. These are the "normal equations" ("normal" as in perpendicular).

**Why it's right on average, in words.** Substitute the model into the formula. This shows that the estimate equals the true $\beta$ plus a weighted sum of the noise terms. If the noise is unrelated to the inputs, that weighted noise averages out to zero. So the estimate is right on average. If the noise is related to the inputs (assumption 1 fails), it doesn't average out. That leftover is the bias.

> [!note]- Full derivations (reference; interviewers do ask for 1 and 5)
> ### 1. The normal equations
> Expand the objective:
> $$S(b) = (y - Xb)^\top(y - Xb) = y^\top y - 2b^\top X^\top y + b^\top X^\top X b.$$
> Using $\partial(b^\top a)/\partial b = a$ and $\partial(b^\top A b)/\partial b = 2Ab$ for symmetric $A$ ([[Matrix Calculus]]):
> $$\nabla S(b) = -2X^\top y + 2X^\top X b = 0 \quad\Longrightarrow\quad X^\top X\,\hat\beta = X^\top y.$$
> The Hessian $2X^\top X$ is positive semidefinite because $v^\top X^\top X v = \lVert Xv\rVert^2 \ge 0$. So $S$ is convex, and any solution of the normal equations is a global minimum. The Hessian is positive definite exactly when $Xv \ne 0$ for every $v \ne 0$, that is, when $X$ has full column rank. In that case $X^\top X$ is invertible and $\hat\beta = (X^\top X)^{-1}X^\top y$ is the unique minimiser.
>
> ### 2. Global minimum without calculus
> Write $y - Xb = (y - X\hat\beta) + X(\hat\beta - b) = e + X(\hat\beta - b)$. The cross term $2(\hat\beta - b)^\top X^\top e$ is zero by the normal equations, so
> $$S(b) = S(\hat\beta) + (b - \hat\beta)^\top X^\top X (b - \hat\beta) \;\ge\; S(\hat\beta),$$
> with equality iff $X(b - \hat\beta) = 0$. Under full rank this forces $b = \hat\beta$, so the minimiser is unique.
>
> ### 3. Unbiasedness
> Substitute $y = X\beta + \varepsilon$:
> $$\hat\beta = (X^\top X)^{-1}X^\top(X\beta + \varepsilon) = \beta + (X^\top X)^{-1}X^\top\varepsilon.$$
> Conditional on $X$, the matrix $(X^\top X)^{-1}X^\top$ is a constant, so
> $$E[\hat\beta \mid X] = \beta + (X^\top X)^{-1}X^\top E[\varepsilon \mid X] = \beta \qquad \text{(by A3)},$$
> and $E[\hat\beta] = \beta$ by the law of iterated expectations. The weaker condition $E[x_i\varepsilon_i] = 0$ is not enough. Each $\hat\beta_j$ is a combination of all the $\varepsilon_i$, with weights that depend on all rows of $X$. So we need $E[\varepsilon_i \mid x_1,\dots,x_n] = 0$ for **every** $i$. A lagged dependent variable as regressor violates this: $\varepsilon_t$ moves $y_t$, which is next period's regressor. OLS is then biased in finite samples but still consistent.
>
> ### 4. Variance
> From step 3, $\hat\beta - \beta = A\varepsilon$ with $A = (X^\top X)^{-1}X^\top$. Writing $\Sigma = \operatorname{Var}(\varepsilon \mid X)$,
> $$\operatorname{Var}(\hat\beta \mid X) = A\,\Sigma\,A^\top = (X^\top X)^{-1}X^\top\Sigma X(X^\top X)^{-1}.$$
> This is the general "sandwich". Under A4, $\Sigma = \sigma^2 I$ and it collapses to $\sigma^2(X^\top X)^{-1}X^\top X(X^\top X)^{-1} = \sigma^2(X^\top X)^{-1}$.
>
> ### 5. Why $s^2$ divides by $n-k$
> Since $MX = 0$, $e = My = M(X\beta + \varepsilon) = M\varepsilon$. Because $M$ is symmetric and idempotent, $e^\top e = \varepsilon^\top M^\top M\varepsilon = \varepsilon^\top M\varepsilon$. A scalar equals its own trace, and the trace is invariant under cyclic permutation, so
> $$E[e^\top e \mid X] = E[\operatorname{tr}(M\varepsilon\varepsilon^\top) \mid X] = \operatorname{tr}(M\,\sigma^2 I_n) = \sigma^2\operatorname{tr}(M).$$
> Finally, $\operatorname{tr}(H) = \operatorname{tr}((X^\top X)^{-1}X^\top X) = \operatorname{tr}(I_k) = k$, so $\operatorname{tr}(M) = n - k$. Hence $E[e^\top e] = \sigma^2(n-k)$ and $s^2 = e^\top e/(n-k)$ is unbiased. Intuitively, the fit uses up $k$ dimensions of $\mathbb{R}^n$. The residuals live in the remaining $(n-k)$-dimensional subspace, so they are systematically smaller than the true errors.
>
> ### 6. Simple regression
> With $X = [\mathbf 1, x]$, the first normal equation $\sum_i(y_i - \hat\beta_0 - \hat\beta_1x_i) = 0$ gives $\hat\beta_0 = \bar y - \hat\beta_1\bar x$. Substitute this into the second, $\sum_i x_i(y_i - \hat\beta_0 - \hat\beta_1x_i) = 0$:
> $$\sum_i x_i\big[(y_i - \bar y) - \hat\beta_1(x_i - \bar x)\big] = 0 \;\Longrightarrow\; \hat\beta_1 = \frac{\sum_i x_i(y_i-\bar y)}{\sum_i x_i(x_i-\bar x)} = \frac{S_{xy}}{S_{xx}}.$$
> The last step uses $\sum_i \bar x(y_i - \bar y) = \sum_i \bar x(x_i - \bar x) = 0$, which lets you replace $x_i$ by $x_i - \bar x$ in both sums.
>
> ### 7. Variance of one coefficient, via FWL
> By the [[Frisch-Waugh-Lovell Theorem]], $\hat\beta_j = \tilde x_j^\top y/(\tilde x_j^\top\tilde x_j)$, where $\tilde x_j$ is the residual from regressing $x_j$ on the other columns. This is linear in $y$ with weight vector $w = \tilde x_j/(\tilde x_j^\top\tilde x_j)$. So under A4, $\operatorname{Var}(\hat\beta_j \mid X) = \sigma^2 w^\top w = \sigma^2/(\tilde x_j^\top\tilde x_j)$. The denominator is the residual sum of squares of that auxiliary regression, which equals $\mathrm{SST}_j(1-R_j^2)$.
>
> ### 8. Asymptotic distribution
> Write
> $$\sqrt n(\hat\beta - \beta) = \Big(\tfrac1n X^\top X\Big)^{-1}\Big(\tfrac{1}{\sqrt n}\textstyle\sum_i x_i\varepsilon_i\Big).$$
> By the law of large numbers, $\tfrac1n X^\top X = \tfrac1n\sum_i x_ix_i^\top \xrightarrow{p} Q$. The terms $x_i\varepsilon_i$ are i.i.d. with mean $0$ (by orthogonality) and variance $\Omega$. So by the CLT the second factor converges in distribution to $N(0, \Omega)$. Combining the two with Slutsky's theorem gives $N(0, Q^{-1}\Omega Q^{-1})$. Consistency follows the same way, since $\hat\beta - \beta = (\tfrac1n X^\top X)^{-1}\,\tfrac1n X^\top\varepsilon \xrightarrow{p} Q^{-1}\cdot 0 = 0$.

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
7. **Test:** $t = 0.6/0.283 = 2.12$ on $3$ df. The 5% two-sided critical value is $3.18$ and $p \approx 0.12$. So the beta is **not** significantly different from zero, even with $R^2 = 0.6$. With $n-k = 3$ degrees of freedom the $t$ distribution has very fat tails. Don't judge significance from $R^2$.

## Common Mistakes

The three most common mistakes come first.

- **"OLS is unbiased" is not "OLS is causal".** OLS always estimates the best linear predictor. A causal reading needs $E[\varepsilon \mid X] = 0$ in the model you care about. That fails with omitted variables, simultaneity ([[Endogeneity and Instrumental Variables]]) and measurement error in $x$ ([[Errors-in-Variables and Attenuation Bias]]).
- **Heteroskedasticity does not bias $\hat\beta$.** (**Heteroskedasticity** means the noise is not the same size everywhere.) It makes the standard errors invalid. In the other direction, take a "significant" $t$-stat built from i.i.d. standard errors on overlapping, autocorrelated or clustered data. It means little.
- **A low $R^2$ is not a failed regression.** Return-prediction $R^2$s are tiny. Also, in-sample $R^2$ never falls when you add a regressor ([[R-squared and Adjusted R-squared]]).
- **Normality is not required** for unbiasedness, consistency or (in large samples) valid inference. It gives exact small-sample $t$ and $F$ distributions. No result requires $x$ or $y$ themselves to be normal.
- **"Linear" means linear in the parameters.** $y = \beta_0 + \beta_1x + \beta_2x^2$ is an OLS problem.
- **Dummy trap.** An intercept plus a full set of category dummies is perfectly collinear. Drop one dummy or drop the intercept.
- **Outliers.** With squared loss, a few extreme returns can dominate the fit. Winsorise or use robust regression ([[Robust Statistics and Outliers]]).
- **Numerics.** Don't compute `inv(X.T @ X) @ X.T @ y`. Forming $X^\top X$ squares the condition number. Solve with QR or SVD (`np.linalg.lstsq`) instead ([[Gram-Schmidt and QR Decomposition]], [[Condition Number and Numerical Stability]]).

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
- Under homoskedasticity (noise of the same size everywhere), both standard errors match the true sampling s.d. The 95% intervals cover about 95% of the time.
- With $\operatorname{Var}(\varepsilon \mid x) = x_1^2$, $\hat\beta$ is **still unbiased**, but the classical SE is too small by a factor of about $\sqrt3$. The true asymptotic variance is $E[x_1^4]/E[x_1^2]^2 = 3$, while the classical formula gives $1$. Nominal 95% intervals cover only about 75% of the time. The theory gives $2\Phi(1.96/\sqrt3) - 1 \approx 0.74$. The sandwich (HC1) SE fixes it.

## Why a Quant Cares

- **Betas and factor exposures.** Regress an asset's excess returns on factor returns over time. The slopes are the loadings and the intercept is alpha ([[CAPM]], [[Fama-French Factor Models]]). The minimum-variance hedge ratio of $y$ against $x$ is the OLS slope $\mathrm{Cov}(x,y)/\mathrm{Var}(x)$.
- **Cross-sectional regressions are portfolios.** Regress date-$t$ returns on stock characteristics: $\hat f = (X^\top X)^{-1}X^\top r = W^\top r$, with $W = X(X^\top X)^{-1}$. Since $W^\top X = I$, column $j$ of $W$ is a long-short portfolio. It has unit exposure to characteristic $j$ and zero exposure to all the others. Among all such portfolios it has the smallest $\lVert w\rVert_2$. This is the idea behind [[Fama-MacBeth Regressions]]. It is also behind factor-return estimation in [[Fundamental Factor Models]], where the regression is usually weighted ([[Weighted and Generalized Least Squares]]).
- **Neutralising signals.** Regress a raw alpha signal on industry dummies, beta and size, then trade the residual. By FWL, the residual is orthogonal to those exposures in-sample ([[Beta and Sector Neutralization]]).
- **Predictive regressions.** In $r_{t+1} = a + b z_t + \varepsilon_{t+1}$, a monthly $R^2$ of about 1% can be economically large. Overlapping horizons need [[Newey-West Standard Errors]] ([[Overlapping Observations]]). Take a persistent predictor whose shocks are correlated with returns. It violates strict exogeneity and biases $\hat b$ in finite samples ([[Predictive Regressions and Stambaugh Bias]]). Two trending series can produce a "significant" slope from nothing ([[Spurious Regression]]).
- **Interviews.** Expect to derive $\hat\beta$ on a whiteboard and to explain $n-k$. Expect to say which assumption gives which result, and to handle "what happens if…" variants ([[Regression Interview Puzzles]]).

## Interview Questions

> [!question]- Derive the OLS estimator. When does it exist, and when is it unique?
> Minimise $S(b) = \lVert y - Xb\rVert^2$. The first-order condition $-2X^\top y + 2X^\top Xb = 0$ gives the normal equations $X^\top X\hat\beta = X^\top y$. The Hessian $2X^\top X$ is PSD, so any solution is a global minimum. A minimiser always exists, because the projection of $y$ onto $\mathrm{col}(X)$ always exists. It is unique if and only if $X$ has full column rank. Then $X^\top X$ is invertible and $\hat\beta = (X^\top X)^{-1}X^\top y$. Rank deficiency happens with perfect collinearity, the dummy-variable trap or $k > n$. Then $\hat y$ is still unique but $\hat\beta$ is not. The pseudo-inverse picks the minimum-norm solution.

> [!question]- You regress $y$ on $x$ and get slope $\hat\beta_{y|x}$. If you regress $x$ on $y$, is the slope $1/\hat\beta_{y|x}$?
> No. $\hat\beta_{y|x} = S_{xy}/S_{xx}$ and $\hat\beta_{x|y} = S_{xy}/S_{yy}$, so $\hat\beta_{y|x}\,\hat\beta_{x|y} = S_{xy}^2/(S_{xx}S_{yy}) = \hat\rho^2 = R^2$. The reverse slope equals $1/\hat\beta_{y|x}$ only when $|\hat\rho| = 1$. The two regressions minimise errors in different directions (vertical and horizontal). Each is pulled toward "no relationship" when the fit is imperfect.

> [!question]- Why is the unbiased estimator of $\sigma^2$ equal to $e^\top e/(n-k)$ and not $e^\top e/n$?
> The residuals are $e = M\varepsilon$, where $M$ projects onto an $(n-k)$-dimensional subspace. So $E[e^\top e] = \sigma^2\operatorname{tr}(M) = \sigma^2(n-k)$. Fitting $k$ parameters imposes $k$ linear constraints on the residuals ($X^\top e = 0$). That makes them systematically smaller than the true errors. The Gaussian MLE divides by $n$ and is biased downward. The difference matters when $k$ is not small relative to $n$, for example in a cross-sectional regression with many industry dummies.

> [!question]- You accidentally stack your dataset twice (every row duplicated). What happens to $\hat\beta$, the standard errors and the $t$-stats?
> $\hat\beta$ is unchanged, because $X^\top X$ and $X^\top y$ both double. The SSR also doubles, so $s^2 = 2\,\mathrm{SSR}/(2n-k)$ barely moves. But $(X^\top X)^{-1}$ halves. The SEs shrink by a factor of $\sqrt{(2n-k)/(n-k)} \approx \sqrt2$, and the $t$-stats grow by about $\sqrt2$. There is zero new information. The same mechanism inflates $t$-stats with overlapping returns or repeated panel observations. The classical formula assumes every row is an independent draw.

> [!question]- What breaks if the errors are heteroskedastic?
> Unbiasedness and consistency survive, because they only need exogeneity. Two things break.
> 1. The classical formula $s^2(X^\top X)^{-1}$ is wrong. The true variance is the sandwich $(X^\top X)^{-1}X^\top\Sigma X(X^\top X)^{-1}$. Often the error variance is larger where $x$ is far from its mean. This is typical when big moves come in high-volatility periods. Then classical SEs are too small and the $t$-stats overstate significance.
> 2. OLS is no longer BLUE (the best linear unbiased estimator). WLS/GLS with the right weights is more efficient.
> The standard fix is White/HC standard errors, plus WLS if you can model the variance ([[Heteroskedasticity and Robust Standard Errors]]).

> [!question]- What breaks if you omit a relevant regressor?
> Suppose the truth is $y = \beta_1x_1 + \beta_2x_2 + \varepsilon$ and you regress $y$ on $x_1$ alone. Then $\operatorname{plim}\hat\beta_1 = \beta_1 + \beta_2\delta$, where $\delta = \mathrm{Cov}(x_1,x_2)/\mathrm{Var}(x_1)$ is the slope from regressing $x_2$ on $x_1$. The estimate is biased and inconsistent unless $\beta_2 = 0$ or $x_1$ and $x_2$ are uncorrelated. The standard errors give no warning. In finance, a "value" signal correlated with size looks better or worse depending on whether size is controlled for ([[Omitted Variable Bias]]).

> [!question]- Is OLS unbiased for $\phi$ in the AR(1) model $y_t = c + \phi y_{t-1} + \varepsilon_t$?
> No. The regressor $y_{t-1}$ is uncorrelated with the current shock $\varepsilon_t$. So contemporaneous orthogonality holds and OLS is **consistent**. But $\varepsilon_t$ moves $y_t$, which is the regressor in the next equation. So strict exogeneity fails and OLS is biased in finite samples. With an intercept the bias is approximately $-(1+3\phi)/T$ (Kendall, 1954). For $\phi = 0.9$ and $T = 100$ that is about $-0.04$, so OLS understates persistence. Stambaugh bias in predictive regressions on persistent valuation ratios is a close cousin.

> [!question]- Each day you regress stock returns cross-sectionally on a signal plus a full set of industry dummies (no intercept). Interpret the signal's coefficient as a portfolio return. What are the portfolio's properties?
> $\hat f = (X^\top X)^{-1}X^\top r$, so $\hat f_s = w^\top r$, where $w$ is the signal's column of $W = X(X^\top X)^{-1}$. From $W^\top X = I$ you get two properties. (i) $w^\top s = 1$: unit exposure to the signal. (ii) $w^\top d_g = \sum_{i\in g} w_i = 0$ for every industry $g$. So the portfolio is dollar-neutral within each industry, and therefore overall. It is also the minimum-$\lVert w\rVert_2$ portfolio with these exposures. Minimising $w^\top w$ subject to $X^\top w = e_s$, the Lagrangian gives $w = X\lambda$ and the constraint gives $\lambda = (X^\top X)^{-1}e_s$. If returns are $r = Xf + u$ with $\operatorname{Var}(u) = \sigma^2 I$, minimum norm means minimum variance among portfolios with those exposures. With heteroskedastic $u$, WLS with weights $1/\sigma_i^2$ restores that property. This is why [[Fama-MacBeth Regressions]] slopes are returns on tradable long-short portfolios.

## Flashcards
#flashcards/statistics

OLS estimator in matrix form::$\hat\beta = (X^\top X)^{-1}X^\top y$

Why does more spread in $x$ make the slope more precise?::It is like measuring a plank's tilt from points far apart, not close together. A wide spread makes the slope easy to see through the noise ($\mathrm{SE} \approx \sigma/(\sqrt n\, s_x)$)

Which assumptions make OLS unbiased?::Linearity, full rank and strict exogeneity $E[\varepsilon \mid X] = 0$

Classical variance of $\hat\beta$, and the assumption it needs::$\sigma^2(X^\top X)^{-1}$. It requires homoskedastic, uncorrelated errors

Why does $s^2$ divide by $n-k$?::The fitted line bends toward the data, so residuals are smaller than the true noise. Each of the $k$ fitted parameters uses up one degree of freedom

Simple-regression slope in terms of moments::$\hat\beta_1 = \widehat{\mathrm{Cov}}(x,y)/\widehat{\mathrm{Var}}(x) = \hat\rho\,s_y/s_x$

Does heteroskedasticity bias OLS coefficients?::No. They stay unbiased and consistent. But classical SEs are wrong and OLS is not BLUE. Use robust (sandwich) SEs

Variance of a slope $\hat\beta_j$ in multiple regression::$\sigma^2/[\mathrm{SST}_j(1-R_j^2)]$, with $R_j^2$ from regressing $x_j$ on the other regressors

Why are OLS residuals uncorrelated with every input?::If they still moved with an input, tilting the fit toward that input would shrink the squared misses. So it wasn't the best fit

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
