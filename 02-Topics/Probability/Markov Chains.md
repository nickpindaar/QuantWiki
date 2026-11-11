---
type: topic
subject: probability
phase: 1
order: 25
sprint: 2
sprint_order: 16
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
prerequisites: ["[[Conditional Probability]]", "[[Law of Total Probability]]", "[[Vectors and Matrix Operations]]", "[[Expectation and Variance]]"]
aliases: ["Markov Chain", "Discrete-Time Markov Chain", "Transition Matrix", "Stationary Distribution"]
---
# Markov Chains

> [!summary] TL;DR
> A Markov chain is a process that hops between a set of **states**. The chance of each next hop depends only on where you are now, not on how you got there. Everything about it sits in one table, the **transition matrix** $P$. Multiplying by $P$ moves a forecast one step ahead, so $P^n$ gives the $n$-step forecast. In the long run a well-behaved chain forgets its start. It settles into fixed time shares, the **stationary distribution** $\pi$ (solve $\pi P = \pi$). Interview puzzles ("expected flips until HH", "who wins from deuce") are solved by **first-step analysis**. You write one equation per state by asking "what can happen on the next step?".

## Intuition

**The big idea.** Many things change step by step with some randomness: a market mood, a tennis game, a run of coin flips. A **Markov chain** is a simple model for them. Its one rule is that the next step depends only on where you are now, not on how you got there.

**Why it matters.** Without this rule, you would need a different probability for every possible history. That is impossible to write down or to estimate. With the rule, one small table describes the whole process. From the table you can forecast ahead, find long-run averages and solve "how long until…" puzzles.

**A real-life analogy.** Think of the board game snakes and ladders. Your next square depends on the square you are on and on the die. It does not matter how you reached your square. A lucky ladder and a slow walk give the same future. The square you are on is all you need to know.

## Simple Example

Each day the market is either Calm or Stressed. Suppose these chances hold:

| Today ↓ / Tomorrow → | Calm | Stressed |
|---|---|---|
| **Calm** | 0.9 | 0.1 |
| **Stressed** | 0.5 | 0.5 |

Read one row at a time. If today is Calm, tomorrow is Calm with chance 0.9 and Stressed with chance 0.1.

**Question:** today is Calm. What is the chance that the market is Stressed in two days?

There are two ways to get there.
- Calm tomorrow, then Stressed: $0.9 \times 0.1 = 0.09$.
- Stressed tomorrow, then still Stressed: $0.1 \times 0.5 = 0.05$.

Add the two ways: $0.09 + 0.05 = 0.14$. So the chance is 14%.

Note what we did not need. We did not ask what the market did last week. Today's state and the table were enough. That is the Markov idea.

## Building Blocks

Four simple ideas are enough. One example runs through the whole note: each day the market is either **Calm** or **Stressed**.

**1. Conditional probability: a probability that depends on what you already know.** $P(A \mid B)$ means "the chance of $A$, given that $B$ happened". The chance of a stressed day tomorrow is not one number. It is one number if today is calm (say 10%) and another if today is stressed (say 50%). See [[Conditional Probability]].

**2. Law of total probability: split into cases, then weight each case by its chance.** Suppose there is an 80% chance today is calm and 20% that it is stressed. Then
$$P(\text{stressed tomorrow}) = 0.8 \times 0.10 + 0.2 \times 0.50 = 0.18.$$
Each term is "chance of the case × chance of the outcome in that case". See [[Law of Total Probability]].

**3. A matrix times a vector does many of these weighted sums at once.** A matrix is a table of numbers. Multiplying a row of weights by a table means: for each column, multiply the weights by that column's entries and add up. The 0.18 above is exactly one such sum. Stack the "calm tomorrow" and "stressed tomorrow" sums side by side and you have a row-times-matrix product. Nothing deeper is needed. See [[Vectors and Matrix Operations]].

**4. Expectation: the long-run average.** If you repeat something many times, the **expected value** is the average result. A fair die averages 3.5. A useful special case: if something succeeds with probability $p$ on each try, you need $1/p$ tries on average. A 10% daily chance of turning stressed means calm spells last $1/0.1 = 10$ days on average. See [[Expectation and Variance]].

**Bonus: eigenvector.** An eigenvector is a vector that a matrix leaves pointing the same way, only rescaled. For this note you need one fact: the long-run time shares of a chain are a vector that the transition table leaves completely unchanged. See [[Eigenvalues and Eigenvectors]].

## How It Works

### The problem: describing something that moves randomly, without drowning in history
Many things evolve step by step with randomness: a market regime, a tennis game, a run of coin flips, an order queue. In principle the next step could depend on the entire past. Then you would need a different probability for every possible history. That is impossible to write down, and even harder to estimate.

The Markov idea is a deal: **pick a description of "now" that is rich enough that the past adds nothing more.** That description is called the **state**. Once you know the state, you can throw the history away.

A board game is the cleanest picture. In snakes and ladders, your next square depends on the square you are on and the die. It does not matter whether you got there by a lucky ladder or a slow walk. The square is the state.

### One table holds everything
For the market example there are two states and four numbers:

| Today ↓ / Tomorrow → | Calm | Stressed |
|---|---|---|
| **Calm** | 0.9 | 0.1 |
| **Stressed** | 0.5 | 0.5 |

Read it by rows. Each row answers "if I am here today, where will I be tomorrow?". Each row must add up to 1, because you have to be somewhere tomorrow. This table is the **transition matrix** $P$.

```mermaid
flowchart LR
    C(("Calm"))
    S(("Stressed"))
    C -- "0.9 stay" --> C
    C -- "0.1" --> S
    S -- "0.5" --> C
    S -- "0.5 stay" --> S
```

Calm days are "sticky" (90% chance of another one). Stressed days are less sticky. A simulated path shows what that looks like:

