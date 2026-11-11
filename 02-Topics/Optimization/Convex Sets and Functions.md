---
type: topic
subject: optimization
phase: 2
order: 2
sprint: 5
sprint_order: 53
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
prerequisites: ["[[Positive Definite Matrices]]", "[[Matrix Calculus]]"]
aliases: ["Convexity", "Convex Function", "Convex Set", "Concave Function"]
---
# Convex Sets and Functions

> [!summary] TL;DR
> A set is **convex** if the straight line between any two of its points stays inside it. It has no dents, no holes and no separate islands. A function is **convex** if it is bowl-shaped. The straight line (chord) between any two points on its graph never dips below the graph. The payoff is one fact: for a convex problem, **any local bottom is the global bottom**. So a solver that just walks downhill gets the true answer, quickly and from any starting point. That is why quants work hard to write portfolio construction as a convex problem. It is also why "is this convex?" is a standard interview question.

## Intuition

**The big idea.** A computer finds the best portfolio by walking downhill until the ground is flat. On most landscapes it can stop in a small dip that is not the lowest point, and it cannot know. A **convex** problem has the shape of one single bowl. In a bowl, the first flat spot is always the lowest point.

**Why it matters.** With a convex problem, the answer is the true best answer. It is also the same answer every time, from any starting point. So quants try to write every portfolio problem, loss function and calibration as a convex problem.

**A real-life analogy.** Drop a marble into a salad bowl. It always rolls to the same lowest point, wherever you drop it. Now drop a marble into an egg carton. It stops in the nearest cup. That cup may not be the deepest one, and a different drop point gives a different cup. A convex problem is the salad bowl. A non-convex problem is the egg carton.

## Simple Example

**A bowl-shaped function.** Take $f(x) = x^2$.
- At $x = 1$ the value is $1$. At $x = 3$ the value is $9$.
- Go to the point halfway between them, $x = 2$. The value there is $4$.
- The average of the two end values is $(1 + 9)/2 = 5$.
- $4$ is below $5$. The curve is below the straight line that joins the two ends.

This holds for every pair of points on $x^2$. That is the test for a convex function: the value at a mix is at most the mix of the values.

**A rule with no dents, and a rule with a dent.** You have two stocks.
- Portfolio A is 100% in stock 1. Portfolio B is 100% in stock 2.
- The half-and-half mix is 50% in each.

Take the rule "the weights are not negative and add up to 100%". A obeys it, B obeys it, and the mix obeys it. Every mix of two allowed portfolios is allowed. So this rule is convex.

Now take the rule "hold at most one stock". A obeys it and B obeys it. But the mix holds two stocks, so it breaks the rule. This rule is not convex.

## Building Blocks

**1. Mixing two points.** Take two portfolios and blend them. Use a fraction $\theta$ of the first plus $1-\theta$ of the second, with $\theta$ between 0 and 1.
- Example: $A = (100\%, 0\%)$ in two stocks and $B = (0\%, 100\%)$. With $\theta = 0.25$ the mix is $0.25A + 0.75B = (25\%, 75\%)$.
- As $\theta$ runs from 0 to 1, the mix slides along the straight segment from $B$ to $A$. Every point on that segment is a **convex combination** of $A$ and $B$.

See [[Vectors and Matrix Operations]].

**2. Slope and curvature.** The first derivative $f'(x)$ is the slope of the graph. The second derivative $f''(x)$ is how fast the slope changes. It tells you which way the graph bends.
- $f(x) = x^2$: slope $2x$, curvature $f''(x) = 2$. The curvature is positive everywhere, so the graph always bends upward.
- $f(x) = x^3$: curvature $6x$, negative for $x < 0$. There the graph bends downward like a hilltop.
- With many variables, the slopes form the **gradient** (one slope per variable). The curvatures form the **Hessian** matrix ([[Matrix Calculus]]).

**3. Positive semidefinite (PSD) matrices: "curvature never negative" for matrices.** A symmetric matrix $A$ is PSD if $w^\top A w \ge 0$ for every vector $w$. An equivalent test is that all its **eigenvalues** are $\ge 0$. The eigenvalues are the curvatures of $w^\top Aw$ along its main axes.
- Example: a covariance matrix $\Sigma$. The number $w^\top\Sigma w$ is the variance of portfolio $w$. A variance can't be negative. So every genuine covariance matrix is PSD.
- With two assets of vol 20% and 30% and correlation 0.3: $\Sigma = \begin{pmatrix}0.04 & 0.018\\ 0.018 & 0.09\end{pmatrix}$, and $w = (1, -1)$ gives $0.04 + 0.09 - 2(0.018) = 0.094 \ge 0$.

See [[Positive Definite Matrices]] and [[Covariance Matrix Properties]].

**4. Local vs global minimum.** A **local minimum** is the lowest point in its own neighbourhood. It is the bottom of one dip. The **global minimum** is the lowest point anywhere. Every practical optimiser only walks downhill (see [[Gradient Descent and Variants]]). Such a method stops at the first bottom it reaches. That bottom need not be the global one.
- Example: the wiggly curve in the second figure below has bottoms at $x = 0.10$ (height 0.15) and $x = 1.84$ (height 0.94). Start a downhill walk at $x = 2.4$ and you stop at 1.84, the worse one.

## How It Works

### The problem
An optimiser is a hiker in fog. It feels the slope under its feet and steps downhill until the ground is flat. When it stops, it knows it is at *a* bottom. But it has no way to tell whether a deeper valley exists somewhere else. Trying many starting points helps but proves nothing.

Convexity removes the doubt. Suppose the landscape is a single bowl and the allowed region has no dents. Then the first flat spot you reach is the lowest point there is. That guarantee makes "can I make this convex?" the first question in design. It applies to a portfolio optimiser, a loss function or a calibration procedure.

### Convex sets: no dents
A set of allowed points is **convex** if, whenever two points are allowed, every mix of them is allowed too. Picture a rubber band stretched between any two points. It never leaves the set.

Most real portfolio constraints are convex:
- **Budget:** $\sum_i w_i = 1$, or dollar neutrality $\sum_i w_i = 0$. A flat (linear) surface.
- **Long-only and position limits:** $0 \le w_i \le 5\%$. Boxes.
- **Factor or sector neutrality:** $\sum_i \beta_i w_i = 0$. Another flat surface.
- **Risk cap:** $w^\top\Sigma w \le \sigma_{\max}^2$. A filled ellipse.
- **Gross leverage and turnover caps:** $\sum_i |w_i| \le L$ and $\sum_i |w_i - w_i^{\text{old}}| \le T$. Diamond shapes.

Some popular constraints are **not** convex:
- **Cardinality:** "hold at most 50 names". Mixing two 50-name portfolios gives up to 100 names.
- **Minimum position size:** "either $w_i = 0$ or $|w_i| \ge 0.5\%$". There is a forbidden gap between the allowed pieces.
- **Round lots** (whole numbers of shares or contracts) and any "either/or" rule.
- **A volatility target as an equality:** "vol *exactly* 10%" is the shell of an ellipse. The chord between two points on a shell passes through the inside, which is not on the shell. "Vol *at most* 10%" is convex.

