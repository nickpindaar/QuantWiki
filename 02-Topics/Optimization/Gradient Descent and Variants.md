---
type: topic
subject: optimization
phase: 2
order: 9
sprint: 5
sprint_order: 56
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
prerequisites: ["[[Convex Sets and Functions]]", "[[Matrix Calculus]]", "[[Eigenvalues and Eigenvectors]]"]
aliases: ["SGD", "Adam Optimizer", "Gradient Descent", "Stochastic Gradient Descent", "Learning Rate"]
---
# Gradient Descent and Variants

> [!summary] TL;DR
> **Gradient descent** minimises a function by repeatedly taking a small step downhill: $x \leftarrow x - \eta\,\nabla f(x)$. The **step size** (learning rate) $\eta$ is the key knob: too small and progress crawls, too large and the steps overshoot and blow up; on a bowl it must stay below $2/(\text{steepest curvature})$. In a long, narrow valley the steepest direction caps the step size, so progress along the flat direction is slow and the path zigzags. Standardising features, **momentum** and adaptive methods such as **Adam** fix that. **Stochastic** gradient descent (SGD) uses the gradient on a small random batch of data: noisier, but far cheaper per step, which is how neural networks are trained.

## Building Blocks

**1. The gradient points uphill.** The **gradient** $\nabla f$ is the list of slopes of $f$, one per variable. It points in the direction in which $f$ rises fastest, so $-\nabla f$ points steepest downhill.
- Example: $f(x, y) = x^2 + 10y^2$ at $(1, 1)$ has $\nabla f = (2x, 20y) = (2, 20)$. The ground is ten times steeper in the $y$ direction.

See [[Matrix Calculus]].

**2. A straight-line forecast of the change.** For a small step $\Delta$, $f(x + \Delta) \approx f(x) + \nabla f(x)^\top\Delta$. The gradient predicts how much $f$ moves.
- Example: $f(x) = x^2$ at $x = 3$ has slope 6. A step of $-0.1$ is forecast to change $f$ by $-0.6$; the truth is $2.9^2 - 9 = -0.59$. Good for small steps, worse for big ones, because the curve bends.

**3. Curvature and the condition number.** **Curvature** (the second derivative) says how fast the slope changes. A bowl can be curved differently in different directions. The ratio of the steepest curvature to the flattest is the **condition number** $\kappa$: a round bowl has $\kappa = 1$, a long narrow valley has a large $\kappa$.
- Example: $f = x^2 + 10y^2$ has curvature 2 along $x$ and 20 along $y$, so $\kappa = 10$. These curvatures are the eigenvalues of the Hessian matrix ([[Eigenvalues and Eigenvectors]], [[Condition Number and Numerical Stability]]).

**4. A loss is an average over data, so its gradient is too.** Fitting a model means minimising the average loss $L(\theta) = \frac1n\sum_i \ell_i(\theta)$ over $n$ data points. Its gradient is the average of the per-point gradients. The average over a small random batch is a noisy but unbiased estimate of it.
- Example: three points with per-point gradients $1.0, 0.4, 1.6$ have average $1.0$. A random batch of one gives $1.0$, $0.4$ or $1.6$: right on average, noisy each time.

**5. Convexity.** On a convex bowl, downhill always leads to the global minimum. On a non-convex landscape (a neural network's loss) it leads to *a* minimum, which depends on where you start ([[Convex Sets and Functions]]).

## Intuition

### The problem
Many models have no formula for their best parameters. Logistic regression, a neural network or a large calibration problem can't be solved by "set the gradient to zero and rearrange". So we search: start somewhere, look at the local slope, step downhill, repeat. Gradient descent is the simplest version of that idea, and its variants run almost all of modern machine learning.

### The update
$$x_{k+1} = x_k - \eta\,\nabla f(x_k).$$
- **$\nabla f(x_k)$:** the uphill direction at the current point. The minus sign turns it downhill.
- **$\eta$ (the step size or learning rate):** how far to trust the local slope. The straight-line forecast is only accurate nearby, so the steps must be small enough that the curve doesn't bend away under you.
- **Big gradient, big step:** steps shrink automatically as you approach the bottom, where the slope flattens.

Control-theory view: on a bowl $f = \tfrac12 x^\top Qx$, the update is the discrete-time linear system $x_{k+1} = (I - \eta Q)\,x_k$. The learning rate is a feedback gain. It converges exactly when every eigenvalue of $I - \eta Q$ lies strictly between $-1$ and $1$, which is the familiar stability condition.

### Step size: the one knob that matters most
On the simplest bowl, $f(x) = x^2$, the gradient is $2x$, so each step does $x \leftarrow x - 2\eta x = (1 - 2\eta)\,x$. Everything depends on that multiplier:
- **$0 < \eta < 0.5$:** the multiplier is between 0 and 1. Steady, one-sided creep towards 0; slow if $\eta$ is tiny.
- **$\eta = 0.5$:** the multiplier is 0. One step lands exactly on the minimum. This is "step = 1/curvature", which is what Newton's method does automatically ([[Newton's Method]]).
- **$0.5 < \eta < 1$:** the multiplier is between $-1$ and 0. Each step overshoots to the other side, but by less each time, so it still converges.
- **$\eta > 1$:** the multiplier is below $-1$. Each overshoot is bigger than the last, and the iterates explode.

In general the limit is $\eta < 2/L$, where $L$ is the largest curvature.

