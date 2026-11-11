---
type: topic
subject: optimization
phase: 2
order: 3
sprint: 5
sprint_order: 54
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
prerequisites: ["[[Optimality Conditions]]", "[[Convex Sets and Functions]]", "[[Matrix Calculus]]"]
aliases: ["Lagrangian", "Lagrange Multiplier", "Shadow Price", "Envelope Theorem"]
---
# Lagrange Multipliers

> [!summary] TL;DR
> Lagrange multipliers solve "make this as small (or large) as possible **while obeying a rule**". One example is to minimise portfolio variance while staying fully invested. At the best point you can't improve by sliding along the rule. That happens exactly when the objective's uphill direction is parallel to the rule's uphill direction: $\nabla f = \lambda\,\nabla g$. In economic terms, every asset has the same marginal cost. The multiplier $\lambda$ is a price. It says how much the optimum would improve if the rule were loosened by one unit. Interviewers expect you to derive the minimum-variance portfolio this way. They also expect you to explain what $\lambda$ means.

## Intuition

**The big idea.** Many problems say "make this as good as possible, but obey a rule". One example is "make the risk of a portfolio as low as possible, but invest all of the money". The method of **Lagrange multipliers** finds the best point that obeys the rule. It also gives you a price for the rule. The price says how much the rule costs you.

**Why it matters.** Almost every portfolio problem has rules. The weights must add up to 1. The portfolio must have no market exposure. Without a method for rules, you cannot solve these problems. The price of each rule also tells you which rule hurts the most.

**A real-life analogy.** You have 10 hours to study for two exams.
- One more hour on exam A adds 5 marks. One more hour on exam B adds 2 marks.
- So you move an hour from B to A. Your total time is the same, and your total marks go up.
- Each extra hour on A helps a little less than the hour before. So the gap between 5 and 2 becomes smaller.
- You stop when one more hour is worth the same in both exams, for example 3 marks.

That common value, 3 marks per hour, is the Lagrange multiplier. It is the value of one more hour of total time. The rule here is "10 hours in total". The multiplier is the price of that rule.

## Simple Example

You have \$1 to split between two assets. You want the lowest risk.
- Asset 1 has a **volatility** of 10%. Volatility is the usual size of the up and down moves of the return.
- Asset 2 has a volatility of 20%.
- The two assets move independently of each other.
- The rule is that the two weights add up to 1.

We measure risk with **variance**, which is volatility squared. Asset 1 has variance $0.10^2 = 0.01$. Asset 2 has variance $0.20^2 = 0.04$. For independent assets, the portfolio variance is $0.01 \times w_1^2 + 0.04 \times w_2^2$. Here $w_1$ and $w_2$ are the two weights.

Try some splits:

| Weight in asset 1 | Weight in asset 2 | Portfolio variance | Portfolio volatility |
|---|---|---|---|
| 0.5 | 0.5 | $0.0025 + 0.0100 = 0.0125$ | 11.2% |
| 0.6 | 0.4 | $0.0036 + 0.0064 = 0.0100$ | 10.0% |
| 0.8 | 0.2 | $0.0064 + 0.0016 = 0.0080$ | 8.9% |
| 0.9 | 0.1 | $0.0081 + 0.0004 = 0.0085$ | 9.2% |
| 1.0 | 0.0 | $0.0100 + 0 = 0.0100$ | 10.0% |

The best split is 80% and 20%. Its volatility is 8.9%, which is lower than either asset alone.

Now look at what one more cent adds to the variance at the best split.
- One more cent in asset 1 adds about $2 \times 0.01 \times 0.8 = 0.016$ per dollar.
- One more cent in asset 2 adds about $2 \times 0.04 \times 0.2 = 0.016$ per dollar.

The two numbers are equal. This is the same as the two exams. If the numbers were different, you would move a cent from the expensive asset to the cheap one. The common value, 0.016, is the Lagrange multiplier.

## Building Blocks

**1. At an unconstrained bottom, the slope is zero.** If the ground still slopes, you can step downhill. So you weren't at the bottom.
- Example: $f(x) = (x-3)^2$ has slope $f'(x) = 2(x-3)$, which is zero at $x = 3$, the minimum.

See [[Optimality Conditions]].

**2. The gradient: the uphill arrow.** With several variables, the **gradient** $\nabla f$ lists the slope in each direction. It points in the direction of steepest ascent, and its length says how steep that is.
- Example: $f(w_1, w_2) = w_1^2 + 4w_2^2$ at $(1, 1)$ has $\nabla f = (2w_1, 8w_2) = (2, 8)$. Nudging $w_2$ raises $f$ four times as fast as nudging $w_1$.

See [[Matrix Calculus]].

**3. Contour lines, and why the gradient crosses them at right angles.** A **contour** (level set) joins all points with the same value of $f$. It is like a height line on a hiking map. Walking along a contour keeps $f$ unchanged. So the uphill arrow has no component along it. The gradient is always perpendicular to the contour.
- Example: for $f = w_1^2 + w_2^2$ the contours are circles around the origin. At $(1, 0)$ the gradient is $(2, 0)$. It points straight outward, at right angles to the circle.

**4. A constraint is a curve or surface you must stay on.** The budget rule $g(w) = w_1 + w_2 = 1$ is a straight line. Its gradient $\nabla g = (1, 1)$ is perpendicular to it. Directions *along* the line are the moves you're allowed to make.

**5. Marginal values.** "Marginal" means "the effect of one more unit". The marginal variance of asset $i$ is $\partial(\text{variance})/\partial w_i$: how much portfolio variance rises per extra unit of weight in asset $i$.
- Example: with uncorrelated assets of vol 10% and 20%, variance is $0.01w_1^2 + 0.04w_2^2$. At $w = (0.5, 0.5)$ the marginal variances are $0.02 \times 0.5 = 0.010$ and $0.08 \times 0.5 = 0.040$. Asset 2 is four times as "expensive" in risk at the margin.

## How It Works

### The problem
Unconstrained optimisation is "find where the slope is zero". But most real problems come with rules. The weights must sum to 1. The portfolio must be beta-neutral (no exposure to the market). The probabilities must add up to 1. At the constrained optimum the slope is usually **not** zero. The minimum-variance point of two risky assets is all cash, which the budget rule forbids. So "set the gradient to zero" no longer works. We need a replacement condition.

With one rule and two variables you could substitute ($w_2 = 1 - w_1$) and solve a one-variable problem. With 500 stocks and a dozen neutrality constraints that becomes hopeless. Lagrange multipliers give a mechanical recipe that works in any dimension. They also give you a useful number, $\lambda$, as a by-product.

