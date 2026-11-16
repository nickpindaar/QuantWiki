---
type: topic
subject: machine-learning
phase: 3
order: 4
sprint: 5
sprint_order: 58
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
prerequisites: ["[[Bias-Variance Tradeoff]]", "[[Overfitting and Generalization]]", "[[Train, Validation and Test Splits]]"]
aliases: ["k-Fold Cross-Validation", "K-Fold", "CV", "LOOCV", "Leave-One-Out Cross-Validation", "Nested Cross-Validation"]
---
# Cross-Validation

> [!summary] TL;DR
> **Cross-validation** estimates how well a model predicts data that it has not seen. You cut the data into $K$ parts. You fit the model on $K - 1$ parts and measure the error on the part left out. You do this $K$ times, so that every part is left out once, and you average the errors. You use the result to choose settings, such as a penalty strength, and to compare models. It works only if the left-out part is truly unseen. Two things break that: steps done on all the data before the split, and data that are linked across the split. Financial data are linked in time, so shuffled folds give results that are far too good. Use blocks of time with a gap.

## Intuition

**The big idea.** A model always looks good on the data it was fitted on. To know how good it really is, you must test it on data it has not seen. But data are scarce, and you do not want to lock a large part away. Cross-validation solves this. It lets every observation take a turn as "unseen" data, while the model is fitted on the rest.

**Why it matters.** Almost every model has settings that you must choose: a penalty, a tree depth, a window length. The training error always prefers the most flexible setting. Cross-validation is the standard way to choose honestly. In finance it is also the place where most false discoveries are made, because the "unseen" data are often not unseen.

**A real-life analogy.** You prepare for an exam with five past papers. If you study all five and then test yourself on one of them, you learn nothing about the real exam. You already know the answers. So you hold one paper back, study the other four, and then sit the fifth. Next you rotate: hold back a different paper, study again from scratch, sit that one. After five rounds you have five honest scores. Their average is a fair guess of your exam mark. The rule that makes it fair: never look at the paper that you hold back.

## Simple Example

You have 300 days of data and two candidate models, A and B. Model B is more flexible. You cut the data into 3 blocks of 100 days.

On the full data, the fitting errors are 0.95 for A and 0.60 for B. Model B looks much better. Now test both on days they did not see.

| Round | Fit on blocks | Test on block | Error of A | Error of B |
|---|---|---|---|---|
| 1 | 2 and 3 | 1 | 1.10 | 1.30 |
| 2 | 1 and 3 | 2 | 0.90 | 0.80 |
| 3 | 1 and 2 | 3 | 1.00 | 1.20 |

**Average the three test errors.**
- Model A: $(1.10 + 0.90 + 1.00) / 3 = 1.00$.
- Model B: $(1.30 + 0.80 + 1.20) / 3 = 1.10$.

Model A wins on unseen data, 1.00 against 1.10. The fitting error said the opposite.

Look at round 2 alone. There B wins, 0.80 against 0.90. A single split can point the wrong way. Three rounds give a steadier answer than one.

After you choose model A, you fit it one last time on all 300 days. That final model is the one you use.

## Building Blocks

Five simple ideas are enough.

**1. Training error and error on new data.** A model is fitted on a sample, the **training data**. Its error there is too low, because the model has adapted to that sample. What counts is the error on new data. Example: fitting error 0.60, error on new data 1.10. See [[Overfitting and Generalization]].

**2. A setting that you choose.** Many models have a number that is not fitted from the data but chosen by you. It is called a **hyperparameter**. Example: the penalty $\lambda$ in ridge regression, or the degree of a polynomial. See [[Hyperparameter Tuning]].

**3. A validation set.** Data that you keep out of the fit, to measure the error honestly. Example: fit on 200 days, measure on the other 100. See [[Train, Validation and Test Splits]].

**4. An average and its noise.** An average of a few numbers is itself uncertain. Its **standard error** is the spread of the numbers divided by the square root of how many there are. Example: three errors with a spread of 0.1 give a standard error of about $0.1/\sqrt{3} = 0.06$.

**5. Leakage.** **Leakage** means that information from the validation data reaches the fit. The measured error is then too low. Example: you studied the exam paper that you were going to test yourself on.

## How It Works

### One split is noisy and wasteful
The simplest honest test is a single split: fit on 80% and test on 20%. It has two problems.
- **It is noisy.** The result depends on which 20% you happened to hold back.
- **It wastes data.** The model never learns from the held-back 20%, and the test uses only that 20%.

### K-fold: every observation gets a turn
**K-fold cross-validation** fixes both problems.
1. Cut the data into $K$ parts of equal size. Each part is a **fold**.
2. Hold fold 1 back. Fit the model on the other $K - 1$ folds. Measure the error on fold 1.
3. Repeat for folds 2, 3, …, $K$. Each time the model is fitted from scratch.
4. Average the $K$ errors. This average is the **cross-validation error**.

Every observation is used for testing exactly once and for fitting $K - 1$ times.