![[Attachments/Convex Sets and Functions/convex-vs-nonconvex-sets.svg]]
*Left: three convex constraints at once (long-only, budget, risk cap). The allowed region (blue) has no dents. So the orange segment between any two allowed portfolios stays inside. Right: "hold at most one asset" allows only the two axes. Mixing two allowed portfolios gives the black point, which holds both assets and breaks the rule.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> # Two assets: vols 20% and 30%, correlation 0.3. Risk cap: portfolio vol <= 22%.
> S = np.array([[0.04, 0.3*0.2*0.3], [0.3*0.2*0.3, 0.09]])
> cap = 0.22**2
> g = np.linspace(-0.05, 1.1, 600)
> W1, W2 = np.meshgrid(g, g)
> var = S[0, 0]*W1**2 + 2*S[0, 1]*W1*W2 + S[1, 1]*W2**2
> ok = (W1 >= 0) & (W2 >= 0) & (W1 + W2 <= 1) & (var <= cap)
>
> fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.6), sharey=True)
> ax = axes[0]
> ax.contourf(W1, W2, ok, levels=[0.5, 1.5], colors=[BLUE], alpha=0.22)
> ax.contour(W1, W2, ok, levels=[0.5], colors=[BLUE], linewidths=2)
> ax.plot([0, 1, 0, 0], [0, 0, 1, 0], color=MUTED, linewidth=1)          # long-only + budget triangle
> ax.contour(W1, W2, var, levels=[cap], colors=[MUTED], linewidths=1)    # risk-cap ellipse
> A, B = np.array([0.8, 0.06]), np.array([0.08, 0.6])
> ax.plot(*zip(A, B), color=ORANGE, zorder=3)
> dots(ax, [A[0], B[0]], [A[1], B[1]], color=ORANGE, zorder=4)
> A_B_mid = (A + B) / 2
> arrow = dict(arrowstyle="-", color=MUTED, linewidth=1)
> ax.annotate("every mix of two allowed\nportfolios is still allowed", xy=A_B_mid, xytext=(0.12, 0.92), fontsize=10,
>             color=INK2, arrowprops=arrow)
> ax.annotate("budget\n$w_1+w_2\\leq 1$", xy=(0.52, 0.48), xytext=(0.74, 0.66), fontsize=9, color=INK2, arrowprops=arrow)
> ax.annotate("risk cap\nvol $\\leq$ 22%", xy=(1.0, 0.165), xytext=(0.86, 0.36), fontsize=9, color=INK2, arrowprops=arrow)
> ax.set_title("Convex: long-only + budget + risk cap")
> ax.set_xlabel("Weight in asset 1, $w_1$"); ax.set_ylabel("Weight in asset 2, $w_2$")
>
> ax = axes[1]
> ax.plot([0, 1], [0, 0], color=BLUE, linewidth=5, solid_capstyle="butt", label="allowed portfolios")
> ax.plot([0, 0], [0, 1], color=BLUE, linewidth=5, solid_capstyle="butt")
> A, B = np.array([0.8, 0.0]), np.array([0.0, 0.8])
> ax.plot(*zip(A, B), color=ORANGE, label="mixes of two allowed portfolios")
> dots(ax, [A[0], B[0]], [A[1], B[1]], color=ORANGE, zorder=4)
> dots(ax, [0.4], [0.4], color=INK, zorder=4)
> ax.annotate("50/50 mix holds both assets:\nnot allowed", xy=(0.4, 0.4), xytext=(0.45, 0.62), fontsize=10,
>             color=INK2, arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=1))
> ax.set_title("Not convex: hold at most one asset")
> ax.set_xlabel("Weight in asset 1, $w_1$")
> ax.legend(loc="upper right")
> for ax in axes:
>     ax.set_xlim(-0.05, 1.1); ax.set_ylim(-0.05, 1.1); ax.set_aspect("equal")
> save(fig, "Convex Sets and Functions", "convex-vs-nonconvex-sets")
> ```

**Why stacking convex constraints stays convex.** Suppose two portfolios satisfy every constraint. Each constraint on its own keeps every mix of the two inside it. So every mix satisfies all of them at once. In set language: the **intersection** of convex sets is convex. The **union** is not (the right panel is the union of two segments). So you can pile on budget, neutrality, position and risk constraints without losing convexity. But a single "either/or" rule breaks it.

### Convex functions: bowls
A function is **convex** if the chord between any two points on its graph lies on or above the graph. In words: **the value at a mix is at most the mix of the values.** Portfolio variance is the classic example. The variance of a 50/50 blend is at most the average of the two variances. That gap is diversification.

Three equivalent ways to see it, from most to least visual:
1. **Chords above:** the chord test just described.
2. **Tangents below:** every tangent line lies on or below the graph. So the straight-line estimate $f(x) + f'(x)(y-x)$ never overestimates $f(y)$.
3. **Curvature never negative:** $f''(x) \ge 0$ everywhere. With many variables, the Hessian is PSD everywhere.

A function is **concave** if its negative is convex. It is an upside-down bowl, and its chords lie below the graph. Maximising a concave function is the same problem as minimising a convex one. Log utility and expected log wealth are concave, for example.

![[Attachments/Convex Sets and Functions/chord-test.svg]]
*Left: a bowl. Every chord sits above the curve and there is one bottom. Right: the same bowl plus a wiggle. Between its two bottoms the curve pokes above the chord (shaded). The right-hand bottom is a trap for a downhill search.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> x = np.linspace(-1.2, 3.0, 800)
> f = 0.5 * (x - 0.6) ** 2                        # convex: a plain bowl
> g = 0.5 * (x - 0.6) ** 2 + 0.6 * (1 - np.cos(3 * x))   # the same bowl plus a wiggle: not convex
> arrow = dict(arrowstyle="-", color=MUTED, linewidth=1)
>
> fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.4), sharey=True)
> ax = axes[0]
> a, b = -0.8, 2.6
> ax.plot(x, f, color=BLUE, label="function")
> ax.plot([a, b], [0.5 * (a - 0.6) ** 2, 0.5 * (b - 0.6) ** 2], color=ORANGE, label="chord between two points")
> dots(ax, [a, b], [0.5 * (a - 0.6) ** 2, 0.5 * (b - 0.6) ** 2], color=ORANGE, zorder=4)
> dots(ax, [0.6], [0], color=INK, zorder=4)
> ax.annotate("one bottom,\nand it is the global one", xy=(0.6, 0), xytext=(0.9, -0.5), fontsize=10, color=INK2, arrowprops=arrow)
> ax.set_title("A bowl: convex")
> ax.set_xlabel("$x$"); ax.set_ylabel("$f(x)$")
> ax.legend(loc="upper center")
>
> ax = axes[1]
> m1, m2 = 0.10, 1.84                              # the two bottoms of the wiggly function
> gm = lambda t: 0.5 * (t - 0.6) ** 2 + 0.6 * (1 - np.cos(3 * t))
> ax.plot(x, g, color=BLUE)
> ax.plot([m1, m2], [gm(m1), gm(m2)], color=ORANGE)
> xs = np.linspace(m1, m2, 200)
> chord = gm(m1) + (gm(m2) - gm(m1)) * (xs - m1) / (m2 - m1)
> ax.fill_between(xs, chord, gm(xs), where=gm(xs) > chord, color=ORANGE, alpha=0.18, linewidth=0)
> dots(ax, [m1, m2], [gm(m1), gm(m2)], color=ORANGE, zorder=4)
> ax.annotate("curve pokes above\nthe chord: not convex", xy=(1.0, 1.25), xytext=(1.25, 2.3), fontsize=10, color=INK2, arrowprops=arrow)
> ax.annotate("local bottom: a downhill\nwalker gets stuck here", xy=(m2, gm(m2)), xytext=(1.55, -0.45), fontsize=10, color=INK2,
>             arrowprops=arrow)
> ax.annotate("global bottom", xy=(m1, gm(m1)), xytext=(-1.0, -0.4), fontsize=10, color=INK2, arrowprops=arrow)
> ax.set_title("The bowl plus a wiggle: not convex")
> ax.set_xlabel("$x$")
> for ax in axes:
>     ax.set_xlim(-1.2, 3.0); ax.set_ylim(-0.7, 3.2)
> save(fig, "Convex Sets and Functions", "chord-test")
> ```