### The picture: a trail across a hillside
You walk along a trail (the constraint) across hilly ground (the objective's contours) and want the trail's lowest point.
- Where the trail **crosses** a contour, it goes from higher ground to lower ground. If you continue downhill along the trail, you go lower. So that point isn't the lowest.
- At the trail's lowest point the trail **just touches** a contour without crossing it. They are tangent there.
- Tangent curves have parallel perpendiculars. The objective's gradient is perpendicular to its contour. The constraint's gradient is perpendicular to the trail. So at the optimum the two gradients are parallel:
$$\nabla f(x^*) = \lambda\,\nabla g(x^*).$$
- **$x^*$:** the best point that obeys the rule.
- **$\nabla f(x^*)$:** the uphill arrow of the objective $f$ at that point.
- **$\nabla g(x^*)$:** the uphill arrow of the constraint function $g$ at that point.
- **$\lambda$:** the stretch factor between the two parallel arrows. This is the Lagrange multiplier.

In words: at the best point, the objective's uphill arrow points along the constraint's uphill arrow.

![[Attachments/Lagrange Multipliers/tangency.svg]]
*Two uncorrelated assets with vols 10% and 20%. The ellipses are portfolios of equal variance. At (0.4, 0.6) the blue arrow (uphill for variance) and the orange arrow (uphill for the budget) point in different directions. So sliding along the budget line towards asset 1 lowers variance. At (0.8, 0.2) the line just touches the lowest reachable ellipse and the arrows are parallel. That is the minimum-variance portfolio.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
> from matplotlib.lines import Line2D
>
> S = np.array([[0.01, 0.0], [0.0, 0.04]])        # vols 10% and 20%, uncorrelated
> g = np.linspace(-0.3, 1.4, 400)
> W1, W2 = np.meshgrid(g, g)
> var = S[0, 0] * W1**2 + S[1, 1] * W2**2
> grad = lambda w: 2 * S @ w                      # gradient of the variance w'Sw
>
> def arrow(ax, p, v, color, length):
>     v = np.asarray(v, float) / np.linalg.norm(v) * length
>     ax.annotate("", xy=p + v, xytext=p, arrowprops=dict(arrowstyle="-|>", color=color, linewidth=2, mutation_scale=14))
>
> fig, ax = plt.subplots(figsize=(7.0, 6.4))
> ax.contour(W1, W2, var, levels=[0.002, 0.004, 0.0125, 0.02, 0.03], colors=[MUTED], linewidths=1)
> ax.contour(W1, W2, var, levels=[0.008], colors=[BLUE], linewidths=2)
> ax.plot(g, 1 - g, color=ORANGE)
> opt, other = np.array([0.8, 0.2]), np.array([0.4, 0.6])
> for p in (opt, other):
>     arrow(ax, p, grad(p), BLUE, 0.3); arrow(ax, p, [1, 1], ORANGE, 0.2)
> dots(ax, [opt[0]], [opt[1]], color=INK, zorder=5); dots(ax, [other[0]], [other[1]], color=INK, zorder=5)
> box = dict(facecolor=SURFACE, edgecolor="none", pad=2)
> ax.annotate("optimum (0.8, 0.2):\narrows parallel", xy=opt, xytext=(1.0, 0.06), fontsize=10, color=INK, bbox=box,
>             arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=1))
> ax.text(-0.27, 0.5, "(0.4, 0.6): arrows\nnot parallel", fontsize=10, color=INK, bbox=box)
> ax.set_xlim(-0.3, 1.4); ax.set_ylim(-0.3, 1.4); ax.set_aspect("equal")
> ax.set_xlabel("Weight in asset 1 (vol 10%), $w_1$"); ax.set_ylabel("Weight in asset 2 (vol 20%), $w_2$")
> ax.set_title("Minimum variance on the budget line")
> handles = [Line2D([], [], color=ORANGE, label="budget line $w_1 + w_2 = 1$"),
>            Line2D([], [], color=BLUE, label="variance contour the line touches (0.008)"),
>            Line2D([], [], color=MUTED, linewidth=1, label="other variance contours"),
>            Line2D([], [], color=BLUE, marker=">", markersize=7, label="arrow: uphill for variance (gradient)"),
>            Line2D([], [], color=ORANGE, marker=">", markersize=7, label="arrow: uphill for the budget, (1, 1)")]
> fig.legend(handles=handles, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.08), fontsize=9)
> save(fig, "Lagrange Multipliers", "tangency")
> ```

### The economic picture: equalise the marginal cost
Here is the same condition in money terms. This is how you'd explain it to a portfolio manager (PM). You have a budget of \$1 to spread across assets, and you want the least risk.
- Each asset has a marginal variance: the extra portfolio variance from one more cent in it.
- If asset A's marginal variance is higher than asset B's, move a cent from A to B. The budget is unchanged and the variance falls.
- So at the best portfolio, **every asset's marginal variance is the same**. That common value is $\lambda$.

Take the budget constraint $g(w) = \sum_i w_i$. The gradient of $g$ is $(1, 1, \dots, 1)$. So $\nabla f = \lambda\nabla g$ says exactly this: every component of $\nabla f$ equals $\lambda$. Each component of $\nabla f$ is one marginal variance. The same logic is behind "equalise marginal utility per dollar" in economics.

![[Attachments/Lagrange Multipliers/equal-marginal-risk.svg]]
*Four assets with vols 10–20% and pairwise correlation 0.2. With equal weights (blue), the marginal variances differ. So moving money from asset 4 to asset 1 would cut risk. At the minimum-variance weights (orange) every bar has the same height, $\lambda$. Low-vol assets get large weights (49%). High-vol assets get small weights (5%). The weights change until the margins match.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> vols = np.array([0.10, 0.12, 0.15, 0.20])          # four assets, all pairwise correlations 0.2
> R = np.full((4, 4), 0.2); np.fill_diagonal(R, 1)
> S = np.outer(vols, vols) * R
> ew = np.full(4, 0.25)
> mv = np.linalg.solve(S, np.ones(4)); mv /= mv.sum()  # minimum-variance weights (budget constraint only)
> marg = lambda w: 2 * S @ w                          # marginal variance: d(variance)/d(w_i)
> lam = 2 * mv @ S @ mv                               # the Lagrange multiplier = 2 x minimum variance
>
> x = np.arange(4)
> fig, ax = plt.subplots(figsize=(8.5, 4.4))
> ax.bar(x - 0.2, marg(ew), width=0.38, color=BLUE, label="equal weights (25% each)")
> ax.bar(x + 0.2, marg(mv), width=0.38, color=ORANGE, label="minimum-variance weights")
> ax.axhline(lam, color=INK2, linewidth=1)
> ax.text(-0.58, lam + 0.0006, f"λ = {lam:.4f}", ha="left", fontsize=10, color=INK2)
> for i, w in enumerate(mv):
>     ax.text(i + 0.2, marg(mv)[i] + 0.0006, f"w = {w:.0%}", ha="center", fontsize=9, color=INK2)
> ax.set_xticks(x, [f"Asset {i+1}\nvol {v:.0%}" for i, v in enumerate(vols)])
> ax.set_ylabel("Marginal variance  $2(\\Sigma w)_i$")
> ax.set_title("At the optimum every asset has the same marginal risk")
> ax.legend(loc="upper left"); ax.set_xlim(-0.65, 3.65); ax.grid(axis="x", visible=False)
> save(fig, "Lagrange Multipliers", "equal-marginal-risk")
> ```

### What $\lambda$ means: the price of the constraint
$\lambda$ is the **shadow price** of the constraint. It says how much the best achievable value changes if you loosen the constraint by one unit.
$$\lambda = \frac{d\,(\text{optimal value})}{d\,(\text{constraint level})}.$$
- **Optimal value:** the best value of the objective that you can reach while you obey the constraint.
- **Constraint level:** the target number in the rule, such as the 1 in "weights sum to 1".
- **$d(\cdot)/d(\cdot)$:** a rate of change. It is the change in the top quantity per small change in the bottom quantity.

In words: $\lambda$ is the change in the best achievable value per unit change in the constraint level.

Three examples:
- In the minimum-variance problem, $\lambda$ says how much minimum variance rises per extra unit of budget you are forced to invest. It turns out to equal $2\sigma^2_{\min}$.
- Take a mean-variance problem with a sector-neutrality constraint. The multiplier on that constraint says how much expected utility you give up when you insist on neutrality. A large multiplier tells you that constraint is expensive.
- A multiplier of zero means the constraint isn't costing you anything at the margin. You would have chosen that point anyway.

This "loosen by one unit" result is called the **envelope theorem**. Here is the reason, in words. When you loosen the constraint slightly, the optimal point moves. But at the optimum the objective's sensitivity to any allowed move is already zero. So only the direct effect of loosening counts. That effect is $\lambda$ times the change.

### The recipe
1. Write the **Lagrangian**. It is the objective minus $\lambda$ times the constraint. Write the constraint as "expression minus its target":
$$\mathcal L(x, \lambda) = f(x) - \lambda\,\big(g(x) - c\big).$$
   - **$x$:** the variables you choose, such as the weights.
   - **$f(x)$:** the objective, the thing you want to make small or large.
   - **$g(x)$:** the expression in the rule, such as the sum of the weights.
   - **$c$:** the target of the rule, such as 1.
   - **$\lambda$:** the multiplier, the price of the rule.
   - **$\mathcal L$:** the Lagrangian, one function that holds the objective and the rule together.

   In words: the Lagrangian is the objective, with a charge of $\lambda$ for each unit that the rule is missed by.