![[Attachments/Markov Chains/regime-path.svg]]
*What to notice: stress comes in short bursts separated by long calm stretches. Nobody put "clusters" into the model. They come from the table alone. The 0.9 on the diagonal makes calm spells long (10 days on average). The 0.5 makes stressed spells short (2 days on average).*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> P = np.array([[0.9, 0.1],     # from Calm:     stay calm 90%, turn stressed 10%
>               [0.5, 0.5]])    # from Stressed: calm down 50%, stay stressed 50%
> rng = np.random.default_rng(7)
>
> # --- Figure 1: one simulated path, 120 days -------------------------------------------------
> n = 120
> s = np.zeros(n, dtype=int)
> for t in range(1, n):
>     s[t] = rng.choice(2, p=P[s[t - 1]])
> fig, ax = plt.subplots(figsize=(8, 2.3))
> days = np.arange(n)
> ax.bar(days[s == 0], 1, width=1.0, color=BLUE, edgecolor=BLUE, linewidth=0.5, label="Calm day")
> ax.bar(days[s == 1], 1, width=1.0, color=ORANGE, edgecolor=ORANGE, linewidth=0.5, label="Stressed day")
> ax.set_yticks([]); ax.set_xlim(-0.5, n - 0.5); ax.set_ylim(0, 1)
> ax.grid(False); ax.spines["left"].set_visible(False)
> ax.set_xlabel("Day")
> ax.set_title(f"One simulated path: {int((s == 1).sum())} stressed days out of {n}")
> ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.38), ncol=2)
> save(fig, "Markov Chains", "regime-path")
> ```

### Forecasting further ahead: apply the table again
Today is calm. What is the chance of stress in **two** days? Split on what happens tomorrow (building block 2):
- Calm tomorrow (0.9), then stressed the day after (0.1): $0.9 \times 0.1 = 0.09$.
- Stressed tomorrow (0.1), then still stressed (0.5): $0.1 \times 0.5 = 0.05$.

Total: $0.14$. That "multiply along each path, add over paths" recipe is exactly matrix multiplication. So the two-day table is $P \times P = P^2$, and the $n$-day table is $P^n$.

### The chain forgets where it started
Keep forecasting further out and something happens. The answer stops depending on today.

![[Attachments/Markov Chains/forgets-start.svg]]
*Left: the forecast "chance of stress $n$ days ahead" starts at 0 if today is calm and at 1 if today is stressed. But within a week both are at 1/6. Right: a single long path spends 1/6 of its days stressed. The same number is both the long-range forecast and the long-run time share.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> P = np.array([[0.9, 0.1],     # from Calm:     stay calm 90%, turn stressed 10%
>               [0.5, 0.5]])    # from Stressed: calm down 50%, stay stressed 50%
> rng = np.random.default_rng(7)
>
> # --- Figure 2: the chain forgets where it started -------------------------------------------
> fig, (a, b) = plt.subplots(1, 2, figsize=(10, 3.8))
> k = np.arange(0, 11)
> from_calm = [np.linalg.matrix_power(P, i)[0, 1] for i in k]
> from_str = [np.linalg.matrix_power(P, i)[1, 1] for i in k]
> a.axhline(1 / 6, color=MUTED, lw=1.5)
> a.plot(k, from_str, color=ORANGE, label="Start stressed"); dots(a, k, from_str, ORANGE)
> a.plot(k, from_calm, color=BLUE, label="Start calm"); dots(a, k, from_calm, BLUE)
> a.text(10, 1 / 6 + 0.04, "long-run share 1/6", ha="right", color=INK2, fontsize=10)
> a.set_xlabel("Days ahead"); a.set_ylabel("P(stressed on that day)")
> a.set_title("Forecasts from both starts meet"); a.set_ylim(-0.03, 1.05); a.legend()
>
> T = 3000
> s = np.zeros(T, dtype=int)
> u = rng.random(T)
> for t in range(1, T):
>     s[t] = int(u[t] < P[s[t - 1], 1])
> frac = np.cumsum(s) / np.arange(1, T + 1)
> b.axhline(1 / 6, color=MUTED, lw=1.5)
> b.plot(np.arange(1, T + 1), frac, color=BLUE)
> b.text(T * 0.9, 1 / 6 - 0.075, "long-run share 1/6", ha="right", color=INK2, fontsize=10)
> b.set_xscale("log"); b.set_xlabel("Days simulated (log scale)"); b.set_ylabel("Share of days stressed so far")
> b.set_title("One long path spends 1/6 of its time stressed"); b.set_ylim(0, 0.4); b.set_xlim(10, T)
> fig.tight_layout(w_pad=3)
> save(fig, "Markov Chains", "forgets-start")
> ```

That limit is the **stationary distribution** $\pi$. It gives the shares of time the chain spends in each state in the long run. Here $\pi = (5/6,\ 1/6)$.

**Why 1/6? Think of flows.** Imagine a huge crowd of independent copies of the market. A fraction $\pi_C$ is calm and a fraction $\pi_S$ is stressed. Each day some copies move calm → stressed and some move back. The shares stay the same only if the two flows cancel:
$$\underbrace{\pi_C \times 0.1}_{\text{flow into stress}} = \underbrace{\pi_S \times 0.5}_{\text{flow out of stress}}.$$
- **$\pi_C$:** the long-run share of calm days.
- **$\pi_S$:** the long-run share of stressed days.
- **0.1:** the chance that a calm day is followed by a stressed day.
- **0.5:** the chance that a stressed day is followed by a calm day.

In words: the share of copies that enter stress each day equals the share that leave it.

Leaving stress is five times more likely than entering it. So there must be five times more calm copies for the flows to match: $\pi_C = 5\pi_S$. With $\pi_C + \pi_S = 1$ that gives $5/6$ and $1/6$. A bathtub is the same picture. The water level settles where inflow equals outflow.

**How fast does it forget?** In the two-state chain, the gap between the forecast and the long-run share shrinks by the same factor every day: $1 - 0.1 - 0.5 = 0.4$. So after one day 40% of the gap is left. After two days 16% is left, and so on. If the regimes were stickier (say 0.02 and 0.05), the factor would be 0.93. Then today's state would matter for weeks. This factor is the second-largest **eigenvalue** of $P$ (the largest is always 1).

Move the sliders. The two switching probabilities set both *where* the forecasts meet and *how fast*.