### Why every local bottom is the global bottom
Stand at a local bottom $x$ of a convex function. Suppose some other point $y$ were lower. Look along the straight line from $x$ to $y$. The chord on that line slopes down towards $y$, because $f(y) < f(x)$. A convex function sits on or below its chord. So it also goes down as soon as you step from $x$ towards $y$. Then $x$ wasn't a local bottom after all. So no lower point can exist.

The tangent picture gives the same result in one line. At a flat spot the tangent is horizontal, at height $f(x)$. The tangent never overestimates, so every $f(y)$ is at least $f(x)$.

Two more facts follow:
- **The bottoms form a convex set.** If two points both achieve the minimum, so does everything between them. You get a flat-bottomed valley, never two separate valleys. In regression this happens with perfectly collinear inputs. Many coefficient vectors then fit equally well.
- **Strictly convex means a unique answer.** If the bowl has no flat stretch (chords lie strictly above), there is at most one bottom.

### Try it: when does a downhill walk get stuck?
The curve is the bowl $\tfrac12(x-0.6)^2$ plus a wiggle $a(1-\cos 3x)$. Drag the wiggle up from zero. Watch where the curvature turns negative (shaded). Then move the starting point and see where the downhill walk ends. Hover over the start, the end or the triangle for the numbers.

```dataviewjs
// Try it: add a wiggle to a bowl. Once it stops being convex, a downhill walk can get stuck in a local bottom.
const dark = document.body.classList.contains("theme-dark");
const C = dark
  ? { line: "#3987e5", path: "#d95926", ink: "#f0efec", ink2: "#c3c2b7", muted: "#898781",
      grid: "#2c2c2a", surface: "#1a1a19", ring: "rgba(255,255,255,0.10)" }
  : { line: "#2a78d6", path: "#eb6834", ink: "#0b0b0b", ink2: "#52514e", muted: "#898781",
      grid: "#e1e0d9", surface: "#fcfcfb", ring: "rgba(11,11,11,0.10)" };
const root = dv.container.createDiv();
root.style.cssText = `position:relative;max-width:560px;padding:12px 14px;border-radius:8px;background:${C.surface};` +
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
const sa = slider("Wiggle a", 0, 1, 0.01, 0.6);
const sx0 = slider("Start x₀", -3, 3, 0.05, 2.4);
const legend = root.createDiv();
legend.style.cssText = `display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 2px;color:${C.ink2};font-size:12px`;
const key = (html, text) => { const s = legend.createSpan(); s.innerHTML = html + " "; s.appendText(text); };
key(`<svg width="18" height="12"><line x1="0" y1="6" x2="18" y2="6" stroke="${C.line}" stroke-width="2"/></svg>`, "f(x)");
key(`<svg width="12" height="12"><rect x="1" y="1" width="10" height="10" fill="${C.path}" fill-opacity="0.18"/></svg>`, "bends downward (not convex here)");
key(`<svg width="12" height="12"><circle cx="6" cy="6" r="4" fill="${C.path}"/></svg>`, "downhill walk");
key(`<svg width="12" height="12"><path d="M6 1 L11 11 L1 11 Z" fill="${C.ink}"/></svg>`, "global minimum");

const f = (x, a) => 0.5 * (x - 0.6) ** 2 + a * (1 - Math.cos(3 * x));
const df = (x, a) => (x - 0.6) + 3 * a * Math.sin(3 * x);
const d2f = (x, a) => 1 + 9 * a * Math.cos(3 * x);
const NS = "http://www.w3.org/2000/svg", W = 520, H = 300, pad = { l: 36, r: 10, t: 10, b: 30 };
const xr = [-3, 3], yr = [-0.3, 6];
const sx = x => pad.l + (x - xr[0]) / (xr[1] - xr[0]) * (W - pad.l - pad.r);
const sy = y => pad.t + (yr[1] - y) / (yr[1] - yr[0]) * (H - pad.t - pad.b);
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
const clipId = "qw-cvx-clip-" + Math.random().toString(36).slice(2, 8);
mk("rect", { x: pad.l, y: pad.t, width: W - pad.l - pad.r, height: H - pad.t - pad.b }, mk("clipPath", { id: clipId }, mk("defs", {})));
for (let g = -3; g <= 3; g++) {
  mk("line", { x1: sx(g), x2: sx(g), y1: sy(yr[0]), y2: sy(yr[1]), stroke: C.grid, "stroke-width": 1 });
  mk("text", { x: sx(g), y: H - 12, "text-anchor": "middle", fill: C.ink2, "font-size": 11 }).textContent = g;
}
for (let g = 0; g <= 6; g += 2) {
  mk("line", { x1: sx(xr[0]), x2: sx(xr[1]), y1: sy(g), y2: sy(g), stroke: C.grid, "stroke-width": 1 });
  mk("text", { x: sx(xr[0]) - 6, y: sy(g) + 4, "text-anchor": "end", fill: C.ink2, "font-size": 11 }).textContent = g;
}
const layer = mk("g", { "clip-path": `url(#${clipId})` });
const tip = root.createDiv();
tip.style.cssText = `position:absolute;pointer-events:none;display:none;padding:6px 8px;border-radius:6px;` +
  `background:${C.surface};border:1px solid ${C.ring};box-shadow:0 2px 8px rgba(0,0,0,.15);color:${C.ink};font-size:12px;white-space:nowrap`;
const hover = (cx, cy, html) => {   // invisible hit target, larger than the mark it describes
  const hit = mk("circle", { cx, cy, r: 12, fill: "transparent" }, layer);
  hit.addEventListener("mouseenter", () => {
    const box = svg.getBoundingClientRect(), rbox = root.getBoundingClientRect(), k = box.width / W;
    tip.innerHTML = html;
    tip.style.left = `${box.left - rbox.left + cx * k + 12}px`;
    tip.style.top = `${box.top - rbox.top + cy * k - 10}px`;
    tip.style.display = "block";
  });
  hit.addEventListener("mouseleave", () => { tip.style.display = "none"; });
};
const readout = root.createDiv();
readout.style.cssText = `margin-top:6px;color:${C.ink2};line-height:1.5`;

function draw() {
  const a = Number(sa.input.value), x0 = Number(sx0.input.value);
  sa.out.textContent = a.toFixed(2); sx0.out.textContent = x0.toFixed(2);
  layer.replaceChildren();
  const N = 600, xs = Array.from({ length: N + 1 }, (_, i) => xr[0] + (xr[1] - xr[0]) * i / N);
  let minCurv = Infinity, gx = xs[0];
  xs.forEach((x, i) => {                                   // shade the stretches where the curve bends downward
    const c = d2f(x, a); minCurv = Math.min(minCurv, c);
    if (f(x, a) < f(gx, a)) gx = x;
    if (c < 0 && i < N) mk("rect", { x: sx(x), y: pad.t, width: sx(xs[i + 1]) - sx(x) + 0.5, height: H - pad.t - pad.b,
                                     fill: C.path, "fill-opacity": 0.13 }, layer);
  });
  mk("path", { d: "M" + xs.map(x => `${sx(x).toFixed(1)},${sy(f(x, a)).toFixed(1)}`).join("L"), fill: "none",
               stroke: C.line, "stroke-width": 2 }, layer);
  let x = x0; const path = [x];                            // gradient descent, fixed step 0.08 (stable: curvature <= 10)
  for (let k = 0; k < 400; k++) { x -= 0.08 * df(x, a); if (k < 30) path.push(x); }
  path.forEach((p, k) => {
    mk("circle", { cx: sx(p), cy: sy(f(p, a)), r: k === 0 ? 5 : 3.5, fill: C.path, stroke: C.surface, "stroke-width": 1.5 }, layer);
  });
  mk("circle", { cx: sx(x), cy: sy(f(x, a)), r: 6, fill: C.path, stroke: C.ink, "stroke-width": 2 }, layer);
  const gX = sx(gx), gY = sy(f(gx, a)) + 14;
  mk("path", { d: `M${gX} ${gY - 7} L${gX + 6} ${gY + 4} L${gX - 6} ${gY + 4} Z`, fill: C.ink }, layer);
  hover(sx(x0), sy(f(x0, a)), `<b>Start</b><br>x₀ = ${x0.toFixed(2)}, f = ${f(x0, a).toFixed(2)}`);
  hover(sx(x), sy(f(x, a)), `<b>Walk ends here</b><br>x = ${x.toFixed(2)}, f = ${f(x, a).toFixed(3)}<br>slope here ≈ 0`);
  hover(gX, gY, `<b>Global minimum</b><br>x = ${gx.toFixed(2)}, f = ${f(gx, a).toFixed(3)}`);
  const gap = f(x, a) - f(gx, a);
  readout.replaceChildren();
  const s1 = readout.createEl("strong", { text: minCurv >= 0 ? "Convex" : "Not convex" });
  s1.style.color = C.ink;
  readout.appendText(minCurv >= 0 ? ` (curvature never drops below ${minCurv.toFixed(2)}; convex exactly when a ≤ 0.11).`
                                  : ` (curvature dips to ${minCurv.toFixed(2)} in the shaded stretches).`);
  readout.createEl("br");
  readout.appendText(`Downhill walk ends at x = ${x.toFixed(2)}, f = ${f(x, a).toFixed(3)}. Global minimum: x = ${gx.toFixed(2)}, f = ${f(gx, a).toFixed(3)}. `);
  const s2 = readout.createEl("strong", { text: gap > 1e-3 ? `Stuck: ${gap.toFixed(3)} above the best.` : "Found the global minimum." });
  s2.style.color = C.ink;
}
sa.input.addEventListener("input", draw);
sx0.input.addEventListener("input", draw);
draw();
```

*What to notice: for $a \le 0.11$ the curve is convex and every start reaches the same bottom. Above that, the answer depends on where you start. That dependence is exactly what convexity rules out.*

### Recognising convex functions without calculus
You rarely check the definition. You build functions from known convex pieces. You use rules that preserve convexity.

**Basic convex pieces:**
- Linear functions $a^\top x + b$. These are both convex and concave, because their chords are flat.
- $x^2$, $|x|$, $e^x$, $-\log x$ (for $x > 0$), $x\log x$, $|x|^{3/2}$.
- Any **norm** (a measure of the size of a vector), such as $\lVert x\rVert_2$ or $\lVert x\rVert_1 = \sum_i|x_i|$.
- Quadratic forms $x^\top Q x$ with $Q$ PSD, such as portfolio variance $w^\top\Sigma w$. Portfolio *volatility* $\sqrt{w^\top\Sigma w}$ is convex too (it is a norm).
- Log-sum-exp $\log\sum_i e^{x_i}$, a smooth version of the max.

**Rules that keep convexity:**
- Add convex functions, or scale them by positive numbers.
- Take the maximum of convex functions.
- Plug a linear expression into a convex function: $f(Aw + b)$. For example, a squared tracking error $(w - w_{\text{bench}})^\top\Sigma(w - w_{\text{bench}})$.

**What does *not* keep convexity:** products, ratios and differences of convex functions. The Sharpe ratio $\mu^\top w/\sqrt{w^\top\Sigma w}$ is a ratio, so it is not concave in $w$. That is why nobody maximises it directly (see the interview questions).

A typical alpha-model optimisation is convex piece by piece:
$$\min_w\; \underbrace{-\mu^\top w}_{\text{linear}} + \underbrace{\tfrac{\gamma}{2}\,w^\top\Sigma w}_{\text{PSD quadratic}} + \underbrace{c\sum_i |w_i - w_i^{\text{old}}|}_{\text{spread costs: a norm}} + \underbrace{k\sum_i |w_i - w_i^{\text{old}}|^{3/2}}_{\text{market impact}}$$
subject to the convex constraints listed above.
- **$w$:** the new portfolio weights. **$w^{\text{old}}$:** the current weights.
- **$\mu$:** the vector of expected returns. $-\mu^\top w$ is minus the expected return of the portfolio.
- **$\Sigma$:** the covariance matrix. $w^\top\Sigma w$ is the variance of the portfolio.
- **$\gamma$:** risk aversion, the price of variance.
- **$c$:** the cost per unit traded from the bid-ask spread.
- **$k$:** the size of the market-impact cost, which grows with the $3/2$ power of the trade.

In words: choose the weights with the best trade-off between expected return, risk and the two trading costs.

Every term is convex, so the whole problem is convex. A solver returns the true optimum ([[Transaction-Cost-Aware Optimization]], [[Using cvxpy]]).

```mermaid
flowchart TD
    A["Optimisation problem"] --> B{"Objective convex?<br/>(built from convex pieces<br/>with convexity-preserving rules)"}
    B -- "No" --> X["Non-convex: local search may get stuck.<br/>Reformulate, relax, or use<br/>multi-start / global methods"]
    B -- "Yes" --> C{"Inequality constraints all of the form<br/>convex function ≤ constant?"}
    C -- "No" --> X
    C -- "Yes" --> D{"Equality constraints all linear?"}
    D -- "No (e.g. vol exactly 10%)" --> X
    D -- "Yes" --> E{"Any integer or either/or rules?<br/>(cardinality, round lots, min size)"}
    E -- "Yes" --> F["Mixed-integer: solvable for small sizes, but slow;<br/>often relaxed (L1 penalty instead of a count)"]
    E -- "No" --> G["Convex: any local optimum is global.<br/>Fast, reliable solvers (cvxpy, OSQP, MOSEK)"]
```

### Prediction-market corner
- **Kelly sizing is a concave problem.** You buy YES at price $p$, and your probability is $q$. The expected log growth of your bankroll is a concave function of the fraction you stake. So it has a single best stake, $f^* = (q-p)/(1-p)$ when $q > p$. Any local search finds it ([[Kelly Criterion and Bet Sizing]]).
- **Automated market makers rely on convexity.** The LMSR market maker charges according to the cost function $C(q) = b\log\sum_i e^{q_i/b}$. Here $q_i$ is the number of shares sold on outcome $i$, and $b$ sets the depth of the market. This is a scaled log-sum-exp, which is convex. The prices are its slopes. Convexity means each price rises as people buy that outcome. So you can't trade around a loop of purchases and sales at a profit ([[Market Scoring Rules and LMSR]]).
- **Proper scoring rules** reward honest forecasts. Your expected score is a function of what you report. That function is concave, with its peak at your true belief ([[Proper Scoring Rules and Calibration]]).

### Jensen's inequality: convexity meets averages
For a convex $f$ and any random $X$,
$$\mathbb E[f(X)] \ \ge\ f(\mathbb E[X]).$$
- **$X$:** a random quantity, such as a return.
- **$\mathbb E[\cdot]$:** the average (expected value).
- **$\mathbb E[f(X)]$:** apply $f$ to each outcome first, then average.
- **$f(\mathbb E[X])$:** average first, then apply $f$.

In words: the average of points on a bowl sits above the bowl's height at the average point. For concave $f$ the inequality flips. Here are three places where it matters:
- **Volatility drag.** $\log$ is concave, so $\mathbb E[\log(1+R)] \le \log(1 + \mathbb E[R])$. Take a strategy that is $+10\%$ or $-10\%$ with equal odds. It has zero mean return but loses money when compounded: $1.1 \times 0.9 = 0.99$ ([[Returns, Compounding and Log Returns]]).
- **Option convexity.** A call payoff $\max(S-K, 0)$ is convex in $S$, so uncertainty about $S$ raises its expected payoff. That is why options gain value with volatility.
- **Inverses.** $1/x$ is convex for $x > 0$, so $\mathbb E[1/X] \ge 1/\mathbb E[X]$. For example, the average of P/E ratios is at least the inverse of the average earnings yield.

See [[Probability Inequalities]].

> [!tip] Explain it back (about 30 seconds)
> "A set is convex if the straight line between any two of its points stays inside, so it has no dents or holes. A budget constraint, long-only limits and a risk cap are convex. 'Hold at most 50 names' is not, because mixing two 50-name portfolios gives more names. A function is convex if it's a bowl. The chord between any two points on the graph lies above the graph. Equivalently, the curvature is never negative. Portfolio variance is convex because a covariance matrix can't give negative variance. Here is why we care. On a convex function over a convex set, any local minimum is the global minimum. If there were a lower point somewhere, the bowl shape means you'd already be going downhill towards it. So a solver that just walks downhill finds the true optimum, fast and from any start. That's why we build portfolio problems out of convex pieces."

## Definition and Key Results

**Convex set.** A set $C$ is convex if
$$x, y \in C,\ 0 \le \theta \le 1 \quad\Longrightarrow\quad \theta x + (1-\theta)y \in C.$$
- **$x$, $y$:** any two points of the set $C$.
- **$\theta$:** the mixing fraction, between 0 and 1.
- **$\theta x + (1-\theta)y$:** the mix, a point on the straight segment between $x$ and $y$.

In words: every mix of two allowed points is allowed.

**Convex function.** A function $f$ on a convex set is convex if, for all $x, y$ and $0 \le \theta \le 1$,
$$f\big(\theta x + (1-\theta)y\big) \ \le\ \theta f(x) + (1-\theta) f(y).$$
- **$x$, $y$:** any two points. **$\theta$:** the mixing fraction.
- **Left side:** the value of the function at the mix.
- **Right side:** the same mix of the two values. This is the height of the chord.

In words: the curve is never above its chord.

- **Strictly convex:** strict $<$ whenever $x \ne y$ and $0 < \theta < 1$. There are no flat stretches, so there is at most one minimiser.
- **Concave:** $-f$ is convex.

**First-order test** (for differentiable $f$):
$$f(y) \ \ge\ f(x) + \nabla f(x)^\top (y - x) \qquad \text{for all } x, y.$$
- **$\nabla f(x)$:** the gradient of $f$ at $x$.
- **$y - x$:** the move from $x$ to $y$.
- **Right side:** the tangent-plane prediction of $f(y)$, made at $x$.

In words: for a convex function, the tangent never overestimates.

**Second-order test** (for twice-differentiable $f$): $f$ is convex if and only if its Hessian $\nabla^2 f(x)$ is PSD at every $x$. In one variable: $f''(x) \ge 0$ everywhere. A Hessian that is positive *definite* everywhere guarantees strict convexity. But strict convexity doesn't require it. For example, $x^4$ is strictly convex with $f''(0) = 0$.

**Strong convexity.** $f$ is **$m$-strongly convex** if $\nabla^2 f(x) \succeq mI$. Here $I$ is the identity matrix and $m > 0$ is a number. In words: everywhere, $f$ curves upward at least as much as the parabola $\tfrac m2\lVert x\rVert^2$. This is the property that makes gradient methods converge fast ([[Gradient Descent and Variants]]).

**Convex optimisation problem.**
$$\min_x f_0(x) \quad\text{subject to}\quad f_i(x) \le 0 \ (i = 1,\dots,m),\qquad Ax = b,$$
with $f_0, \dots, f_m$ convex.
- **$x$:** the variables you choose.
- **$f_0$:** the objective.
- **$f_i(x) \le 0$:** inequality constraint $i$. There are $m$ of them.
- **$Ax = b$:** the linear equality constraints.

In words: minimise a convex function over a region cut out by convex inequalities and linear equalities.

Note the asymmetry. Inequalities can use any convex function, but **equalities must be linear**.

**Key results.**

| Result | In words |
|---|---|
| Every local minimum is a global minimum | Downhill search can't get trapped |
| The set of minimisers is convex | Ties form a flat valley floor, never separate valleys |
| Strictly convex $\Rightarrow$ at most one minimiser | The answer is unique |
| Differentiable, unconstrained: $\nabla f(x^*) = 0 \iff x^*$ is a global minimum | Setting the gradient to zero is enough; no second-order check needed |
| $w^\top\Sigma w$ is convex $\iff \Sigma$ is PSD | A valid covariance matrix gives a convex risk term |
| Jensen: $\mathbb E[f(X)] \ge f(\mathbb E[X])$ for convex $f$ | The average of the values is at least the value at the average |

> [!note]- Advanced: epigraphs, sublevel sets, quasi-convexity and non-smooth functions
> - **Epigraph.** The epigraph of $f$ is the set of points on or above its graph, $\{(x, t): f(x) \le t\}$. $f$ is a convex function if and only if its epigraph is a convex set. This links the two definitions. It is also how modelling tools such as cvxpy turn convex functions into constraints.
> - **Sublevel sets** $\{x : f(x) \le c\}$ of a convex function are convex sets. That is why "convex function $\le$ constant" is an allowed constraint. "Convex function $\ge$ constant" (e.g. variance at least some level) generally is not.
> - **Quasi-convexity.** A function is quasi-convex if all its sublevel sets are convex. On the region $\mu^\top w > 0$, the Sharpe ratio is quasi-concave. Its superlevel sets $\{w : \mu^\top w \ge s\sqrt{w^\top\Sigma w}\}$ are convex (second-order) cones. That is why it can be maximised with convex methods after a change of variables.
> - **Non-smooth convex functions** such as $|x|$ or $\max_i x_i$ have kinks. In place of a gradient they have **subgradients**. A subgradient is any slope $g$ with $f(y) \ge f(x) + g^\top(y - x)$ for all $y$. At the kink of $|x|$, every $g \in [-1, 1]$ works. The optimality condition becomes "$0$ is a subgradient". That is why the lasso sets coefficients exactly to zero ([[Lasso and Elastic Net]]).
> - **Composition rule.** $h(g(x))$ is convex in two cases. In the first, $h$ is convex and non-decreasing and $g$ is convex (e.g. $e^{g(x)}$). In the second, $h$ is convex and non-increasing and $g$ is concave (e.g. $-\log g(x)$ with $g$ concave and positive).
> - **Hard problems.** Minimising a convex function over a convex set is "easy" (polynomial time for the standard classes). Maximising a convex function, or minimising a non-convex quadratic over a polytope, is NP-hard in general.

## Derivation

**Why curvature $\ge 0$ means "chords above", in words.** If the slope never decreases as you move right, the curve can only bend upward. A curve that only bends upward starts at one end of a chord. It sags below the chord and comes back up to meet the other end. It can never rise above the chord in between. To do so, it would have to bend downward somewhere.

**Why convexity of variance is diversification, in words.** Mix two portfolios. The variance of the mix equals the mix of the variances *minus* the term $\theta(1-\theta)\,(x-y)^\top\Sigma(x-y)$. That term is the variance of the long-short "difference portfolio" $x - y$, scaled by how evenly you mix. A variance can't be negative, so the mix is always at most the average. If $\Sigma$ were not PSD, some difference portfolio would have negative "variance". Then the inequality would flip.

> [!note]- Full derivations (reference)
> ### 1. Local minimum $\Rightarrow$ global minimum
> Let $x$ be a local minimum of convex $f$ on convex $C$. This means there is $r > 0$ with $f(x) \le f(z)$ for all $z \in C$ with $\lVert z - x\rVert < r$. Suppose some $y \in C$ had $f(y) < f(x)$. For small $\theta > 0$, the point $z = (1-\theta)x + \theta y$ lies in $C$ (convex set) and within distance $r$ of $x$. By convexity,
> $$f(z) \le (1-\theta)f(x) + \theta f(y) < (1-\theta)f(x) + \theta f(x) = f(x),$$
> which contradicts local minimality. Hence $f(x) \le f(y)$ for all $y \in C$.
>
> ### 2. Zero gradient $\Rightarrow$ global minimum
> From the first-order condition with $\nabla f(x^*) = 0$: $f(y) \ge f(x^*) + 0^\top(y - x^*) = f(x^*)$ for every $y$.
>
> ### 3. First-order condition from the definition
> Rearrange the definition with $\theta \in (0, 1]$: $f(x + \theta(y-x)) - f(x) \le \theta\,[f(y) - f(x)]$. Divide by $\theta$ and let $\theta \to 0$. The left side tends to the directional derivative $\nabla f(x)^\top(y-x)$, giving $f(y) \ge f(x) + \nabla f(x)^\top(y - x)$.
>
> ### 4. Second-order condition in one variable
> If $f'' \ge 0$ then $f'$ is non-decreasing. For $x < y$, the mean value theorem gives $f(y) - f(x) = f'(\xi)(y-x)$ for some $\xi \in (x, y)$, and $f'(\xi) \ge f'(x)$, so $f(y) \ge f(x) + f'(x)(y - x)$. The case $y < x$ is symmetric. That is the first-order condition, hence convexity. The multivariate case applies this to $g(t) = f(x + t d)$ along every direction $d$: $g''(t) = d^\top\nabla^2 f\,d \ge 0$.
>
> ### 5. Quadratic forms: the exact chord gap
> Let $f(w) = w^\top\Sigma w$ with $\Sigma$ symmetric, $d = x - y$ and $m = y + \theta d = \theta x + (1-\theta)y$. Then
> $$f(m) = y^\top\Sigma y + 2\theta\,d^\top\Sigma y + \theta^2 d^\top\Sigma d,$$
> $$\theta f(x) + (1-\theta)f(y) = \theta(y + d)^\top\Sigma(y + d) + (1-\theta)y^\top\Sigma y = y^\top\Sigma y + 2\theta\,d^\top\Sigma y + \theta\,d^\top\Sigma d.$$
> Subtracting,
> $$\theta f(x) + (1-\theta)f(y) - f(m) = \theta(1-\theta)\,d^\top\Sigma d.$$
> This is $\ge 0$ for all $x, y, \theta$ iff $d^\top\Sigma d \ge 0$ for all $d$, i.e. iff $\Sigma$ is PSD.
>
> ### 6. Jensen's inequality
> Let $\mu = \mathbb E[X]$ and take the tangent at $\mu$ (a subgradient $g$ if $f$ has a kink there): $f(X) \ge f(\mu) + g\,(X - \mu)$ for every outcome. Take expectations: $\mathbb E[f(X)] \ge f(\mu) + g\,(\mathbb E[X] - \mu) = f(\mu)$.
>
> ### 7. Intersections of convex sets are convex
> If $x, y \in C_1 \cap C_2$ then $x, y \in C_1$, so the mix is in $C_1$; likewise for $C_2$. So the mix is in the intersection. The same argument works for any number of sets.

## Worked Example

**1. Variance is convex: diversification by hand.** Two assets with vols 20% and 30% and correlation 0.3, so $\Sigma = \begin{pmatrix}0.04 & 0.018\\ 0.018 & 0.09\end{pmatrix}$. Take $A = (1, 0)$ (all in asset 1) and $B = (0, 1)$, and mix 50/50.
- Variances: $A^\top\Sigma A = 0.04$ and $B^\top\Sigma B = 0.09$.
- Chord (mix of the variances): $0.5 \times 0.04 + 0.5 \times 0.09 = 0.065$.
- Variance of the mix $m = (0.5, 0.5)$: $0.25(0.04) + 0.25(0.09) + 2(0.25)(0.018) = 0.01 + 0.0225 + 0.009 = 0.0415$.
- Gap: $0.065 - 0.0415 = 0.0235$. Check with the formula: $\theta(1-\theta)\,d^\top\Sigma d = 0.25 \times (0.04 + 0.09 - 2 \times 0.018) = 0.25 \times 0.094 = 0.0235$. ✓
- In vol terms: the mix has vol $\sqrt{0.0415} = 20.4\%$, below the 25% average of the two vols. Volatility is convex too.

**2. An impossible "covariance" matrix.** Someone hands you pairwise correlations $\rho_{AB} = 0.9$, $\rho_{BC} = 0.9$, $\rho_{AC} = -0.9$. Use unit vols and the portfolio $w = (1, -1, 1)$:
$$w^\top R\, w = 3 + 2\big[(1)(-1)(0.9) + (1)(1)(-0.9) + (-1)(1)(0.9)\big] = 3 + 2(-2.7) = -2.4.$$
A negative variance. The matrix is not PSD, so no real assets have these correlations. If A and C both track B at 0.9, their correlation with each other must be at least $0.81 - \sqrt{(1-0.81)(1-0.81)} = 0.81 - 0.19 = 0.62$. Hand this matrix to a mean-variance optimiser, and it will pile into the direction $w$ (scaled up). The reason is that the "risk" there is negative.

**3. Jensen and volatility drag.** A strategy returns $+10\%$ or $-10\%$ with equal odds. The mean return is $0$. The mean log return is
$$\tfrac12\big[\log 1.1 + \log 0.9\big] = \tfrac12[0.0953 - 0.1054] = -0.0050.$$
So the strategy loses about 0.5% per period when compounded. That is roughly $\sigma^2/2 = 0.01/2$. Jensen with the concave $\log$ predicted the sign.

## Common Mistakes

The three most common mistakes come first.

- **Mixing up the definitions.** A convex *set* has no dents. A convex *function* is a bowl. A function can be convex on one region and not on another. Its domain must itself be a convex set.
- **Nonlinear equalities break convexity.** "Vol exactly 10%" or "$\sum w_i^2 = 1$" are not convex, even though the same expressions with $\le$ are.
- **Convex is not the same as unique or solvable.** A convex problem can be infeasible or unbounded (no bottom). It can also have a whole flat valley of optima (collinear regressors). Strict or strong convexity is what gives uniqueness.
- **Maximising a convex function is hard.** The maximum of a bowl over a region sits at a corner or on the boundary, and there may be many candidates. "Maximise variance" or "maximise tracking error" are not convex problems.
- **Sums are safe; products, ratios and differences are not.** The Sharpe ratio, the information ratio and "return minus a concave cost" all need care.
- **$f'' > 0$ is sufficient, not necessary,** for strict convexity ($x^4$). And $f'' \ge 0$ must hold *everywhere* on the domain, not just at the optimum.
- **Numerical non-PSD.** A matrix that should be PSD can come out with eigenvalues like $-10^{-12}$ from rounding. Strict solvers will reject it. Symmetrise with $(\Sigma + \Sigma^\top)/2$ and add a tiny ridge $\epsilon I$ ([[Floating Point Precision]]).

## Python

The code has three parts. The first is local search on a convex and a non-convex function. The second is the chord test on a valid and an impossible covariance matrix. The third is Jensen's inequality.

```python
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(0)

# 1) Local search from 20 random starts: one answer on a convex function, several on a non-convex one
f = lambda x: 0.5 * (x[0] - 0.6) ** 2                      # a bowl (convex)
g = lambda x: f(x) + 0.6 * (1 - np.cos(3 * x[0]))          # the bowl plus a wiggle (not convex)
starts = rng.uniform(-3, 3, 20)
for name, fun in [("bowl", f), ("bowl + wiggle", g)]:
    ends = np.array([minimize(fun, [s]).x[0] for s in starts])
    vals = np.array([fun([e]) for e in ends])
    print(f"{name:14s} end points: {np.unique(ends.round(2))}  worst/best value: {vals.max():.3f}/{vals.min():.3f}")

# 2) Portfolio variance w'Sw is convex exactly when S is positive semidefinite (no negative eigenvalues)
def chord_failures(S, trials=20_000):
    """Share of random (w1, w2, t) where the variance of the mix exceeds the mix of the variances."""
    fails = 0
    for _ in range(trials):
        w1, w2 = rng.normal(size=(2, len(S)))
        t = rng.uniform()
        m = t * w1 + (1 - t) * w2
        fails += m @ S @ m > t * (w1 @ S @ w1) + (1 - t) * (w2 @ S @ w2) + 1e-12
    return fails / trials

vols = np.array([0.20, 0.30, 0.25])
valid = np.array([[1, .6, .3], [.6, 1, .5], [.3, .5, 1]])
impossible = np.array([[1, .9, -.9], [.9, 1, .9], [-.9, .9, 1]])   # A~B 0.9, B~C 0.9, yet A~C -0.9
for name, R in [("valid", valid), ("impossible", impossible)]:
    S = np.outer(vols, vols) * R
    print(f"{name:10s} correlations: smallest eigenvalue {np.linalg.eigvalsh(R).min():+.3f}, "
          f"chord test fails {chord_failures(S):.1%} of the time")

# 3) What an optimiser sees with the impossible matrix: a 'portfolio' with negative variance
S = np.outer(vols, vols) * impossible
w = np.linalg.eigh(S)[1][:, 0]                              # eigenvector of the most negative eigenvalue
print("weights", w.round(2), "-> 'variance'", round(w @ S @ w, 4), "(scale w up and it goes to -infinity)")

# 4) Jensen's inequality: log is concave, so E[log(1+R)] < log(1+E[R]) (volatility drag)
R = rng.normal(0.01, 0.10, 1_000_000)                       # monthly returns: mean 1%, vol 10%
print(f"E[log(1+R)] = {np.mean(np.log1p(R)):.4f}  <  log(1+E[R]) = {np.log1p(R.mean()):.4f}")
```

Expected output (the last digits may vary with your numpy/scipy versions; the pattern won't):
```
bowl           end points: [0.6]  worst/best value: 0.000/0.000
bowl + wiggle  end points: [0.09 1.84]  worst/best value: 0.935/0.152
valid      correlations: smallest eigenvalue +0.349, chord test fails 0.0% of the time
impossible correlations: smallest eigenvalue -0.800, chord test fails 15.7% of the time
weights [-0.62  0.53 -0.58] -> 'variance' -0.0476 (scale w up and it goes to -infinity)
E[log(1+R)] = 0.0050  <  log(1+E[R]) = 0.0100
```

What it shows:
- On the bowl, all 20 starts end at the same point. With the wiggle, the answer depends on the start, and the worst run ends six times higher than the best.
- A valid covariance matrix never fails the chord test. The impossible one fails about one time in six. It fails exactly when the difference portfolio $w_1 - w_2$ points into a negative-eigenvalue direction.
- That direction is what an optimiser would exploit. It is a "portfolio" with negative variance, and the problem is unbounded as you scale it up.
- Volatility drag: with 10% monthly vol, the compounded growth rate is about half the mean return, close to $\mu - \sigma^2/2 = 0.005$.

## Why a Quant Cares

- **Portfolio construction is designed to be convex.** Mean-variance with linear constraints, risk caps, neutrality and convex cost terms is a convex problem. So the solver returns the true optimum in milliseconds. The same inputs always give the same portfolio. Add cardinality or minimum-trade-size rules and the problem becomes mixed-integer. That is slower, and often solved only approximately ([[Mean-Variance Optimization]], [[Quadratic Programming]]).
- **Your risk model must be PSD.** Some covariance matrices are estimated pairwise on stocks with different histories. Others are adjusted by hand (stress overrides, imposed correlations). Both kinds can have negative eigenvalues. The optimiser then finds the "negative variance" directions and loads up on them. Shrinkage, eigenvalue clipping and factor-model structure keep $\Sigma$ PSD ([[Covariance Estimation and Shrinkage]], [[Factor Risk Models]]).
- **Choosing the risk measure.** Expected shortfall (CVaR) is convex in the weights and can be optimised as a linear program over scenarios. Value at Risk is not convex, and diversifying can even increase it ([[Value at Risk and Expected Shortfall]]).
- **Machine learning.** Least squares, ridge, lasso and logistic regression have convex losses, so the fitted model is reproducible. Neural networks are non-convex, so results depend on the random seed and the training recipe ([[Loss Functions]], [[Neural Network Fundamentals]]).
- **Sparsity via convex relaxation.** "Use at most $k$ signals" is non-convex. Penalising $\sum|\beta_i|$ (the lasso) is the closest convex substitute, and it still produces exact zeros ([[Regularization as Constrained Optimization]]).
- **Prediction markets.** Kelly sizing is a concave maximisation. LMSR pricing is built on a convex cost function. Proper scoring rules are concave in the reported forecast.

## Interview Questions

> [!question]- What is a convex function, and why do optimisers care?
> It is a function whose chord between any two points lies on or above its graph: $f(\theta x + (1-\theta)y) \le \theta f(x) + (1-\theta)f(y)$. There are two equivalent tests. Its tangents lie below it. Or, if it is twice differentiable, its Hessian is PSD everywhere. Optimisers care because, over a convex feasible set, every local minimum is global. A zero gradient also certifies optimality. So local, downhill methods are guaranteed to find the best answer. There are fast, reliable solvers for the standard convex classes (LP, QP, SOCP).

> [!question]- Which of these portfolio constraints are convex: fully invested; long-only; at most 30 names; vol at most 10%; vol exactly 10%; turnover at most 20%?
> - Fully invested ($\sum w_i = 1$, linear): convex.
> - Long-only ($w_i \ge 0$): convex.
> - At most 30 names: **not** convex. Mixing two different 30-name portfolios can give 60 names.
> - Vol $\le 10\%$ ($w^\top\Sigma w \le 0.01$): convex. It is a filled ellipsoid.
> - Vol exactly 10%: **not** convex. It is the surface of the ellipsoid, and chords pass through the inside.
> - Turnover $\sum|w_i - w_i^{\text{old}}| \le 0.2$: convex (a norm ball).
>
> Rule: inequalities "convex function $\le$ constant" and linear equalities are fine. Everything else needs a second look.

> [!question]- Can three assets have pairwise correlations 0.9, 0.9 and −0.9?
> No. A correlation matrix must be PSD, since every portfolio's variance is non-negative. With $\rho_{12} = \rho_{23} = 0.9$, $\rho_{13} = -0.9$ and $w = (1, -1, 1)$: $w^\top R w = 3 + 2(-0.9 - 0.9 - 0.9) = -2.4 < 0$. More generally, take $\rho_{12}$ and $\rho_{23}$ as given. Then the third correlation must lie in $\rho_{12}\rho_{23} \pm \sqrt{(1-\rho_{12}^2)(1-\rho_{23}^2)}$. Here that range is $[0.62, 1]$. Intuition: if A and C both move closely with B, they can't move against each other.

> [!question]- Is $f(x) = x^4$ strictly convex? Does the second-derivative test say so?
> Yes, it is strictly convex. Its chords lie strictly above the graph. But $f''(0) = 0$, so the test "$f'' > 0$ everywhere" fails at the origin. That test is sufficient for strict convexity, not necessary. $x^4$ is not *strongly* convex either, because near 0 it is flatter than any parabola. The practical consequence is that gradient descent becomes very slow near the bottom. The gradient $4x^3$ vanishes much faster than the distance to the minimum.

> [!question]- Is the Sharpe ratio a concave function of the weights? How do you maximise it?
> No. It is a ratio, $\mu^\top w/\sqrt{w^\top\Sigma w}$, and ratios are generally neither convex nor concave. It is also scale-invariant: $w$ and $2w$ have the same Sharpe. So its maximiser is a ray, not a point. On the region $\mu^\top w > 0$ it is quasi-concave. The standard trick turns it into a convex problem. Fix the scale with $\mu^\top w = 1$ and minimise $w^\top\Sigma w$, which is a convex QP. Then rescale the answer to your budget. Without other constraints the result is the tangency portfolio $w \propto \Sigma^{-1}\mu$ ([[Efficient Frontier and Tangency Portfolio]]).

> [!question]- What breaks if your covariance matrix is not positive semidefinite?
> The risk term $w^\top\Sigma w$ is no longer convex, and some portfolios have negative "variance". An unconstrained mean-variance optimiser is then unbounded. It scales up the negative-eigenvalue direction for ever-lower risk. With constraints it piles into that direction until a limit binds. This gives large, nonsensical long-short positions. Solvers such as cvxpy may also reject the problem as non-convex. It happens with pairwise estimation on missing data, with hand edits, and with imposed stress correlations. There are three fixes. Shrink towards a structured target. Clip negative eigenvalues to a small positive floor (nearest PSD matrix). Or use a factor model, which is PSD by construction.

> [!question]- A strategy's average monthly return is exactly zero. Does the investor break even over time?
> No, not if returns vary. Wealth compounds, so long-run growth is governed by $\mathbb E[\log(1+R)]$. And $\log$ is concave. By Jensen, $\mathbb E[\log(1+R)] < \log(1 + \mathbb E[R]) = 0$. Approximately, growth $\approx \mu - \sigma^2/2$. With $\pm10\%$ months, two periods give $1.1 \times 0.9 = 0.99$. This is volatility drag. It is why Kelly sizing maximises expected *log* wealth rather than expected wealth.

> [!question]- Why do risk managers prefer expected shortfall to VaR when optimising portfolios?
> VaR (a quantile of the loss) is not convex in the weights. So it can reward concentration, and it has local optima. Classic example: two independent bonds, each losing 100 with probability 4%. Each alone has a 95% VaR of 0. A 50/50 mix loses at least 50 with probability $1 - 0.96^2 = 7.84\% > 5\%$. So its 95% VaR is 50, and diversification "increased" the risk. Expected shortfall (the average loss beyond the quantile) is convex. Rockafellar and Uryasev showed it can be written as $\min_t \{t + \mathbb E[(L - t)^+]/(1-\alpha)\}$. Here $L$ is the loss and $\alpha$ is the confidence level. With scenarios this becomes a linear program jointly in $(w, t)$. So ES can be minimised exactly and quickly.

## Flashcards
#flashcards/optimization

Definition of a convex set::Any mix $\theta x + (1-\theta)y$, $0\le\theta\le1$, of two points in the set is also in the set (no dents)

Definition of a convex function::$f(\theta x + (1-\theta)y) \le \theta f(x) + (1-\theta) f(y)$: the chord lies on or above the graph

Why do optimisers love convex problems?::Every local minimum is a global minimum. So downhill search can't get stuck, and a zero gradient certifies the optimum

Second-order test for convexity::Hessian positive semidefinite everywhere ($f'' \ge 0$ in one variable)

When is portfolio variance $w^\top\Sigma w$ convex?::Exactly when $\Sigma$ is positive semidefinite, which every genuine covariance matrix is

Is the intersection of convex sets convex? The union?::Intersection yes (so stacking convex constraints is safe); union no

Which kinds of constraints keep a problem convex?::Convex function $\le$ constant, and linear equalities. Nonlinear equalities and integer or either/or rules break convexity

Is "hold at most 50 names" a convex constraint?::No: mixing two 50-name portfolios can hold up to 100 names. Its convex relaxation is an L1 (lasso-style) penalty

Jensen's inequality::For convex $f$, $\mathbb E[f(X)] \ge f(\mathbb E[X])$. It is reversed for concave $f$ (e.g. volatility drag with log)

Is the Sharpe ratio concave in the weights?::No (it's a ratio and scale-invariant). Maximise it by minimising $w^\top\Sigma w$ subject to $\mu^\top w = 1$, a convex QP

## Related

- [[Optimality Conditions]]: what "zero gradient" does and doesn't guarantee
- [[Lagrange Multipliers]], [[KKT Conditions]], [[Duality]]: optimality with constraints, cleanest for convex problems
- [[Quadratic Programming]], [[Linear Programming]]: the convex problem classes portfolio construction uses
- [[Gradient Descent and Variants]], [[Newton's Method]]: the downhill methods that convexity makes reliable
- [[Using cvxpy]]: a modelling tool that only accepts problems it can prove convex
- [[Regularization as Constrained Optimization]], [[Lasso and Elastic Net]]: convex relaxation of sparsity
- [[Positive Definite Matrices]], [[Covariance Matrix Properties]], [[Eigenvalues and Eigenvectors]]
- [[Probability Inequalities]]: Jensen and friends
- [[Mean-Variance Optimization]], [[Covariance Estimation and Shrinkage]], [[Value at Risk and Expected Shortfall]]
- [[Kelly Criterion and Bet Sizing]], [[Market Scoring Rules and LMSR]], [[Proper Scoring Rules and Calibration]]

## Sources

- [[Convex Optimization]]: Boyd and Vandenberghe, chapter 2 (convex sets), chapter 3 (convex functions) and chapter 4 (convex optimisation problems). The standard reference; the authors make the PDF freely available.
- [[Logarithmic Market Scoring Rules for Modular Combinatorial Information Aggregation]]: Hanson's LMSR, whose cost function is the convex log-sum-exp.
- Rockafellar and Uryasev (2000), "Optimization of Conditional Value-at-Risk", *Journal of Risk*: the convex reformulation of expected shortfall.
- Artzner, Delbaen, Eber and Heath (1999), "Coherent Measures of Risk", *Mathematical Finance*: why VaR can fail subadditivity, and what a well-behaved risk measure needs.

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