2. Set every partial derivative to zero. The derivatives with respect to each $x_i$ give $\nabla f = \lambda\nabla g$. The derivative with respect to $\lambda$ just gives back the constraint $g(x) = c$.
3. Solve the resulting $n + 1$ equations for the $n$ unknowns and $\lambda$.

With several constraints $g_1, \dots, g_m$, you get one multiplier each and
$$\nabla f = \lambda_1\nabla g_1 + \dots + \lambda_m\nabla g_m.$$
- **$\nabla g_j$:** the uphill arrow of constraint $j$.
- **$\lambda_j$:** the multiplier (the price) of constraint $j$.
- **$m$:** the number of constraints.

In words: the only directions in which the objective still slopes are directions the constraints forbid you to move in.

**Sign conventions vary.** Some books write $f + \lambda g$. That flips the sign of $\lambda$ but not its meaning. Check which convention an interviewer uses before arguing about signs.

**The recipe finds candidates, not guaranteed minima.** It lists every point where you can't improve to first order. These points are minima, maxima and saddle points. Suppose the objective is convex (bowl-shaped) and the constraints are linear. Every mean-variance problem with a valid covariance matrix is like this. Then the candidate is the global minimum ([[Convex Sets and Functions]]). Otherwise compare the candidates or check second-order conditions.

### Try it: slide along the budget line
Drag the weight to move along the budget line. Watch the two arrows and the marginal variances in the readout. Then change the correlation: above $\rho = 0.5$ the optimum shorts asset 2.