```dataviewjs
// Try it: change the two switching probabilities and watch how fast the two forecasts meet, and where.
const dark = document.body.classList.contains("theme-dark");
const C = dark
  ? { calm: "#3987e5", str: "#d95926", ink: "#f0efec", ink2: "#c3c2b7", muted: "#898781",
      grid: "#2c2c2a", surface: "#1a1a19", ring: "rgba(255,255,255,0.10)" }
  : { calm: "#2a78d6", str: "#eb6834", ink: "#0b0b0b", ink2: "#52514e", muted: "#898781",
      grid: "#e1e0d9", surface: "#fcfcfb", ring: "rgba(11,11,11,0.10)" };
const root = dv.container.createDiv();
root.style.cssText = `position:relative;max-width:560px;padding:12px 14px;border-radius:8px;background:${C.surface};` +
  `border:1px solid ${C.ring};color:${C.ink};font:13px system-ui,-apple-system,"Segoe UI",sans-serif`;

const controls = root.createDiv();
controls.style.cssText = "display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center";
const slider = (label, value) => {
  const wrap = controls.createEl("label");
  wrap.style.cssText = `display:flex;gap:6px;align-items:center;color:${C.ink2}`;
  wrap.createSpan({ text: label });
  const input = wrap.createEl("input", { type: "range" });
  Object.assign(input, { min: 0.02, max: 0.98, step: 0.02, value });
  const out = wrap.createSpan();
  out.style.cssText = `min-width:2.6em;color:${C.ink};font-variant-numeric:tabular-nums`;
  return { input, out };
};
const sa = slider("Calm → stressed", 0.1);
const sb = slider("Stressed → calm", 0.5);

const legend = root.createDiv();
legend.style.cssText = `display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 2px;color:${C.ink2};font-size:12px`;
const key = (color, text) => {
  const s = legend.createSpan();
  s.innerHTML = `<svg width="22" height="12"><line x1="0" y1="6" x2="22" y2="6" stroke="${color}" stroke-width="2"/>` +
    (text.startsWith("long") ? "" : `<circle cx="11" cy="6" r="4" fill="${color}"/>`) + `</svg> `;
  s.appendText(text);
};
key(C.str, "start stressed"); key(C.calm, "start calm"); key(C.muted, "long-run share");

const NS = "http://www.w3.org/2000/svg", N = 20, W = 540, H = 280, pad = { l: 40, r: 10, t: 10, b: 38 };
const sx = n => pad.l + (W - pad.l - pad.r) * n / N, sy = p => pad.t + (H - pad.t - pad.b) * (1 - p);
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
for (let g = 0; g <= 5; g++) {
  mk("line", { x1: sx(0), x2: sx(N), y1: sy(g / 5), y2: sy(g / 5), stroke: C.grid, "stroke-width": 1 });
  mk("text", { x: sx(0) - 6, y: sy(g / 5) + 4, "text-anchor": "end", fill: C.ink2, "font-size": 11 }).textContent = (g / 5).toFixed(1);
}
for (let n = 0; n <= N; n += 5)
  mk("text", { x: sx(n), y: sy(0) + 16, "text-anchor": "middle", fill: C.ink2, "font-size": 11 }).textContent = n;
mk("text", { x: sx(N / 2), y: H - 4, "text-anchor": "middle", fill: C.ink2, "font-size": 12 }).textContent =
  "Days ahead  ·  vertical: P(stressed on that day)";
const marks = mk("g", {});

const tip = root.createDiv();
tip.style.cssText = `position:absolute;pointer-events:none;display:none;padding:6px 8px;border-radius:6px;` +
  `background:${C.surface};border:1px solid ${C.ring};box-shadow:0 2px 8px rgba(0,0,0,.15);color:${C.ink};` +
  `font-size:12px;line-height:1.4;white-space:nowrap`;
const readout = root.createDiv();
readout.style.cssText = `margin-top:6px;color:${C.ink2};line-height:1.5`;

function draw() {
  const a = Number(sa.input.value), b = Number(sb.input.value);
  sa.out.textContent = a.toFixed(2); sb.out.textContent = b.toFixed(2);
  const share = a / (a + b), mem = 1 - a - b;     // long-run share stressed; memory kept per day
  marks.replaceChildren();
  mk("line", { x1: sx(0), x2: sx(N), y1: sy(share), y2: sy(share), stroke: C.muted, "stroke-width": 2 }, marks);
  [["start stressed", C.str, 1 - share], ["start calm", C.calm, -share]].forEach(([name, color, gap0]) => {
    const pts = [];
    for (let n = 0; n <= N; n++) pts.push(share + gap0 * Math.pow(mem, n));
    mk("polyline", { points: pts.map((p, n) => `${sx(n)},${sy(p)}`).join(" "), fill: "none", stroke: color,
                     "stroke-width": 2, "stroke-linejoin": "round" }, marks);
    pts.forEach((p, n) => {
      mk("circle", { cx: sx(n), cy: sy(p), r: 4, fill: color, stroke: C.surface, "stroke-width": 1.5 }, marks);
      const hit = mk("circle", { cx: sx(n), cy: sy(p), r: 11, fill: "transparent" }, marks);
      hit.addEventListener("mouseenter", () => {
        tip.innerHTML = `<b>${name}</b><br>${n} day${n === 1 ? "" : "s"} ahead<br>P(stressed) = ${p.toFixed(3)}`;
        const box = svg.getBoundingClientRect(), rbox = root.getBoundingClientRect(), k = box.width / W;
        tip.style.left = `${box.left - rbox.left + Math.min(sx(n), W - 150) * k + 12}px`;
        tip.style.top = `${box.top - rbox.top + sy(p) * k - 10}px`;
        tip.style.display = "block";
      });
      hit.addEventListener("mouseleave", () => { tip.style.display = "none"; });
    });
  });
  readout.replaceChildren();
  readout.createEl("strong", { text: `Long-run share of stressed days: ${share.toFixed(3)}` }).style.color = C.ink;
  readout.createEl("br");
  readout.appendText(`Average spell: calm ${(1 / a).toFixed(1)} days, stressed ${(1 / b).toFixed(1)} days.`);
  readout.createEl("br");
  readout.appendText(`Memory kept per day: ${mem.toFixed(2)}. ` +
    (Math.abs(mem) < 0.011 ? "Zero: tomorrow does not depend on today at all."
      : mem < 0 ? "Negative: the chain tends to flip every day, so the forecasts zigzag as they meet."
      : mem > 0.8 ? "Close to 1: regimes are sticky and the start matters for a long time."
      : "The gap between the two forecasts shrinks by this factor each day."));
}
sa.input.addEventListener("input", draw);
sb.input.addEventListener("input", draw);
draw();
```

### When the long run misbehaves
Two things can break "forgets its start and settles down":
- **The chain can get trapped.** Some states can never be left (a finished tennis game, a defaulted bond). Then where you end up depends on where you started. A chain where you can get from every state to every other state is called **irreducible**. Irreducible means one unique $\pi$.
- **The chain is locked in a rhythm.** Take a chain that flips Calm → Stressed → Calm → … with certainty. It is in each state half the time. But the forecast for "day 7" never settles. It depends on whether you started on an odd or even day. That is a **periodic** chain. A chain with no such rhythm is **aperiodic**. One state that can stay the same for a step is enough to guarantee this in an irreducible chain.

Irreducible and aperiodic together give the clean behaviour in the figure above.

### Chains that end: first-step analysis
The other family of questions is about chains with **absorbing** states. These are states you never leave. "Flip a coin until you see two heads in a row" ends at HH. "Play from deuce" ends when someone wins. The questions are *how long until it ends?* and *which ending do I reach?*