![[Attachments/Cross-Validation/fold-layouts.svg]]
*What to notice. Left: in five rounds, the orange validation block moves across the data, so every block is tested once. Right: for data in time order, the model is fitted only on the past. A small gap separates the fit from the test, and the future is never used.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
>
> fig, (a, b) = plt.subplots(1, 2, figsize=(10.6, 3.8))
> K, T = 5, 100
>
> # Left: plain 5-fold. Every block is the validation block once.
> for k in range(K):
>     y = K - 1 - k
>     a.barh(y, T, 0.62, color=BLUE, label="Fit the model here (training)" if k == 0 else None)
>     a.barh(y, T / K, 0.62, left=k * T / K, color=ORANGE, label="Measure the error here (validation)" if k == 0 else None)
> a.set_yticks(range(K)); a.set_yticklabels([f"Round {K - i}" for i in range(K)])
> a.set_xlim(0, T); a.set_xticks([]); a.set_xlabel("The data, cut into 5 blocks")
> a.set_title("5-fold cross-validation"); a.grid(False)
> for side in ("left", "bottom"): a.spines[side].set_visible(False)
>
> # Right: for time series. Train only on the past, and leave a gap before the validation block.
> gap = 4
> for k in range(K):
>     y = K - 1 - k
>     start = 30 + k * 14
>     b.barh(y, T, 0.62, color=GRID)
>     b.barh(y, start - gap, 0.62, color=BLUE)
>     b.barh(y, 14, 0.62, left=start, color=ORANGE)
> b.annotate("gap: data that is\nnot used", xy=(30 - gap / 2, K - 1 - 0.31), xytext=(4, K - 0.15), color=INK, fontsize=10, va="bottom",
>            arrowprops=dict(arrowstyle="-", color=INK2, lw=1, relpos=(0.6, 0)))
> b.text(72, K - 1, "the future: not used", color=INK2, fontsize=10, ha="center", va="center")
> b.set_yticks(range(K)); b.set_yticklabels([f"Round {K - i}" for i in range(K)])
> b.set_xlim(0, T); b.set_ylim(-0.5, K + 0.75); b.set_xticks([]); b.set_xlabel("Time  →")
> b.set_title("Walk-forward, for data in time order"); b.grid(False)
> for side in ("left", "bottom"): b.spines[side].set_visible(False)
> fig.legend(*a.get_legend_handles_labels(), loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.07))
> fig.tight_layout(w_pad=3)
> save(fig, "Cross-Validation", "fold-layouts")
> ```

### How large should K be?
- **A small K (2 or 3).** Each model is fitted on much less data than you really have. So the measured error is too high. It is a pessimistic estimate.
- **A large K (up to the number of observations).** Each model sees almost all the data, so the estimate is nearly unbiased. But you fit the model many times, which is slow. The case of $K = n$ is **leave-one-out** cross-validation (LOOCV).
- **The usual choice is K = 5 or 10.** It is a good balance of bias, noise and computing time.

Move the slider and press the button. Each blue dot is the error on one fold. Watch how far apart the dots are, and how the orange average moves when you reshuffle.

```dataviewjs
// Try it: 40 data points, a straight-line model. Change the number of folds and reshuffle the split.
const dark = document.body.classList.contains("theme-dark");
const C = dark
  ? { fold: "#3987e5", cv: "#d95926", ink: "#f0efec", ink2: "#c3c2b7", grid: "#2c2c2a", surface: "#1a1a19", ring: "rgba(255,255,255,0.10)" }
  : { fold: "#2a78d6", cv: "#eb6834", ink: "#0b0b0b", ink2: "#52514e", grid: "#e1e0d9", surface: "#fcfcfb", ring: "rgba(11,11,11,0.10)" };
const root = dv.container.createDiv();
root.style.cssText = `position:relative;max-width:580px;padding:12px 14px;border-radius:8px;background:${C.surface};` +
  `border:1px solid ${C.ring};color:${C.ink};font:13px system-ui,-apple-system,"Segoe UI",sans-serif`;
const controls = root.createDiv();
controls.style.cssText = `display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;color:${C.ink2}`;
const wrap = controls.createEl("label");
wrap.style.cssText = "display:flex;gap:6px;align-items:center;flex:1 1 240px";
wrap.createSpan({ text: "Number of folds K" });
const kIn = wrap.createEl("input", { type: "range" });
Object.assign(kIn, { min: 0, max: 6, step: 1, value: 2 });
kIn.style.cssText = "flex:1;min-width:60px";
const kOut = wrap.createSpan();
kOut.style.cssText = `min-width:2em;text-align:right;color:${C.ink};font-variant-numeric:tabular-nums`;
const btn = controls.createEl("button", { text: "Reshuffle the split" });
btn.style.cssText = `padding:4px 10px;border-radius:6px;border:1px solid ${C.ring};background:${C.surface};color:${C.ink};cursor:pointer`;
const legend = root.createDiv();
legend.style.cssText = `display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 2px;color:${C.ink2};font-size:12px`;
[[C.fold, "error on one fold", "dot"], [C.cv, "cross-validation error (the average)", "line"], [C.ink, "true error on new data", "line"]].forEach(([color, text, kind]) => {
  const s = legend.createSpan();
  s.innerHTML = `<svg width="20" height="12">` + (kind === "dot" ? `<circle cx="10" cy="6" r="5" fill="${color}"/>`
    : `<line x1="0" y1="6" x2="20" y2="6" stroke="${color}" stroke-width="2"/>`) + `</svg> `;
  s.appendText(text);
});
const NS = "http://www.w3.org/2000/svg", W = 540, H = 240, pad = { l: 34, r: 10, t: 10, b: 26 }, YMAX = 4, N = 40, KS = [2, 4, 5, 8, 10, 20, 40];
const sy = v => pad.t + (H - pad.t - pad.b) * (1 - Math.min(v, YMAX) / YMAX);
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
for (let v = 0; v <= YMAX; v++) {
  mk("line", { x1: pad.l, x2: W - pad.r, y1: sy(v), y2: sy(v), stroke: C.grid, "stroke-width": 1 });
  mk("text", { x: pad.l - 6, y: sy(v) + 4, "text-anchor": "end", fill: C.ink2, "font-size": 11 }).textContent = v;
}
mk("text", { x: (pad.l + W - pad.r) / 2, y: H - 6, "text-anchor": "middle", fill: C.ink2, "font-size": 12 }).textContent = "one dot per fold  ·  vertical: squared error";
const marks = mk("g", {});
const tip = root.createDiv();
tip.style.cssText = `position:absolute;pointer-events:none;display:none;padding:6px 8px;border-radius:6px;background:${C.surface};` +
  `border:1px solid ${C.ring};box-shadow:0 2px 8px rgba(0,0,0,.15);color:${C.ink};font-size:12px;line-height:1.4;white-space:nowrap`;
const readout = root.createDiv();
readout.style.cssText = `margin-top:4px;color:${C.ink2};line-height:1.55`;

