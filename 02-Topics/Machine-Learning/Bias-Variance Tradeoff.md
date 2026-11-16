---
type: topic
subject: machine-learning
phase: 3
order: 1
sprint: 5
sprint_order: 57
status: learning
confidence: 0
priority: high
origin: curriculum
verified: false
created: 2026-11-02
last_reviewed:
next_review: 2026-11-17
review_count: 0
gap_count: 0
last_asked:
mistake_count: 0
prerequisites: ["[[Expectation and Variance]]", "[[OLS Regression]]", "[[Bias, Variance and MSE of Estimators]]"]
aliases: ["Bias-Variance Decomposition", "Bias-Variance", "Bias Variance Tradeoff", "Model Complexity"]
---
# Bias-Variance Tradeoff

> [!summary] TL;DR
> A model's error on new data has three parts. **Bias** is the error of the average fit: the model is too simple to follow the truth. **Variance** is how much the fit changes from one training sample to the next: the model follows the noise. **Noise** is the part that no model can predict. Expected squared error = bias² + variance + noise. A more flexible model has less bias and more variance, so the best model is in between. The error on the training data cannot show this, because it always falls as the model gets more flexible. In finance the noise is huge and the data are few. So variance is the main enemy, and simple, shrunk and averaged models usually win.

## Intuition

**The big idea.** A model can be wrong in two different ways. It can be wrong in the same direction every time, because it is too simple for the job. Or it can be right on average but jump around, because it reacts to every accident in its data. The first problem is **bias**. The second is **variance**. Reducing one usually increases the other.

**Why it matters.** Every modelling choice is a position on this trade. How many predictors? How deep a tree? How long a data window? How strong a penalty? You cannot answer these with the fit on your own data, because that fit always rewards more flexibility. You must think about error on new data.

**A real-life analogy.** Think of two bathroom scales. The first always shows 2 kg too much. It is wrong, but it is wrong in the same way every time. The second is right on average, but it shows a different number each time you step on it, give or take 4 kg. Which one would you trust for a single weighing? The first one, by far. Being right on average is worth little if each single answer is far off.

## Simple Example

Three forecasters each guess the same number four times. The true value is 10.

| Forecaster | Guesses | Average guess |
|---|---|---|
| A | 8, 8, 8, 8 | 8.0 |
| B | 6, 14, 7, 13 | 10.0 |
| C | 8, 10, 9, 11 | 9.5 |

**How wrong is each one?** Take the miss of each guess, square it, and average.
- **A:** every miss is −2. Squared: 4, 4, 4, 4. Average: **4.0**.
- **B:** the misses are −4, +4, −3, +3. Squared: 16, 16, 9, 9. Average: **12.5**.
- **C:** the misses are −2, 0, −1, +1. Squared: 4, 0, 1, 1. Average: **1.5**.

**Now split each score into two parts.**
- *Part 1: the miss of the average guess, squared.* A: $(8 - 10)^2 = 4$. B: $(10 - 10)^2 = 0$. C: $(9.5 - 10)^2 = 0.25$.
- *Part 2: the spread of the guesses around their own average.* A: 0. B: 12.5. C: 1.25.

| Forecaster | Part 1 (bias squared) | Part 2 (variance) | Sum |
|---|---|---|---|
| A | 4.00 | 0.00 | 4.0 |
| B | 0.00 | 12.50 | 12.5 |
| C | 0.25 | 1.25 | 1.5 |

The two parts add up to the score, every time. Forecaster B is "unbiased" and is the worst of the three. Forecaster C is a little off on average and a little unsteady, and is the best. That is the whole topic: the total error is what counts, and it has two sources.

## Building Blocks

Six simple ideas are enough.

**1. Average (expected value).** The average of many results. Example: the guesses 8, 10, 9 and 11 average 9.5. See [[Expectation and Variance]].

**2. Variance.** The average squared distance of results from their own average. It measures spread. Example: 8, 10, 9, 11 have the distances −1.5, 0.5, −0.5, 1.5 from 9.5. The squares average 1.25.

**3. Squared error.** The miss of a prediction, squared. Squaring makes big misses count much more than small ones. The average over many predictions is the **mean squared error** (MSE). Example: misses of −2, 0, −1, +1 give an MSE of 1.5.

**4. A model and its training data.** A **model** is a rule that turns inputs into a prediction. You fit it on a sample, the **training data**. What you care about is its error on *new* data. Example: fit return = slope × signal on last year, then predict next month. See [[OLS Regression]].

**5. Noise.** The part of the outcome that the inputs cannot explain, however good the model is. Example: tomorrow's stock return is almost all noise. A model with the true relation would still miss by about 2% a day.

**6. Flexibility.** A **flexible** model can take many shapes. A straight line is rigid. A polynomial of degree 13 can bend 12 times. More predictors, deeper trees and weaker penalties all make a model more flexible. Another word is **complexity**.

## How It Works

### A thought experiment: many training samples
You have one training sample. Imagine that you could get many more of the same size, from the same source. Each one has different noise. Fit your model on each sample. You now have many fitted curves. Ask two questions.
- **Where is the average of these curves?** If the average curve is far from the truth, the model has **bias**. No single sample causes this. The model cannot take the right shape.
- **How far apart are the curves?** If they differ a lot from sample to sample, the model has **variance**. Each fit depends heavily on the accidents of its sample.

The figure runs this experiment. The truth is a wave. Each sample has 20 noisy points.