![[Attachments/Gradient Descent and Variants/step-size.svg]]
*Gradient descent on $f(x) = x^2$ from $x = 1$ with four step sizes. Small steps creep, $\eta = 1/\text{curvature}$ jumps straight to the bottom, larger steps overshoot back and forth, and beyond $2/\text{curvature}$ the overshoots grow until the method blows up.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> f = lambda x: x**2                       # curvature f'' = 2, so steps must satisfy eta < 2/2 = 1
> xs = np.linspace(-2.2, 2.2, 300)
> cases = [(0.15, "η = 0.15: slow, steady creep"), (0.5, "η = 0.5 = 1/curvature: one step"),
>          (0.85, "η = 0.85: overshoots, still converges"), (1.05, "η = 1.05: overshoots more, diverges")]
>
> fig, axes = plt.subplots(2, 2, figsize=(9.5, 7.0), sharex=True, sharey=True)
> for ax, (eta, title) in zip(axes.flat, cases):
>     x, path = 1.0, [1.0]
>     for _ in range(6):
>         x = x - eta * 2 * x              # gradient step: f'(x) = 2x
>         path.append(x)
>     path = np.array(path)
>     ax.plot(xs, f(xs), color=MUTED, linewidth=1.5)
>     ax.plot(path, f(path), color=ORANGE, linewidth=1.5, zorder=2)
>     dots(ax, path, f(path), color=ORANGE, size=7, zorder=3)
>     dots(ax, [path[0]], [f(path[0])], color=INK, size=8, zorder=4)
>     ax.set_title(f"{title}\neach step multiplies x by 1 − 2η = {1 - 2 * eta:+.1f}", fontsize=10.5)
>     ax.set_xlim(-2.2, 2.2); ax.set_ylim(-0.3, 4.2)
> for ax in axes[1]: ax.set_xlabel("$x$")
> for ax in axes[:, 0]: ax.set_ylabel("$f(x) = x^2$")
> h1, = axes[0, 0].plot([], [], "o", color=INK, label="start, x = 1")
> h2, = axes[0, 0].plot([], [], "o-", color=ORANGE, label="gradient steps")
> fig.legend(handles=[h1, h2], loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.04))
> save(fig, "Gradient Descent and Variants", "step-size")
> ```

### Narrow valleys: why it zigzags, and how to fix it
In several dimensions, the step size must be small enough for the *steepest* direction, or the method blows up there. But that step is then tiny compared with what the *flattest* direction could take. Progress along the valley floor slows to a crawl, while across the valley the iterates bounce from wall to wall. The number of steps grows in proportion to the condition number $\kappa$: a valley 100 times narrower needs about 100 times more steps.

Fixes, in the order you'd reach for them:
- **Rescale the inputs.** In regression-type problems the curvature comes from the features. A feature measured in dollars next to one measured as a z-score makes a very narrow valley. Standardising each feature to mean 0 and standard deviation 1 often brings $\kappa$ close to 1. The Python below shows a logistic regression that converges in 20 steps after standardising and not at all in 20,000 before.
- **Momentum.** Keep a running "velocity" that accumulates past gradients. Across the valley the gradients flip sign and cancel; along the valley they keep pointing the same way and add up. Like a heavy ball rolling downhill, the iterate builds up speed along the floor and stops bouncing. With good tuning the step count grows like $\sqrt\kappa$ instead of $\kappa$: for $\kappa = 100$, about 10 times fewer steps. In control terms, momentum turns a first-order system into a second-order one, and $\beta$ plays the role of damping.
- **Per-coordinate step sizes (Adam, RMSProp).** Divide each coordinate's step by a running average of the size of its recent gradients. Steep directions get smaller steps, flat ones bigger. This is a cheap, approximate rescaling done on the fly.
- **Use curvature directly.** Newton's method divides by the full curvature matrix, which makes every valley round, at the price of solving a linear system each step ([[Newton's Method]]).

![[Attachments/Gradient Descent and Variants/zigzag-vs-momentum.svg]]
*A valley 20 times steeper across ($y$) than along ($x$). Plain gradient descent (blue), with the largest step that is still safe, bounces between the walls and creeps along the floor. With momentum (orange), the bouncing dies out and the ball rolls down the floor: after 30 steps it is 13 times closer to the minimum.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> kappa = 20.0                                       # curvature 1 along x, 20 along y: condition number 20
> Q = np.diag([1.0, kappa])
> f = lambda X, Y: 0.5 * (X**2 + kappa * Y**2)
>
> def run(eta, beta, steps=30, start=(-10.0, 2.0)):
>     x, v, path = np.array(start), np.zeros(2), [np.array(start)]
>     for _ in range(steps):
>         v = beta * v - eta * Q @ x                 # beta = 0 gives plain gradient descent
>         x = x + v
>         path.append(x)
>     return np.array(path)
>
> gd = run(eta=1.8 / kappa, beta=0.0)                # a large but stable step: 1.8/L
> hb = run(eta=1.0 / kappa, beta=0.6)                # a smaller step, plus momentum 0.6
>
> gx, gy = np.meshgrid(np.linspace(-11, 2.5, 400), np.linspace(-2.6, 2.6, 300))
> fig, ax = plt.subplots(figsize=(9.5, 4.4))
> ax.contour(gx, gy, f(gx, gy), levels=[0.5, 2, 5, 12, 25, 45, 70], colors=[MUTED], linewidths=1)
> ax.plot(gd[:, 0], gd[:, 1], "-o", color=BLUE, markersize=4, linewidth=1.5, label="plain gradient descent, η = 1.8/20")
> ax.plot(hb[:, 0], hb[:, 1], "-o", color=ORANGE, markersize=4, linewidth=1.5, label="momentum β = 0.6, η = 1/20")
> dots(ax, [-10], [2], color=INK, zorder=5)
> dots(ax, [0], [0], color=INK, size=9, zorder=5)
> ax.annotate("start", xy=(-10, 2), xytext=(-10.6, 2.35), fontsize=10, color=INK2)
> ax.annotate("minimum", xy=(0, 0), xytext=(0.4, 0.5), fontsize=10, color=INK2)
> d_gd, d_hb = np.linalg.norm(gd[-1]), np.linalg.norm(hb[-1])
> ax.text(0.01, 0.03, f"after 30 steps, distance to the minimum: plain {d_gd:.2f}, momentum {d_hb:.3f}",
>         transform=ax.transAxes, fontsize=10, color=INK, fontweight="bold",
>         bbox=dict(facecolor=SURFACE, edgecolor="none", pad=2))
> ax.set_aspect("equal"); ax.set_xlim(-11, 2.5); ax.set_ylim(-2.6, 2.6)
> ax.set_xlabel("$x$ (flat direction, curvature 1)"); ax.set_ylabel("$y$ (steep, curvature 20)")
> ax.set_title("A long, narrow valley: zigzag vs momentum")
> ax.legend(loc="upper right")
> save(fig, "Gradient Descent and Variants", "zigzag-vs-momentum")
> ```

### Try it: step size, narrowness and momentum
Start with $\eta\kappa = 1.8$ and no momentum, and watch the zigzag. Push the step past 2 and it blows up. Then add momentum around 0.6–0.8 and see the step count fall, and how momentum lets a larger step survive. Hover over any point to see that step.