const rng = seed => () => { seed = (seed * 1664525 + 1013904223) % 4294967296; return (seed + 0.5) / 4294967296; };
const r0 = rng(2024), gauss = r => Math.sqrt(-2 * Math.log(r())) * Math.cos(2 * Math.PI * r());
const X = Array.from({ length: N }, () => 2 * r0() - 1), Y = X.map(x => 1 + 2 * x + gauss(r0));     // truth: y = 1 + 2x + noise
const fit = idx => {                                   // least-squares line through the points in idx
  const m = idx.length, mx = idx.reduce((a, i) => a + X[i], 0) / m, my = idx.reduce((a, i) => a + Y[i], 0) / m;
  const b = idx.reduce((a, i) => a + (X[i] - mx) * (Y[i] - my), 0) / idx.reduce((a, i) => a + (X[i] - mx) ** 2, 0);
  return [my - b * mx, b];
};
const all = Array.from({ length: N }, (_, i) => i), [a0, b0] = fit(all);
const trueErr = 1 + (a0 - 1) ** 2 + (b0 - 2) ** 2 / 3;   // noise + squared error of the fitted line, averaged over x
function foldErrors(K, seed) {
  const r = rng(seed), order = all.slice();
  for (let i = N - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [order[i], order[j]] = [order[j], order[i]]; }
  const size = N / K, errs = [];
  for (let k = 0; k < K; k++) {
    const test = order.slice(k * size, (k + 1) * size), [a, b] = fit(order.filter((_, i) => i < k * size || i >= (k + 1) * size));
    errs.push(test.reduce((s, i) => s + (Y[i] - a - b * X[i]) ** 2, 0) / size);
  }
  return errs;
}
let shuffle = 1;
function draw() {
  const K = KS[Number(kIn.value)], errs = foldErrors(K, shuffle), cv = errs.reduce((a, v) => a + v, 0) / K;
  kOut.textContent = K;
  marks.replaceChildren();
  const fx = k => pad.l + (W - pad.l - pad.r) * (k + 0.5) / K;
  mk("line", { x1: pad.l, x2: W - pad.r, y1: sy(trueErr), y2: sy(trueErr), stroke: C.ink, "stroke-width": 2 }, marks);
  mk("line", { x1: pad.l, x2: W - pad.r, y1: sy(cv), y2: sy(cv), stroke: C.cv, "stroke-width": 2.5 }, marks);
  errs.forEach((e, k) => {
    mk("circle", { cx: fx(k), cy: sy(e), r: 5, fill: C.fold, stroke: C.surface, "stroke-width": 1.5 }, marks);
    const hit = mk("circle", { cx: fx(k), cy: sy(e), r: 12, fill: "transparent" }, marks);
    hit.addEventListener("mouseenter", () => {
      tip.innerHTML = `<b>Fold ${k + 1} of ${K}</b><br>error ${e.toFixed(2)}${e > YMAX ? " (off the chart)" : ""}<br>tested on ${N / K} points, fitted on ${N - N / K}`;
      const box = svg.getBoundingClientRect(), rbox = root.getBoundingClientRect(), s = box.width / W;
      tip.style.left = `${box.left - rbox.left + Math.min(fx(k), W - 190) * s + 10}px`;
      tip.style.top = `${box.top - rbox.top + sy(e) * s - 12}px`;
      tip.style.display = "block";
    });
    hit.addEventListener("mouseleave", () => { tip.style.display = "none"; });
  });
  const many = Array.from({ length: 200 }, (_, s) => { const e = foldErrors(K, 1000 + s); return e.reduce((a, v) => a + v, 0) / K; }).sort((a, b) => a - b);
  readout.replaceChildren();
  const line = (text, strong) => { const el = readout.createDiv({ text }); if (strong) el.style.cssText = `color:${C.ink};font-weight:600`; };
  line(`Cross-validation error ${cv.toFixed(2)} from ${K} folds. True error on new data ${trueErr.toFixed(2)}.`, true);
  line(`Each round fits the line on ${N - N / K} of the 40 points and tests it on ${N / K}.`);
  line(`The fold errors run from ${Math.min(...errs).toFixed(2)} to ${Math.max(...errs).toFixed(2)}. One fold alone is a poor estimate.`);
  line("The gap to the true error comes mostly from this one sample of 40 points. No reshuffle can remove it.");
  line(K === N ? "Leave-one-out has only one possible split, so reshuffling changes nothing."
    : `Over 200 random splits, the average lands between ${many[10].toFixed(2)} and ${many[189].toFixed(2)} in 90% of cases.`);
}
kIn.addEventListener("input", draw);
btn.addEventListener("click", () => { shuffle += 1; draw(); });
draw();
```

### Two jobs: choosing and judging
Cross-validation does two different jobs.
- **Choosing (model selection).** Compute the cross-validation error for each candidate setting. Take the setting with the lowest error.
- **Judging (model assessment).** Report how well the final model will do on new data.

You cannot do both with the same number. You picked the winner *because* its cross-validation error was the lowest. Part of that is luck. So the winner's error is too optimistic as a forecast.

Two repairs exist.
- **A final test set.** Lock some data away before you start. Use cross-validation on the rest for all choices. Touch the test set once, at the end.
- **Nested cross-validation.** An outer loop holds back a fold for judging. Inside the remaining data, an inner cross-validation makes all the choices.

### The golden rule: the held-back fold must be truly unseen
Cross-validation is honest only if nothing from the validation fold reaches the fit. Two things break this rule.

**Leak 1: steps done on all the data before the split.** Suppose you first pick the 20 features that correlate best with the outcome, using all the data. Then you cross-validate a model on those 20. The choice of features has already seen every outcome, also the ones in the validation folds. The result is far too good. The same holds for scaling, filling in missing values and any other fitted step. *Every step that learns from data must be repeated inside each fold.*

**Leak 2: observations that are linked across the split.** Cross-validation assumes that the folds are independent. If a training observation is nearly a copy of a validation observation, the model has seen the answer. In finance this is the normal case.
- **Overlap in time.** A 20-day forward return on Monday shares 19 days with the one on Tuesday. With shuffled folds, Monday is in the fit and Tuesday is in the test.
- **The same date across stocks.** On one day all stocks share the market's move. If you split a panel by rows, the model learns the day from other stocks.
- **Groups.** Ten contracts on one election resolve together. If they are spread over the folds, the model learns the event.

![[Attachments/Cross-Validation/two-leaks.svg]]
*What to notice: in both experiments there is nothing to predict. Left: with the features chosen before the split, cross-validation reports 96% accuracy on coin flips. With the choice inside each fold it reports 52%. Right: with shuffled folds, a model "explains" 85% of pure noise. With time blocks and a gap, the R-squared is below zero, as it should be.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
> from sklearn.model_selection import KFold, cross_val_score
> from sklearn.linear_model import LogisticRegression
> from sklearn.neighbors import KNeighborsRegressor
> from sklearn.feature_selection import SelectKBest, f_classif
> from sklearn.pipeline import make_pipeline
>
> rng = np.random.default_rng(0)
>
> # Leak 1: 50 coin-flip labels and 5,000 noise features. Pick the 20 "best" features, then cross-validate.
> X = rng.normal(size=(50, 5000)); labels = rng.integers(0, 2, 50)
> top = SelectKBest(f_classif, k=20).fit(X, labels).get_support()               # wrong: this step saw every label
> wrong = 100 * cross_val_score(LogisticRegression(), X[:, top], labels, cv=5).mean()
> right = 100 * cross_val_score(make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression()), X, labels, cv=5).mean()
>
> # Leak 2: a 20-day forward return of pure noise, and a slow-moving feature. Shuffled folds against time blocks.
> t = 2000
> feature = np.cumsum(0.05 + 0.02 * rng.normal(size=t)).reshape(-1, 1)
> daily = rng.normal(size=t + 20)
> target = np.array([daily[i + 1:i + 21].sum() for i in range(t)])
> model = KNeighborsRegressor(10)
> shuffled = cross_val_score(model, feature, target, cv=KFold(5, shuffle=True, random_state=0), scoring="r2").mean()
> blocked = []
> for k in range(5):
>     lo, hi = k * t // 5, (k + 1) * t // 5
>     train = np.r_[0:max(lo - 20, 0), min(hi + 20, t):t]                       # leave a 20-day gap on both sides
>     pred = model.fit(feature[train], target[train]).predict(feature[lo:hi])
>     blocked.append(1 - np.mean((target[lo:hi] - pred) ** 2) / np.var(target[lo:hi]))
> blocked = float(np.mean(blocked))
>
> fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.0))
> a.bar([0, 1], [wrong, right], 0.55, color=[ORANGE, BLUE])
> a.axhline(50, color=INK2, lw=1.5); a.text(0.5, 52.5, "truth: 50%", color=INK, fontsize=10, ha="center")
> for x, v in zip([0, 1], [wrong, right]):
>     a.text(x, v - 7, f"{v:.0f}%", ha="center", color="white", fontweight="bold", fontsize=11)
> a.set_xticks([0, 1]); a.set_xticklabels(["Features chosen\nBEFORE the split (leak)", "Features chosen\ninside each fold"])
> a.set_ylabel("Cross-validated accuracy"); a.set_ylim(0, 108); a.set_xlim(-0.5, 1.5); a.grid(axis="x", visible=False)
> a.set_title("Leak 1: the labels are coin flips")
>
> b.bar([0, 1], [shuffled, max(blocked, -0.5)], 0.55, color=[ORANGE, BLUE])
> b.axhline(0, color=INK2, lw=1.5); b.text(1.0, 0.04, "truth: 0 at best", color=INK, fontsize=10, ha="center")
> b.text(0, shuffled - 0.09, f"{shuffled:+.2f}", ha="center", color="white", fontweight="bold", fontsize=11)
> b.text(1, -0.43, f"{blocked:+.2f}\n(off the chart)" if blocked < -0.5 else f"{blocked:+.2f}", ha="center", va="center", color="white", fontweight="bold", fontsize=10)
> b.set_xticks([0, 1]); b.set_xticklabels(["Shuffled folds\n(leak)", "Time blocks\nwith a gap"])
> b.set_ylabel("Cross-validated R-squared"); b.set_ylim(-0.5, 1.0); b.set_xlim(-0.5, 1.5); b.grid(axis="x", visible=False)
> b.set_title("Leak 2: the target is pure noise")
> fig.tight_layout(w_pad=3)
> save(fig, "Cross-Validation", "two-leaks")
> ```