![[Attachments/Bias-Variance Tradeoff/three-fits.svg]]
*What to notice. Left: the straight lines are close to each other, so the variance is low. But their average (orange) is far from the truth (black), so the bias is high. Right: the average is almost on the truth, so the bias is near zero. But the single fits swing wildly, most of all at the edges. Middle: a little of both, and the smallest total.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
> from numpy.polynomial import chebyshev as cheb
>
> rng = np.random.default_rng(1)
> truth = lambda x: np.sin(1.6 * np.pi * x + 0.5)      # the true relation
> n, noise_sd, samples = 20, 0.4, 200                  # points per sample, noise, number of samples
> x = np.linspace(-1, 1, n)                            # the same x values in every sample
> grid = np.linspace(-1, 1, 201)
>
> fig, axes = plt.subplots(1, 3, figsize=(11.2, 3.9), sharey=True)
> for ax, degree, title in zip(axes, (1, 6, 13), ("Too simple: a straight line", "About right: degree 6", "Too flexible: degree 13")):
>     fits = []
>     for s in range(samples):
>         y = truth(x) + rng.normal(0, noise_sd, n)        # new noise each time
>         fits.append(cheb.chebval(grid, cheb.chebfit(x, y, degree)))    # fit a polynomial to this sample
>         if s < 25:
>             ax.plot(grid, fits[-1], color=BLUE, lw=1, alpha=0.35, label="Fits to different samples" if s == 0 else None)
>     fits = np.array(fits)
>     ax.plot(grid, truth(grid), color=INK, lw=2, label="Truth")
>     ax.plot(grid, fits.mean(axis=0), color=ORANGE, lw=2.5, label="Average fit")
>     bias2 = np.mean((fits.mean(axis=0) - truth(grid)) ** 2)
>     var = np.mean(fits.var(axis=0))
>     ax.set_title(title)
>     ax.text(0.03, 0.04, f"bias² {bias2:.3f}\nvariance {var:.3f}", transform=ax.transAxes, color=INK, fontsize=10, va="bottom",
>             bbox=dict(facecolor=SURFACE, edgecolor="none", pad=2, alpha=0.85))
>     ax.set_ylim(-2.2, 2.2); ax.set_xlim(-1, 1); ax.set_xlabel("x")
> axes[0].set_ylabel("y")
> fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.08))
> fig.tight_layout(w_pad=1.5)
> save(fig, "Bias-Variance Tradeoff", "three-fits")
> ```

In real life you have one sample and one fit. You do not see the fan. A fit from the right panel looks impressive on its own data. It is still a bad forecast, because the next sample would give a very different curve.

### The three parts of the error
For squared error the parts add up exactly:

> error on new data = bias² + variance + noise

- **Bias²** falls when the model becomes more flexible.
- **Variance** rises when the model becomes more flexible.
- **Noise** does not depend on the model. It is the floor.

So the total has the shape of a U. Too simple: the bias dominates. This is **underfitting**. Too flexible: the variance dominates. This is **overfitting** ([[Overfitting and Generalization]]).

![[Attachments/Bias-Variance Tradeoff/error-curves.svg]]
*What to notice. Left: bias squared falls and variance rises with the degree. The error on new data (green) is lowest at degree 6. The error on the training data (grey) keeps falling and even drops below the noise level, which no honest forecast can do. Right: with 16 points the simple model wins. From about 20 points on, the flexible model wins, and the gap grows.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
> from numpy.polynomial import chebyshev as cheb
>
> rng = np.random.default_rng(2)
> truth = lambda x: np.sin(1.6 * np.pi * x + 0.5)
> noise_sd, samples = 0.4, 400
> grid = np.linspace(-1, 1, 201)
>
> def errors(n, degree):
>     """Bias squared, variance and training error of a polynomial fit, averaged over many samples of size n."""
>     fits, train = [], 0.0
>     for _ in range(samples):
>         x = np.linspace(-1, 1, n); y = truth(x) + rng.normal(0, noise_sd, n)
>         c = cheb.chebfit(x, y, degree)
>         fits.append(cheb.chebval(grid, c)); train += np.mean((y - cheb.chebval(x, c)) ** 2) / samples
>     fits = np.array(fits)
>     return np.mean((fits.mean(0) - truth(grid)) ** 2), np.mean(fits.var(0)), train
>
> degrees = np.arange(1, 14)
> res = np.array([errors(20, d) for d in degrees])
> bias2, var, train = res[:, 0], res[:, 1], res[:, 2]
> test = bias2 + var + noise_sd ** 2
>
> fig, (a, b) = plt.subplots(1, 2, figsize=(10.8, 4.3))
> a.plot(degrees, var, color=BLUE, label="Variance"); a.plot(degrees, bias2, color=ORANGE, label="Bias squared")
> a.plot(degrees, test, color=AQUA, lw=2.5); a.plot(degrees, train, color=MUTED, lw=2)
> a.axhline(noise_sd ** 2, color=AXIS, lw=1)
> a.text(13, noise_sd ** 2 + 0.012, "noise level", color=INK2, fontsize=9.5, ha="right")
> a.text(8.0, 0.285, "error on new data", color=INK, fontsize=10, ha="center")
> a.text(3.0, 0.555, "error on the\ntraining data", color=INK2, fontsize=10, ha="left")
> best = test.argmin(); dots(a, [degrees[best]], [test[best]], AQUA, size=10)
> a.set_ylim(0, 0.75); a.set_xlim(1, 13); a.set_xticks(degrees[::2])
> a.set_xlabel("Flexibility of the model (polynomial degree)"); a.set_ylabel("Squared error")
> a.set_title("20 points: the best model is in the middle"); a.legend(loc="upper right")
>
> sizes = np.array([16, 20, 30, 50, 80, 120, 200, 400])
> simple = np.array([sum(errors(n, 4)[:2]) for n in sizes]) + noise_sd ** 2
> flexible = np.array([sum(errors(n, 12)[:2]) for n in sizes]) + noise_sd ** 2
> b.plot(sizes, simple, color=BLUE, label="Simple model (degree 4)"); dots(b, sizes, simple, BLUE)
> b.plot(sizes, flexible, color=ORANGE, label="Flexible model (degree 12)"); dots(b, sizes, flexible, ORANGE)
> b.axhline(noise_sd ** 2, color=AXIS, lw=1); b.text(400, noise_sd ** 2 - 0.04, "noise level", color=INK2, fontsize=9.5, ha="right")
> b.set_xscale("log"); b.set_xticks(sizes[[0, 2, 3, 5, 6, 7]]); b.set_xticklabels([str(s) for s in sizes[[0, 2, 3, 5, 6, 7]]]); b.minorticks_off()
> b.set_ylim(0, 0.75); b.set_xlabel("Number of training points (log scale)"); b.set_ylabel("Error on new data")
> b.set_title("With more data, the flexible model wins"); b.legend(loc="upper right")
> fig.tight_layout(w_pad=2.5)
> save(fig, "Bias-Variance Tradeoff", "error-curves")
> ```

### The training error tells the wrong story
A more flexible model always fits its own sample at least as well. So the training error falls and falls. It says nothing about where the bottom of the U is. Worse, it flatters the most overfitted model the most.

To find the bottom of the U you need data that the fit has not seen. That is the job of a validation set and of cross-validation ([[Train, Validation and Test Splits]], [[Cross-Validation]]).

Move the sliders. The thin blue curves are fits to different samples. Watch the fan open as the degree rises, and close again when you add points.