```dataviewjs
// Try it: slide along the budget line w1 + w2 = 1 and watch the two arrows. At the minimum-variance point they line up.
const s1 = 0.10, s2 = 0.20;                                  // vols of asset 1 and asset 2
const dark = document.body.classList.contains("theme-dark");
const C = dark
  ? { f: "#3987e5", g: "#d95926", ink: "#f0efec", ink2: "#c3c2b7", muted: "#898781", grid: "#2c2c2a", surface: "#1a1a19", ring: "rgba(255,255,255,0.10)" }
  : { f: "#2a78d6", g: "#eb6834", ink: "#0b0b0b", ink2: "#52514e", muted: "#898781", grid: "#e1e0d9", surface: "#fcfcfb", ring: "rgba(11,11,11,0.10)" };
const root = dv.container.createDiv();
root.style.cssText = `position:relative;max-width:520px;padding:12px 14px;border-radius:8px;background:${C.surface};` +
  `border:1px solid ${C.ring};color:${C.ink};font:13px system-ui,-apple-system,"Segoe UI",sans-serif`;
const controls = root.createDiv();
controls.style.cssText = "display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center";
const slider = (label, min, max, step, value) => {
  const wrap = controls.createEl("label");
  wrap.style.cssText = `display:flex;gap:6px;align-items:center;color:${C.ink2}`;
  wrap.createSpan({ text: label });
  const input = wrap.createEl("input", { type: "range" });
  Object.assign(input, { min, max, step, value });
  const out = wrap.createSpan();
  out.style.cssText = `min-width:2.8em;color:${C.ink};font-variant-numeric:tabular-nums`;
  return { input, out };
};
const sw = slider("Weight in asset 1", -0.4, 1.4, 0.01, 0.4);
const sr = slider("Correlation ρ", -0.8, 0.9, 0.05, 0);
const btn = controls.createEl("button", { text: "Jump to the optimum" });
const legend = root.createDiv();
legend.style.cssText = `display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 2px;color:${C.ink2};font-size:12px`;
const key = (html, text) => { const s = legend.createSpan(); s.innerHTML = html + " "; s.appendText(text); };
const ln = (c, w = 2) => `<svg width="18" height="12"><line x1="0" y1="6" x2="18" y2="6" stroke="${c}" stroke-width="${w}"/></svg>`;
key(ln(C.g), "budget line w₁ + w₂ = 1");
key(ln(C.f, 1.5), "variance contour through your point");
key(ln(C.muted, 1.5), "lowest contour the line touches");
key(`<svg width="18" height="12"><path d="M1 6 H12 M10 2 L17 6 L10 10 Z" stroke="${C.f}" fill="${C.f}" stroke-width="2"/></svg>`, "uphill for variance");
key(`<svg width="18" height="12"><path d="M1 6 H12 M10 2 L17 6 L10 10 Z" stroke="${C.g}" fill="${C.g}" stroke-width="2"/></svg>`, "uphill for the budget");

const NS = "http://www.w3.org/2000/svg", u = 150, lo = -0.5, hi = 1.5, pad = { l: 34, r: 8, t: 8, b: 34 };
const W = pad.l + pad.r + u * (hi - lo), H = pad.t + pad.b + u * (hi - lo);
const X = x => pad.l + (x - lo) * u, Y = y => pad.t + (hi - y) * u;
const svg = document.createElementNS(NS, "svg");
svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
svg.style.cssText = "width:100%;height:auto;display:block";
root.appendChild(svg);
const mk = (tag, attrs, parent = svg) => {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  parent.appendChild(e); return e;
};
const clipId = "qw-lag-clip-" + Math.random().toString(36).slice(2, 8);
mk("rect", { x: X(lo), y: Y(hi), width: u * (hi - lo), height: u * (hi - lo) }, mk("clipPath", { id: clipId }, mk("defs", {})));
for (let t = -0.5; t <= 1.51; t += 0.5) {
  mk("line", { x1: X(t), x2: X(t), y1: Y(lo), y2: Y(hi), stroke: C.grid, "stroke-width": 1 });
  mk("line", { x1: X(lo), x2: X(hi), y1: Y(t), y2: Y(t), stroke: C.grid, "stroke-width": 1 });
  mk("text", { x: X(t), y: Y(lo) + 15, "text-anchor": "middle", fill: C.ink2, "font-size": 11 }).textContent = t;
  mk("text", { x: X(lo) - 5, y: Y(t) + 4, "text-anchor": "end", fill: C.ink2, "font-size": 11 }).textContent = t;
}
mk("text", { x: X(0.5), y: H - 4, "text-anchor": "middle", fill: C.ink2, "font-size": 12 }).textContent = "w₁ (vol 10%)  ·  vertical: w₂ (vol 20%)";
const layer = mk("g", { "clip-path": `url(#${clipId})` });
const tip = root.createDiv();
tip.style.cssText = `position:absolute;pointer-events:none;display:none;padding:6px 8px;border-radius:6px;background:${C.surface};` +
  `border:1px solid ${C.ring};box-shadow:0 2px 8px rgba(0,0,0,.15);color:${C.ink};font-size:12px;white-space:nowrap`;
const readout = root.createDiv();
readout.style.cssText = `margin-top:6px;color:${C.ink2};line-height:1.5`;

function draw() {
  const w1 = Number(sw.input.value), r = Number(sr.input.value), w2 = 1 - w1;
  sw.out.textContent = w1.toFixed(2); sr.out.textContent = r.toFixed(2);
  const c12 = r * s1 * s2, v = (a, b) => s1 * s1 * a * a + 2 * c12 * a * b + s2 * s2 * b * b;
  const g1 = 2 * (s1 * s1 * w1 + c12 * w2), g2 = 2 * (c12 * w1 + s2 * s2 * w2);   // gradient of variance = marginal variances
  const o1 = (s2 * s2 - c12) / (s1 * s1 + s2 * s2 - 2 * c12), vmin = v(o1, 1 - o1), lam = 2 * vmin;
  layer.replaceChildren();
  const ellipse = (c, stroke, width) => {                  // contour {w : w'Σw = c}, via Cholesky of Σ
    const a = s1, b = r * s2, d = s2 * Math.sqrt(1 - r * r), k = Math.sqrt(c), pts = [];
    for (let i = 0; i <= 120; i++) {
      const t = 2 * Math.PI * i / 120, p = Math.cos(t), q = Math.sin(t);
      pts.push(`${X(k * (p / a - b * q / (a * d))).toFixed(1)},${Y(k * q / d).toFixed(1)}`);
    }
    mk("path", { d: "M" + pts.join("L") + "Z", fill: "none", stroke, "stroke-width": width }, layer);
  };
  ellipse(vmin, C.muted, 1.5);
  ellipse(v(w1, w2), C.f, 1.5);
  mk("line", { x1: X(lo), y1: Y(1 - lo), x2: X(hi), y2: Y(1 - hi), stroke: C.g, "stroke-width": 2 }, layer);
  const arrow = (dx, dy, color, len) => {                  // unit-direction arrow from the current point
    const n = Math.hypot(dx, dy) || 1, ex = X(w1) + len * dx / n, ey = Y(w2) - len * dy / n, ang = Math.atan2(-dy, dx);
    mk("line", { x1: X(w1), y1: Y(w2), x2: ex, y2: ey, stroke: color, "stroke-width": 2.5 }, layer);
    const hx = (s) => ex - 9 * Math.cos(ang + s), hy = (s) => ey - 9 * Math.sin(ang + s);
    mk("path", { d: `M${ex},${ey} L${hx(0.45)},${hy(0.45)} L${hx(-0.45)},${hy(-0.45)} Z`, fill: color }, layer);
  };
  arrow(g1, g2, C.f, 48); arrow(1, 1, C.g, 34);
  mk("circle", { cx: X(o1), cy: Y(1 - o1), r: 4, fill: C.muted }, layer);
  mk("circle", { cx: X(w1), cy: Y(w2), r: 6, fill: C.ink, stroke: C.surface, "stroke-width": 2 }, layer);
  const hit = mk("circle", { cx: X(w1), cy: Y(w2), r: 14, fill: "transparent" }, layer);
  hit.addEventListener("mouseenter", () => {
    const box = svg.getBoundingClientRect(), rb = root.getBoundingClientRect(), k = box.width / W;
    tip.innerHTML = `<b>Your portfolio</b><br>w = (${w1.toFixed(2)}, ${w2.toFixed(2)})<br>variance ${v(w1, w2).toFixed(5)}, vol ${(100 * Math.sqrt(v(w1, w2))).toFixed(1)}%` +
      `<br>marginal variance: ${g1.toFixed(4)} | ${g2.toFixed(4)}`;
    tip.style.left = `${box.left - rb.left + X(w1) * k + 12}px`; tip.style.top = `${box.top - rb.top + Y(w2) * k - 10}px`;
    tip.style.display = "block";
  });
  hit.addEventListener("mouseleave", () => { tip.style.display = "none"; });
  readout.replaceChildren();
  const b = readout.createEl("strong", { text: `Variance ${v(w1, w2).toFixed(5)} (vol ${(100 * Math.sqrt(v(w1, w2))).toFixed(1)}%)` });
  b.style.color = C.ink;
  readout.appendText(`. Marginal variance of asset 1: ${g1.toFixed(4)}, of asset 2: ${g2.toFixed(4)}.`);
  readout.createEl("br");
  if (Math.abs(g1 - g2) < 5e-4) readout.appendText(`At the optimum: both marginals equal λ = ${lam.toFixed(4)} = 2 × minimum variance.`);
  else readout.appendText(`Not optimal: moving 1% of the budget from asset ${g1 > g2 ? 1 : 2} to asset ${g1 > g2 ? 2 : 1} cuts variance by about ` +
    `${(0.01 * Math.abs(g1 - g2)).toFixed(5)}. Best: w₁ = ${o1.toFixed(2)}, variance ${vmin.toFixed(5)}.`);
}
sw.input.addEventListener("input", draw);
sr.input.addEventListener("input", draw);
btn.addEventListener("click", () => {
  const r = Number(sr.input.value), c12 = r * s1 * s2;
  sw.input.value = ((s2 * s2 - c12) / (s1 * s1 + s2 * s2 - 2 * c12)).toFixed(2); draw();
});
draw();
```

*What to notice: the arrows line up exactly when the two marginal variances are equal. That common value is $\lambda = 2 \times$ the minimum variance. With high correlation the high-vol asset becomes a hedge, and its optimal weight goes negative.*

### Prediction-market corner: bet your beliefs
A market has mutually exclusive outcomes (say, three candidates). Each outcome has a contract that pays \$1 if it happens. The prices $p_i$ sum to 1. Your probabilities are $q_i$. You split your whole bankroll across the contracts, a fraction $b_i$ on outcome $i$. You want to maximise expected log wealth (the Kelly criterion). If outcome $i$ happens, your wealth multiplies by $b_i/p_i$.
$$\max_b \sum_i q_i \log\frac{b_i}{p_i}\quad\text{subject to}\quad \sum_i b_i = 1.$$
- **$b_i$:** the fraction of your bankroll that you stake on outcome $i$.
- **$p_i$:** the market price of the contract on outcome $i$.
- **$q_i$:** your probability that outcome $i$ happens.
- **$b_i/p_i$:** the number of contracts you hold on outcome $i$. It is also your wealth multiple if $i$ happens.
- **$\sum_i b_i = 1$:** the budget rule. You stake the whole bankroll.

In words: choose the stakes that give the highest average log growth of wealth, using all of the bankroll.

The Lagrange condition is $q_i/b_i = \lambda$ for every $i$. So $b_i = q_i/\lambda$, and the budget forces $\lambda = 1$. Answer: **$b_i = q_i$, whatever the prices.** The prices only decide how fast you grow. The expected log growth is $\sum_i q_i\log(q_i/p_i)$. This is the Kullback–Leibler (KL) divergence between your beliefs and the market's prices. If you agree with the market, it is zero ([[Kelly Criterion and Bet Sizing]]).

The tidy answer depends on two things: prices that sum to exactly 1, and the freedom to hold any mix. With fees or an overround (prices summing to more than 1), cash becomes better than buying every outcome. The "stake must be $\ge 0$" constraints then start to bind. You then need [[KKT Conditions]], the inequality version of this note.

### When the constraint is an inequality
"Long-only" ($w_i \ge 0$) or "risk at most 10%" are inequalities. There are two cases.
- The constraint is **slack** at the optimum (the optimum does not touch it). Then it plays no role, and its multiplier is 0.
- The constraint is **binding**. Then it acts like an equality. Its multiplier has a sign that says the constraint is pushing you back.

That's the KKT conditions in short ([[KKT Conditions]]).

> [!tip] Explain it back (about 30 seconds)
> "Lagrange multipliers are for optimising with a rule, like minimising variance while staying fully invested. Picture walking along the rule's line across the contour lines of the objective. Wherever the line crosses a contour you can still go lower along the line. So at the best point the line just touches a contour. Touching means the two uphill arrows, the gradients, are parallel: gradient of f equals lambda times gradient of g. For a budget constraint, that says every asset has the same marginal risk. Otherwise you'd move a dollar from the high-margin asset to the low one. Lambda itself is a price. It says how much the optimum improves if you loosen the rule by one unit. To use it, write f minus lambda times the constraint, set all the partial derivatives to zero, and solve."

## Definition and Key Results

**Equality-constrained problem.**
$$\min_x f(x)\quad\text{subject to}\quad g_j(x) = c_j,\qquad j = 1, \dots, m.$$
- **$x$:** the vector of $n$ variables you choose.
- **$f(x)$:** the objective, the function to minimise.
- **$g_j(x) = c_j$:** rule number $j$. The expression $g_j(x)$ must equal the target $c_j$.
- **$m$:** the number of rules.

In words: find the $x$ that makes $f$ smallest among all $x$ that obey every rule.

**Lagrangian.**
$$\mathcal L(x, \lambda) = f(x) - \sum_{j=1}^m \lambda_j\,\big(g_j(x) - c_j\big).$$
- **$f(x)$:** what you care about.
- **$g_j(x) - c_j$:** how far constraint $j$ is from being satisfied (zero when it holds).
- **$\lambda_j$:** the exchange rate between the objective and constraint $j$.

In words: the Lagrangian is the objective minus a charge for each constraint, at price $\lambda_j$ per unit missed.

**First-order (Lagrange) conditions.** Suppose $x^*$ is a local optimum. Suppose also that the constraint gradients $\nabla g_1(x^*), \dots, \nabla g_m(x^*)$ are linearly independent. This second condition is the **constraint qualification**. It means that no constraint gradient is a combination of the others. Then there exist multipliers $\lambda^*$ with
$$\nabla f(x^*) = \sum_j \lambda_j^*\,\nabla g_j(x^*),\qquad g_j(x^*) = c_j \ \text{ for all } j.$$
- **$x^*$:** the optimum.
- **$\nabla f(x^*)$:** the gradient of the objective at the optimum.
- **$\nabla g_j(x^*)$:** the gradient of constraint $j$ at the optimum.
- **$\lambda_j^*$:** the multiplier of constraint $j$ at the optimum.

In words: at the optimum, the objective's gradient is a weighted sum of the constraint gradients, and every constraint holds. That is $n + m$ equations in $n + m$ unknowns.

**Sufficiency.** Suppose $f$ is convex and the constraints are linear ($Ax = b$). Then any point that satisfies these conditions is a global minimum.

**Envelope theorem (shadow price).** Let $V(c)$ be the optimal value as a function of the constraint levels. Then
$$\frac{\partial V}{\partial c_j} = \lambda_j^*.$$
- **$V(c)$:** the best value of the objective when the constraint targets are $c$.
- **$\partial V/\partial c_j$:** the change in that best value per unit change in target $c_j$.
- **$\lambda_j^*$:** the multiplier of constraint $j$ at the optimum.

In words: $\lambda_j$ is the rate at which the best achievable objective changes as constraint $j$ is loosened.

**Global minimum-variance (GMV) portfolio.** Minimise $w^\top\Sigma w$ subject to $\mathbf 1^\top w = 1$:
$$w_{\text{GMV}} = \frac{\Sigma^{-1}\mathbf 1}{\mathbf 1^\top\Sigma^{-1}\mathbf 1},\qquad \sigma^2_{\text{GMV}} = \frac{1}{\mathbf 1^\top\Sigma^{-1}\mathbf 1},\qquad \lambda = 2\sigma^2_{\text{GMV}}.$$
- **$w$:** the vector of portfolio weights. $w_{\text{GMV}}$ is the vector with the lowest variance.
- **$\Sigma$:** the covariance matrix of the asset returns. $\Sigma^{-1}$ is its inverse.
- **$\mathbf 1$:** a vector of ones. So $\mathbf 1^\top w$ is the sum of the weights.
- **$\sigma^2_{\text{GMV}}$:** the variance of the GMV portfolio.
- **$\Sigma^{-1}\mathbf 1$:** "risk-adjusted" raw weights. With uncorrelated assets this is just $1/\sigma_i^2$, which is inverse-variance weighting.
- **The denominator $\mathbf 1^\top\Sigma^{-1}\mathbf 1$:** rescales the raw weights so they sum to 1.
- **$\lambda$:** the multiplier of the budget rule. It equals twice the minimum variance.

In words: weight each asset by its risk-adjusted raw weight, then rescale so the weights sum to 1.

**Equal marginal risk:** $(\Sigma w)_i = \sigma^2_{\text{GMV}}$ for every $i$. So every asset has the same covariance with the GMV portfolio. That covariance equals the variance of the GMV portfolio. So every asset has a beta of exactly 1 to the GMV portfolio.

**Two assets.**
$$w_1 = \frac{\sigma_2^2 - \sigma_{12}}{\sigma_1^2 + \sigma_2^2 - 2\sigma_{12}},\qquad w_2 = 1 - w_1,$$
- **$w_1$, $w_2$:** the weights in asset 1 and asset 2.
- **$\sigma_1^2$, $\sigma_2^2$:** the variances of the two assets.
- **$\sigma_{12} = \rho\sigma_1\sigma_2$:** the covariance of the two assets. $\rho$ is their correlation.
- **The denominator:** the variance of the long-short portfolio "asset 1 minus asset 2".

In words: asset 1 gets more weight when asset 2 is riskier, and the covariance shifts the split.

Take asset 1 as the low-vol asset. The high-vol asset gets a negative weight exactly when $\sigma_{12} > \sigma_1^2$, i.e. $\rho > \sigma_1/\sigma_2$. With vols 10% and 20% that means $\rho > 0.5$. The high-vol asset is then more useful as a hedge than as a holding.

**Mean-variance with a budget.** Maximise $\mu^\top w - \tfrac{\gamma}{2}w^\top\Sigma w$ subject to $\mathbf 1^\top w = 1$:
$$w = \frac{1}{\gamma}\,\Sigma^{-1}\big(\mu - \eta\,\mathbf 1\big),\qquad \eta = \frac{\mathbf 1^\top\Sigma^{-1}\mu - \gamma}{\mathbf 1^\top\Sigma^{-1}\mathbf 1}.$$
- **$\mu$:** the vector of expected returns.
- **$w$, $\Sigma$, $\mathbf 1$:** the weights, the covariance matrix and the vector of ones, as before.
- **$\gamma$:** risk aversion. Larger $\gamma$ means smaller active bets.
- **$\eta$:** the budget's multiplier. It acts as a hurdle rate. Each asset's expected return is judged relative to $\eta$. Only the excess gets risk-adjusted weight.

In words: hold each asset in proportion to its risk-adjusted expected return above the hurdle rate $\eta$, scaled down by risk aversion.

**Minimum-variance portfolio with given exposures** (Grinold and Kahn's "characteristic portfolios"). Minimise $w^\top\Sigma w$ subject to $X^\top w = e$ (for example, unit exposure to a signal and zero exposure to each sector):
$$w = \Sigma^{-1}X\,\big(X^\top\Sigma^{-1}X\big)^{-1}e.$$
- **$X$:** a matrix with one column per attribute (a signal, a sector dummy, beta). Each row is one asset.
- **$X^\top w$:** the exposures of the portfolio $w$ to the attributes.
- **$e$:** the target exposures, such as 1 for the signal and 0 for each sector.
- **$\Sigma$:** the covariance matrix of the asset returns.

In words: this is the lowest-variance portfolio that has exactly the target exposures.

> [!note]- Advanced: second-order conditions and constraint qualification
> - **Second-order test.** Take a candidate $(x^*, \lambda^*)$. Look at the Hessian (the matrix of second derivatives) of the Lagrangian, $\nabla^2_{xx}\mathcal L = \nabla^2 f - \sum_j\lambda_j\nabla^2 g_j$. Restrict it to directions $d$ that keep the constraints satisfied to first order ($\nabla g_j^\top d = 0$ for all $j$). If $d^\top\nabla^2_{xx}\mathcal L\,d > 0$ for all such $d \ne 0$, the candidate is a strict local minimum. (The "bordered Hessian" determinant test is a way of checking this.) Note that the curvature of the constraints enters through $\lambda_j\nabla^2 g_j$. A curved constraint can turn a candidate into a minimum or a maximum.
> - **Constraint qualification.** Suppose the constraint gradients are linearly dependent at the optimum. Then multipliers may not exist, because the gradient condition can fail at the true optimum. Or they may not be unique, as with duplicated constraints. The linear-independence condition (LICQ) rules this out. Linear constraints that are consistent and non-redundant always satisfy it.
> - **Saddle-point view.** For convex problems, the optimum is a saddle point of $\mathcal L$. It is a minimum over $x$ and a maximum over $\lambda$. This leads to [[Duality]], where you solve for the multipliers directly.

## Derivation

**Why the gradients must be parallel, in words.** At the optimum, consider any direction $d$ you're allowed to move in. An allowed direction keeps $g$ constant to first order. Moving in direction $d$ or $-d$ must not lower $f$. So $f$'s slope in that direction is zero. So $\nabla f$ is perpendicular to every allowed direction. The allowed directions are exactly those perpendicular to $\nabla g$. A vector perpendicular to everything that is perpendicular to $\nabla g$ must point along $\nabla g$: $\nabla f = \lambda\nabla g$.

**Why the GMV formula looks like that, in words.** Setting the Lagrangian's gradient to zero gives $2\Sigma w = \lambda\mathbf 1$. This says "covariance matrix times weights is the same number for every asset". Undo the covariance matrix: $w$ is proportional to $\Sigma^{-1}\mathbf 1$. The budget fixes the proportionality constant.

> [!note]- Full derivations (reference; the GMV portfolio is a common whiteboard question)
> ### 1. The Lagrange condition (one constraint)
> Let $x^*$ minimise $f$ on $\{g = c\}$ with $\nabla g(x^*) \ne 0$. Take any smooth path $x(t)$ on the constraint surface with $x(0) = x^*$ and velocity $d = x'(0)$. Since $g(x(t)) = c$ for all $t$, differentiating gives $\nabla g(x^*)^\top d = 0$. Since $t = 0$ minimises $f(x(t))$, its derivative is zero: $\nabla f(x^*)^\top d = 0$. By the implicit function theorem, every $d$ with $\nabla g^\top d = 0$ is the velocity of some such path. So $\nabla f(x^*)$ is orthogonal to the subspace $\{d : \nabla g^\top d = 0\} = (\operatorname{span}\nabla g)^\perp$, hence lies in $\operatorname{span}\nabla g$: $\nabla f(x^*) = \lambda\nabla g(x^*)$. With $m$ constraints the same argument gives $\nabla f \in \operatorname{span}\{\nabla g_1, \dots, \nabla g_m\}$.
>
> ### 2. Global minimum-variance portfolio
> $\mathcal L = w^\top\Sigma w - \lambda(\mathbf 1^\top w - 1)$. Then
> $$\nabla_w\mathcal L = 2\Sigma w - \lambda\mathbf 1 = 0 \;\Longrightarrow\; w = \tfrac{\lambda}{2}\,\Sigma^{-1}\mathbf 1.$$
> The budget gives $\tfrac{\lambda}{2}\,\mathbf 1^\top\Sigma^{-1}\mathbf 1 = 1$, so $\tfrac{\lambda}{2} = 1/(\mathbf 1^\top\Sigma^{-1}\mathbf 1)$ and $w = \Sigma^{-1}\mathbf 1/(\mathbf 1^\top\Sigma^{-1}\mathbf 1)$. The minimum variance is $w^\top\Sigma w = \tfrac{\lambda}{2}\,w^\top\mathbf 1 = \tfrac{\lambda}{2}$, so $\lambda = 2\sigma^2_{\text{GMV}}$ and $\Sigma w = \sigma^2_{\text{GMV}}\mathbf 1$. Since $\Sigma \succ 0$ the objective is strictly convex and this is the unique global minimum.
>
> ### 3. Envelope theorem
> Let $x^*(c)$ and $\lambda^*(c)$ solve the problem for level $c$, and $V(c) = f(x^*(c))$. By the chain rule and the Lagrange condition,
> $$V'(c) = \nabla f^\top\frac{dx^*}{dc} = \lambda^*\,\nabla g^\top\frac{dx^*}{dc} = \lambda^*\,\frac{d}{dc}\,g(x^*(c)) = \lambda^*\,\frac{d}{dc}\,c = \lambda^*.$$
> Check on GMV with budget $\mathbf 1^\top w = c$: $V(c) = c^2/(\mathbf 1^\top\Sigma^{-1}\mathbf 1)$, so $V'(1) = 2/(\mathbf 1^\top\Sigma^{-1}\mathbf 1) = \lambda$. ✓
>
> ### 4. Mean-variance with a budget
> $\mathcal L = \mu^\top w - \tfrac\gamma2 w^\top\Sigma w - \eta(\mathbf 1^\top w - 1)$. Stationarity: $\mu - \gamma\Sigma w - \eta\mathbf 1 = 0$, so $w = \Sigma^{-1}(\mu - \eta\mathbf 1)/\gamma$. The budget gives $\mathbf 1^\top\Sigma^{-1}\mu - \eta\,\mathbf 1^\top\Sigma^{-1}\mathbf 1 = \gamma$, hence $\eta = (\mathbf 1^\top\Sigma^{-1}\mu - \gamma)/(\mathbf 1^\top\Sigma^{-1}\mathbf 1)$.
>
> ### 5. Characteristic portfolios
> $\mathcal L = w^\top\Sigma w - \lambda^\top(X^\top w - e)$ with a vector of multipliers. Stationarity: $2\Sigma w = X\lambda$, so $w = \tfrac12\Sigma^{-1}X\lambda$. The constraints give $\tfrac12 X^\top\Sigma^{-1}X\lambda = e$, so $\tfrac12\lambda = (X^\top\Sigma^{-1}X)^{-1}e$ and $w = \Sigma^{-1}X(X^\top\Sigma^{-1}X)^{-1}e$. With $\Sigma = \sigma^2 I$ this is the OLS weight matrix $X(X^\top X)^{-1}$ from [[OLS Regression]].
>
> ### 6. Bet your beliefs
> $\mathcal L = \sum_i q_i\log(b_i/p_i) - \lambda(\sum_i b_i - 1)$. Stationarity: $q_i/b_i = \lambda$, so $b_i = q_i/\lambda$. The budget gives $\sum_i q_i/\lambda = 1/\lambda = 1$, so $b_i = q_i$. The objective is concave (a positive sum of logs) and the constraint linear, so this is the global maximum. Its value is $\sum_i q_i\log(q_i/p_i) = D_{\mathrm{KL}}(q\,\|\,p) \ge 0$.

## Worked Example

**1. Two-asset minimum variance by hand.** Asset 1 has vol 10%, asset 2 has vol 20%, correlation 0. Minimise $0.01w_1^2 + 0.04w_2^2$ subject to $w_1 + w_2 = 1$.
1. Lagrangian: $\mathcal L = 0.01w_1^2 + 0.04w_2^2 - \lambda(w_1 + w_2 - 1)$.
2. Partial derivatives set to zero: $0.02\,w_1 = \lambda$ and $0.08\,w_2 = \lambda$. So $w_1 = 50\lambda$ and $w_2 = 12.5\lambda$.
3. Budget: $62.5\lambda = 1$, so $\lambda = 0.016$, $w_1 = 0.8$, $w_2 = 0.2$.
4. Minimum variance: $0.01(0.64) + 0.04(0.04) = 0.0064 + 0.0016 = 0.008$, a vol of 8.9%, lower than either asset alone. As promised, $\lambda = 2 \times 0.008$.
5. Check "equal marginal risk": $0.02 \times 0.8 = 0.016$ and $0.08 \times 0.2 = 0.016$. ✓ With zero correlation the weights are inverse-variance: $1/0.01 : 1/0.04 = 100 : 25 = 0.8 : 0.2$.
6. Shadow price: force a budget of 1.01 instead. The weights scale by 1.01, so the variance scales by $1.01^2$: $0.008 \times 1.0201 = 0.0081608$. The increase, $0.000161$, matches $\lambda \times 0.01 = 0.00016$.

**2. A classic brainteaser.** Maximise $xy$ subject to $x + y = 10$.
- $\nabla(xy) = (y, x)$ and $\nabla(x + y) = (1, 1)$. Parallel means $y = \lambda$ and $x = \lambda$, so $x = y = 5$ and the maximum is $25$.
- $\lambda = 5$ predicts that raising the sum to 10.1 raises the best product by about $5 \times 0.1 = 0.5$. Exact: $5.05^2 = 25.5025$. ✓

**3. Bet your beliefs.** Three mutually exclusive outcomes priced $p = (0.50, 0.30, 0.20)$; you believe $q = (0.60, 0.25, 0.15)$.
- Kelly stakes: $b = q = (0.60, 0.25, 0.15)$ of your bankroll. That buys $b_i/p_i = 1.2$, $0.83$ and $0.75$ contracts per \$1 of bankroll.
- You end with 1.2× your money if outcome 1 happens, and *lose* money otherwise. You still grow on average: expected log growth is $0.6\log 1.2 + 0.25\log 0.833 + 0.15\log 0.75 = 0.1094 - 0.0456 - 0.0432 = 0.0207$ per bet, about 2%.

## Common Mistakes

The three most common mistakes come first.

- **Treating the candidate as the answer.** The recipe finds candidates. Stationary points of the Lagrangian include constrained maxima and saddles. Without convexity, check them.
- **Treating inequalities as equalities.** Some people impose $w_i = 0$ instead of $w_i \ge 0$, or force a risk limit to bind. This gives the wrong answer whenever the constraint should be slack. Use KKT.
- **Reading $\lambda$ as a meaningless helper number.** $\lambda$ is a price with units, and it answers "what does this rule cost me?". See the units point below.
- **Sign conventions.** $f - \lambda g$ and $f + \lambda g$ give multipliers of opposite sign. The meaning (a shadow price) is the same. Only the bookkeeping differs.
- **Reading $\lambda$ without units.** A multiplier is "objective units per unit of constraint". Rescale the constraint (weights in % instead of fractions) and $\lambda$ rescales too. Compare multipliers only after normalising.
- **Inverting $\Sigma$ blindly.** The closed forms use $\Sigma^{-1}$. With a noisy or near-singular sample covariance, GMV weights become extreme and unstable. Shrink $\Sigma$ first. Also solve the linear system rather than forming the inverse ([[Covariance Estimation and Shrinkage]], [[Estimation Error in Optimization]]).
- **Constraint qualification.** Redundant or degenerate constraints (the same neutrality imposed twice, a cusp) make multipliers non-unique or non-existent.

## Python

The closed-form GMV portfolio against a numerical optimiser, the equal-marginal-risk property, the shadow price, and "bet your beliefs".

```python
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(1)

# A random but valid 5-asset covariance matrix (vols 15-35%)
n = 5
B = rng.normal(size=(n, n))
C = B @ B.T + n * np.eye(n)                      # positive definite by construction
corr = C / np.sqrt(np.outer(np.diag(C), np.diag(C)))
vols = rng.uniform(0.15, 0.35, n)
S = np.outer(vols, vols) * corr
one = np.ones(n)

# 1) Minimum-variance portfolio: Lagrange closed form vs a numerical constrained optimiser
w_lagr = np.linalg.solve(S, one) / (one @ np.linalg.solve(S, one))
res = minimize(lambda w: w @ S @ w, x0=one / n, method="SLSQP",
               constraints=[{"type": "eq", "fun": lambda w: w.sum() - 1}], options={"ftol": 1e-14})
print("closed form :", w_lagr.round(4))
print("SLSQP       :", res.x.round(4))

# 2) Every asset has the same marginal variance, and it equals lambda = 2 * minimum variance
var_min = w_lagr @ S @ w_lagr
print("marginal variances 2(Sw)_i:", (2 * S @ w_lagr).round(5), "  2*var_min:", round(2 * var_min, 5))

# 3) Shadow price: loosen the budget from 1 to 1.01; the minimum variance rises by about lambda * 0.01
var_at = lambda c: c**2 / (one @ np.linalg.solve(S, one))   # min variance with budget sum(w) = c
print(f"actual change {var_at(1.01) - var_at(1.0):.6f}  vs  lambda * 0.01 = {2 * var_min * 0.01:.6f}")

# 4) Prediction market, mutually exclusive outcomes: maximise expected log wealth sum q_i log(b_i/p_i)
#    subject to sum b_i = 1. Lagrange says: stake your beliefs, b_i = q_i, whatever the prices.
p = np.array([0.50, 0.30, 0.20])     # market prices (sum to 1)
q = np.array([0.60, 0.25, 0.15])     # your probabilities
res = minimize(lambda b: -(q * np.log(b / p)).sum(), x0=np.full(3, 1 / 3), method="SLSQP",
               bounds=[(1e-9, 1)] * 3, constraints=[{"type": "eq", "fun": lambda b: b.sum() - 1}])
print("optimal stakes:", res.x.round(4), "| growth per bet:", round(-res.fun, 5),
      "| KL(q||p):", round((q * np.log(q / p)).sum(), 5))
```

Expected output (last digits may vary with your numpy/scipy versions):
```
closed form : [0.1488 0.1916 0.2569 0.2767 0.1259]
SLSQP       : [0.1488 0.1916 0.2569 0.2767 0.1259]
marginal variances 2(Sw)_i: [0.02039 0.02039 0.02039 0.02039 0.02039]   2*var_min: 0.02039
actual change 0.000205  vs  lambda * 0.01 = 0.000204
optimal stakes: [0.6  0.25 0.15] | growth per bet: 0.02066 | KL(q||p): 0.02066
```

What it shows:
- The Lagrange closed form and a general-purpose constrained optimiser (SLSQP) agree.
- At the optimum all five marginal variances are identical and equal $\lambda = 2\sigma^2_{\min}$.
- Loosening the budget by 0.01 raises the minimum variance by $\lambda \times 0.01$, to first order (the tiny gap is the second-order term).
- The Kelly stakes equal your probabilities, and the growth rate equals the KL divergence between your beliefs and the prices.

## Why a Quant Cares

- **Closed-form portfolios.** GMV, mean-variance with a budget, the tangency portfolio and factor-mimicking (characteristic) portfolios all come from one Lagrangian each. They are the benchmarks you compare a numerical optimiser against ([[Mean-Variance Optimization]], [[Minimum Variance Portfolio]], [[Efficient Frontier and Tangency Portfolio]]).
- **Risk attribution.** The equal-marginal-risk condition is the starting point of [[Risk Decomposition and Marginal Contribution]]. It is also the starting point of [[Risk Parity]], which equalises *total* rather than marginal risk contributions.
- **Pricing your constraints.** Production optimisers report a multiplier (dual value) for every constraint. They tell you which limit is costing the most expected return. For example: "the sector-neutrality constraint costs 40 bp of alpha a year, the turnover cap costs 10". That is the evidence for renegotiating a limit with risk management. In cvxpy it's `constraint.dual_value` ([[Using cvxpy]]).
- **Neutralisation.** "The minimum-variance portfolio with unit exposure to my signal and zero exposure to sectors and beta" is a Lagrangian problem. Its solution is a GLS regression, which links portfolio construction to [[OLS Regression]] and [[Beta and Sector Neutralization]].
- **Statistics and ML.** Three examples use multipliers. The first is maximum likelihood with probabilities that must sum to 1 (the multinomial MLE $\hat p_i = n_i/N$). The second is maximum-entropy distributions. The third is the SVM dual. The econometric "Lagrange multiplier test" is named after the multiplier of the restriction being tested.
- **Prediction markets.** There are three uses.
  - Kelly staking across mutually exclusive outcomes ("bet your beliefs").
  - Turning quoted prices into probabilities that sum to 1. Minimising the KL distance to the quotes under $\sum_i p_i = 1$ gives plain proportional rescaling.
  - Sizing across several markets under a capital limit.

## Interview Questions

> [!question]- Maximise $xy$ subject to $x + y = 10$. Then explain the method you used.
> Lagrange: $\nabla(xy) = (y, x) = \lambda(1, 1)$, so $x = y = \lambda$; the constraint gives $x = y = 5$ and $xy = 25$. The method: at a constrained optimum you can't improve by moving along the constraint. So the objective's gradient has no component along the constraint. That means it is parallel to the constraint's gradient. You can also substitute $y = 10 - x$ here. But the multiplier method scales to many variables and constraints. Also, $\lambda = 5$ tells you the best product rises by about 5 per unit increase in the sum.

> [!question]- Why must $\nabla f$ be parallel to $\nabla g$ at the optimum?
> Allowed moves keep $g$ constant, so they are perpendicular to $\nabla g$. At the optimum, no allowed move can lower $f$ to first order, so $\nabla f$ is perpendicular to every allowed move. The vectors perpendicular to all of those are exactly the multiples of $\nabla g$. Geometrically: the constraint curve is tangent to a contour of $f$. If it crossed one, you could slide along the constraint to a lower contour.

> [!question]- Derive the global minimum-variance portfolio.
> Minimise $w^\top\Sigma w$ subject to $\mathbf 1^\top w = 1$. Lagrangian $w^\top\Sigma w - \lambda(\mathbf 1^\top w - 1)$; stationarity $2\Sigma w = \lambda\mathbf 1$, so $w \propto \Sigma^{-1}\mathbf 1$. Normalising: $w = \Sigma^{-1}\mathbf 1/(\mathbf 1^\top\Sigma^{-1}\mathbf 1)$, with variance $1/(\mathbf 1^\top\Sigma^{-1}\mathbf 1)$. It's the global minimum because $\Sigma \succ 0$ makes the objective strictly convex. Two assets: $w_1 = (\sigma_2^2 - \sigma_{12})/(\sigma_1^2 + \sigma_2^2 - 2\sigma_{12})$. With zero correlations it reduces to inverse-variance weights.

> [!question]- What does the multiplier mean? What is it in the GMV problem?
> It's the shadow price of the constraint. It is the rate of change of the optimal value as the constraint level is loosened: $\partial V/\partial c = \lambda$ (envelope theorem). In GMV with budget $c$, $V(c) = c^2\sigma^2_{\text{GMV}}$, so $\lambda = V'(1) = 2\sigma^2_{\text{GMV}}$. Forcing one more unit of investment raises the minimum variance by about twice the minimum variance. Its units are "objective units per constraint unit". A multiplier of zero means the constraint isn't costing you anything at the margin.

> [!question]- Show that every asset has the same covariance with the GMV portfolio.
> The first-order condition is $\Sigma w = \tfrac{\lambda}{2}\mathbf 1$. But $(\Sigma w)_i = \mathrm{Cov}(r_i, w^\top r)$, the covariance of asset $i$ with the portfolio. So it's the same for every asset, and multiplying by $w^\top$ shows it equals $\sigma^2_{\text{GMV}}$. Hence every asset's beta to the GMV portfolio is exactly 1. Intuition: suppose some asset had a lower covariance with the portfolio. Then adding a little of it (funded from the others) would reduce variance.

> [!question]- What changes if the constraint is an inequality, such as long-only?
> You can no longer just solve the stationarity equations. The reason is that you don't know in advance which constraints will bind. The KKT conditions add two things. First, multipliers on inequalities have a definite sign, because the constraint can only push, not pull. Second, complementary slackness holds: $\mu_i w_i = 0$, where $\mu_i$ is the multiplier of $w_i \ge 0$. So either the weight is positive and its multiplier is 0, or the weight sits at 0 and the multiplier is positive. In long-only GMV, the assets with zero weight are the ones whose marginal variance at the optimum is *above* $\lambda$. You'd short them if you could. The problem becomes a quadratic program solved numerically ([[KKT Conditions]], [[Quadratic Programming]]).

> [!question]- What breaks if the constraint's gradient is zero at the optimum?
> The Lagrange condition can fail at the true optimum. Example: minimise $x$ subject to $y^2 - x^3 = 0$. Feasible points have $x = y^{2/3} \ge 0$, so the minimum is at the origin. There $\nabla f = (1, 0)$ but $\nabla g = (-3x^2, 2y) = (0, 0)$. So no $\lambda$ satisfies $\nabla f = \lambda\nabla g$. The constraint has a cusp (a sharp point), and the "allowed directions" argument breaks down. That's why the theorem requires linearly independent constraint gradients. A milder version: duplicated constraints (the budget written twice) still have optima, but the multipliers are no longer unique.

> [!question]- In a prediction market with mutually exclusive outcomes, how should a Kelly bettor split their bankroll? What changes with fees?
> Maximise $\sum_i q_i\log(b_i/p_i)$ subject to $\sum_i b_i = 1$. Lagrange gives $q_i/b_i = \lambda$, so $b_i = q_i$. Stake your probabilities, regardless of the prices. The expected log growth is $D_{\mathrm{KL}}(q\,\|\,p)$, zero if you agree with the market. With fees or prices summing to more than 1, a full set of contracts costs more than the \$1 it pays. So holding cash beats "betting on everything". The non-negativity constraints $b_i \ge 0$ then bind for outcomes where your edge $q_i/p_i$ is too small. The KKT solution bets only on outcomes whose $q_i/p_i$ clears a threshold. It keeps the rest in cash. Also, in practice $q$ is uncertain. That argues for betting a fraction of Kelly ([[Kelly Criterion and Bet Sizing]]).

## Flashcards
#flashcards/optimization

Lagrange condition for $\min f$ subject to $g = c$::$\nabla f(x^*) = \lambda\nabla g(x^*)$ together with $g(x^*) = c$

Geometric meaning of $\nabla f = \lambda\nabla g$::The constraint curve is tangent to a contour of $f$. The two gradients are parallel, so no allowed move improves $f$

Economic meaning of the Lagrange condition with a budget constraint::Every asset has the same marginal cost (e.g. marginal variance). Otherwise you'd move a dollar from the high-margin asset to the low one

What does the multiplier $\lambda$ measure?::The shadow price. It is the change in the optimal value per unit loosening of the constraint (envelope theorem, $\partial V/\partial c = \lambda$)

Global minimum-variance portfolio::$w = \Sigma^{-1}\mathbf 1/(\mathbf 1^\top\Sigma^{-1}\mathbf 1)$, variance $1/(\mathbf 1^\top\Sigma^{-1}\mathbf 1)$

Two-asset minimum-variance weight on asset 1::$w_1 = (\sigma_2^2 - \sigma_{12})/(\sigma_1^2 + \sigma_2^2 - 2\sigma_{12})$

Covariance of any asset with the GMV portfolio::Equal to $\sigma^2_{\text{GMV}}$ for every asset, so every asset has beta 1 to it

Kelly stakes across mutually exclusive outcomes priced $p_i$ (sum 1), beliefs $q_i$::$b_i = q_i$ (bet your beliefs); expected log growth $= D_{\mathrm{KL}}(q\,\|\,p)$

Multiplier of a constraint that isn't binding::Zero: loosening it wouldn't change the optimum

When are the Lagrange conditions sufficient for a global minimum?::When the objective is convex and the constraints are linear (e.g. mean-variance with a PSD covariance)

## Related

- [[Optimality Conditions]]: the unconstrained case, "gradient equals zero"
- [[KKT Conditions]]: the inequality version (long-only, risk limits)
- [[Duality]]: solving for the multipliers directly; the saddle-point view
- [[Convex Sets and Functions]]: when the Lagrange candidate is the global optimum
- [[Quadratic Programming]]: mean-variance problems with inequality constraints
- [[Minimum Variance Portfolio]], [[Mean-Variance Optimization]], [[Efficient Frontier and Tangency Portfolio]]
- [[Risk Decomposition and Marginal Contribution]], [[Risk Parity]]
- [[Beta and Sector Neutralization]], [[OLS Regression]]: characteristic portfolios are GLS regressions
- [[Kelly Criterion and Bet Sizing]], [[Maximum Likelihood Estimation]]

## Sources

- [[Convex Optimization]]: Boyd and Vandenberghe, chapter 5 (duality), which develops the Lagrangian, multipliers as prices and the KKT conditions.
- [[Active Portfolio Management]]: Grinold and Kahn's "characteristic portfolios" are minimum-variance portfolios with a unit exposure to an attribute, derived with exactly this Lagrangian.
- Cover and Thomas, *Elements of Information Theory*: the horse-race model, where proportional ("bet your beliefs") betting and the KL growth rate come from.

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