### Which scheme for which data?

```mermaid
flowchart TD
    A["How are the observations linked?"] --> B{"Not linked at all<br>(independent)"}
    B -- yes --> C["Plain K-fold, shuffled.<br>Keep class shares equal in each fold<br>if one class is rare (stratified)."]
    B -- no --> D{"Linked in groups?<br>(one event, one patient, one firm)"}
    D -- yes --> E["Group K-fold:<br>a whole group goes into one fold"]
    D -- no --> F{"Linked in time?<br>(overlapping labels, slow features)"}
    F -- yes --> G["Blocks of time with a gap,<br>or walk-forward:<br>fit on the past, test on the future"]
    G --> H["Panel of stocks:<br>split by date, never by row"]
```

For financial time series, two details matter.
- **The gap.** Drop the training observations whose labels overlap the validation block. This is called **purging**. Also drop a short stretch right after the validation block. This is called an **embargo**. See [[Purged and Embargoed Cross-Validation]].
- **The direction.** **Walk-forward** testing fits only on the past and tests on the future, as in real trading. It uses the data less efficiently, but it also tests if the relation is stable over time. See [[Walk-Forward Testing]].

### The result is an estimate, with noise
A cross-validation error is an average of $K$ noisy numbers. Small differences between two models mean little. A rough standard error is the spread of the fold errors divided by $\sqrt{K}$. A common habit is the **one-standard-error rule**: among all settings within one standard error of the best, take the simplest one.

### Two examples
- **Equity.** You tune a model that predicts 5-day returns for 1,000 stocks over 10 years. Split by date into blocks of several months. Remove at least 5 trading days of training data on each side of a validation block. Fit every scaler and every feature choice inside the training part. Keep the last two years as a final test that you look at once.
- **Prediction market.** You have 150 resolved contracts from 12 events. Use group folds by event, so that each round tests on events the model has never seen. You then have 12 groups, not 150 independent points. *Research caveat: the fold errors will differ a lot between events. Report the spread, not only the average.*