```dataviewjs
// Try it: fit a polynomial to many noisy samples of the same wave. Change degree, sample size and noise.
const dark = document.body.classList.contains("theme-dark");
const C = dark
  ? { fit: "#3987e5", avg: "#d95926", ink: "#f0efec", ink2: "#c3c2b7", grid: "#2c2c2a", surface: "#1a1a19", ring: "rgba(255,255,255,0.10)" }
  : { fit: "#2a78d6", avg: "#eb6834", ink: "#0b0b0b", ink2: "#52514e", grid: "#e1e0d9", surface: "#fcfcfb", ring: "rgba(11,11,11,0.10)" };
const root = dv.container.createDiv();
root.style.cssText = `position:relative;max-width:580px;padding:12px 14px;border-radius:8px;background:${C.surface};` +
  `border:1px solid ${C.ring};color:${C.ink};font:13px system-ui,-apple-system,"Segoe UI",sans-serif`;
const controls = root.createDiv();
controls.style.cssText = "display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:6px 16px";
const slider = (label, min, max, step, value, fmt) => {
  const wrap = controls.createEl("label");
  wrap.style.cssText = `display:flex;gap:6px;align-items:center;color:${C.ink2}`;
  wrap.createSpan({ text: label });
  const input = wrap.createEl("input", { type: "range" });
  Object.assign(input, { min, max, step, value });
  input.style.cssText = "flex:1;min-width:50px";
  const out = wrap.createSpan();
  out.style.cssText = `min-width:2.2em;text-align:right;color:${C.ink};font-variant-numeric:tabular-nums`;
  return { input, out, fmt };
};
const sDeg = slider("Degree", 1, 12, 1, 6, v => `${v}`);
const sN = slider("Points", 15, 100, 5, 20, v => `${v}`);
const sSd = slider("Noise", 0.1, 1, 0.05, 0.4, v => v.toFixed(2));
const legend = root.createDiv();
legend.style.cssText = `display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 2px;color:${C.ink2};font-size:12px`;
[[C.fit, "fits to 15 different samples"], [C.avg, "average of 60 fits"], [C.ink, "truth"]].forEach(([color, text]) => {
  const s = legend.createSpan();
  s.innerHTML = `<svg width="20" height="12"><line x1="0" y1="6" x2="20" y2="6" stroke="${color}" stroke-width="2"/></svg> `;
  s.appendText(text);
});
const NS = "http://www.w3.org/2000/svg", W = 540, H = 270, pad = { l: 34, r: 8, t: 8, b: 22 }, G = 81, YMAX = 2.2;
const sx = x => pad.l + (W - pad.l - pad.r) * (x + 1) / 2, sy = y => pad.t + (H - pad.t - pad.b) * (1 - (y + YMAX) / (2 * YMAX));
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
const clipId = "bvclip" + Math.random().toString(36).slice(2, 8);
mk("rect", { x: sx(-1), y: sy(YMAX), width: sx(1) - sx(-1), height: sy(-YMAX) - sy(YMAX) }, mk("clipPath", { id: clipId }, mk("defs", {})));
for (let v = -2; v <= 2; v++) {
  mk("line", { x1: sx(-1), x2: sx(1), y1: sy(v), y2: sy(v), stroke: C.grid, "stroke-width": 1 });
  mk("text", { x: sx(-1) - 6, y: sy(v) + 4, "text-anchor": "end", fill: C.ink2, "font-size": 11 }).textContent = v;
}
[-1, -0.5, 0, 0.5, 1].forEach(v => mk("text", { x: sx(v), y: H - 6, "text-anchor": "middle", fill: C.ink2, "font-size": 11 }).textContent = v);
const marks = mk("g", { "clip-path": `url(#${clipId})` });
const tip = root.createDiv();
tip.style.cssText = `position:absolute;pointer-events:none;display:none;padding:6px 8px;border-radius:6px;background:${C.surface};` +
  `border:1px solid ${C.ring};box-shadow:0 2px 8px rgba(0,0,0,.15);color:${C.ink};font-size:12px;line-height:1.4;white-space:nowrap`;
const readout = root.createDiv();
readout.style.cssText = `margin-top:4px;color:${C.ink2};line-height:1.55`;

const truth = x => Math.sin(1.6 * Math.PI * x + 0.5);
const basis = (x, d) => { const t = [1, x]; for (let k = 2; k <= d; k++) t.push(2 * x * t[k - 1] - t[k - 2]); return t.slice(0, d + 1); };
function solve(A, b) {                      // Gaussian elimination with pivoting
  const n = b.length;
  for (let i = 0; i < n; i++) {
    let p = i;
    for (let r = i + 1; r < n; r++) if (Math.abs(A[r][i]) > Math.abs(A[p][i])) p = r;
    [A[i], A[p]] = [A[p], A[i]]; [b[i], b[p]] = [b[p], b[i]];
    for (let r = i + 1; r < n; r++) { const f = A[r][i] / A[i][i]; for (let c = i; c < n; c++) A[r][c] -= f * A[i][c]; b[r] -= f * b[i]; }
  }
  for (let i = n - 1; i >= 0; i--) { for (let c = i + 1; c < n; c++) b[i] -= A[i][c] * b[c]; b[i] /= A[i][i]; }
  return b;
}
function stats(d, n, sd) {                  // 60 samples: fit each, then bias squared and variance on a grid
  let seed = 12345;
  const rnd = () => { seed = (seed * 1664525 + 1013904223) % 4294967296; return (seed + 0.5) / 4294967296; };
  const gauss = () => Math.sqrt(-2 * Math.log(rnd())) * Math.cos(2 * Math.PI * rnd());
  const xs = Array.from({ length: n }, (_, i) => -1 + 2 * i / (n - 1)), X = xs.map(x => basis(x, d));
  const gx = Array.from({ length: G }, (_, i) => -1 + 2 * i / (G - 1)), GB = gx.map(x => basis(x, d)), fits = [];
  for (let s = 0; s < 60; s++) {
    const y = xs.map(x => truth(x) + sd * gauss());
    const A = Array.from({ length: d + 1 }, (_, i) => Array.from({ length: d + 1 }, (_, j) => X.reduce((a, r) => a + r[i] * r[j], 0)));
    const c = solve(A, Array.from({ length: d + 1 }, (_, i) => X.reduce((a, r, k) => a + r[i] * y[k], 0)));
    fits.push(GB.map(r => r.reduce((a, v, k) => a + v * c[k], 0)));
  }
  const mean = gx.map((_, g) => fits.reduce((a, f) => a + f[g], 0) / 60);
  const sdv = gx.map((_, g) => Math.sqrt(fits.reduce((a, f) => a + (f[g] - mean[g]) ** 2, 0) / 60));
  const bias2 = gx.reduce((a, x, g) => a + (mean[g] - truth(x)) ** 2, 0) / G, vari = sdv.reduce((a, v) => a + v * v, 0) / G;
  return { gx, fits, mean, sdv, bias2, vari };
}
function draw() {
  const d = Number(sDeg.input.value), n = Number(sN.input.value), sd = Number(sSd.input.value);
  [[sDeg, d], [sN, n], [sSd, sd]].forEach(([s, v]) => { s.out.textContent = s.fmt(v); });
  const r = stats(d, n, sd);
  marks.replaceChildren();
  const path = (ys, color, width, opacity) => mk("polyline", { points: ys.map((y, g) => `${sx(r.gx[g])},${sy(Math.max(-9, Math.min(9, y)))}`).join(" "),
    fill: "none", stroke: color, "stroke-width": width, opacity, "stroke-linejoin": "round" }, marks);
  r.fits.slice(0, 15).forEach(f => path(f, C.fit, 1, 0.45));
  path(r.gx.map(truth), C.ink, 2, 1); path(r.mean, C.avg, 2.5, 1);
  for (let g = 0; g < G; g += 8) {
    const hit = mk("circle", { cx: sx(r.gx[g]), cy: sy(r.mean[g]), r: 12, fill: "transparent" }, marks);
    hit.addEventListener("mouseenter", () => {
      tip.innerHTML = `<b>x = ${r.gx[g].toFixed(1)}</b><br>truth ${truth(r.gx[g]).toFixed(2)}<br>average fit ${r.mean[g].toFixed(2)}<br>spread of fits ±${r.sdv[g].toFixed(2)}`;
      const box = svg.getBoundingClientRect(), rbox = root.getBoundingClientRect(), k = box.width / W;
      tip.style.left = `${box.left - rbox.left + Math.min(sx(r.gx[g]), W - 150) * k + 10}px`;
      tip.style.top = `${box.top - rbox.top + 12 * k}px`;
      tip.style.display = "block";
    });
    hit.addEventListener("mouseleave", () => { tip.style.display = "none"; });
  }
  let best = 1, bestErr = Infinity;
  for (let k = 1; k <= 12; k++) { const t = k === d ? r : stats(k, n, sd), e = t.bias2 + t.vari; if (e < bestErr) { bestErr = e; best = k; } }
  readout.replaceChildren();
  const line = (text, strong) => { const el = readout.createDiv({ text }); if (strong) el.style.cssText = `color:${C.ink};font-weight:600`; };
  line(`Bias² ${r.bias2.toFixed(3)} + variance ${r.vari.toFixed(3)} + noise ${(sd * sd).toFixed(3)} = error on new data ${(r.bias2 + r.vari + sd * sd).toFixed(3)}`, true);
  line(`For these settings the lowest error is at degree ${best}.`);
  line(r.bias2 + r.vari + sd * sd <= 1.03 * (bestErr + sd * sd) ? "Close to the best here: bias and variance are in balance."
    : d < best ? "Too simple: the average fit misses the truth. More flexibility would help."
    : "Too flexible: the fits follow the noise of each sample. A simpler model, more points or less noise would help.");
}
[sDeg, sN, sSd].forEach(s => s.input.addEventListener("input", draw));
draw();
```

### What moves the balance
The U-curve is not fixed. Four things move it.

| Change | Bias | Variance | Note |
|---|---|---|---|
| A more flexible model | down | up | The basic trade |
| A stronger penalty (ridge, lasso) | up | down | Flexibility with a brake ([[Ridge Regression]]) |
| More training data | same | down | So the best model becomes more flexible |
| Averaging many models | same | down | Bagging, random forests, forecast averages |
| Better predictors | down | same or down | The one way to improve both |

The knobs differ by method, and the direction is always the same.

| Method | Knob | More bias, less variance when… |
|---|---|---|
| Linear regression | number of predictors | fewer predictors |
| Ridge and lasso | penalty $\lambda$ | larger $\lambda$ |
| k-nearest neighbours | number of neighbours $k$ | larger $k$ |
| Decision tree | depth | shallower tree |
| Rolling estimate | window length | longer window |

### In finance, variance is the main enemy
Three facts make finance special.
- **The noise is huge.** A good daily return forecast explains well under 1% of the variation. The rest is noise.
- **The data are few.** History is short, and old data come from a different market.
- **There are many candidate predictors.**

There is a useful rule of thumb. An ordinary regression with $p$ predictors and $n$ observations loses about $p/n$ of R-squared when you move to new data. Suppose the true R-squared is 1% and you fit 40 predictors on 2,000 days. Then $p/n = 2\%$. The expected R-squared on new data is about $1\% - 2\% = -1\%$. The model is worse than no model, even though every predictor has real content. So in finance people prefer few parameters, strong penalties and averages of models ([[Low Signal-to-Noise Learning]]).

A second finance example is the **window length**. You estimate a stock's volatility from recent returns.
- A 20-day window follows changes fast. But an estimate from 20 points is noisy, with a standard error of about 16% of its value.
- A 250-day window is steady, with a standard error of about 4.5%. But if volatility doubled last month, it still reports mostly the old level. That is bias.

The choice of window is a bias-variance trade ([[Regime Changes and Non-Stationarity]]).

### Two examples
- **Equity.** You can fit one model on all stocks, or one model per sector. The pooled model has more bias, because sectors differ. The sector models have more variance, because each one sees less data. With a weak signal, the pooled model usually wins. A middle way is to shrink each sector's coefficients toward the pooled ones.
- **Prediction market.** You estimate how good a forecaster is from 12 resolved questions. The raw hit rate is unbiased and very noisy. A rate shrunk toward the average forecaster is biased and far more accurate. The same holds for a calibration curve: many narrow price buckets give low bias and wild estimates, and a few wide buckets give the opposite. *Research caveat: with few and correlated events, variance is larger than the usual formulas say.*

> [!tip] Explain it back (about 30 seconds)
> "When I fit a model on one sample and use it on new data, its squared error has three parts. Bias is the error of the average fit: imagine many training samples, fit the model on each, and average the fits. If that average is off, the model is too rigid. Variance is how much the single fits differ from sample to sample: the model is chasing noise. The third part is noise that nothing can predict. A more flexible model has less bias and more variance. So the error on new data is U-shaped in flexibility, and the best model is in the middle. The training error cannot show this, because it always falls with flexibility. So I choose the flexibility on held-out data. More data, penalties and averaging all cut variance. In finance the signal is tiny and data are short, so variance dominates, and I prefer simple, shrunk and averaged models."

## Definition and Key Results

**Setup.** The outcome is $y = f(x) + \varepsilon$. You fit a model $\hat f$ on a random training sample. You then predict a new outcome $y_0$ at a point $x_0$.

**1. The decomposition.**
$$E\left[\left(y_0 - \hat f(x_0)\right)^2\right] = \underbrace{\left(E[\hat f(x_0)] - f(x_0)\right)^2}_{\text{bias}^2} + \underbrace{\text{Var}\left(\hat f(x_0)\right)}_{\text{variance}} + \underbrace{\sigma^2}_{\text{noise}}$$
- **$f(x_0)$:** the true relation at the point $x_0$.
- **$\hat f(x_0)$:** the model's prediction there. It is random, because the training sample is random.
- **$E[\hat f(x_0)]$:** the average prediction over all possible training samples.
- **$\text{Var}(\hat f(x_0))$:** how much the prediction changes from sample to sample.
- **$\sigma^2$:** the variance of the noise $\varepsilon$.
- **$E[\cdot]$ on the left:** the average over training samples and over the new noise.

In words: the expected squared error has three parts. They are the squared miss of the average fit, the spread of the fit, and noise that nobody can remove.

**2. The same split for any estimate of a fixed number.**
$$\text{MSE}(\hat\theta) = \left(E[\hat\theta] - \theta\right)^2 + \text{Var}(\hat\theta)$$
- **$\theta$:** the true number, such as a mean or a slope.
- **$\hat\theta$:** your estimate from a sample.

In words: an estimate's mean squared error is its bias squared plus its variance. See [[Bias, Variance and MSE of Estimators]].

**3. The cost of a parameter in OLS.** For a regression with $p$ coefficients and $n$ observations, averaged over the training points:
$$\text{average variance of the fit} = \frac{\sigma^2\, p}{n}$$
- **$p$:** the number of fitted coefficients.
- **$n$:** the number of observations.
- **$\sigma^2$:** the noise variance.

In words: each extra coefficient adds $\sigma^2/n$ of variance to the predictions, useful or not.

At the extremes: with $p = n$ the fit passes through every point, and the variance equals the full noise variance.

**4. Training error is too optimistic.** For the same OLS model, when it has no bias:
$$E[\text{training error}] = \sigma^2\left(1 - \frac{p}{n}\right) \qquad\qquad E[\text{error on new outcomes at the same points}] = \sigma^2\left(1 + \frac{p}{n}\right)$$
- **Training error:** the average squared residual on the sample that was used for the fit.
- **The gap:** $2\sigma^2 p/n$, called the **optimism**.

In words: the training error is below the noise level by the same amount that the true error is above it.

**5. R-squared on new data, rule of thumb.**
$$R^2_{\text{new}} \approx R^2_{\text{true}} - \frac{p}{n}$$
- **$R^2_{\text{true}}$:** the share of variance that the true relation explains.
- **$p/n$:** predictors per observation.

In words: estimation noise costs about $p/n$ of R-squared. A model helps only if the true R-squared is larger than that.

This is an approximation for small $R^2$ and small $p/n$, with no penalty and stable data.

**6. Averaging models.** Average $B$ models that each have variance $s^2$ and pairwise correlation $\rho$:
$$\text{Var}(\text{average}) = \rho\, s^2 + \frac{1 - \rho}{B}\, s^2$$
- **$B$:** the number of models.
- **$s^2$:** the variance of one model's prediction.
- **$\rho$:** the correlation between the predictions of two models.

In words: averaging removes the part of the variance that the models do not share.

At the extremes: with $\rho = 0$ the variance falls like $1/B$. With $\rho = 1$ averaging does nothing. The bias of the average is the bias of one model. See [[Random Forests and Bagging]] and [[Ensembling and Stacking]].

**7. A biased estimate can win: shrinking a mean.** Estimate a mean $\theta$ by $c \bar x$, a fraction $c$ of the sample average.
$$\text{MSE}(c) = c^2 \frac{\sigma^2}{n} + (1 - c)^2 \theta^2 \qquad\qquad c^* = \frac{\theta^2}{\theta^2 + \sigma^2/n}$$
- **$\bar x$:** the sample average of $n$ observations with variance $\sigma^2$.
- **$c$:** the shrink factor. $c = 1$ is the plain average.
- **$c^2\sigma^2/n$:** the variance of the shrunk estimate.
- **$(1-c)^2\theta^2$:** its bias squared.
- **$c^*$:** the factor with the lowest MSE.

In words: shrinking cuts the variance by $c^2$ and adds a bias of $(1 - c)\theta$. The best factor is the signal's share of "signal plus noise".

Because $c^*$ is always below 1, some shrinkage always beats the plain average. The weaker the signal against the noise, the more you shrink.

**8. k-nearest neighbours.**
$$\text{Var}\left(\hat f(x_0)\right) = \frac{\sigma^2}{k}$$
- **$k$:** the number of neighbours that are averaged.

In words: averaging more neighbours cuts the variance. The price is bias, because far neighbours have a different true value. See [[k-Nearest Neighbors]].

> [!note]- Advanced: limits of the picture
> - **Only for squared error.** The clean sum holds for squared error. For yes/no classification, bias and variance interact in a more complicated way.
> - **Not a law of nature.** The trade describes one model family as its flexibility changes. Better predictors, more data or a better model family can lower both parts.
> - **Flexibility is not the parameter count.** A model with a million parameters and a strong penalty can have low variance. What counts is the *effective* number of parameters, such as $\sum_j d_j^2/(d_j^2 + \lambda)$ for ridge.
> - **Double descent.** For very flexible models, the test error can fall again after the point where the model fits the training data exactly. Among all exact fits, the fitting method picks a smooth one, which acts like a hidden penalty. This extends the classical picture, and the three-part split still holds.
> - **Changing truth.** The decomposition assumes that training and test data come from the same source. In markets the relation $f$ itself changes. That adds an error that more data from the far past cannot remove, and can increase.
> - **Selection adds variance.** If you try 100 models and keep the best on a validation set, the choice itself is noisy. That is the link to [[Data Snooping and Backtest Overfitting]].

## Derivation

**Why the error splits into three parts.** Write the miss as three pieces. The first is the new noise. The second is the gap between the truth and the average fit. The third is the gap between the average fit and this sample's fit. Square the sum and take the average. The three squared pieces are noise, bias squared and variance. Every cross term is zero. The new noise is unrelated to the fit, and the last piece has an average of zero by definition.

**Why each OLS coefficient costs $\sigma^2/n$.** OLS can match $p$ independent directions of the noise in the sample. Each matched direction puts its noise into the fit. With $n$ observations, a share $p/n$ of the noise ends up in the fitted values.

**Why averaging helps.** Independent errors partly cancel in an average. Shared errors do not. So only the part that the models do not share shrinks.

> [!note]- Full derivation (the decomposition, the OLS results, the averaging formula, the best shrink factor)
> **The decomposition.** Let $\bar f = E[\hat f(x_0)]$, and write $f$ and $\hat f$ for the values at $x_0$. Then
> $$y_0 - \hat f = \varepsilon_0 + (f - \bar f) + (\bar f - \hat f).$$
> Square and take expectations. The squares give $\sigma^2$, $(f - \bar f)^2$ and $E[(\hat f - \bar f)^2] = \text{Var}(\hat f)$. The cross terms vanish:
> - $E[\varepsilon_0 (f - \bar f)] = 0$, because $\varepsilon_0$ has mean zero and $f - \bar f$ is a fixed number.
> - $E[\varepsilon_0 (\bar f - \hat f)] = 0$, because the new noise is independent of the training sample.
> - $E[(f - \bar f)(\bar f - \hat f)] = (f - \bar f)\,E[\bar f - \hat f] = 0$, by the definition of $\bar f$.
>
> **OLS variance.** The fitted values are $\hat y = H y$ with $H = X(X^\top X)^{-1}X^\top$. Their covariance matrix is $\sigma^2 H H^\top = \sigma^2 H$, because $H$ is a symmetric projection. The average variance is $\sigma^2\,\text{tr}(H)/n = \sigma^2 p/n$, because the trace of a projection is its rank.
>
> **Training error and optimism.** The residuals are $(I - H)y = (I - H)\varepsilon$ when the model has no bias. So $E[\text{RSS}] = \sigma^2\,\text{tr}(I - H) = \sigma^2 (n - p)$, and the average is $\sigma^2(1 - p/n)$. For new outcomes at the same points, the error is the new noise $\sigma^2$ plus the variance of the fit $\sigma^2 p/n$.
>
> **R-squared on new data.** With $\sigma^2 = (1 - R^2_{\text{true}})\,\text{Var}(y)$, the error on new data is about $(1 - R^2_{\text{true}})(1 + p/n)\,\text{Var}(y)$. So $R^2_{\text{new}} \approx 1 - (1 - R^2_{\text{true}})(1 + p/n) \approx R^2_{\text{true}} - p/n$ when both are small.
>
> **Averaging.** For $B$ variables with variance $s^2$ and pairwise covariance $\rho s^2$: the variance of the sum is $B s^2 + B(B - 1)\rho s^2$. Divide by $B^2$: $\frac{s^2}{B} + \frac{B - 1}{B}\rho s^2 = \rho s^2 + \frac{1 - \rho}{B}s^2$.
>
> **Best shrink factor.** $\text{MSE}(c) = c^2\sigma^2/n + (1 - c)^2\theta^2$. The derivative is $2c\sigma^2/n - 2(1 - c)\theta^2$. Setting it to zero gives $c^* = \theta^2/(\theta^2 + \sigma^2/n)$. At $c = 1$ the derivative is $2\sigma^2/n > 0$, so a small move below 1 always lowers the MSE.

## Worked Example

**Part 1: the three forecasters, with the formula.** The truth is 10.

| Forecaster | Average | Bias | Bias² | Variance | MSE |
|---|---|---|---|---|---|
| A | 8.0 | −2.0 | 4.00 | 0.00 | 4.00 |
| B | 10.0 | 0.0 | 0.00 | 12.50 | 12.50 |
| C | 9.5 | −0.5 | 0.25 | 1.25 | 1.50 |

**Part 2: what a parameter costs.** The noise variance is 1. You have 500 observations.
- 5 coefficients: the average variance of the fit is $5/500 = 0.01$.
- 50 coefficients: $50/500 = 0.10$.
- The training error with 50 coefficients is about $1 - 0.10 = 0.90$. The error on new outcomes is about $1 + 0.10 = 1.10$. The model looks 10% better than the noise and is 10% worse.

**Part 3: R-squared in return prediction.** The true R-squared is 1%, and you have 2,000 days.
- 10 predictors: $1\% - 10/2{,}000 = 1\% - 0.5\% = +0.5\%$.
- 40 predictors: $1\% - 2\% = -1\%$.
- To break even with 40 predictors you need $n = 40 / 0.01 = 4{,}000$ days. That is 16 years.

**Part 4: shrinking an alpha estimate.** A strategy's true monthly alpha is 0.5%. Its monthly volatility is 5%. You have 24 months.
- Variance of the plain average: $\sigma^2/n = 25/24 = 1.04$. Its MSE is 1.04 (in percent squared).
- Best shrink factor: $c^* = 0.25/(0.25 + 1.04) = 0.19$.
- MSE at $c^*$: $0.19^2 \times 1.04 + 0.81^2 \times 0.25 = 0.04 + 0.16 = 0.20$.

Keeping only 19% of the measured alpha cuts the error by about 80%. Two years of returns say very little about a 0.5% alpha.

**Part 5: averaging.** Ten models each have a prediction variance of 1.
- Correlation 0: the average has variance $1/10 = 0.10$.
- Correlation 0.5: $0.5 + 0.5/10 = 0.55$.
- Correlation 0.9: $0.9 + 0.1/10 = 0.91$.

Averaging helps only as far as the models differ.

**Part 6: nearest neighbours.** The noise variance is 1. With $k = 1$ the variance of the prediction is 1. With $k = 25$ it is $1/25 = 0.04$. The price is bias, if the 25 neighbours are far away.

## Common Mistakes

The three most common mistakes come first.

- **Judging a model by its training error.** In-sample R-squared, in-sample Sharpe ratio and the fit on the screen all improve with flexibility. They cannot find the best model.
- **"Unbiased" read as "best".** An unbiased estimate with a large variance loses to a slightly biased, stable one. OLS and the plain sample mean are the classic cases.
- **Mixing up variance and noise.** Noise is in the outcome and cannot be reduced. Variance is in your fit and can be reduced, with more data, penalties or averaging.
- **Mixing up this bias with other "biases".** Look-ahead bias, survivorship bias and selection bias are faults in the data. The bias in this note is the error of the average fit.
- **Treating the trade as fixed.** More data moves the best model toward more flexibility. Better predictors lower both parts.
- **Counting parameters only.** A heavily penalised model with many parameters can have less variance than a small unpenalised one.
- **Tuning on the test set.** If you pick the flexibility on the test data, the test error is no longer honest. Keep a final set that you never tune on.
- **Forgetting that the market changes.** A longer history lowers the variance, but old data can describe a different market. That adds bias.

## Python

```python
import numpy as np
from numpy.polynomial import chebyshev as cheb
from sklearn.tree import DecisionTreeRegressor

rng = np.random.default_rng(0)
truth = lambda x: np.sin(1.6 * np.pi * x + 0.5)
noise_sd = 0.4

# 1. Three forecasters guess a number whose true value is 10
for name, guesses in (("A: steady but off", [8, 8, 8, 8]), ("B: right on average", [6, 14, 7, 13]), ("C: in between", [8, 10, 9, 11])):
    g = np.array(guesses, float)
    bias, var, mse = g.mean() - 10, g.var(), np.mean((g - 10) ** 2)
    assert abs(mse - (bias ** 2 + var)) < 1e-12                      # the decomposition holds exactly
    print(f"{name:<20} bias {bias:+.1f}, variance {var:5.2f}, mean squared error {mse:5.2f}")

# 2. Polynomial fits: split the error on new data into bias squared, variance and noise
def experiment(n, degree, samples=2000):
    x = np.linspace(-1, 1, n)
    x0 = np.linspace(-0.95, 0.95, 200)                               # where we test
    preds = np.empty((samples, x0.size)); train = 0.0
    for s in range(samples):
        y = truth(x) + rng.normal(0, noise_sd, n)                    # a fresh training sample
        c = cheb.chebfit(x, y, degree)
        preds[s] = cheb.chebval(x0, c); train += np.mean((y - cheb.chebval(x, c)) ** 2) / samples
    bias2 = np.mean((preds.mean(axis=0) - truth(x0)) ** 2)
    var = np.mean(preds.var(axis=0))
    y0 = truth(x0) + rng.normal(0, noise_sd, (samples, x0.size))     # fresh outcomes at the test points
    return bias2, var, np.mean((y0 - preds) ** 2), train

print("\n20 training points (noise variance 0.160)")
print("degree   bias^2  variance   sum+noise   measured error   training error")
for degree in (1, 3, 6, 9, 13):
    b, v, test, train = experiment(20, degree)
    print(f"{degree:>4}    {b:6.3f}   {v:6.3f}     {b + v + noise_sd ** 2:6.3f}        {test:6.3f}          {train:6.3f}")

# 3. More data lowers the variance, not the bias
for n in (20, 200):
    b, v, _, _ = experiment(n, 13, samples=500)
    print(f"degree 13 with {n:>3} points: bias^2 {b:.3f}, variance {v:.3f}")

# 4. Averaging lowers the variance: one deep tree against the average of 50 trees
def tree_predictions(n_trees, samples=300):
    x0 = np.linspace(-0.9, 0.9, 50).reshape(-1, 1)
    preds = np.empty((samples, 50))
    for s in range(samples):
        x = rng.uniform(-1, 1, (200, 1)); y = truth(x[:, 0]) + rng.normal(0, noise_sd, 200)
        fits = []
        for _ in range(n_trees):
            i = rng.integers(0, 200, 200) if n_trees > 1 else np.arange(200)     # resample the data for each tree
            fits.append(DecisionTreeRegressor().fit(x[i], y[i]).predict(x0))
        preds[s] = np.mean(fits, axis=0)
    return np.mean((preds.mean(0) - truth(x0[:, 0])) ** 2), np.mean(preds.var(0))
for n_trees in (1, 50):
    b, v = tree_predictions(n_trees)
    print(f"{n_trees:>2} deep tree(s): bias^2 {b:.3f}, variance {v:.3f}")
```

Expected output:
```
A: steady but off    bias -2.0, variance  0.00, mean squared error  4.00
B: right on average  bias +0.0, variance 12.50, mean squared error 12.50
C: in between        bias -0.5, variance  1.25, mean squared error  1.50

20 training points (noise variance 0.160)
degree   bias^2  variance   sum+noise   measured error   training error
   1     0.496    0.014      0.670         0.669           0.621
   3     0.200    0.026      0.386         0.386           0.344
   6     0.006    0.045      0.211         0.210           0.109
   9     0.000    0.073      0.233         0.233           0.079
  13     0.000    0.148      0.309         0.308           0.048
degree 13 with  20 points: bias^2 0.000, variance 0.147
degree 13 with 200 points: bias^2 0.000, variance 0.010
 1 deep tree(s): bias^2 0.001, variance 0.162
50 deep tree(s): bias^2 0.000, variance 0.077
```
What it shows:
- **Part 1.** For each forecaster, bias squared plus variance equals the mean squared error (the assert passes).
- **Part 2.** Bias squared falls with the degree and variance rises. Their sum plus the noise matches the measured error on new data. The training error keeps falling, to 0.05 at degree 13, far below the noise of 0.16.
- **Part 3.** Ten times more data cuts the variance of the degree-13 fit by a factor of about 15. The bias stays near zero.
- **Part 4.** One deep tree has a variance equal to the noise, 0.16. The average of 50 trees on resampled data has about half of that. The bias does not change.

## Why a Quant Cares

- **It is the reason for regularisation.** Ridge, lasso, shrinkage of covariance matrices and Bayesian priors all trade a little bias for less variance ([[Ridge Regression]], [[Covariance Estimation and Shrinkage]]).
- **It explains why backtests disappoint.** The in-sample result includes the optimism. The more you tuned, the larger it is ([[Data Snooping and Backtest Overfitting]]).
- **It sets model size.** With a true R-squared near 1%, the $p/n$ rule limits how many free parameters a return model can carry.
- **It explains ensembles.** Averaging signals, models or forecasters cuts variance. It works best when they are not highly correlated ([[Signal Combination and Alpha Blending]], [[Forecast Aggregation and Extremizing]]).
- **It is behind every window length.** Volatility, beta and correlation estimates all trade speed against stability ([[Volatility Targeting]]).
- **It governs portfolio optimisation.** The optimiser's inputs have variance, and the optimiser magnifies it ([[Mean-Variance Optimization]]).
- **Interviews.** Expect "explain the tradeoff" and the decomposition. Expect the effect of more data, bagging and boosting. Expect a diagnosis of "good in sample, bad out of sample".

## Interview Questions

> [!question]- Explain the bias-variance tradeoff from the basics.
> I fit a model on one sample and care about its error on new data. For squared error, that error has three parts. Bias is the error of the average fit over many possible training samples. It is high when the model is too rigid for the truth. Variance is how much the fit changes between samples. It is high when the model is flexible enough to follow noise. The third part is noise that no model can predict. More flexibility lowers the bias and raises the variance. So the error on new data is U-shaped, and the best model sits between underfitting and overfitting.

> [!question]- Derive the decomposition of the expected squared error.
> Let $y_0 = f + \varepsilon_0$ and let $\bar f = E[\hat f]$. Then $y_0 - \hat f = \varepsilon_0 + (f - \bar f) + (\bar f - \hat f)$. I square and take expectations. The squared terms give $\sigma^2$, the bias squared $(f - \bar f)^2$, and the variance $E[(\hat f - \bar f)^2]$. The cross terms are zero. The new noise has mean zero and is independent of the training sample. And $E[\bar f - \hat f] = 0$ by the definition of $\bar f$. So the expected squared error is $\sigma^2 + \text{bias}^2 + \text{variance}$.

> [!question]- How does each of these change bias and variance: more data, more predictors, a stronger ridge penalty, bagging, boosting?
> - **More data:** the variance falls. The bias of a given model does not change.
> - **More predictors:** the bias falls or stays the same. The variance rises by about $\sigma^2/n$ per coefficient.
> - **A stronger ridge penalty:** the bias rises and the variance falls.
> - **Bagging:** the variance falls, because many fits are averaged. The bias stays about the same.
> - **Boosting:** each round fits what is left over, so the bias falls. With too many rounds the variance rises. Shrinkage and early stopping control it.

> [!question]- For k-nearest neighbours and for a decision tree, which settings give high bias and which give high variance?
> For k-nearest neighbours, a small $k$ gives low bias and high variance. With $k = 1$ the prediction copies one noisy neighbour, and its variance is the full noise variance. A large $k$ averages many points, so the variance is $\sigma^2/k$. But far neighbours pull the prediction away from the local truth, which is bias. For a tree, depth is the knob. A deep tree has small leaves, low bias and high variance. A shallow tree has large leaves, high bias and low variance.

> [!question]- How can a biased estimator beat an unbiased one? Give an example.
> The mean squared error is bias squared plus variance. If a small bias buys a large cut in variance, the total falls. Take the estimate $c\bar x$ of a mean $\theta$. Its MSE is $c^2\sigma^2/n + (1 - c)^2\theta^2$. The best $c$ is $\theta^2/(\theta^2 + \sigma^2/n)$, which is below 1. So the plain average, with $c = 1$, is never the best choice. Ridge regression and shrinkage of covariance matrices use the same idea. The gain is largest when the signal is weak against the noise.

> [!question]- Your return model has an R-squared of 5% in sample and −1% out of sample. What is going on, and what do you do?
> That is overfitting: the variance is too large for the amount of signal. With noise this strong, a regression loses about $p/n$ of R-squared out of sample. The in-sample number also contains the same amount as a bonus. First I rule out data faults, such as look-ahead in the predictors or a leak in the validation split. Then I cut variance. I use fewer predictors, a ridge penalty chosen by time-aware cross-validation, and more data through pooling across stocks. I also average simple models. I expect the honest R-squared to be far below 5%, and I check that it is stable across periods.

> [!question]- You estimate volatility with a rolling window. What breaks if the window is very short? What breaks if it is very long?
> A short window has high variance. With 20 daily returns, the standard error of a volatility estimate is about $1/\sqrt{40}$, or 16% of its value. Position sizes built on it jump around and create turnover. A long window has low variance, about 4.5% for 250 days. But it has bias when volatility changes, because most of the window comes from the old regime. The estimate reacts late to a crisis and stays high long after it. A common middle way is exponential weights, with the half-life chosen out of sample.

> [!question]- Does a model with more parameters always have more variance?
> No. Variance depends on how freely the model can follow the data, not on the count of parameters. A ridge model with a thousand coefficients and a strong penalty can have fewer effective parameters than OLS with twenty. Averaging also lowers variance while the number of parameters grows, as in a random forest. Very large models can even show double descent. Past the point of exact fit, the test error can fall again, because the fitting method prefers smooth solutions. So I look at effective flexibility and at held-out error, not at the parameter count.

## Flashcards
#flashcards/machine-learning

Decomposition of expected squared prediction error::Bias² + variance + noise ($\sigma^2$).

What is the bias of a model?::The gap between the average fit (over many training samples) and the truth. High when the model is too rigid.

What is the variance of a model?::How much the fit changes from one training sample to the next. High when the model is flexible enough to follow noise.

What happens to bias and variance as a model becomes more flexible?::Bias falls and variance rises, so the error on new data is U-shaped.

Why can the training error not find the best model?::It always falls as flexibility grows, and it is most optimistic for the most overfitted model.

OLS: average variance of the fitted values::$\sigma^2 p/n$. Each coefficient costs $\sigma^2/n$.

Rule of thumb for R-squared on new data::$R^2_{\text{new}} \approx R^2_{\text{true}} - p/n$.

How does more training data change bias and variance?::Variance falls. The bias of a given model stays the same, so the best model becomes more flexible.

Variance of an average of $B$ models with correlation $\rho$::$\rho s^2 + (1-\rho)s^2/B$. Averaging removes only the part that the models do not share.

Bagging against boosting, in bias-variance terms::Bagging averages many high-variance models, so it cuts variance. Boosting adds models that fit the remaining error, so it cuts bias.

Best shrink factor for a sample mean::$c^* = \theta^2/(\theta^2 + \sigma^2/n)$: the signal's share of signal plus noise. It is always below 1.

What is the difference between noise and variance?::Noise is the unpredictable part of the outcome and cannot be reduced. Variance is the instability of the fit and can be reduced with data, penalties or averaging.

Short against long estimation window::Short: low bias when things change, high variance. Long: low variance, biased toward the old regime.

## Related
- [[Bias, Variance and MSE of Estimators]]: the same split for estimates of single numbers.
- [[Overfitting and Generalization]]: the high-variance side in detail.
- [[Train, Validation and Test Splits]] and [[Cross-Validation]]: how to find the bottom of the U.
- [[Ridge Regression]] and [[Lasso and Elastic Net]]: penalties that trade bias for variance.
- [[Random Forests and Bagging]] and [[Gradient Boosting]]: averaging against variance, boosting against bias.
- [[Ensembling and Stacking]]: combining different models.
- [[k-Nearest Neighbors]] and [[Decision Trees]]: methods with a clear flexibility knob.
- [[Shrinkage and the James-Stein Estimator]]: why a biased estimate can win.
- [[Low Signal-to-Noise Learning]]: why variance dominates in return prediction.
- [[Data Snooping and Backtest Overfitting]]: the variance that comes from choosing among many models.
- [[Regime Changes and Non-Stationarity]]: when old data add bias.
- [[OLS Regression]]: the unbiased benchmark.

## Sources
- [[The Elements of Statistical Learning]]: Chapter 7 covers the decomposition, optimism of the training error and effective degrees of freedom.
- [[An Introduction to Statistical Learning (Python Edition)]]: Chapter 2 introduces the tradeoff with pictures.
- [[Advances in Financial Machine Learning]]: bias, variance and noise as the reason for ensemble methods in finance.
- S. Geman, E. Bienenstock and R. Doursat, "Neural Networks and the Bias/Variance Dilemma", *Neural Computation* (1992).
- M. Belkin, D. Hsu, S. Ma and S. Mandal, "Reconciling Modern Machine-Learning Practice and the Classical Bias-Variance Trade-Off", *Proceedings of the National Academy of Sciences* (2019): double descent.

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