```dataviewjs
// Try it: gradient descent on the valley f = ½(x² + κy²). Change the step size, the valley's narrowness and the momentum.
const dark = document.body.classList.contains("theme-dark");
const C = dark
  ? { path: "#3987e5", ink: "#f0efec", ink2: "#c3c2b7", muted: "#898781", grid: "#2c2c2a", surface: "#1a1a19", ring: "rgba(255,255,255,0.10)", bad: "#d95926" }
  : { path: "#2a78d6", ink: "#0b0b0b", ink2: "#52514e", muted: "#898781", grid: "#e1e0d9", surface: "#fcfcfb", ring: "rgba(11,11,11,0.10)", bad: "#eb6834" };
const root = dv.container.createDiv();
root.style.cssText = `position:relative;max-width:580px;padding:12px 14px;border-radius:8px;background:${C.surface};` +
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
  out.style.cssText = `min-width:2.6em;color:${C.ink};font-variant-numeric:tabular-nums`;
  return { input, out };
};
const sk = slider("Narrowness κ", 1, 50, 1, 20);
const se = slider("Step η × κ", 0.1, 2.4, 0.05, 1.8);
const sb = slider("Momentum β", 0, 0.95, 0.05, 0);
const legend = root.createDiv();
legend.style.cssText = `display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 2px;color:${C.ink2};font-size:12px`;
const key = (html, text) => { const s = legend.createSpan(); s.innerHTML = html + " "; s.appendText(text); };
key(`<svg width="18" height="12"><line x1="0" y1="6" x2="18" y2="6" stroke="${C.path}" stroke-width="2"/><circle cx="9" cy="6" r="3" fill="${C.path}"/></svg>`, "first 40 steps");
key(`<svg width="18" height="12"><ellipse cx="9" cy="6" rx="8" ry="4" fill="none" stroke="${C.muted}"/></svg>`, "contours of f");
key(`<svg width="12" height="12"><circle cx="6" cy="6" r="5" fill="${C.ink}"/></svg>`, "start (−9, 2) and minimum (0, 0)");

const NS = "http://www.w3.org/2000/svg", xr = [-10, 2], yr = [-3, 3], u = 46, pad = { l: 30, r: 8, t: 8, b: 26 };
const W = pad.l + pad.r + u * (xr[1] - xr[0]), H = pad.t + pad.b + u * (yr[1] - yr[0]);
const X = x => pad.l + (x - xr[0]) * u, Y = y => pad.t + (yr[1] - y) * u;
const svg = document.createElementNS(NS, "svg");
svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
svg.style.cssText = "width:100%;height:auto;display:block";
root.appendChild(svg);
const mk = (tag, attrs, parent = svg) => {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  parent.appendChild(e); return e;
};
const clipId = "qw-gd-clip-" + Math.random().toString(36).slice(2, 8);
mk("rect", { x: X(xr[0]), y: Y(yr[1]), width: u * (xr[1] - xr[0]), height: u * (yr[1] - yr[0]) }, mk("clipPath", { id: clipId }, mk("defs", {})));
for (let g = -10; g <= 2; g += 2) {
  mk("line", { x1: X(g), x2: X(g), y1: Y(yr[0]), y2: Y(yr[1]), stroke: C.grid, "stroke-width": 1 });
  mk("text", { x: X(g), y: H - 8, "text-anchor": "middle", fill: C.ink2, "font-size": 11 }).textContent = g;
}
for (let g = -2; g <= 2; g += 2) {
  mk("line", { x1: X(xr[0]), x2: X(xr[1]), y1: Y(g), y2: Y(g), stroke: C.grid, "stroke-width": 1 });
  mk("text", { x: X(xr[0]) - 5, y: Y(g) + 4, "text-anchor": "end", fill: C.ink2, "font-size": 11 }).textContent = g;
}
const layer = mk("g", { "clip-path": `url(#${clipId})` });
const tip = root.createDiv();
tip.style.cssText = `position:absolute;pointer-events:none;display:none;padding:6px 8px;border-radius:6px;background:${C.surface};` +
  `border:1px solid ${C.ring};box-shadow:0 2px 8px rgba(0,0,0,.15);color:${C.ink};font-size:12px;white-space:nowrap`;
const readout = root.createDiv();
readout.style.cssText = `margin-top:6px;color:${C.ink2};line-height:1.5`;

function draw() {
  const kap = Number(sk.input.value), eta = Number(se.input.value) / kap, beta = Number(sb.input.value);
  sk.out.textContent = kap; se.out.textContent = Number(se.input.value).toFixed(2); sb.out.textContent = beta.toFixed(2);
  const f = (x, y) => 0.5 * (x * x + kap * y * y);
  layer.replaceChildren();
  for (const c of [0.5, 2, 5, 12, 25, 45, 70]) {               // contour ellipses x²/(2c) + y²/(2c/κ) = 1
    mk("ellipse", { cx: X(0), cy: Y(0), rx: Math.sqrt(2 * c) * u, ry: Math.sqrt(2 * c / kap) * u, fill: "none",
                    stroke: C.muted, "stroke-width": 1 }, layer);
  }
  let x = -9, y = 2, vx = 0, vy = 0, hit = null; const pts = [[x, y]];
  for (let k = 1; k <= 5000; k++) {
    vx = beta * vx - eta * x; vy = beta * vy - eta * kap * y;   // gradient of f is (x, κy)
    x += vx; y += vy;
    if (k <= 40) pts.push([x, y]);
    if (hit === null && Math.hypot(x, y) < 0.01 * Math.hypot(9, 2)) hit = k;
    if (!isFinite(x) || Math.abs(x) + Math.abs(y) > 1e6) break;
  }
  const clampP = ([a, b]) => [Math.max(-1e4, Math.min(1e4, a)), Math.max(-1e4, Math.min(1e4, b))];
  mk("path", { d: "M" + pts.map(p => clampP(p)).map(([a, b]) => `${X(a).toFixed(1)},${Y(b).toFixed(1)}`).join("L"),
               fill: "none", stroke: C.path, "stroke-width": 1.5 }, layer);
  pts.forEach((p, k) => {
    const [a, b] = clampP(p);
    mk("circle", { cx: X(a), cy: Y(b), r: 3, fill: C.path }, layer);
    const h = mk("circle", { cx: X(a), cy: Y(b), r: 9, fill: "transparent" }, layer);
    h.addEventListener("mouseenter", () => {
      const box = svg.getBoundingClientRect(), rb = root.getBoundingClientRect(), s = box.width / W;
      tip.innerHTML = `<b>Step ${k}</b><br>(${p[0].toFixed(2)}, ${p[1].toFixed(2)})<br>f = ${f(p[0], p[1]).toPrecision(3)}`;
      tip.style.left = `${box.left - rb.left + X(a) * s + 12}px`; tip.style.top = `${box.top - rb.top + Y(b) * s - 10}px`;
      tip.style.display = "block";
    });
    h.addEventListener("mouseleave", () => { tip.style.display = "none"; });
  });
  mk("circle", { cx: X(-9), cy: Y(2), r: 5, fill: C.ink }, layer);
  mk("circle", { cx: X(0), cy: Y(0), r: 5, fill: C.ink }, layer);
  const stable = Number(se.input.value) < 2 * (1 + beta), steps = n => n + (n === 1 ? " step" : " steps");
  readout.replaceChildren();
  const b = readout.createEl("strong", { text: hit ? `Within 1% of the minimum after ${steps(hit)}.` : (stable ? "Not there after 5,000 steps." : "Diverges.") });
  b.style.color = hit ? C.ink : C.bad;
  readout.appendText(` Stable only if η × κ < 2(1 + β) = ${(2 * (1 + beta)).toFixed(2)}: the steepest direction sets the speed limit.`);
  readout.createEl("br");
  readout.appendText(`Plain GD at its best step needs about ${steps(Math.ceil(Math.log(100) / -Math.log((kap - 1) / (kap + 1) || 1e-9)))} here (∝ κ); good momentum needs about ` +
    `${Math.ceil(Math.log(100) / -Math.log((Math.sqrt(kap) - 1) / (Math.sqrt(kap) + 1) || 1e-9))} (∝ √κ).`);
}
[sk, se, sb].forEach(s => s.input.addEventListener("input", draw));
draw();
```

*What to notice: the steepest direction sets the speed limit, so as you make the valley narrower, plain gradient descent needs proportionally more steps. Momentum's step count grows much more slowly.*

### Stochastic gradient descent: cheap, noisy steps
With a million data points, every exact gradient costs a pass over a million points. **Stochastic gradient descent (SGD)** instead computes the gradient on a small random **mini-batch** (say 32 or 256 points) and steps on that.
- **Why it works:** the mini-batch gradient is right on average, so the noise roughly cancels over many steps. You get thousands of rough steps for the price of one exact one.
- **The catch:** near the minimum, the noise keeps kicking you around. With a constant step size SGD settles into a cloud around the minimum whose size grows with $\eta$. To converge exactly, the step size must shrink over time, but not too fast (the **Robbins–Monro conditions**: the steps must add up to infinity, so you can travel any distance, while their squares add up to a finite number, so the noise dies down).
- **Batch size trade-off:** bigger batches mean less noise per step but more cost per step. Small batches add noise that can help escape poor regions of a non-convex landscape.

**Adam**, the default for neural networks, combines momentum (a running average of gradients) with per-coordinate scaling (a running average of squared gradients), plus a correction for starting both averages at zero.

### Non-convex landscapes
For a neural network the loss surface has many minima, flat regions and **saddle points** (minimum in some directions, maximum in others). Gradient descent then finds *a* low point, and which one depends on the random initialisation, the batch order and the learning-rate schedule. Two training runs with different seeds give different models, so in research you average across seeds before believing a result ([[Neural Network Fundamentals]], [[Backpropagation]]). With noisy financial targets, stopping training early also acts as regularisation: the parameters haven't had time to fit the noise.

```mermaid
flowchart TD
    A["Minimise a smooth loss"] --> B{"Closed-form solution?<br/>(OLS, ridge, unconstrained mean-variance)"}
    B -- "Yes" --> C["Use it: one linear solve"]
    B -- "No" --> D{"Hard constraints?<br/>(budget, bounds, neutrality)"}
    D -- "Yes" --> E["A QP / convex solver,<br/>not hand-rolled gradient descent"]
    D -- "No" --> F{"Huge data or<br/>a neural network?"}
    F -- "No" --> G["Newton or L-BFGS (scipy.optimize):<br/>few, curvature-aware steps"]
    F -- "Yes" --> H["Mini-batch SGD with momentum, or Adam;<br/>standardise inputs, tune the learning rate"]
```

### Prediction-market corner: Elo ratings are SGD
Rating systems for sports and games model the probability that A beats B as a logistic function of the rating gap, $\hat p = \sigma(r_A - r_B)$, where $\sigma(z) = 1/(1 + e^{-z})$. Take the log-loss of one game's outcome ($y = 1$ if A won) and do one SGD step on it. The gradient with respect to $r_A$ is $\hat p - y$, so the update is
$$r_A \leftarrow r_A + \eta\,(y - \hat p),\qquad r_B \leftarrow r_B - \eta\,(y - \hat p).$$
That is exactly the Elo update. Elo's **K-factor is a learning rate**: a large K reacts quickly to form but is noisy, and a small K is stable but slow to notice real changes. Choosing K is a learning-rate tuning problem, best done by checking out-of-sample log-loss ([[Sports Rating Models]]). The same structure, updating a forecast online with a constant step, is the LMS adaptive filter from signal processing and behaves like an exponentially weighted average of past data ([[Online Learning and Model Updating]], [[Exponentially Weighted Moving Average]]).

> [!tip] Explain it back (about 30 seconds)
> "Gradient descent minimises a function by repeatedly stepping downhill: new point equals old point minus a step size times the gradient, because the gradient points uphill. The step size is the crucial choice. Too small and it crawls; too large and it overshoots and blows up. On a bowl it has to be less than two over the steepest curvature. In a long, narrow valley, that limit set by the steep direction makes progress along the flat direction painfully slow, and the path zigzags. You fix that by standardising features, adding momentum, which averages out the zigzag and builds speed along the valley, or using adaptive methods like Adam. With lots of data you use stochastic gradient descent: estimate the gradient on a small random batch, which is noisy but much cheaper, and shrink the step size over time."

## Definition and Key Results

**Gradient descent.** $x_{k+1} = x_k - \eta\,\nabla f(x_k)$.

**Two numbers describe a smooth convex problem.**
- **$L$-smooth:** the curvature is at most $L$ everywhere ($\nabla^2 f \preceq LI$). $L$ caps the safe step size.
- **$\mu$-strongly convex:** the curvature is at least $\mu > 0$ everywhere ($\nabla^2 f \succeq \mu I$). $\mu$ guarantees a unique minimum and fast convergence.
- **Condition number:** $\kappa = L/\mu \ge 1$. For a quadratic, the ratio of the largest to smallest eigenvalue of its Hessian.

**Step-size rule.** For an $L$-smooth function, any $\eta \le 1/L$ guarantees each step goes downhill:
$$f(x_{k+1}) \le f(x_k) - \tfrac{\eta}{2}\,\lVert\nabla f(x_k)\rVert^2.$$
In words: you are guaranteed to lose at least a fixed fraction of the squared slope. On a quadratic, the method converges for any $0 < \eta < 2/L$ and diverges beyond.

**Convergence rates** (with a good fixed step):

| Setting | Error after $k$ steps | Steps to cut the error by a factor $1/\varepsilon$ |
|---|---|---|
| Convex, $L$-smooth, $\eta = 1/L$ | $f(x_k) - f^* \le \dfrac{L\lVert x_0 - x^*\rVert^2}{2k}$ | about $1/\varepsilon$ |
| Strongly convex, $\eta = 2/(L + \mu)$ | $\lVert x_k - x^*\rVert \le \left(\dfrac{\kappa - 1}{\kappa + 1}\right)^k\lVert x_0 - x^*\rVert$ | about $\tfrac{\kappa}{2}\log(1/\varepsilon)$ |
| Strongly convex, with momentum (heavy ball on quadratics, Nesterov in general) | rate about $\dfrac{\sqrt\kappa - 1}{\sqrt\kappa + 1}$ per step | about $\tfrac{\sqrt\kappa}{2}\log(1/\varepsilon)$ |

**Momentum (heavy ball).**
$$v_{k+1} = \beta\,v_k - \eta\,\nabla f(x_k),\qquad x_{k+1} = x_k + v_{k+1}.$$
- **$\beta \in [0, 1)$:** how much velocity is kept between steps. $\beta = 0$ is plain gradient descent.
- Along a direction where the gradient is steady, the effective step grows to about $\eta/(1 - \beta)$: tenfold for $\beta = 0.9$.
- On a quadratic it is stable when $0 < \eta\lambda < 2(1 + \beta)$ for every curvature $\lambda$. Polyak's tuning, $\eta = 4/(\sqrt L + \sqrt\mu)^2$ and $\beta = \big((\sqrt\kappa - 1)/(\sqrt\kappa + 1)\big)^2$, gives the $\sqrt\kappa$ rate.
- **Nesterov momentum** evaluates the gradient at the look-ahead point $x_k + \beta v_k$. It achieves the $\sqrt\kappa$-type rate for all smooth strongly convex functions, not just quadratics.

**Stochastic gradient descent.** $x_{k+1} = x_k - \eta_k\,g_k$, with $\mathbb E[g_k] = \nabla f(x_k)$ (e.g. a mini-batch average). Convergence to the minimum needs a decaying step: $\sum_k\eta_k = \infty$ and $\sum_k\eta_k^2 < \infty$ (e.g. $\eta_k \propto 1/k$). With a constant step it hovers in a region around the minimum of size proportional to $\eta$ times the gradient-noise variance.

**Adam** (with $g_t$ the current stochastic gradient, operations per coordinate):
$$m_t = \beta_1 m_{t-1} + (1 - \beta_1)\,g_t,\qquad v_t = \beta_2 v_{t-1} + (1 - \beta_2)\,g_t^2,$$
$$\hat m_t = \frac{m_t}{1 - \beta_1^t},\qquad \hat v_t = \frac{v_t}{1 - \beta_2^t},\qquad x_t = x_{t-1} - \eta\,\frac{\hat m_t}{\sqrt{\hat v_t} + \epsilon}.$$
- **$m_t$:** momentum, a running average of gradients.
- **$v_t$:** a running average of squared gradients, i.e. each coordinate's typical gradient size.
- **The hats:** correct for starting both averages at zero.
- **The ratio:** a step of roughly $\eta$ in each coordinate, scaled by how consistent the gradient's sign has been. Defaults from the paper: $\eta = 10^{-3}$, $\beta_1 = 0.9$, $\beta_2 = 0.999$, $\epsilon = 10^{-8}$.

**Per-step cost versus number of steps.**

| Method | Cost per step ($n$ data points, $p$ parameters) | Steps needed |
|---|---|---|
| Full-batch gradient descent | $O(np)$ | grows like $\kappa$ |
| With momentum / Nesterov | $O(np)$ | grows like $\sqrt\kappa$ |
| SGD / Adam, batch size $b$ | $O(bp)$ | many, noisy; needs a step-size schedule |
| Newton | $O(np^2 + p^3)$ | a handful, near the minimum |
| L-BFGS (approximate Newton) | $O(np)$ | between gradient descent and Newton |

> [!note]- Advanced: why momentum helps, and what non-convexity changes
> - **Heavy ball as a second-order system.** On a quadratic, each eigen-direction with curvature $\lambda$ follows $e_{k+1} = (1 + \beta - \eta\lambda)e_k - \beta e_{k-1}$, with characteristic roots $z^2 - (1 + \beta - \eta\lambda)z + \beta = 0$. When the roots are complex their modulus is $\sqrt\beta$, the same for every direction. Polyak's tuning makes all directions complex with $\sqrt\beta = (\sqrt\kappa - 1)/(\sqrt\kappa + 1)$, so steep and flat directions converge at the same rate. That is the source of the $\sqrt\kappa$ speed-up.
> - **Lower bound.** No method that only combines past gradients can beat a rate of about $(\sqrt\kappa - 1)/(\sqrt\kappa + 1)$ on all smooth strongly convex functions (Nesterov), so accelerated methods are optimal in that class.
> - **Non-convex functions.** Gradient descent with $\eta < 1/L$ still makes $\min_{j\le k}\lVert\nabla f(x_j)\rVert^2 \le 2L(f(x_0) - f^*)/k$, so it finds approximately flat points, which may be minima or saddles. From a random start, gradient descent almost surely does not converge to a strict saddle, and the noise in SGD helps it leave saddle regions faster.
> - **Implicit regularisation.** For least squares started at zero, the gradient descent path stays close to the ridge regression path, with early stopping playing the role of the ridge penalty (roughly $\lambda \approx 1/(\eta k)$). Stopping early is a form of shrinkage.
> - **Proximal and coordinate methods.** For non-smooth objectives such as the lasso, take a gradient step on the smooth part and then apply the "proximal" map of the non-smooth part (soft-thresholding for L1), or update one coordinate at a time. scikit-learn's lasso uses coordinate descent ([[Lasso and Elastic Net]]).

## Derivation

**Why the negative gradient is the steepest way down, in words.** For a small step of fixed length, the change in $f$ is (gradient)·(step). A dot product is most negative when the two vectors point in opposite directions, so the best direction is minus the gradient.

**Why the limit is $2/L$, in words.** On a bowl, each eigen-direction behaves like its own one-dimensional problem with curvature $\lambda$, where every step multiplies the error by $1 - \eta\lambda$. All directions must shrink, so $|1 - \eta\lambda| < 1$ for every $\lambda$, which means $\eta < 2/\lambda$ for the largest one. The flattest direction then shrinks by only $1 - \eta\mu \approx 1 - 2/\kappa$ per step: that is the cost of a narrow valley.

> [!note]- Full derivations (reference)
> ### 1. Steepest descent direction
> For a unit vector $d$, $f(x + td) = f(x) + t\,\nabla f(x)^\top d + O(t^2)$. By Cauchy–Schwarz, $\nabla f^\top d \ge -\lVert\nabla f\rVert$, with equality iff $d = -\nabla f/\lVert\nabla f\rVert$.
>
> ### 2. Gradient descent on a quadratic
> Let $f(x) = \tfrac12(x - x^*)^\top Q(x - x^*)$ with $Q = U\Lambda U^\top$, eigenvalues $\mu = \lambda_1 \le \dots \le \lambda_n = L$. The error $e_k = x_k - x^*$ obeys $e_{k+1} = e_k - \eta Qe_k = (I - \eta Q)e_k$. In eigen-coordinates $z = U^\top e$, each component evolves independently: $z_{k+1,i} = (1 - \eta\lambda_i)z_{k,i}$. Convergence for every start requires $|1 - \eta\lambda_i| < 1$ for all $i$, i.e. $0 < \eta < 2/L$. The worst factor $\max_i|1 - \eta\lambda_i| = \max(|1 - \eta\mu|, |1 - \eta L|)$ is minimised when $1 - \eta\mu = \eta L - 1$, i.e. $\eta = 2/(L + \mu)$, giving the rate $(L - \mu)/(L + \mu) = (\kappa - 1)/(\kappa + 1)$.
>
> ### 3. The descent lemma
> $L$-smoothness gives $f(y) \le f(x) + \nabla f(x)^\top(y - x) + \tfrac L2\lVert y - x\rVert^2$. With $y = x - \eta\nabla f(x)$:
> $$f(y) \le f(x) - \eta\lVert\nabla f\rVert^2 + \tfrac{L\eta^2}{2}\lVert\nabla f\rVert^2 = f(x) - \eta\big(1 - \tfrac{L\eta}{2}\big)\lVert\nabla f\rVert^2,$$
> which is at most $f(x) - \tfrac\eta2\lVert\nabla f\rVert^2$ for $\eta \le 1/L$.
>
> ### 4. Mini-batch gradients are unbiased
> If the batch $B$ is drawn uniformly at random, $\mathbb E\big[\tfrac{1}{|B|}\sum_{i\in B}\nabla\ell_i(x)\big] = \tfrac1n\sum_{i=1}^n\nabla\ell_i(x) = \nabla L(x)$. Sampling with replacement, the variance is $\sigma^2/|B|$, where $\sigma^2$ is the variance of the per-point gradients, so quadrupling the batch halves the noise's standard deviation.
>
> ### 5. Logistic loss gradient, and Elo
> For one observation with features $z$, $\hat p = \sigma(\theta^\top z)$ and $\ell = -y\log\hat p - (1 - y)\log(1 - \hat p)$. Using $\sigma'(t) = \sigma(t)(1 - \sigma(t))$: $\nabla_\theta\ell = (\hat p - y)\,z$. For a game between A and B, take $\theta = (r_A, r_B)$ and $z = (1, -1)$, so $\theta^\top z = r_A - r_B$. Then $\partial\ell/\partial r_A = \hat p - y$ and $\partial\ell/\partial r_B = -(\hat p - y)$. One SGD step with rate $\eta$ is the Elo update. In chess Elo, $\hat p = 1/(1 + 10^{-(R_A - R_B)/400})$, i.e. $r = R\ln 10/400$, so $K = 400\,\eta/\ln 10$.

## Worked Example

**1. Step sizes on $f(x) = x^2$, by hand.** The gradient is $2x$; start at $x_0 = 1$, so each step multiplies $x$ by $1 - 2\eta$.
- $\eta = 0.1$ (multiplier 0.8): $1 \to 0.8 \to 0.64 \to 0.512$. Steady and slow.
- $\eta = 0.5$ (multiplier 0): $1 \to 0$. Done in one step.
- $\eta = 0.9$ (multiplier $-0.8$): $1 \to -0.8 \to 0.64 \to -0.512$. Overshoots but converges.
- $\eta = 1.1$ (multiplier $-1.2$): $1 \to -1.2 \to 1.44 \to -1.728$. Diverges. The limit is $\eta < 2/\text{curvature} = 2/2 = 1$.

**2. The price of a narrow valley.** $f = \tfrac12(x^2 + 10y^2)$ has curvatures 1 and 10, so $\kappa = 10$.
- Safe steps need $\eta < 2/10 = 0.2$. The best fixed step, $\eta = 2/(1 + 10) = 0.18$, shrinks the error in both directions by $9/11 = 0.82$ per step.
- To cut the error 1000-fold: $\ln 1000/\ln(11/9) = 6.91/0.20 \approx 35$ steps.
- Make the valley ten times narrower ($\kappa = 100$): the factor becomes $99/101 = 0.98$ and you need about $6.91/0.02 \approx 345$ steps.
- Momentum on the $\kappa = 100$ valley: the rate is about $(\sqrt{100} - 1)/(\sqrt{100} + 1) = 9/11$ again, so roughly 35 steps plus a short transient. Momentum makes a $\kappa = 100$ valley feel like a $\kappa = 10$ one.

**3. One Elo update as one SGD step.** Ratings on the log-odds scale: $r_A = r_B = 0$, and A wins ($y = 1$).
- Forecast: $\hat p = \sigma(0) = 0.5$. Gradient of the log-loss with respect to $r_A$: $\hat p - y = -0.5$.
- With $\eta = 0.2$: $r_A = 0 + 0.2 \times 0.5 = 0.1$ and $r_B = -0.1$. Next time the forecast is $\sigma(0.2) = 0.55$.
- In chess units with $K = 32$: expected score 0.5, actual 1, so A gains $32 \times 0.5 = 16$ points and B loses 16.

## Python

Plain gradient descent vs momentum on valleys of increasing narrowness; logistic regression by gradient descent with raw vs standardised features (checked against scikit-learn); and mini-batch SGD.

```python
import numpy as np
from sklearn.linear_model import LogisticRegression

rng = np.random.default_rng(0)

# 1) Ill-conditioned bowl f(x) = 0.5 x'Qx with curvatures 1 and kappa: plain GD vs heavy-ball momentum
def steps_to_converge(kappa, momentum, tol=1e-6, max_steps=100_000):
    Q = np.diag([1.0, kappa]); L, mu = kappa, 1.0
    if momentum:   # Polyak's tuning for quadratics
        eta = 4 / (np.sqrt(L) + np.sqrt(mu)) ** 2
        beta = ((np.sqrt(L) - np.sqrt(mu)) / (np.sqrt(L) + np.sqrt(mu))) ** 2
    else:          # best fixed step for plain gradient descent
        eta, beta = 2 / (L + mu), 0.0
    x = np.array([1.0, 1.0]); v = np.zeros(2)
    for k in range(1, max_steps + 1):
        v = beta * v - eta * (Q @ x)
        x = x + v
        if np.linalg.norm(x) < tol * np.sqrt(2):
            return k
    return None

for kappa in (10, 100, 1000):
    print(f"kappa {kappa:5d}: plain GD {steps_to_converge(kappa, False):6d} steps, "
          f"momentum {steps_to_converge(kappa, True):5d} steps")

# 2) Logistic regression by gradient descent: raw features (very different scales) vs standardised
n = 5_000
X_raw = np.column_stack([rng.normal(0, 1, n), rng.normal(0, 50, n)])     # e.g. a z-score and a raw level
X_raw[:, 1] += 100
logit = 0.8 * X_raw[:, 0] + 0.02 * (X_raw[:, 1] - 100)
y = (rng.uniform(size=n) < 1 / (1 + np.exp(-logit))).astype(float)

def fit_gd(X, y, eta, tol=1e-6, max_steps=20_000):
    Xb = np.column_stack([np.ones(len(X)), X])
    H_max = np.linalg.eigvalsh(Xb.T @ Xb / len(X)).max() / 4             # largest curvature of the log-loss
    eta = eta / H_max                                                    # step size relative to 1/L
    b = np.zeros(Xb.shape[1])
    for k in range(1, max_steps + 1):
        p = 1 / (1 + np.exp(-Xb @ b))
        grad = Xb.T @ (p - y) / len(y)
        b -= eta * grad
        if np.linalg.norm(grad) < tol:
            return b, f"{k} steps"
    return b, f"not converged after {max_steps:,} steps (gradient still {np.linalg.norm(grad):.0e})"

b_raw, k_raw = fit_gd(X_raw, y, eta=1.0)
Z = (X_raw - X_raw.mean(0)) / X_raw.std(0)
b_std, k_std = fit_gd(Z, y, eta=1.0)
print(f"\nGD on raw features: {k_raw}\nGD on standardised features: {k_std}")
sk = LogisticRegression(C=1e12, tol=1e-10, max_iter=10_000).fit(Z, y)   # huge C = no penalty
print("GD (standardised) slopes:", b_std[1:].round(4), " sklearn:", sk.coef_[0].round(4))

# 3) Stochastic gradient descent: mini-batches of 32, step size decaying like 1/sqrt(t)
Zb = np.column_stack([np.ones(n), Z]); b = np.zeros(3)
for t in range(1, 20_001):
    i = rng.integers(0, n, 32)
    p = 1 / (1 + np.exp(-Zb[i] @ b))
    b -= 1.0 / np.sqrt(t) * Zb[i].T @ (p - y[i]) / 32
print("SGD slopes after 20,000 mini-batches:", b[1:].round(4))
```

Expected output (last digits may vary with your numpy/scikit-learn versions):
```
kappa    10: plain GD     69 steps, momentum    27 steps
kappa   100: plain GD    691 steps, momentum    93 steps
kappa  1000: plain GD   6908 steps, momentum   315 steps

GD on raw features: not converged after 20,000 steps (gradient still 7e-02)
GD on standardised features: 20 steps
GD (standardised) slopes: [0.834  1.0026]  sklearn: [0.8341 1.0026]
SGD slopes after 20,000 mini-batches: [0.8291 0.9983]
```

What it shows:
- Plain gradient descent's step count scales with $\kappa$ (69, 691, 6908: almost exactly tenfold each time, as $\tfrac\kappa2\ln(10^6)$ predicts). Momentum's grows roughly with $\sqrt\kappa$.
- One raw feature on a scale 50 times larger makes the logistic-regression valley so narrow that gradient descent, even with the largest safe step, hasn't converged after 20,000 steps. After standardising, it converges in 20, to the same answer as scikit-learn.
- Mini-batch SGD gets close to the full-batch answer while touching only 32 points per step; the small remaining gap is SGD noise.

## Why a Quant Cares

- **Fitting models.** Logistic regression, neural networks and many custom losses (ranking losses, Sharpe-like objectives in end-to-end models) are fitted by gradient methods. Knowing why training stalls or blows up (learning rate, scaling, conditioning) saves days ([[Logistic Regression]], [[Neural Network Fundamentals]], [[Backpropagation]]).
- **Gradient boosting is gradient descent in function space.** Each new tree is fitted to the negative gradient of the loss, and the learning rate (shrinkage) plays the same role as $\eta$ ([[Gradient Boosting]], [[LightGBM and XGBoost in Practice]]).
- **Low signal-to-noise.** Return-prediction losses are very flat. Learning rate, early stopping and averaging over seeds matter more than in image or text tasks, and an overfitted network can look converged ([[Low Signal-to-Noise Learning]]).
- **Online updating.** Updating a model as new data arrives with a constant step is SGD on a stream. The step size sets how fast the model forgets, like an EWMA half-life ([[Online Learning and Model Updating]]).
- **Knowing when not to use it.** Portfolio construction with budgets and bounds belongs to a QP solver, and small smooth problems to L-BFGS or Newton. Hand-rolled gradient descent is rarely the right tool there ([[Quadratic Programming]], [[SciPy Optimize in Practice]]).
- **Prediction markets and sports.** Elo-style rating systems and online calibration of forecast models are SGD with a K-factor as the learning rate ([[Sports Rating Models]]).

## Interview Questions

> [!question]- Write the gradient descent update. Why move against the gradient?
> $x_{k+1} = x_k - \eta\nabla f(x_k)$. For a small step $d$, the change in $f$ is about $\nabla f^\top d$. Among steps of a given length this is most negative when $d$ points opposite the gradient (Cauchy–Schwarz). So $-\nabla f$ is the direction of steepest local decrease, and $\eta$ controls how far you trust that local, straight-line picture.

> [!question]- What happens if the learning rate is too small or too large? Find the limit on a quadratic.
> Too small: very slow progress. Too large: overshooting, oscillation, then divergence. On $f = \tfrac12 x^\top Qx$, the error evolves as $e_{k+1} = (I - \eta Q)e_k$, so each eigen-direction is multiplied by $1 - \eta\lambda_i$ per step. Convergence needs $|1 - \eta\lambda_i| < 1$ for all $i$, i.e. $0 < \eta < 2/\lambda_{\max}$. The best fixed step is $2/(\lambda_{\min} + \lambda_{\max})$. In 1D with curvature $a$, $\eta = 1/a$ lands on the minimum in one step.

> [!question]- Why should you standardise features before training with gradient descent?
> The loss's curvature in each direction comes from the scale of the features. A feature with values in the thousands next to one in $[-1, 1]$ creates a long, narrow valley: a huge condition number. The safe step size is set by the steep direction, so the flat direction barely moves and the path zigzags. Standardising makes the valley rounder, allowing larger effective steps and far fewer iterations. It also makes penalties like ridge and lasso treat features fairly. Tree models don't need it; gradient-based and distance-based models do.

> [!question]- Full-batch gradient descent, SGD or mini-batch? What are the trade-offs?
> Full batch: an exact gradient, smooth convergence, but each step costs a full pass over the data. Pure SGD (one point per step): very cheap steps but very noisy. Mini-batch: the practical middle, and it vectorises well on hardware. Stochastic methods need a decaying learning rate (or averaging of the iterates) to settle exactly, because with a constant rate the noise keeps them bouncing around the minimum. For non-convex models the noise is partly a feature: it helps escape saddle points and sharp minima. In finance, with modest data sizes, full-batch L-BFGS is often fine for linear and logistic models.

> [!question]- Explain momentum and Adam intuitively.
> Momentum keeps a velocity: a decaying sum of past gradients. Where the gradient keeps flipping sign (across a narrow valley) the contributions cancel; where it keeps pointing the same way (along the valley) they add up. That damps the zigzag and speeds up progress, improving the dependence on the condition number from $\kappa$ to about $\sqrt\kappa$. Adam adds per-parameter step sizes: it divides each coordinate's momentum by the root-mean-square of that coordinate's recent gradients, so parameters with consistently large gradients take smaller steps and rarely-updated ones larger steps. It also corrects for initialising its averages at zero. It's robust to tuning and the default for neural networks, though well-tuned SGD with momentum sometimes generalises better.

> [!question]- Gradient descent or Newton's method: when would you use each?
> Newton uses the curvature (Hessian): $x \leftarrow x - H^{-1}\nabla f$. It is unaffected by the scaling or narrowness of the valley and converges quadratically near the optimum, so a handful of steps suffices. But each step needs the Hessian ($p^2$ entries) and a linear solve ($O(p^3)$). Use Newton or quasi-Newton (L-BFGS) for small-to-medium smooth problems, such as logistic regression with hundreds of features or MLE of a GARCH model. Use first-order methods (GD, SGD, Adam) when $p$ is huge (neural networks) or the data don't fit in memory ([[Newton's Method]]).

> [!question]- Your training loss suddenly becomes NaN. What went wrong, and what do you check?
> Usually the step was too large for the local curvature, so the iterates diverged and overflowed. Other causes: exploding gradients in deep or recurrent networks, $\log(0)$ in the loss (predicted probability exactly 0 or 1), unscaled features with huge values, or NaNs and infinities already in the data (a divide-by-zero in a ratio feature is common in financial data). Checks: lower the learning rate, standardise inputs, clip gradients, compute log-losses on the logit scale (log-sum-exp), and assert there are no NaN or infinite values in the features.

> [!question]- Show that the Elo rating update is stochastic gradient descent. What does the K-factor do, and how would you choose it?
> Model $P(\text{A wins}) = \hat p = \sigma(r_A - r_B)$. The log-loss of a game with outcome $y$ has gradient $\hat p - y$ with respect to $r_A$ and $y - \hat p$ with respect to $r_B$. One SGD step with rate $\eta$ gives $r_A \leftarrow r_A + \eta(y - \hat p)$ and $r_B \leftarrow r_B - \eta(y - \hat p)$: Elo, with $K$ proportional to $\eta$. A large $K$ adapts fast to real changes in strength but chases noise; a small $K$ is stable but slow. Choose $K$ by minimising out-of-sample log-loss (or Brier score) on a walk-forward basis. It's the same trade-off as choosing an EWMA half-life, and it can differ for new versus established players.

## Pitfalls

- **One learning rate does not fit all problems.** The safe step depends on the curvature, which depends on the data's scale. Rescale the data, or re-tune.
- **Unscaled features.** The most common cause of slow or failed convergence in regression-type models.
- **Declaring convergence too early.** A tiny change in the loss can mean "converged" or "crawling along a flat valley". Check the gradient norm and compare with a second-order solver on a small version of the problem.
- **Constant-step SGD never settles.** Use a decay schedule, or average the iterates, before reading off coefficients.
- **Non-convex results depend on the seed.** Report results across several random initialisations, especially with noisy financial targets.
- **Data leakage through standardisation.** Compute the scaling statistics on the training window only, then apply them to the test window ([[Look-Ahead Bias]]).
- **Using gradient descent for a constrained portfolio problem.** Projected gradient methods exist, but a QP solver is faster, more accurate and handles constraints exactly.

## Flashcards
#flashcards/optimization

Gradient descent update::$x_{k+1} = x_k - \eta\nabla f(x_k)$

Largest stable step size for gradient descent on a quadratic::$\eta < 2/L$, where $L$ is the largest eigenvalue (curvature) of the Hessian

Best fixed step and convergence rate on a strongly convex quadratic::$\eta = 2/(L + \mu)$; the error shrinks by $(\kappa - 1)/(\kappa + 1)$ per step, $\kappa = L/\mu$

Why does gradient descent zigzag in a narrow valley?::The steep direction caps the step size, so the flat direction barely moves while the steep one bounces between the walls

Why standardise features before gradient descent?::It lowers the condition number of the loss, making the valley rounder so gradient descent converges much faster

What does momentum do?::Accumulates past gradients: zigzags cancel and consistent directions build speed; steps needed scale like $\sqrt\kappa$ instead of $\kappa$

What does Adam add to momentum?::Per-coordinate step sizes, dividing by a running RMS of recent gradients, plus bias correction for the zero start

Why does SGD need a decaying learning rate?::Mini-batch gradients are noisy; with a constant step the iterates keep bouncing around the minimum (Robbins–Monro: $\sum\eta_k = \infty$, $\sum\eta_k^2 < \infty$)

Gradient of the log-loss of a logistic model with respect to its parameters::$(\hat p - y)\,x$

The Elo update as an optimisation step::One SGD step on the log-loss of a logistic model of the rating gap; the K-factor is the learning rate

## Related

- [[Convex Sets and Functions]]: when downhill leads to the global minimum
- [[Newton's Method]]: using curvature to remove the condition-number problem
- [[Optimality Conditions]]: what gradient descent is searching for
- [[Quadratic Programming]], [[SciPy Optimize in Practice]], [[Using cvxpy]]: better tools for constrained or small problems
- [[Eigenvalues and Eigenvectors]], [[Condition Number and Numerical Stability]]
- [[Logistic Regression]], [[Loss Functions]], [[Neural Network Fundamentals]], [[Backpropagation]]
- [[Gradient Boosting]], [[Lasso and Elastic Net]]
- [[Online Learning and Model Updating]], [[Exponentially Weighted Moving Average]], [[Sports Rating Models]]

## Sources

- [[Convex Optimization]]: Boyd and Vandenberghe, chapter 9 (unconstrained minimisation: gradient descent, steepest descent and Newton's method, with convergence analysis in terms of the condition number).
- [[An Introduction to Statistical Learning (Python Edition)]]: chapter 10, "Deep Learning", for gradient descent, SGD and regularisation by early stopping in practice.
- Goodfellow, Bengio and Courville (2016), *Deep Learning*, chapter 8, "Optimization for Training Deep Models": SGD, momentum, adaptive methods and the non-convex landscape.
- Kingma and Ba (2015), "Adam: A Method for Stochastic Optimization", ICLR.
- Polyak (1964): the heavy-ball (momentum) method. Robbins and Monro (1951), "A Stochastic Approximation Method", *Annals of Mathematical Statistics*.
- Elo (1978), *The Rating of Chessplayers, Past and Present*: the rating system that turns out to be SGD on log-loss.

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