> [!tip] Explain it back (about 30 seconds)
> "A model's error on its own training data is too low, so I need data it has not seen. Cross-validation cuts the data into K folds. I fit on K minus one folds, measure the error on the fold I held back, and rotate until every fold was held back once. The average of the K errors estimates the error on new data. I use it to choose settings like a penalty. Five or ten folds are standard. Two things can ruin it. First, any step that learns from data, like scaling or feature selection, must be done inside each fold, or the held-back fold has leaked. Second, the folds must be independent. Financial data are linked in time and across stocks on one day. So I split by blocks of time and leave a gap as long as the label horizon. I never split a panel by rows. Finally, the error of the chosen setting is optimistic, so I keep a final test set that I touch once."

## Definition and Key Results

Notation: there are $n$ observations $(x_i, y_i)$. They are split into $K$ folds. $\hat f^{(-k)}$ is the model fitted with fold $k$ removed. $L$ is a loss, such as the squared error.

**1. The K-fold estimate.**
$$\text{CV}_K = \frac{1}{K} \sum_{k=1}^{K} \; \frac{1}{n_k} \sum_{i \in \text{fold } k} L\left(y_i,\ \hat f^{(-k)}(x_i)\right)$$
- **$K$:** the number of folds.
- **$n_k$:** the number of observations in fold $k$.
- **$\hat f^{(-k)}(x_i)$:** the prediction for observation $i$ from the model that did not see fold $k$.
- **$L(y, \hat y)$:** the loss of predicting $\hat y$ when the outcome is $y$, for example $(y - \hat y)^2$.

In words: predict every observation with a model that never saw it, and average the losses.

**2. How much data each fit sees.**
$$n_{\text{train}} = n \times \frac{K - 1}{K}$$
- **$n_{\text{train}}$:** the number of observations in each fit.

In words: with 5 folds each model is fitted on 80% of the data, and with 10 folds on 90%.

A smaller training set gives a worse model. So the K-fold estimate is a little too high for the model fitted on all the data. The effect is larger for a small $K$.

**3. Choosing a setting.**
$$\hat\lambda = \arg\min_{\lambda} \; \text{CV}_K(\lambda)$$
- **$\lambda$:** a setting of the model, such as a penalty strength.
- **$\text{CV}_K(\lambda)$:** the cross-validation error with that setting.
- **$\hat\lambda$:** the chosen setting.

In words: try each setting, and keep the one with the lowest cross-validation error.

The minimum itself, $\text{CV}_K(\hat\lambda)$, is too low as a forecast of future error, because it is the smallest of several noisy numbers.

**4. The noise of the estimate.**
$$\text{SE} \approx \frac{\text{sd}(e_1, \dots, e_K)}{\sqrt{K}}$$
- **$e_k$:** the average loss on fold $k$.
- **$\text{sd}$:** the standard deviation of the $K$ fold errors.

In words: the spread of the fold errors, divided by the square root of the number of folds, is a rough standard error.

It is only rough, because the folds share training data and so are not independent.

**5. The leave-one-out shortcut for linear regression.**
$$\text{CV}_n = \frac{1}{n} \sum_{i=1}^{n} \left( \frac{y_i - \hat y_i}{1 - h_{ii}} \right)^2$$
- **$\hat y_i$:** the fitted value for observation $i$ from one fit on all the data.
- **$h_{ii}$:** the **leverage** of observation $i$, the $i$-th diagonal entry of $H = X(X^\top X)^{-1}X^\top$. It lies between 0 and 1.

In words: one fit is enough. Divide each ordinary residual by one minus its leverage to get the residual that you would see if that point were left out.

A point with high leverage pulls the fit toward itself. So its ordinary residual is too small, and the correction is large. The same formula works for ridge regression, with the ridge version of $H$.

**6. The size of the gap for time series.**
$$\text{gap} \;\ge\; h$$
- **$h$:** the label horizon, the number of periods that one label looks ahead.
- **gap:** the number of periods removed between the training data and the validation block.

In words: no training label may use returns from inside the validation block.

For a 20-day forward return, remove at least 20 days. If features use long look-back windows, or if the data are strongly autocorrelated, use a larger gap.

> [!note]- Advanced: finer points
> - **What exactly is estimated.** Cross-validation estimates the average error of the fitting *procedure* over training sets of this size. It is a weaker estimate of the error of the one model that you fitted (Bates, Hastie and Tibshirani).
> - **Leave-one-out.** It is nearly unbiased. Its $n$ fitted models are almost the same, so their errors are highly correlated. For unstable methods the estimate can be noisy. It is cheap only where a shortcut exists.
> - **Repeated K-fold.** Repeat the whole procedure with new random splits and average. This removes the noise from the choice of split. It does not remove the noise from the sample itself.
> - **Generalised cross-validation.** Replace each $h_{ii}$ in result 5 by the average leverage $\text{tr}(H)/n$. This is a fast approximation.
> - **Stratified folds.** For a yes/no outcome with a rare class, build the folds so that each has the same share of the rare class.
> - **Selection bias, with numbers.** If you compare many settings, the best cross-validation score is biased down. Cawley and Talbot (2010) show that this can be as large as the differences between methods.
> - **Combinatorial purged cross-validation.** With $N$ time blocks, test on every choice of $k$ blocks. This gives many backtest paths from one history, not only one ([[Purged and Embargoed Cross-Validation]]).
> - **When plain K-fold is fine for time series.** For a pure autoregression with uncorrelated errors, standard K-fold can be valid. Overlapping labels and slow-moving features break that case, and both are usual in return prediction.

## Derivation

**Why the training error is too low and the cross-validation error is not.** A fit adapts to the noise of its own sample. On the same sample that looks like skill. On a held-back fold the noise is different, so the adaptation does not help. The error there has the same expected size as on fresh data, for a model fitted on $n(K-1)/K$ points.

**Why choosing by cross-validation makes the winner look too good.** Each candidate's score is its true error plus noise. The lowest score tends to have a negative noise term. So the minimum of several scores is below the true error of the winner, on average.

**Why the leave-one-out shortcut works.** In a linear fit, leaving out point $i$ changes the prediction at $x_i$ by a known amount. That amount depends only on the residual and the leverage of the point. The algebra gives the factor $1/(1 - h_{ii})$.