One trick solves all of them. Stand in a state and ask what the very next step can do:

> answer from here = (cost of this step) + average of (answer from wherever I land).

Write that sentence once per state. You then have a small system of ordinary equations. This is **first-step analysis**. It works because of the Markov property. Once you land in the next state, the problem starts again from there. The Worked Example does it with numbers. [[Recursive Expectation]] is the same trick as a general technique. [[Random Walks and Gambler's Ruin]] is the most famous special case.

### Markov is a modelling choice, and you can often rescue it
Real processes are rarely exactly Markov in the obvious state. If tomorrow's return depends on the last *two* days, then "today's return" is not a good enough state. The fix is to **enlarge the state**: use the pair (yesterday, today). Then the pair is Markov again. This is the same idea as "state" in state-space models from control theory. The state is whatever you need to carry forward so the past can be forgotten. ([[Kalman Filter and State Space Models]] is a Markov chain whose state is a continuous vector instead of a label.)

- **Equity example.** Sort stocks into signal deciles (ten equal groups) each month. Count how often a stock moves from decile $i$ to decile $j$. That table is a transition matrix. Its diagonal tells you how persistent the signal is. So it also tells you how much turnover a strategy built on the signal will have.
- **Prediction-market example.** You can price a live tennis or basketball contract with an absorbing chain. The state is the score, and each point moves the state. The fair price is the probability of being absorbed in "player A wins". You compare that with the market price.

> [!tip] Explain it back (about 30 seconds)
> "A Markov chain is a process that jumps between states. The odds of the next jump depend only on the current state, not on the path that led there. So the whole model is one table. The row is where I am, the column is where I go next, and each row sums to one. To forecast two steps ahead I apply the table twice, which is just multiplying the matrix by itself. Suppose I can get from any state to any other, and the chain isn't stuck in a fixed rhythm. Then the forecasts stop depending on the start. They settle on the stationary distribution, which is also the share of time spent in each state. I find it by balancing flows: probability flowing into a state equals probability flowing out. For questions like 'how long until I hit this state', I condition on the first step and write one equation per state."

## Definition and Key Results

**Markov property.** A sequence of random states $X_0, X_1, X_2, \dots$ is a Markov chain if
$$P(X_{n+1} = j \mid X_n = i,\ X_{n-1},\ \dots,\ X_0) = P(X_{n+1} = j \mid X_n = i).$$
- **$X_n$:** the state at step $n$ (today). **$X_{n+1}$:** the state at the next step (tomorrow).
- **$X_{n-1}, \dots, X_0$:** the earlier states (the history).
- **$i$, $j$:** two particular states.
- **$P(\cdot \mid \cdot)$:** a conditional probability, "the chance of the left part, given the right part".

In words: once you know today's state $X_n$, you can delete the earlier states from the left-hand side, and the probability does not change. The future depends on the past only through the present.

**Transition matrix.** $P_{ij} = P(X_{n+1} = j \mid X_n = i)$. In words: entry $(i, j)$ of the table is the chance of moving from state $i$ to state $j$ in one step.
- $i$ is the row (where you are). $j$ is the column (where you go).
- Every entry is between 0 and 1 and every row sums to 1.
- We assume the table is the same every day (**time-homogeneous**). In real data that is an assumption worth checking.

**Moving a forecast forward.** Write your current beliefs as a row vector $\mu_n$ (one probability per state). Then
$$\mu_{n+1} = \mu_n P, \qquad \mu_n = \mu_0 P^n.$$
- **$\mu_n$:** your beliefs at step $n$, one probability per state.
- **$\mu_0$:** your beliefs at the start.
- **$P$:** the transition matrix. **$P^n$:** the matrix multiplied by itself $n$ times.

In words: tomorrow's probability of state $j$ is the sum over today's states of "chance I'm in $i$" × "chance of $i \to j$".

The entry $(P^n)_{ij}$ is the chance of being in $j$ exactly $n$ steps after being in $i$. The rule $P^{m+n} = P^m P^n$ is called the **Chapman-Kolmogorov equation**. To go from $i$ to $j$ in $m+n$ steps you must be somewhere after $m$ steps. So you sum over that midpoint.

**Stationary distribution.** A probability vector $\pi$ with
$$\pi P = \pi, \qquad \sum_i \pi_i = 1.$$
- **$\pi$:** a row vector with one probability per state.
- **$\pi_i$:** the probability of state $i$, which is also its long-run time share.
- **$\pi P$:** the beliefs one step later, if the beliefs today are $\pi$.

In words: if your beliefs today are $\pi$, they are still $\pi$ tomorrow.

Three facts for a chain with finitely many states:
- **Irreducible** ⇒ exactly one $\pi$ exists, and the long-run share of time in state $i$ is $\pi_i$, whatever the start.
- **Irreducible and aperiodic** ⇒ in addition, forecasts converge: every row of $P^n$ tends to $\pi$.
- **Mean return time.** Starting in $i$, the expected number of steps until you are next in $i$ is $1/\pi_i$. If you are stressed on 1/6 of days, visits to stress are on average 6 days apart.

**Two-state chain** with $a = P(\text{state 1} \to \text{state 2})$ and $b = P(\text{state 2} \to \text{state 1})$:
$$\pi = \Big(\frac{b}{a+b},\ \frac{a}{a+b}\Big), \qquad P(\text{in state 2 after } n \text{ steps}) = \pi_2 + (\text{start} - \pi_2)\,\lambda^n, \quad \lambda = 1 - a - b.$$
- **$a$:** the chance of a move from state 1 to state 2. **$b$:** the chance of a move back.
- **$\pi_2$:** the long-run share of state 2. It is big when entering state 2 is easy ($a$ large) relative to leaving it ($b$ small).
- **"start":** 1 if you begin in state 2, and 0 otherwise.
- **$\lambda$:** the factor by which the gap to the long-run share shrinks each step.
- **$n$:** the number of steps ahead.

In words: the forecast starts at the starting state and decays towards the long-run share, by a factor $\lambda$ per step.

What $\lambda$ tells you:
- $\lambda$ near 1 means sticky regimes and slow forgetting.
- $\lambda = 0$ means tomorrow is independent of today.
- $\lambda < 0$ means the chain tends to alternate.
- This is the same "decay towards a mean" shape as an AR(1) process ([[AR and MA Processes]]).

**Time spent in a state.** Let $P_{ii}$ be the chance of staying in state $i$ for one more step. Then the length of a visit has a geometric distribution, and its mean is $1/(1 - P_{ii})$. In words: the mean visit length is one over the chance of leaving. Calm: $1/0.1 = 10$ days. Stressed: $1/0.5 = 2$ days. See [[Common Discrete Distributions]].

**First-step equations.** Let $A$ be a target set of states.
- **Hitting probability** $h_i$ = chance of reaching $A$ starting from $i$: $h_i = 1$ for $i$ in $A$, and otherwise
$$h_i = \sum_j P_{ij}\, h_j.$$
- **$h_i$:** the chance of reaching the target from state $i$. **$h_j$:** the same chance from state $j$.
- **$P_{ij}$:** the chance that the next step goes from $i$ to $j$.

In words: my chance from here is the average of the chances from wherever I land next.
- **Expected hitting time** $k_i$ = expected steps to reach $A$ from $i$: $k_i = 0$ for $i$ in $A$, and otherwise
$$k_i = 1 + \sum_j P_{ij}\, k_j.$$
- **$k_i$:** the expected number of steps to reach the target from state $i$. **$k_j$:** the same from state $j$.
- **The 1:** the step you are about to take.
- **$P_{ij}$:** the chance that this step goes from $i$ to $j$.

In words: one step for the move I'm about to make, plus the average remaining time from wherever I land.

**Estimating $P$ from data.** Count transitions and normalise each row:
$$\hat P_{ij} = \frac{\text{number of moves } i \to j}{\text{number of visits to } i}.$$
- **$\hat P_{ij}$:** the estimate of the transition probability $P_{ij}$. The hat means "estimated from data".
- **Top:** how many times the data show a move from $i$ to $j$.
- **Bottom:** how many times the chain was in state $i$.

In words: the estimate is the fraction of the visits to $i$ that were followed by $j$.

This is the maximum-likelihood estimate ([[Maximum Likelihood Estimation]]). Its standard error is roughly $\sqrt{\hat P_{ij}(1-\hat P_{ij})/n_i}$, where $n_i$ is the number of visits to state $i$. So rows for rarely visited states are poorly estimated.

> [!note]- Advanced: classification of states, periodicity, reversibility, the fundamental matrix
> - **Communicating classes.** States $i$ and $j$ communicate if each can be reached from the other. The chain is irreducible when there is a single class.
> - **Recurrent vs transient.** A state is recurrent if, starting there, you return with probability 1. Otherwise it is transient. In a finite chain, transient states are those from which you can leak into a place with no way back. Infinite chains are more subtle. The simple symmetric random walk is recurrent in one and two dimensions, and transient in three or more (Pólya's theorem).
> - **Period.** The period of state $i$ is the greatest common divisor of all $n$ with $(P^n)_{ii} > 0$. Aperiodic means period 1. A self-loop ($P_{ii} > 0$) in an irreducible chain makes the whole chain aperiodic.
> - **Convergence rate.** For an irreducible aperiodic finite chain, $\|\mu_0 P^n - \pi\|$ decays like $|\lambda_2|^n$. Here $\lambda_2$ is the eigenvalue of $P$ with the second-largest absolute value. $1 - |\lambda_2|$ is called the spectral gap. (If $P$ is not diagonalisable a polynomial factor appears, but the geometric rate is the same.)
> - **Perron-Frobenius.** $P$ always has eigenvalue 1. The right eigenvector is the all-ones vector, because rows sum to 1. No eigenvalue is larger than 1 in absolute value. $\pi$ is the *left* eigenvector for eigenvalue 1.
> - **Reversibility (detailed balance).** Suppose $\pi_i P_{ij} = \pi_j P_{ji}$ for all pairs. Then $\pi$ is stationary, and the chain looks statistically the same when run backwards. Every two-state chain and every random walk on an undirected graph is reversible. Markov chain Monte Carlo (MCMC) methods such as Metropolis-Hastings use this. They build a chain that satisfies detailed balance for a chosen $\pi$. Then simulating the chain samples from $\pi$.
> - **Random walk on a graph.** If each step moves to a uniformly chosen neighbour, then $\pi_i = \deg(i) / \sum_j \deg(j)$.
> - **Fundamental matrix.** Order the states so the transient ones come first: $P = \begin{pmatrix} Q & R \\ 0 & I \end{pmatrix}$. Then define $N = (I - Q)^{-1} = I + Q + Q^2 + \dots$. Its entry $N_{ij}$ is the expected number of visits to transient state $j$ starting from $i$. The expected time to absorption is $N\mathbf{1}$, and the absorption probabilities are $NR$. This is first-step analysis written in matrix form.
> - **Strong Markov property.** The Markov property also holds at random "stopping times" such as "the first time the chain hits state $j$". This is what justifies restarting the clock in first-step and return-time arguments.
> - **Continuous time.** If the chain waits an exponentially distributed time in each state before jumping, you get a continuous-time Markov chain. The [[Poisson Process]] is the simplest example.

## Derivation

**Why $P^n$ gives the $n$-step forecast.** To be in $j$ two steps from now you have to pass through some state $k$ tomorrow. The Markov property says the second step does not depend on how you got to $k$. So the chance of the path $i \to k \to j$ is the product $P_{ik}P_{kj}$. Adding over all midpoints $k$ is the definition of the matrix product. Repeat for more steps.

**Why the stationary distribution balances flows.** $\pi P = \pi$ says "the probability arriving in each state equals the probability that was there". Subtract the part that stays in the state from both sides. You get "flow in from other states = flow out to other states".

**Why the mean return time is $1/\pi_i$.** Over a very long run of $T$ days the chain is in state $i$ about $\pi_i T$ times. Those visits cut the timeline into $\pi_i T$ return trips. The lengths of the trips add up to about $T$. So the average trip is $T / (\pi_i T) = 1/\pi_i$.

**Why first-step equations hold.** Use the law of total probability (or of total expectation) and split on the first move. Then use the Markov property. It says "after the first move the problem restarts from the new state".

> [!note]- Full derivation (two-state closed form, first-step equations)
> **Two-state closed form.** Let $P = \begin{pmatrix} 1-a & a \\ b & 1-b \end{pmatrix}$ and let $s_n$ be the probability of being in state 2 at step $n$. Conditioning on the state at step $n$:
> $$s_{n+1} = (1 - s_n)\,a + s_n (1 - b) = a + (1 - a - b)\,s_n.$$
> The fixed point solves $s = a + (1-a-b)s$, so $s = a/(a+b) = \pi_2$. Subtract the fixed-point equation from the recursion:
> $$s_{n+1} - \pi_2 = (1 - a - b)(s_n - \pi_2) \quad\Rightarrow\quad s_n = \pi_2 + (s_0 - \pi_2)\,\lambda^n, \quad \lambda = 1-a-b.$$
> Since $0 < a, b < 1$ gives $|\lambda| < 1$, $s_n \to \pi_2$ from any start. $\lambda$ is the second eigenvalue of $P$. The trace is $2 - a - b$ and one eigenvalue is 1, so the other is $1 - a - b$. With $a = 0.1$, $b = 0.5$: $\pi_2 = 1/6$ and $\lambda = 0.4$.
>
> **Chapman-Kolmogorov.**
> $$P(X_{m+n} = j \mid X_0 = i) = \sum_k P(X_{m+n} = j \mid X_m = k, X_0 = i)\,P(X_m = k \mid X_0 = i) = \sum_k (P^m)_{ik}\,(P^n)_{kj},$$
> The first equality is the law of total probability. The second uses the Markov property to drop $X_0 = i$ from the first factor.
>
> **Expected hitting time.** Let $T$ be the first time the chain is in $A$ and $k_i = E[T \mid X_0 = i]$. For $i \notin A$, at least one step is taken, and conditioning on $X_1$:
> $$k_i = \sum_j P_{ij}\,E[T \mid X_0 = i, X_1 = j] = \sum_j P_{ij}\,(1 + k_j) = 1 + \sum_j P_{ij} k_j.$$
> The middle step is the Markov property. Given $X_1 = j$, the remaining time has the same distribution as the hitting time started from $j$. The equation for $h_i$ is the same argument without the "+1". (If the system has several solutions, the hitting quantities are the smallest non-negative one. For finite chains where absorption is certain the solution is unique.)

## Worked Example

**Part 1: the Calm/Stressed chain, by hand.**

$$P = \begin{pmatrix} 0.9 & 0.1 \\ 0.5 & 0.5 \end{pmatrix}.$$

*Two-day table.* Row times column:
$$P^2 = \begin{pmatrix} 0.9\cdot0.9 + 0.1\cdot0.5 & 0.9\cdot0.1 + 0.1\cdot0.5 \\ 0.5\cdot0.9 + 0.5\cdot0.5 & 0.5\cdot0.1 + 0.5\cdot0.5 \end{pmatrix} = \begin{pmatrix} 0.86 & 0.14 \\ 0.70 & 0.30 \end{pmatrix}.$$
From calm, stress in two days has probability 0.14. From stressed, 0.30. The rows are already closer to each other than in $P$.

*Stationary distribution.* Flow balance: $0.1\,\pi_C = 0.5\,\pi_S$, so $\pi_C = 5\pi_S$, and $\pi = (5/6,\ 1/6) \approx (0.833,\ 0.167)$. Check: $0.833 \times 0.1 + 0.167 \times 0.5 = 0.167$. ✓

*Five days ahead from calm.* $1/6 + (0 - 1/6)\times 0.4^5 = 0.1667 - 0.0017 = 0.165$. Nearly at the long-run value already.

*Return time.* From a stressed day, the next stressed day is on average $1/\pi_S = 6$ days later. Check directly. Half the time it is tomorrow (1 day). Otherwise the market goes calm for one day, and then you wait 10 days on average for stress. So the mean is $0.5 \times 1 + 0.5 \times (1 + 10) = 6$. ✓

**Part 2: expected number of fair coin flips until HH.**

The state is "how much of the pattern I currently have". The states are **0** (nothing useful), **H** (last flip was a head) and **HH** (done).

```mermaid
flowchart LR
    Z(("0")) -- "H, ½" --> H(("H"))
    Z -- "T, ½" --> Z
    H -- "H, ½" --> D(("HH done"))
    H -- "T, ½" --> Z
```

Let $k_0$ and $k_H$ be the expected flips still needed from each state. First-step equations:
$$k_0 = 1 + \tfrac12 k_H + \tfrac12 k_0, \qquad k_H = 1 + \tfrac12 \cdot 0 + \tfrac12 k_0.$$
Substitute the second into the first: $k_0 = 1 + \tfrac12(1 + \tfrac12 k_0) + \tfrac12 k_0 = 1.5 + 0.75\,k_0$, so $k_0 = 6$ and $k_H = 4$.

For comparison, the pattern HT takes only 4 flips on average. Once you have an H, a tail finishes and a head keeps you at H. So you never fall back to zero. With HH, a tail after the first H throws away your progress.

**Part 3: a prediction-market price from deuce.**

A tennis game is at deuce. The server wins each point with probability $p = 0.6$, independently. Let $h_D$, $h_A$ and $h_B$ be the server's chance of winning the game from three states. The states are deuce, advantage server and advantage receiver.
$$h_A = p + (1-p)\,h_D, \qquad h_B = p\,h_D, \qquad h_D = p\,h_A + (1-p)\,h_B.$$
Substituting: $h_D = p^2 + 2p(1-p)\,h_D$, so
$$h_D = \frac{p^2}{p^2 + (1-p)^2} = \frac{0.36}{0.36 + 0.16} = 0.692.$$
A "server wins this game" contract should trade near 69 cents. Notice how the game *amplifies* the edge: 60% per point becomes 69% per game. The same amplification applies to sets and matches. That is why small skill gaps produce lopsided match odds.

## Common Mistakes

The three most common mistakes come first.

- **Markov does not mean independent.** Consecutive states are dependent. What is true is that the past and the future are independent *once you know the present*.
- **Stationary distribution ≠ the chain stops moving.** The chain keeps jumping forever. Only the *probabilities* stop changing.
- **Wrong state.** If the equations seem to need the history, the state is too small. Add what is missing.
- **Rows vs columns.** In this note (and most probability texts) rows are "from" and beliefs are row vectors: $\mu P$. Some engineering and linear-algebra texts use columns as "from" and write $P\mu$. Check which convention a source uses before reading its matrix. In numpy, the stationary distribution is an eigenvector of `P.T`, not of `P`.
- **Markov does not mean memoryless about everything.** The state can carry as much memory as you choose to put into it.
- **Having a stationary distribution ≠ converging to it.** Periodic chains have $\pi$ but $P^n$ oscillates. Reducible chains can have many.
- **Markov ≠ martingale.** One is about dependence, the other about expected value.
- **Forgetting a restart in first-step analysis.** In pattern problems, think carefully about where a "wrong" flip sends you. It is not always back to the start (for HT, a head keeps you at H).
- **Trusting an estimated matrix for rare states.** A row estimated from a handful of episodes is mostly noise. Also, small errors in a near-1 diagonal entry become large errors in the implied duration $1/(1-P_{ii})$. For example, 0.98 gives 50 days and 0.99 gives 100 days.

## Python

```python
import numpy as np

rng = np.random.default_rng(0)
P = np.array([[0.9, 0.1],    # from Calm:     stay calm, turn stressed
              [0.5, 0.5]])   # from Stressed: calm down, stay stressed

# 1. Multi-step forecasts are matrix powers
print("P^2 =\n", np.linalg.matrix_power(P, 2).round(4))
print("P^20 =\n", np.linalg.matrix_power(P, 20).round(4))

# 2. Stationary distribution: solve pi P = pi together with sum(pi) = 1
A = np.vstack([P.T - np.eye(2), np.ones(2)])
pi = np.linalg.lstsq(A, np.array([0, 0, 1.0]), rcond=None)[0]
print("stationary pi =", pi.round(4))
lam = -np.sort(-np.abs(np.linalg.eigvals(P)))
print("eigenvalue sizes =", lam.round(4), "(second one = speed of forgetting)")

# 3. Simulate one long path; time shares should match pi
T = 200_000
u = rng.random(T)
s = np.zeros(T, dtype=int)
for t in range(1, T):
    s[t] = int(u[t] < P[s[t - 1], 1])
print("share of days stressed =", s.mean().round(4))

# 4. Estimate P back from the path: count transitions, divide each row by its total
counts = np.zeros((2, 2))
np.add.at(counts, (s[:-1], s[1:]), 1)
P_hat = counts / counts.sum(axis=1, keepdims=True)
print("estimated P =\n", P_hat.round(3))

# 5. Expected flips until HH. Transient states: 0 = nothing useful, 1 = last flip was H
Q = np.array([[0.5, 0.5],    # from 0: tails keeps us at 0, heads moves to 1
              [0.5, 0.0]])   # from 1: tails sends us back to 0 (heads ends the game)
k = np.linalg.solve(np.eye(2) - Q, np.ones(2))
print("expected flips to HH from [start, after H] =", k)

def flips_until_hh():
    n, run = 0, 0
    while run < 2:
        n += 1
        run = run + 1 if rng.random() < 0.5 else 0
    return n
print("simulated mean =", np.mean([flips_until_hh() for _ in range(100_000)]).round(2))

assert np.allclose(pi, [5 / 6, 1 / 6]) and np.allclose(k, [6, 4])
assert abs(s.mean() - 1 / 6) < 0.005 and np.abs(P_hat - P).max() < 0.01
```

Expected output:
```
P^2 =
 [[0.86 0.14]
 [0.7  0.3 ]]
P^20 =
 [[0.8333 0.1667]
 [0.8333 0.1667]]
stationary pi = [0.8333 0.1667]
eigenvalue sizes = [1.  0.4] (second one = speed of forgetting)
share of days stressed = 0.1678
estimated P =
 [[0.899 0.101]
 [0.501 0.499]]
expected flips to HH from [start, after H] = [6. 4.]
simulated mean = 6.01
```
What it shows:
- Both rows of $P^{20}$ equal $\pi$, so the start is forgotten.
- The simulated time share matches $\pi_S = 1/6$.
- Counting transitions recovers $P$.
- Solving $(I - Q)k = \mathbf 1$ is first-step analysis done by the computer.

## Why a Quant Cares

- **Regimes.** Volatility and correlation regimes are usually modelled as a Markov chain that you cannot observe directly. The distribution of returns depends on the hidden state. That is a hidden Markov model. See [[Regime Switching Models]]. The transition matrix gives expected regime durations ($1/(1-P_{ii})$) and regime forecasts ($\mu P^n$).
- **Signal persistence and turnover.** The decile-to-decile transition matrix of a signal tells you how fast positions change. That goes straight into cost estimates.
- **State-space thinking.** AR(1), GARCH and the Kalman filter are all Markov once you choose the right state. "What is the state?" is the first question to ask of any dynamic model ([[Kalman Filter and State Space Models]], [[AR and MA Processes]]).
- **Microstructure.** Order-book queue models treat the queue lengths as a Markov chain. The "probability my order fills before the price moves" is a hitting probability.
- **Prediction markets.** In-play sports models are absorbing chains on the score. For any event contract, though, remember that the market *price* should be a martingale ([[Prediction Market Prices as Martingales]]). That is a different property from being Markov. There are three research caveats. The per-step probabilities (like $p$ per point) are estimated from few, correlated events. Real points are not independent (serve, fatigue, pressure). And a fair-value edge must still be larger than the fees and the spread.
- **Sampling.** MCMC is used for Bayesian models. It builds a Markov chain whose stationary distribution is the one you want to sample from. Slow forgetting ($\lambda_2$ near 1) means highly autocorrelated samples and few effective draws.
- **Interviews.** Pattern-in-coin-flips, gambler's ruin, random walks on graphs and "expected time to reach" are all Markov chains solved by first-step analysis.

## Interview Questions

> [!question]- Explain what a Markov chain is from the basics. What is the transition matrix and why do its rows sum to one?
> It is a process that jumps between states. The probabilities for the next jump depend only on the current state, not on the history. The transition matrix has one row per current state and one column per next state. Entry $(i,j)$ is the chance of going $i \to j$. Each row lists every possible destination from one state. You must end up somewhere, so the row sums to 1. Multi-step forecasts are powers of the matrix.

> [!question]- A fair coin is flipped until HH appears. What is the expected number of flips? Why is it different for HT?
> States 0, H, HH. $k_0 = 1 + \tfrac12 k_H + \tfrac12 k_0$ and $k_H = 1 + \tfrac12 k_0$ give $k_0 = 6$. For HT: from H, a head keeps you at H, so $k_H = 1 + \tfrac12 k_H$, $k_H = 2$, and $k_0 = 1 + \tfrac12 k_H + \tfrac12 k_0$ gives $k_0 = 4$. HH is slower because a failure after the first H sends you back to the start. For HT, a "failure" (another H) keeps your progress. Both patterns appear equally often in a long sequence. But HH occurrences overlap and come in clusters (HHH contains two). So the wait for a first appearance must be longer on average.

> [!question]- The market is calm or stressed. P(calm → stressed) = 0.1 and P(stressed → calm) = 0.5. What fraction of days are stressed? How long does a stressed spell last? Starting from a stressed day, how long until the next one?
> Flow balance: $0.1\,\pi_C = 0.5\,\pi_S$ gives $\pi_S = 0.1/0.6 = 1/6$. A stressed spell is geometric with mean $1/0.5 = 2$ days. The mean return time is $1/\pi_S = 6$ days. Follow-up "how quickly does a forecast converge?": the gap shrinks by $1 - 0.1 - 0.5 = 0.4$ per day.

> [!question]- Is every Markov chain a martingale? Is every martingale Markov?
> No to both. Markov is about *dependence*. The whole distribution of the future depends on the past only through the present. Martingale is about the *mean*. The expected next value equals the current value. A random walk with upward drift is Markov but not a martingale. Now take a process whose next step is a fair ±bet, with a size set by something from two steps ago. It is a martingale, because the bet is fair. It is not Markov in its current value, because you need older history to know the bet size. A symmetric random walk is both.

> [!question]- What breaks if the chain is periodic? What if it is reducible?
> **Periodic:** a stationary distribution still exists, and long-run time shares still converge to it. But $P^n$ does not converge. Example: the chain that flips state every step has $\pi = (\tfrac12, \tfrac12)$. Yet $P^n$ alternates between the identity and the swap matrix. Forecasts for a specific future date keep depending on the start.
>
> **Reducible:** the stationary distribution is not unique. Each closed class has its own, and any mixture works. The long-run behaviour depends on the start. With absorbing states, the right questions become absorption probabilities and times instead of $\pi$.

> [!question]- Daily returns show momentum: tomorrow's up/down probability depends on the last two days. Is the up/down sequence a Markov chain? How would you model it?
> Not with state "today's direction", because yesterday still helps predict tomorrow. Enlarge the state to the pair (yesterday, today): four states UU, UD, DU, DD. Tomorrow's pair depends only on today's pair. So the pair process is Markov with a 4×4 matrix (each row has only two non-zero entries). The general lesson is that Markov is a property of the process *and* the choice of state. The cost is more parameters to estimate from the same data.

> [!question]- A knight starts in a corner of an empty chessboard and moves uniformly at random among its legal moves. What is the expected number of moves until it first returns to the corner?
> It is a random walk on a graph, so $\pi_i = \deg(i)/\sum_j \deg(j)$. A corner has 2 knight moves. Summing legal knight moves over all 64 squares gives 336. So $\pi_{\text{corner}} = 2/336$ and the mean return time is $1/\pi = 168$ moves. (The knight's graph is periodic, because the square colour alternates. But the return-time formula only needs irreducibility.)

> [!question]- You estimate a 3-regime transition matrix from 10 years of daily data and the "crisis" row looks very persistent. How much do you trust it, and what could go wrong?
> Each row is estimated only from visits to that state. The standard error of $\hat P_{ij}$ is about $\sqrt{p(1-p)/n_i}$. More importantly, days inside one crisis are not independent pieces of evidence about how crises *end*. If there were only two or three crisis episodes, you have two or three observations of an exit. Other issues:
> - The regimes are not observed but inferred. Labelling error biases the diagonal upwards, because smoothed labels look stickier.
> - The matrix may not be constant over time.
> - Actual durations may not be geometric. A Markov chain forces a constant exit hazard.
>
> Sanity checks: compare the implied mean durations $1/(1-P_{ii})$ with the episodes you can see. Bootstrap by whole episodes. Test out of sample.

## Flashcards
#flashcards/probability

Markov property in one sentence::Given the present state, the future is independent of the past, so next-step probabilities depend only on where the chain is now.

In a transition matrix $P$ (row convention), what does $P_{ij}$ mean and what must each row sum to?::The probability of moving from state $i$ to state $j$ in one step. Each row sums to 1.

How do you get the $n$-step transition probabilities?::Take the matrix power $P^n$. Beliefs move forward as $\mu_n = \mu_0 P^n$ (Chapman-Kolmogorov).

What equation defines the stationary distribution and how do you read it?::$\pi P = \pi$ with entries summing to 1. Flow of probability into each state equals flow out, so the distribution does not change from one step to the next.

Two-state chain with switching probabilities $a$ (1→2) and $b$ (2→1). Stationary distribution and speed of convergence?::$\pi = (b/(a+b),\ a/(a+b))$. The gap to $\pi$ shrinks by $\lambda = 1-a-b$ each step.

What do irreducible and aperiodic each buy you?
?
Irreducible (every state reachable from every other): a unique stationary distribution, and long-run time shares equal to it. Adding aperiodic (no fixed rhythm): $P^n$ itself converges, so forecasts forget the start.

Mean return time to state $i$ in an irreducible chain::$1/\pi_i$.

Expected length of a visit to state $i$::$1/(1-P_{ii})$, because the visit length is geometric with exit probability $1-P_{ii}$.

First-step equation for the expected time $k_i$ to hit a target set::$k_i = 1 + \sum_j P_{ij} k_j$ outside the target and $k_i = 0$ inside it.

Expected fair coin flips until HH, and until HT::6 for HH, 4 for HT. HH is slower because a tail after H resets progress to zero.

Stationary distribution of a random walk on an undirected graph::$\pi_i = \deg(i)/\sum_j \deg(j)$: proportional to the number of neighbours.

How do you estimate a transition matrix from an observed path?::Count transitions $i \to j$ and divide by the number of visits to $i$ (the maximum-likelihood estimate). Rows for rarely visited states are noisy.

## Related
- [[Conditional Probability]] and [[Law of Total Probability]]: the two tools behind every Markov calculation.
- [[Recursive Expectation]]: first-step analysis as a general problem-solving technique.
- [[Random Walks and Gambler's Ruin]]: the most famous Markov chain, with absorbing barriers.
- [[Martingales and Optional Stopping]]: the other way to solve hitting problems; contrast with the Markov property.
- [[Poisson Process]]: the simplest continuous-time Markov process.
- [[Eigenvalues and Eigenvectors]]: $\pi$ is a left eigenvector; the second eigenvalue sets the forgetting speed.
- [[Regime Switching Models]]: hidden Markov chains for market regimes.
- [[Kalman Filter and State Space Models]]: a Markov chain with a continuous state, observed with noise.
- [[AR and MA Processes]]: AR(1) is Markov, with the same geometric decay to the mean.
- [[Maximum Likelihood Estimation]]: why "count and normalise" is the right estimator.
- [[Prediction Market Prices as Martingales]]: prices are martingales, which is not the same as Markov.
- [[Sports Rating Models]]: where the per-point or per-game probabilities for in-play chains come from.

## Sources
- [[A Practical Guide to Quantitative Finance Interviews]]: Chapter 5 has a Markov chain section with first-step-analysis interview problems (coin patterns, gambler's ruin).
- [[Fifty Challenging Problems in Probability]]: several problems are Markov chains in disguise.
- J. R. Norris, *Markov Chains* (Cambridge University Press, 1997): the standard rigorous text for hitting times, classification and convergence.
- J. D. Hamilton, "A New Approach to the Economic Analysis of Nonstationary Time Series and the Business Cycle", *Econometrica* (1989): the origin of Markov regime-switching models in economics.

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