> [!note]- Full derivation (the leave-one-out shortcut, the bias of the minimum)
> **Leave-one-out for OLS.** Let $\hat\beta$ be the fit on all data and $\hat\beta_{(-i)}$ the fit without point $i$. Let $A = X^\top X$. Without point $i$, the matrix is $A - x_i x_i^\top$ and the right-hand side is $X^\top y - x_i y_i$. The Sherman-Morrison formula gives
> $$(A - x_i x_i^\top)^{-1} = A^{-1} + \frac{A^{-1} x_i x_i^\top A^{-1}}{1 - h_{ii}}, \qquad h_{ii} = x_i^\top A^{-1} x_i.$$
> Multiply by $X^\top y - x_i y_i$ and collect terms, using $A^{-1}X^\top y = \hat\beta$ and $x_i^\top\hat\beta = \hat y_i$:
> $$\hat\beta_{(-i)} = \hat\beta - \frac{A^{-1} x_i\,(y_i - \hat y_i)}{1 - h_{ii}}.$$
> The left-out prediction is $x_i^\top\hat\beta_{(-i)} = \hat y_i - \dfrac{h_{ii}(y_i - \hat y_i)}{1 - h_{ii}}$. So the left-out residual is
> $$y_i - x_i^\top\hat\beta_{(-i)} = (y_i - \hat y_i)\left(1 + \frac{h_{ii}}{1 - h_{ii}}\right) = \frac{y_i - \hat y_i}{1 - h_{ii}}.$$
>
> **A check with the simplest model.** The model "predict the mean" has $h_{ii} = 1/n$. For the data 2, 4, 6 the mean is 4 and the residuals are $-2, 0, 2$. The shortcut gives $-2/(1 - \tfrac13) = -3$, 0 and 3. Directly: without the point 2, the mean of 4 and 6 is 5, and $2 - 5 = -3$.
>
> **Bias of the minimum.** Let the scores be $S_j = \mu_j + \eta_j$, with true errors $\mu_j$ and noise $\eta_j$ of mean zero. For every $j$, $\min_j S_j \le S_j$. Take expectations: $E[\min_j S_j] \le \mu_j$ for every $j$, so $E[\min_j S_j] \le \min_j \mu_j$. The inequality is strict when the noise can change the ranking.

## Worked Example

**Part 1: three folds, by hand.** From the Simple Example: A has fold errors 1.10, 0.90 and 1.00. B has 1.30, 0.80 and 1.20.
- $\text{CV}(A) = 1.00$ and $\text{CV}(B) = 1.10$.
- Spread of A's fold errors: the deviations from 1.00 are $0.10, -0.10, 0$. The standard deviation is $\sqrt{(0.01 + 0.01 + 0)/2} = 0.10$. The standard error is $0.10/\sqrt{3} = 0.06$.
- Spread of B's: the deviations from 1.10 are $0.20, -0.30, 0.10$. The standard deviation is $\sqrt{(0.04 + 0.09 + 0.01)/2} = 0.26$. The standard error is $0.26/\sqrt{3} = 0.15$.

The difference between A and B is 0.10. That is less than B's standard error. Three folds do not separate these models clearly. You prefer A because it is at least as good and simpler.

**Part 2: the one-standard-error rule.** A ridge penalty is tuned with 5 folds.

| Penalty | CV error | Standard error |
|---|---|---|
| 10 | 1.96 | 0.14 |
| 30 | 1.81 | 0.16 |
| 60 | 1.87 | 0.21 |
| 100 | 1.99 | 0.25 |

The lowest error is 1.81, at a penalty of 30. One standard error above it is $1.81 + 0.16 = 1.97$. The penalties 30 and 60 are within that limit, and 100 is not. The rule takes the simplest model within the limit. For ridge that is the strongest penalty, 60.

**Part 3: how much data per fit.** With 1,000 observations:
- 2 folds: each fit uses 500.
- 5 folds: 800.
- 10 folds: 900.
- Leave-one-out: 999, and you need 1,000 fits.

**Part 4: the gap.** The label is a 5-day forward return. A validation block starts on day 501 and ends on day 600.
- The label of day 498 uses the returns of days 499 to 503. It overlaps the block, so day 498 must go.
- Remove days 496 to 500 from the training data. That is 5 days.
- After the block, the label of day 600 uses days 601 to 605. Remove days 601 to 605 as well, so that no training label shares returns with a validation label.

**Part 5: groups.** You have 150 contracts in 12 events. With 5 shuffled folds, each validation fold holds contracts from almost every event, and the model has seen their siblings. With group folds, each round holds back 2 or 3 whole events. The honest sample size for judging the model is about 12, not 150.

## Common Mistakes

The three most common mistakes come first.

- **Fitting a step on all the data before the split.** Scaling, filling in missing values, selecting features and encoding categories all learn from data. Do them inside each fold, on the training part only.
- **Shuffled folds on linked data.** Time series with overlapping labels, panels split by row, and grouped data all leak. Split by time block with a gap, by date, or by group.
- **Reporting the tuned score as the expected performance.** The best of many cross-validation scores is too good. Use a final test set or nested cross-validation.
- **Reading meaning into small differences.** Fold errors vary a lot. A gap smaller than the standard error is noise.
- **Trying many things and keeping the best.** Every extra model, feature set or split that you compare makes the winner's score more optimistic. Count your trials ([[Data Snooping and Backtest Overfitting]]).
- **Looking at the test set more than once.** After the second look it is a validation set.
- **Forgetting the final fit.** Cross-validation leaves you with $K$ models. Refit on all the data with the chosen setting.
- **Assuming that a good score means a stable relation.** Cross-validation averages over periods. Check the fold errors one by one. A model that works in two blocks of five is fragile.

## Python

```python
import numpy as np
from sklearn.model_selection import KFold, cross_val_score
from sklearn.linear_model import Ridge, LogisticRegression, LinearRegression
from sklearn.neighbors import KNeighborsRegressor
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.pipeline import make_pipeline

rng = np.random.default_rng(0)

# 1. Choose a ridge penalty with 5-fold cross-validation
n, p = 100, 30
beta = rng.normal(0, 0.3, p)
X = rng.normal(size=(n, p)); y = X @ beta + rng.normal(size=n)
folds = KFold(5, shuffle=True, random_state=0)
print("penalty   CV error   +/- one standard error")
table = []
for lam in (0.01, 1, 10, 30, 60, 100, 1000):
    errs = -cross_val_score(Ridge(alpha=lam), X, y, cv=folds, scoring="neg_mean_squared_error")
    table.append((lam, errs.mean(), errs.std(ddof=1) / np.sqrt(5)))
    print(f"{lam:>7}   {table[-1][1]:7.3f}   {table[-1][2]:6.3f}")
best = min(table, key=lambda r: r[1])
one_se = max((r for r in table if r[1] <= best[1] + best[2]), key=lambda r: r[0])
print(f"lowest CV error at penalty {best[0]}; one-standard-error rule picks {one_se[0]}")

# 2. The leave-one-out shortcut for linear regression: one fit gives all n leave-one-out errors
Xs, ys = X[:, :5], y
H = Xs @ np.linalg.inv(Xs.T @ Xs) @ Xs.T
shortcut = np.mean(((ys - H @ ys) / (1 - np.diag(H))) ** 2)
brute = np.mean([(ys[i] - Xs[i] @ np.linalg.lstsq(np.delete(Xs, i, 0), np.delete(ys, i), rcond=None)[0]) ** 2 for i in range(n)])
assert abs(shortcut - brute) < 1e-10
print(f"leave-one-out error: shortcut {shortcut:.4f} = brute force {brute:.4f}")

# 3. A leak: choose the 'best' features on ALL the data, then cross-validate. The labels are pure coin flips.
Xn = rng.normal(size=(50, 5000)); labels = rng.integers(0, 2, 50)
top = SelectKBest(f_classif, k=20).fit(Xn, labels).get_support()             # wrong: this step saw every label
wrong = cross_val_score(LogisticRegression(), Xn[:, top], labels, cv=5).mean()
right = cross_val_score(make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression()), Xn, labels, cv=5).mean()
print(f"accuracy on coin flips: selection outside the folds {wrong:.0%}, selection inside the folds {right:.0%}")

# 4. A leak in time: overlapping labels and a slow-moving feature. There is nothing to predict.
t = 2000
feature = np.cumsum(0.05 + 0.02 * rng.normal(size=t))                         # a slow-moving feature, such as a price level
daily = rng.normal(size=t + 20)
target = np.array([daily[i + 1:i + 21].sum() for i in range(t)])              # 20-day forward return: neighbours overlap
Xf = feature.reshape(-1, 1)
model = KNeighborsRegressor(10)
shuffled = cross_val_score(model, Xf, target, cv=KFold(5, shuffle=True, random_state=0), scoring="r2").mean()
r2 = []
for k in range(5):                                                            # 5 blocks in time, with a 20-day gap on both sides
    lo, hi = k * t // 5, (k + 1) * t // 5
    train = np.r_[0:max(lo - 20, 0), min(hi + 20, t):t]
    pred = model.fit(Xf[train], target[train]).predict(Xf[lo:hi])
    r2.append(1 - np.mean((target[lo:hi] - pred) ** 2) / np.var(target[lo:hi]))
print(f"R-squared on pure noise: shuffled folds {shuffled:+.2f}, time blocks with a gap {np.mean(r2):+.2f}")
```

Expected output:
```
penalty   CV error   +/- one standard error
   0.01     2.457    0.196
      1     2.369    0.185
     10     1.961    0.139
     30     1.809    0.162
     60     1.872    0.213
    100     1.988    0.254
   1000     2.514    0.347
lowest CV error at penalty 30; one-standard-error rule picks 60
leave-one-out error: shortcut 2.8252 = brute force 2.8252
accuracy on coin flips: selection outside the folds 100%, selection inside the folds 40%
R-squared on pure noise: shuffled folds +0.84, time blocks with a gap -1.44
```
What it shows:
- **Part 1.** The cross-validation error is lowest at a penalty of 30. The one-standard-error rule picks 60.
- **Part 2.** The leave-one-out shortcut matches 100 separate fits (the assert passes).
- **Part 3.** With feature selection outside the folds, a model scores 100% on coin flips. With selection inside the folds it scores 40%. That is close to the 50% of pure chance, given only 50 points.
- **Part 4.** With shuffled folds, a model reaches an R-squared of +0.84 on pure noise. With time blocks and a 20-day gap the R-squared is far below zero. The model is worse than predicting the average there, because it must reach across the gap.

## Why a Quant Cares

- **It is how every model setting is chosen.** Penalties, tree depths, look-back windows and feature sets all pass through it ([[Hyperparameter Tuning]]).
- **Leakage is the most common research error.** A leak makes a worthless signal look excellent. Interviewers ask about it for that reason ([[Look-Ahead Bias]]).
- **Financial data break the standard recipe.** Overlapping labels, shared dates and regime changes need purging, embargoes and walk-forward tests ([[Purged and Embargoed Cross-Validation]], [[Walk-Forward Testing]]).
- **A backtest is a form of cross-validation.** Tuning a strategy on its backtest is tuning on the validation set. The more you tune, the less the result means ([[Data Snooping and Backtest Overfitting]], [[Deflated Sharpe Ratio]]).
- **Sample sizes are smaller than they look.** With linked data, the number of independent blocks or events is what counts.
- **Interviews.** Expect "how do you cross-validate a time series?" and "what is wrong with this pipeline?". Expect "how do you choose K?" and "why is the tuned score optimistic?".

## Interview Questions

> [!question]- Explain cross-validation from the basics. Why not use the training error?
> The training error is too low, because the model has adapted to the noise of its own sample. A more flexible model always has a lower training error, so it cannot guide a choice. I need the error on unseen data. K-fold cross-validation cuts the data into K folds. I fit on K minus one folds and measure the error on the fold that I held back. I rotate until each fold was held back once, and I average the K errors. That average estimates the error on new data. It uses every observation for testing and almost all of them for fitting.

> [!question]- How do you choose K?
> It is a trade between bias, noise and cost. With a small K each model is fitted on much less data than I have, so the error estimate is too high. With a large K each fit uses almost all the data, so that bias is small, but I must fit many models. Leave-one-out is the extreme case. It is nearly unbiased, and for unstable models it can be noisy. In practice I use 5 or 10 folds. With time series the choice is driven more by the block length that I need for independence than by a rule for K.

> [!question]- You select the 20 features most correlated with the target on the full data set, then cross-validate a model on them. What is wrong?
> The selection step used the outcomes of all observations, including those in each validation fold. So the validation folds are not unseen. With many candidate features, some correlate with the outcome by chance. Selecting them on the full data bakes that chance into the features, and the cross-validation then confirms it. On pure noise this gives accuracies far above chance. The fix is to put the selection inside the loop. In each round I select the features on the training folds only. The same rule holds for scaling and every other fitted step.

> [!question]- Why does shuffled K-fold fail for a model that predicts 20-day forward returns? What do you use?
> The labels overlap. The 20-day return from Monday shares 19 days with the one from Tuesday. Shuffling puts one in the training set and the other in the validation set. A flexible model can then match the neighbours and copy their labels. Slow-moving features make that easy, because close dates have close feature values. The score is far too good. I split into blocks of time. I remove at least 20 days of training data on each side of a validation block, which is purging and an embargo. For the final judgement I use a walk-forward test, where the model is fitted only on the past.

> [!question]- You have a panel of 1,000 stocks over 2,000 days. Why should you not split it by rows?
> On one day, all stocks share common moves: the market, sectors and style factors. Suppose rows of one date are in both the training and the validation set. Then the model can learn that day's common move from the training rows. That is not available in real trading, where the whole day is in the future. The score is then too good. I split by date, so that all stocks of one day are on the same side. With forward-return labels I also leave a gap between the training dates and the validation dates.

> [!question]- What is nested cross-validation, and when do you need it?
> I need it when I want to both tune a model and report an honest performance from the same data. The inner loop tunes: for each candidate setting it runs a cross-validation and picks the best. The outer loop judges. It holds back a fold and runs the whole inner procedure on the rest. Then it tests the tuned model on the held-back fold. The outer score is honest, because the held-back fold took no part in the tuning. A simpler option is a final test set that I lock away at the start and use once.

> [!question]- Cross-validation says that model B is 0.5% better than model A. Do you switch?
> Not on that number alone. I look at the fold errors of both models and at the standard error of the difference, fold by fold. If B wins in three folds and loses in two, the difference is noise. I also ask how many models I compared before I found B. The best of many candidates always looks better than it is. If the difference is within the noise, I keep the simpler or cheaper model. If B is more complex, it must win by a clear margin and in most folds.

> [!question]- What breaks if you tune a trading strategy's parameters on its backtest and then report that backtest?
> The backtest has become the validation set, and I am reporting the tuned validation score. It is the best of all the versions that I tried, so it contains luck. The more parameters and versions I tried, the larger that share is. The reported Sharpe ratio is too high, and it will fall in live trading. I need a period that the tuning never touched, and a count of the trials, so that I can discount the result. I would also check if the performance is stable across sub-periods and if nearby parameter values work as well.

## Flashcards
#flashcards/machine-learning

What does K-fold cross-validation do?::Cuts the data into $K$ folds. Fits on $K-1$ folds, measures the error on the fold held back, rotates $K$ times and averages the errors.

Why not choose a model by its training error?::The training error always falls as the model gets more flexible. It rewards overfitting.

What are the usual values of K, and why?::5 or 10. A small K gives a pessimistic estimate (less training data per fit). A very large K costs many fits.

What is leave-one-out cross-validation?::$K = n$: each observation is held back once. Nearly unbiased, expensive unless a shortcut exists.

Leave-one-out shortcut for linear regression::$\frac{1}{n}\sum_i \left(\frac{y_i - \hat y_i}{1 - h_{ii}}\right)^2$, from one fit on all the data. $h_{ii}$ is the leverage.

Name the two main sources of leakage in cross-validation.
?
Steps fitted on all the data before the split (scaling, feature selection). Observations linked across the split (overlapping labels in time, the same date across stocks, groups).

Why is the cross-validation score of the chosen setting too optimistic?::It is the minimum of several noisy scores, and the minimum tends to carry favourable noise. Use a final test set or nested cross-validation.

How do you cross-validate financial time series?::Blocks of time, not shuffled rows. Remove a gap at least as long as the label horizon (purging and embargo). Or walk-forward: fit on the past, test on the future.

How do you split a panel of stocks?::By date. All stocks of one day go on the same side of the split.

What is group K-fold, and when do you use it?::Whole groups (one event, one firm) go into one fold. Use it when observations in a group are linked.

What is the one-standard-error rule?::Among all settings whose cross-validation error is within one standard error of the best, take the simplest.

What is nested cross-validation?::An outer loop holds back a fold to judge. An inner cross-validation on the rest does all the tuning. It gives an honest performance estimate.

## Related
- [[Train, Validation and Test Splits]]: the single split that cross-validation improves on.
- [[Bias-Variance Tradeoff]] and [[Overfitting and Generalization]]: why the training error misleads.
- [[Hyperparameter Tuning]]: the main use of cross-validation.
- [[Ridge Regression]] and [[Lasso and Elastic Net]]: penalties chosen by cross-validation.
- [[Purged and Embargoed Cross-Validation]]: the gap for financial labels, in detail.
- [[Walk-Forward Testing]]: fit on the past, test on the future.
- [[Look-Ahead Bias]]: leakage in the data itself.
- [[Data Snooping and Backtest Overfitting]] and [[Deflated Sharpe Ratio]]: the cost of many trials.
- [[Evaluation Metrics]] and [[Loss Functions]]: what you average over the folds.
- [[Bootstrap]]: the other main resampling method.

## Sources
- [[The Elements of Statistical Learning]]: Chapter 7 covers cross-validation, including "the wrong and right way" to do it with feature selection.
- [[An Introduction to Statistical Learning (Python Edition)]]: Chapter 5 introduces the validation set, leave-one-out and K-fold.
- [[Advances in Financial Machine Learning]]: why standard cross-validation fails in finance, with purging and embargoes.
- M. Stone, "Cross-Validatory Choice and Assessment of Statistical Predictions", *Journal of the Royal Statistical Society B* (1974).
- G. Cawley and N. Talbot, "On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation", *Journal of Machine Learning Research* (2010).
- S. Bates, T. Hastie and R. Tibshirani, "Cross-Validation: What Does It Estimate and How Well Does It Do It?" (arXiv, 2021; later in the *Journal of the American Statistical Association*).

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
