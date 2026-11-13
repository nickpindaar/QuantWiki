---
type: topic
subject: prediction-markets
phase: 5
order: 5
sprint: 1
sprint_order: 13
status: learning
confidence: 0
priority: high
origin: curriculum
verified: false
created: 2026-11-03
last_reviewed:
next_review: 2026-11-13
review_count: 0
gap_count: 0
last_asked:
mistake_count: 0
prerequisites: ["[[Prediction Markets]]", "[[Expectation and Variance]]", "[[Conditional Probability]]"]
aliases: ["Prices as Probabilities", "Manski Critique", "Market-Implied Probability", "Implied Probability"]
---
# Interpreting Prediction Market Prices

> [!summary] TL;DR
> A contract that pays \$1 if an event happens and trades at 60 cents says "about a 60% chance". This reading is a good first approximation, and it is exact only in an ideal market. Real prices differ from true probabilities for several reasons. Traders disagree and have limited money. People pay extra to insure against bad outcomes. Money is locked until the event. Fees and spreads leave a band where nobody corrects the price. And the contract's rules may not match the event you have in mind. So read a price as a probability with an error band. Then test the reading with **calibration** on many resolved contracts.

## Intuition

**The big idea.** A prediction-market contract pays \$1 if an event happens and nothing if it does not. Suppose it trades at 60 cents. Then a buyer breaks even only if the event happens 60% of the time. So the price is the crowd's break-even chance. People read it as a probability.

**Why it matters.** These prices are used as forecasts for elections, central-bank decisions and sports. A researcher uses them as data and trades against them. For both jobs you must know when "price = probability" is true and when it is not.

**A real-life analogy.** Compare a weather forecast with an insurance premium. A forecast of "6% chance of flood" is a pure probability. A flood policy that costs \$60 for \$1,000 of cover also seems to say 6%. But the premium includes the insurer's fee. It is also higher because people fear floods and pay extra for protection. A market price is like the premium, not like the forecast. It is close to the probability, with a few predictable gaps.

## Simple Example

A contract says "Team A wins on Saturday". It pays \$1 if Team A wins. It trades at 60 cents.

**Why 60 cents reads as 60%.** Suppose you think the true chance is 70%. You buy at 60 cents, and you do this in 100 similar games.
- You win 70 times. Each win gains $100 - 60 = 40$ cents. Total: $70 \times 40 = 2{,}800$ cents.
- You lose 30 times. Each loss costs 60 cents. Total: $30 \times 60 = 1{,}800$ cents.
- Net: $2{,}800 - 1{,}800 = 1{,}000$ cents. That is 10 cents per contract.

The profit per contract is your chance minus the price: $70 - 60 = 10$ cents.

Now suppose you think the chance is 60%. The same count gives $60 \times 40 - 40 \times 60 = 0$. You have no reason to trade. A person who thinks 50% wants to sell. So 60 cents is the price at which the buyers and the sellers balance. That is why we read it as the market's probability.

**Now the first complication.** The screen really shows two prices. You can sell at 58 cents and buy at 62 cents. Each trade also costs a 1-cent fee.
- You buy only if you think the chance is above $62 + 1 = 63\%$.
- You sell only if you think the chance is below $58 - 1 = 57\%$.
- If you think anything from 57% to 63%, you do nothing.

So this market does not say "60%". It says "somewhere from 57% to 63%". Nobody has a reason to make it more exact.

## Building Blocks

Five simple ideas are enough.

**1. Probability as a long-run share.** A probability of 60% means that the event happens in about 60 of 100 similar cases. Example: a fair coin lands heads in about 50 of 100 flips. See [[Conditional Probability]] for probabilities that depend on what you know.

**2. Expected value: the average result of a bet.** Multiply each result by its chance and add up. Example: a ticket pays \$1 with a chance of 70% and \$0 with a chance of 30%. Its expected value is $0.7 \times 1 + 0.3 \times 0 = 0.70$. If you pay less than 70 cents, you gain on average. See [[Expectation and Variance]].

**3. A binary contract.** A **YES contract** pays \$1 if the event happens. A **NO contract** pays \$1 if it does not. One YES and one NO together always pay \$1. So their prices add up to about \$1. Example: YES at 60 cents goes with NO at about 40 cents. See [[Prediction Markets]].

**4. Bid, ask and mid.** The **bid** is the price at which you can sell now. The **ask** is the price at which you can buy now. The **mid** is halfway between. Example: bid 58 and ask 62 give a mid of 60. See [[Limit Order Books]].

**5. Risk aversion.** Most people dislike risk. They prefer a sure \$50 to a coin flip for \$100. So they pay extra for a contract that pays in bad times, as with insurance. A trader who does not care about risk is called **risk-neutral**.

## How It Works

### The ideal case: the price is the probability
Take a market with three properties. Every trader is risk-neutral. There are no fees and no spread. Money is free to borrow and to lend. In this market a trader with belief $q$ buys whenever the price is below $q$. The trader sells whenever the price is above $q$. If all traders share one belief, the only price with no trades left is that belief.

So "price = probability" is the answer for an ideal market. The rest of this section removes the ideal properties one at a time. Each one creates a gap, and each gap has a direction.

### Gap 1: traders disagree, and money is limited
Real traders hold different beliefs. Then "the market's probability" must be some kind of average. Which average? It depends on how people bet.

- **Bet-the-budget traders.** Suppose every trader is risk-neutral and bets the whole budget on the side that looks cheap. Then the price is not the average belief. The price $\pi$ settles where a share $\pi$ of the money believes in a chance above $\pi$. This is the **Manski critique**. A price of 50 cents then fits any average belief from 25% to 75%.
- **Kelly traders.** Suppose every trader bets more when the edge is larger, in the way that maximises long-run growth. This is the **Kelly** rule. Then the price is exactly the average belief, weighted by wealth.

![[Attachments/Interpreting Prediction Market Prices/manski-band.svg]]
*What to notice: with bet-the-budget traders, the average belief can be anywhere inside the blue band. The band is widest at 50 cents and closes at 0 and at 100. With Kelly traders the average belief sits on the orange line, so the price equals it.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> p = np.linspace(0, 1, 201)
> low, high = p ** 2, 2 * p - p ** 2               # Manski's bounds on the mean belief, given the price
>
> fig, ax = plt.subplots(figsize=(6.6, 5.0))
> ax.fill_between(100 * p, 100 * low, 100 * high, color=BLUE, alpha=0.18, lw=0,
>                 label="Possible average belief if traders bet their whole budget")
> ax.plot(100 * p, 100 * low, color=BLUE, lw=1.5); ax.plot(100 * p, 100 * high, color=BLUE, lw=1.5)
> ax.plot(100 * p, 100 * p, color=ORANGE, label="Average belief if traders bet in the log-utility (Kelly) way")
> ax.plot([50, 50], [25, 75], color=INK, lw=1.5)
> dots(ax, [50, 50], [25, 75], INK, size=7)
> ax.text(52, 24, "price 50¢: the average belief\ncan be from 25% to 75%", color=INK, fontsize=10, va="top")
> ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.set_aspect("equal")
> ax.set_xticks(range(0, 101, 25)); ax.set_yticks(range(0, 101, 25))
> ax.set_xticklabels([f"{v}¢" for v in range(0, 101, 25)]); ax.set_yticklabels([f"{v}%" for v in range(0, 101, 25)])
> ax.set_xlabel("Market price of YES"); ax.set_ylabel("Average belief of the traders")
> ax.set_title("One price fits many average beliefs")
> ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=1)
> save(fig, "Interpreting Prediction Market Prices", "manski-band")
> ```

Real traders are between the two cases. Studies with realistic risk aversion find that the price is usually close to the average belief. So this gap is a warning about precision, not a reason to ignore prices.

Move the sliders. Make the optimists very sure (95%) and watch the blue price. It does not move, because it depends only on how much money the optimists have.

```dataviewjs
// Try it: two groups of traders disagree. Change their beliefs and the optimists' share of the money.
const dark = document.body.classList.contains("theme-dark");
const C = dark
  ? { rn: "#3987e5", avg: "#d95926", ink: "#f0efec", ink2: "#c3c2b7", grid: "#2c2c2a",
      surface: "#1a1a19", ring: "rgba(255,255,255,0.10)" }
  : { rn: "#2a78d6", avg: "#eb6834", ink: "#0b0b0b", ink2: "#52514e", grid: "#e1e0d9",
      surface: "#fcfcfb", ring: "rgba(11,11,11,0.10)" };
const root = dv.container.createDiv();
root.style.cssText = `position:relative;max-width:580px;padding:12px 14px;border-radius:8px;background:${C.surface};` +
  `border:1px solid ${C.ring};color:${C.ink};font:13px system-ui,-apple-system,"Segoe UI",sans-serif`;

const controls = root.createDiv();
controls.style.cssText = "display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:6px 18px";
const slider = (label, value) => {
  const wrap = controls.createEl("label");
  wrap.style.cssText = `display:flex;gap:6px;align-items:center;color:${C.ink2}`;
  wrap.createSpan({ text: label }).style.cssText = "flex:0 0 11.5em";
  const input = wrap.createEl("input", { type: "range" });
  Object.assign(input, { min: 1, max: 99, step: 1, value });
  input.style.cssText = "flex:1;min-width:60px";
  const out = wrap.createSpan();
  out.style.cssText = `min-width:2.8em;text-align:right;color:${C.ink};font-variant-numeric:tabular-nums`;
  return { input, out };
};
const sLo = slider("Pessimists believe", 30);
const sHi = slider("Optimists believe", 90);
const sW = slider("Optimists' share of money", 50);

const legend = root.createDiv();
legend.style.cssText = `display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 2px;color:${C.ink2};font-size:12px`;
[[C.rn, "price if traders bet their whole budget"], [C.avg, "average belief = price if traders bet the Kelly way"]].forEach(([color, text]) => {
  const s = legend.createSpan();
  s.innerHTML = `<svg width="12" height="12"><circle cx="6" cy="6" r="5" fill="${color}"/></svg> `;
  s.appendText(text);
});

const NS = "http://www.w3.org/2000/svg", W = 540, H = 112, x0 = 20, x1 = 520, yAxis = 50;
const sx = v => x0 + (x1 - x0) * v / 100;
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
mk("line", { x1: sx(0), x2: sx(100), y1: yAxis, y2: yAxis, stroke: C.ink2, "stroke-width": 1.5 });
for (let v = 0; v <= 100; v += 25) {
  mk("line", { x1: sx(v), x2: sx(v), y1: yAxis - 4, y2: yAxis + 4, stroke: C.ink2, "stroke-width": 1 });
  mk("text", { x: sx(v), y: yAxis + 17, "text-anchor": "middle", fill: C.ink2, "font-size": 11 }).textContent = `${v}%`;
}
const marks = mk("g", {});
const tip = root.createDiv();
tip.style.cssText = `position:absolute;pointer-events:none;display:none;padding:6px 8px;border-radius:6px;` +
  `background:${C.surface};border:1px solid ${C.ring};box-shadow:0 2px 8px rgba(0,0,0,.15);color:${C.ink};` +
  `font-size:12px;line-height:1.4;white-space:nowrap`;
const readout = root.createDiv();
readout.style.cssText = `margin-top:4px;color:${C.ink2};line-height:1.55`;

function draw() {
  const a = Number(sLo.input.value), b = Number(sHi.input.value), w = Number(sW.input.value);
  [[sLo, a], [sHi, b], [sW, w]].forEach(([s, v]) => { s.out.textContent = `${v}%`; });
  const lo = Math.min(a, b), hi = Math.max(a, b);
  const mean = (w * hi + (100 - w) * lo) / 100, rn = Math.min(Math.max(w, lo), hi);
  marks.replaceChildren();
  const label = (v, y, text, color) => mk("text", { x: sx(v) + (v < 50 ? 8 : -8), y, "text-anchor": v < 50 ? "start" : "end",
    fill: color, "font-size": 12 }, marks).textContent = text;
  const point = (v, color, name, r) => {
    mk("circle", { cx: sx(v), cy: yAxis, r, fill: color, stroke: C.surface, "stroke-width": 2 }, marks);
    const hit = mk("circle", { cx: sx(v), cy: yAxis, r: 13, fill: "transparent" }, marks);
    hit.addEventListener("mouseenter", () => {
      tip.innerHTML = `<b>${name}</b><br>${v.toFixed(1)}%`;
      const box = svg.getBoundingClientRect(), rbox = root.getBoundingClientRect(), k = box.width / W;
      tip.style.left = `${box.left - rbox.left + Math.min(sx(v), W - 200) * k + 10}px`;
      tip.style.top = `${box.top - rbox.top + (yAxis - 44) * k}px`;
      tip.style.display = "block";
    });
    hit.addEventListener("mouseleave", () => { tip.style.display = "none"; });
  };
  [[lo, 14, "pessimists"], [hi, 30, "optimists"]].forEach(([v, y, name]) => {
    mk("line", { x1: sx(v), x2: sx(v), y1: y - 2, y2: yAxis, stroke: C.ink2, "stroke-width": 1.5 }, marks);
    label(v, y + 2, `${name} believe ${v}%`, C.ink2);
  });
  point(mean, C.avg, "Average belief (weighted by money)", 7);
  point(rn, C.rn, "Price with bet-the-budget traders", 5);
  label(mean, yAxis + 36, `average belief ${mean.toFixed(1)}%`, C.ink);
  label(rn, yAxis + 54, `bet-the-budget price ${rn.toFixed(0)}¢`, C.ink);

  readout.replaceChildren();
  const line = (text, strong) => {
    const d = readout.createDiv({ text });
    if (strong) d.style.cssText = `color:${C.ink};font-weight:600`;
  };
  line(`Average belief ${mean.toFixed(1)}%. Kelly price ${mean.toFixed(1)}¢. Bet-the-budget price ${rn.toFixed(0)}¢.`, true);
  line(w > lo && w < hi
    ? `The bet-the-budget price equals the optimists' share of the money (${w}%). It ignores how strong the beliefs are.`
    : `The optimists' money share is outside the two beliefs. So the bet-the-budget price stops at the ${w <= lo ? "pessimists'" : "optimists'"} belief.`);
  line(`Gap between that price and the average belief: ${Math.abs(rn - mean).toFixed(1)} points.`);
}
[sLo, sHi, sW].forEach(s => s.input.addEventListener("input", draw));
draw();
```

### Gap 2: people pay extra for insurance
Some events hurt most people when they happen. A recession is the standard example. A contract that pays in a recession works as insurance. People pay more than the fair price for insurance. So the contract trades above the true probability.

The price of any asset already includes this effect. Finance calls the result a **risk-neutral probability**. It is the true probability, tilted toward the outcomes that people fear. See [[Risk-Neutral Pricing]].

- For a football match the tilt is close to zero. Few people's wealth depends on the result.
- For "recession next year" or "stock index falls 20%" the tilt can be large.

*Equity example.* Interest-rate futures may "price a 70% chance of a rate cut". That 70% is a risk-neutral probability too. The same holds for probabilities taken from option prices ([[Pricing Event Contracts from Options]]).

### Gap 3: money is locked until the event
You pay for a contract today, and you get \$1 at resolution. Until then your money usually earns nothing. This matters for contracts that are far from resolution and close to 0 or 100.

Take an event with a true chance of 2% that resolves in one year. The NO side should cost 98 cents. But a NO buyer locks 98 cents for a year to make 2 cents. Cash earns 4% in that time. So nobody buys NO at 98. Buyers appear only near 94 cents, and YES then trades near 6 cents. The screen says "6%". The truth is 2%.

So long-dated prices are pulled away from 0 and 100. Unlikely events look more likely than they are. Some venues pay interest on positions, which makes this gap smaller.

### Gap 4: fees and spreads leave a dead band
This is the second half of the Simple Example. A trader corrects a price only if the gain is larger than the cost. The cost is half the spread plus the fee. So the price can sit anywhere in a band around the true probability. In a thin market the band can be several cents wide.

A related trap is the **last-trade price**. Many charts show the price of the most recent trade. In a quiet market that trade can be hours old. Use the current bid and ask.

### Gap 5: the contract is not the event
The price is about the contract's rules, not about the headline. "Will the government shut down?" may need a lapse of a certain length, confirmed by a named source. The price also includes small chances of a disputed resolution or a failed venue. See [[Event Contract Mechanics and Resolution]].

### Gap 6: systematic bias at the extremes
In many betting markets, cheap contracts win less often than their prices say. Expensive contracts win a little more often. This is the **favourite-longshot bias**. Gaps 1, 3 and 4 all push in this direction. See [[Favorite-Longshot Bias]].

### From a quote to a probability: a recipe

```mermaid
flowchart TD
    A["Take the live bid and ask,<br>not the last trade"] --> B["Mid = first estimate.<br>Spread plus fees = error band."]
    B --> C{"Several outcomes,<br>one winner?"}
    C -- yes --> D["Rescale the prices<br>so that they add up to 100%"]
    C -- no --> E
    D --> E{"Far from resolution<br>and near 0 or 100?"}
    E -- yes --> F["Correct for locked money:<br>the true chance is more extreme"]
    E -- no --> G
    F --> G{"Does the event hurt<br>most investors?"}
    G -- yes --> H["Insurance tilt:<br>the true chance is lower"]
    G -- no --> I
    H --> I["Read the rules.<br>Then check calibration on past contracts."]
```

**Rescaling.** Suppose exactly one of three candidates wins. Their YES prices are 50, 35 and 20 cents. They add up to 105. Divide each price by 1.05. You get 47.6%, 33.3% and 19.0%, which add up to 100%. The extra 5 cents is called the **overround**.

**Price changes.** A move from 50 to 55 cents is small news. A move from 94 to 99 cents is large news, because the remaining doubt falls from 6% to 1%. Compare moves on the **log-odds** scale (see result 8 below). See [[Prediction Market Prices as Martingales]].

### How to test the reading: calibration
You cannot test one price. A 30% event that happens does not prove that the price was wrong. You test many prices together. Collect resolved contracts. Group them by price. Then check each group: did the contracts priced near 30 cents resolve YES about 30% of the time? This property is called **calibration**. See [[Proper Scoring Rules and Calibration]].

![[Attachments/Interpreting Prediction Market Prices/calibration-sample-size.svg]]
*What to notice: both panels come from the same simulated market, where prices are a little too close to 50%. With 20,000 contracts the dots bend away from the line: cheap contracts win too rarely. With 200 contracts the error bars are so wide that you cannot see the bias.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> rng = np.random.default_rng(4)
> logit = lambda x: np.log(x / (1 - x))
> expit = lambda z: 1 / (1 + np.exp(-z))
>
> def calibration(n):
>     price = rng.uniform(0.03, 0.97, n)
>     true_prob = expit(1.15 * logit(price))        # prices are a little too close to 50%
>     won = rng.random(n) < true_prob
>     edges = np.linspace(0, 1, 11)                  # ten price buckets
>     mids, freq, err = [], [], []
>     for lo, hi in zip(edges[:-1], edges[1:]):
>         m = (price >= lo) & (price < hi)
>         if m.sum() < 2: continue
>         f = won[m].mean()
>         mids.append(price[m].mean()); freq.append(f); err.append(2 * np.sqrt(f * (1 - f) / m.sum()))
>     return 100 * np.array(mids), 100 * np.array(freq), 100 * np.array(err)
>
> fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.6), sharey=True)
> for ax, n, title in zip(axes, (20_000, 200), ("20,000 contracts: the bias shows", "200 contracts: noise hides the bias")):
>     x, f, e = calibration(n)
>     ax.plot([0, 100], [0, 100], color=MUTED, lw=1.5, label="Perfect calibration")
>     ax.errorbar(x, f, yerr=e, fmt="none", ecolor=BLUE, elinewidth=1.5, capsize=3)
>     dots(ax, x, f, BLUE, label="Share that resolved YES (bar = ±2 standard errors)")
>     ax.set_xlim(0, 100); ax.set_ylim(-3, 103)
>     ax.set_xticks(range(0, 101, 20)); ax.set_xticklabels([f"{v}¢" for v in range(0, 101, 20)])
>     ax.set_xlabel("Price of YES"); ax.set_title(title)
> axes[0].set_yticks(range(0, 101, 20)); axes[0].set_yticklabels([f"{v}%" for v in range(0, 101, 20)])
> axes[0].set_ylabel("Share that resolved YES")
> axes[0].legend(loc="upper left")
> fig.tight_layout(w_pad=2)
> save(fig, "Interpreting Prediction Market Prices", "calibration-sample-size")
> ```

This test needs care in four places.
- **Few events.** Each bucket needs many contracts. With 20 contracts in a bucket, the share of wins has a standard error of about 10 points.
- **Correlated events.** On one election night, 150 state contracts move together. If the polls are wrong, all of them are wrong the same way. So 150 contracts are closer to a handful of observations.
- **Which price?** The price one minute before resolution is always "right". Fix the horizon in advance, for example the mid price 7 days before resolution.
- **Which contracts?** Markets with no trading, voided markets and the choice of the YES side can all bias the sample. A question is usually worded so that YES is the unlikely change.

See [[Prediction Market Data]] and [[Project - Prediction Market Calibration]].

> [!tip] Explain it back (about 30 seconds)
> "A prediction-market contract pays one dollar if an event happens. If I think the chance is higher than the price, I buy. If I think it is lower, I sell. So the price settles at the break-even chance, and we read 60 cents as 60%. That reading is exact only in an ideal market. In real markets there are gaps. Traders disagree and have limited money, so the price is some average of beliefs, not always the plain one. People pay extra for contracts that pay in bad times, like insurance. Money is locked until the event, so long-dated unlikely events look too likely. Fees and spreads leave a band of several cents where nobody corrects the price. And the contract's rules may differ from the headline. So I treat the price as a probability with an error band. I test it by calibration: of many contracts priced near 30 cents, about 30% should resolve yes."

## Definition and Key Results

Notation: $p$ is the price of a YES contract in dollars. $q$ is a probability that the event happens. The contract pays \$1 or \$0.

**1. Expected profit and the ideal reading.**
$$E[\text{profit of buying one YES}] = q \,(1 - p) - (1 - q)\, p = q - p$$
- **$q$:** your probability that the event happens.
- **$p$:** the price that you pay.
- **$1 - p$:** your gain if the event happens.

In words: on average you gain your probability minus the price.

A risk-neutral trader buys if $q > p$ and sells if $q < p$. With no costs and one shared belief, the price is $p = q$.

**2. The no-trade band.**
$$b - f \;\le\; q \;\le\; a + f$$
- **$b$:** the bid price.
- **$a$:** the ask price.
- **$f$:** the fee per contract.
- **$q$:** the belief of a risk-neutral trader.

In words: a trader whose belief lies inside this band does not trade. So the quotes identify the probability only up to the spread plus fees.

**3. The Manski result (risk-neutral traders who bet their whole budget).**
$$\pi = P(q_i > \pi) \qquad\text{and so}\qquad \pi^2 \;\le\; \bar q \;\le\; 2\pi - \pi^2$$
- **$\pi$:** the market price.
- **$q_i$:** the belief of trader $i$.
- **$P(q_i > \pi)$:** the share of the money held by traders whose belief is above the price.
- **$\bar q$:** the average belief.

In words: the price is the point where a share $\pi$ of the money thinks the chance is higher than $\pi$. The average belief can then be anywhere in a band around the price.

At the extremes: at $\pi = 0.5$ the band runs from 0.25 to 0.75. Near 0 and near 1 the band closes.

**4. The log-utility (Kelly) result.**
$$x_i = w_i \, \frac{q_i - \pi}{\pi \,(1 - \pi)} \qquad\Longrightarrow\qquad \pi = \frac{\sum_i w_i \, q_i}{\sum_i w_i}$$
- **$x_i$:** the number of YES contracts that trader $i$ wants (negative means NO).
- **$w_i$:** the wealth of trader $i$.
- **$q_i$:** the belief of trader $i$.
- **$\pi$:** the market price.

In words: each trader buys in proportion to wealth and to the gap between belief and price. The price that balances all demands is the wealth-weighted average belief.

**5. The insurance tilt (risk premium).**
$$p = q + \text{Cov}(M, \mathbf{1}_A)$$
- **$\mathbf{1}_A$:** the payoff of the contract, 1 if the event $A$ happens and 0 if not.
- **$q$:** the true probability of the event.
- **$M$:** the value that investors put on one extra dollar in each outcome, scaled to an average of 1. It is high in bad times.
- **$\text{Cov}$:** the covariance between that value and the payoff.

In words: the price is the true probability plus a premium. The premium is positive when the contract pays in bad times.

$M$ is called the **stochastic discount factor** ([[Stochastic Discount Factor]]). The formula ignores interest. If the event has nothing to do with investors' wealth, the covariance is zero and $p = q$.

**6. The locked-money bound.**
$$p_{\text{YES}} \;\ge\; 1 - \frac{1 - q}{1 + r\,T}$$
- **$q$:** the true probability of the event.
- **$r$:** the yearly interest rate on cash.
- **$T$:** the time to resolution in years.
- **$p_{\text{YES}}$:** the YES price, under the assumption that NO buyers demand at least the cash return.

In words: NO buyers pay at most the discounted value of their expected payoff. What is left of the dollar is the lowest YES price.

At the extremes: with $T$ near zero the bound is just $q$. With $q = 2\%$, $r = 4\%$ and $T = 1$, the bound is 5.8 cents. The same logic on the other side keeps prices of near-certain events below their true chance.

**7. Rescaling several outcomes.**
$$\hat q_i = \frac{p_i}{\sum_j p_j}$$
- **$p_i$:** the price of YES on outcome $i$.
- **$\sum_j p_j$:** the sum of the prices of all outcomes, where exactly one outcome wins.
- **$\hat q_i$:** the rescaled probability of outcome $i$.

In words: divide each price by the total, so that the probabilities add up to 1.

This is the simplest fix. It spreads the overround in proportion to the prices. Other choices exist ([[Quadratic Programming]]).

**8. Log-odds and recalibration.**
$$\text{logit}(p) = \ln\frac{p}{1 - p} \qquad\qquad \text{logit}(\hat q) = \alpha + \beta \,\text{logit}(p)$$
- **$\text{logit}(p)$:** the log-odds of the price.
- **$\hat q$:** the calibrated probability.
- **$\alpha$, $\beta$:** numbers that you estimate from resolved contracts with [[Logistic Regression]].

In words: fit a straight line between the log-odds of prices and the outcomes. Then use it to correct new prices.

A perfectly calibrated market has $\alpha = 0$ and $\beta = 1$. A slope $\beta$ above 1 means that prices are too close to 50%. That is the favourite-longshot pattern.

**9. How much to bet (Kelly).**
$$f^* = \frac{q - p}{1 - p}$$
- **$f^*$:** the share of your wealth to spend on YES contracts.
- **$q$:** your probability.
- **$p$:** the price.

In words: bet the edge divided by what you can gain per dollar of payout. See [[Kelly Criterion and Bet Sizing]].

**10. Odds formats.** A price $p$ is the same information as these odds.

| Price | Decimal odds $1/p$ | Fractional odds $(1-p)/p$ | American odds |
|---|---|---|---|
| 40¢ | 2.50 | 3/2 | +150 |
| 50¢ | 2.00 | 1/1 | +100 |
| 66.7¢ | 1.50 | 1/2 | −200 |

American odds are $+100\,(1-p)/p$ for $p$ below 0.5, and $-100\,p/(1-p)$ for $p$ above 0.5. Bookmaker odds include a margin. A two-way bet at decimal 1.91 on both sides implies $1/1.91 = 52.4\%$ for each side. The sum is 104.7%. Rescale to get 50% each.

> [!note]- Advanced: what the research says, and finer points
> - **Between the two belief models.** Wolfers and Zitzewitz (2006) and Gjerstad (2005) solve the market for traders with a range of risk aversion. For log utility the price is the mean belief. For other realistic cases the price is close to the mean, unless beliefs are very spread out.
> - **Where the favourite-longshot bias can come from.** Ottaviani and Sørensen (2015) show that different beliefs plus limited wealth make prices underreact to information. That gives prices that are too close to 50%.
> - **Time and calibration.** Page and Clemen (2013) study many contracts and report that prices far from resolution are biased toward 50%. This fits the locked-money effect.
> - **With interest.** If cash earns interest, the insurance formula becomes $p = E[M]\,q + \text{Cov}(M, \mathbf{1}_A)$, where $E[M]$ is the discount factor $1/(1 + rT)$. On event venues you pay in full today, and a YES plus a NO costs \$1 today. So the discount cannot fall on both sides at once. That is why it shows as the bound in result 6.
> - **Conditional prices.** With a contract on "A and B" and a contract on "B", you get $P(A \mid B) = P(A \text{ and } B)/P(B)$. This is a correlation, not a cause. "The stock market is higher if candidate X wins" does not say that X causes it.
> - **Manipulation.** A large trader can move a thin market for a while. Studies of past attempts find that prices usually return quickly, because other traders take the other side. See [[Prediction Market Efficiency]].

## Derivation

**Why the price is the break-even chance.** A buyer gains $1 - p$ with chance $q$ and loses $p$ with chance $1 - q$. The average is $q - p$. It is zero exactly when $q = p$.

**Why bet-the-budget traders give the Manski price.** These traders put all their money on one side. The optimists buy YES and the pessimists buy NO. Every YES needs a matching NO. So the price must balance the money on the two sides, and it does not matter how strongly each side believes.

**Why Kelly traders give the average belief.** A Kelly trader's demand is a straight line in the gap between belief and price. When you add straight lines and set the sum to zero, you get a weighted average.

**Why insurance raises the price.** A dollar is worth more to you when you are poor. A contract that pays when most people are poor delivers dollars at the best time. So people accept a lower average return on it, which means a higher price.

> [!note]- Full derivation (Manski price and bounds, log-utility price, Kelly fraction, the locked-money bound)
> **Manski price.** Each trader has budget $y$ and is risk-neutral. A trader with belief $q_i > \pi$ spends the whole budget on YES and gets $y/\pi$ contracts. A trader with $q_i < \pi$ spends it on NO and gets $y/(1 - \pi)$ contracts. Let $s = P(q_i > \pi)$ be the share of optimists. Each YES contract must be matched by one NO contract:
> $$\frac{y}{\pi}\, s = \frac{y}{1 - \pi}\,(1 - s) \quad\Longrightarrow\quad (1 - \pi)\, s = \pi\,(1 - s) \quad\Longrightarrow\quad s = \pi.$$
> **Bounds.** A share $\pi$ of the traders has beliefs between $\pi$ and 1. The other share $1 - \pi$ has beliefs between 0 and $\pi$. The lowest possible mean puts the optimists at $\pi$ and the pessimists at 0: $\bar q \ge \pi \cdot \pi = \pi^2$. The highest puts the optimists at 1 and the pessimists at $\pi$: $\bar q \le \pi + (1 - \pi)\pi = 2\pi - \pi^2$.
>
> **Log-utility demand.** A trader with wealth $w$ and belief $q$ buys $x$ YES contracts at price $\pi$. The final wealth is $w + x(1 - \pi)$ if the event happens and $w - x\pi$ if not. The trader maximises
> $$q \ln\big(w + x(1 - \pi)\big) + (1 - q)\ln\big(w - x\pi\big).$$
> Set the derivative with respect to $x$ to zero:
> $$\frac{q\,(1 - \pi)}{w + x(1 - \pi)} = \frac{(1 - q)\,\pi}{w - x\pi}.$$
> Cross-multiply. The terms with $x$ are $-x\pi(1-\pi)q$ on the left and $x\pi(1-\pi)(1-q)$ on the right, so
> $$q(1 - \pi)w - (1 - q)\pi w = x\,\pi(1 - \pi) \quad\Longrightarrow\quad x = w\,\frac{q - \pi}{\pi(1 - \pi)}.$$
> **Market clearing.** The demands must add up to zero: $\sum_i w_i (q_i - \pi) = 0$, so $\pi = \sum_i w_i q_i / \sum_i w_i$.
>
> **Kelly fraction.** The money spent on YES is $x\pi = w\,(q - \pi)/(1 - \pi)$. As a share of wealth this is $f^* = (q - \pi)/(1 - \pi)$.
>
> **Locked-money bound.** A NO contract pays \$1 with probability $1 - q$ at time $T$. A buyer who wants at least the cash return $rT$ pays at most $(1 - q)/(1 + rT)$. A YES and a NO together cost \$1 today. So $p_{\text{YES}} = 1 - p_{\text{NO}} \ge 1 - (1 - q)/(1 + rT)$.

## Worked Example

**Part 1: what a quote tells you.** YES shows a bid of 58 and an ask of 62. The fee is 1 cent.
- First estimate: the mid, 60%.
- Band: from $58 - 1 = 57\%$ to $62 + 1 = 63\%$.
- You believe 65%. You buy at 62 and pay the fee. Expected profit: $65 - 63 = 2$ cents per contract.
- You believe 61%. Expected profit of a buy: $61 - 63 = -2$ cents. You do not trade.

**Part 2: two groups of traders.** The pessimists believe 30%. The optimists believe 90%. Each group holds half of the money.
- Average belief: $0.5 \times 30 + 0.5 \times 90 = 60\%$.
- Kelly traders: the price is 60 cents.
- Bet-the-budget traders: the price is 50 cents, the optimists' share of the money. Check: 50 cents buys 2 contracts per dollar on each side, so the two sides match.
- Manski's bounds at 50 cents: from $0.5^2 = 25\%$ to $2 \times 0.5 - 0.25 = 75\%$. The true average of 60% is inside.

**Part 3: a long-dated longshot.** The true chance is 2%. The contract resolves in one year. Cash earns 4%.
- NO buyers pay at most $0.98 / 1.04 = 94.2$ cents.
- So YES trades at $100 - 94.2 = 5.8$ cents or more.
- A reader who takes the price as a probability sees 5.8%. That is almost three times the truth.

**Part 4: three candidates.** The YES prices are 50, 35 and 20 cents. The sum is 105.
- Rescaled: $50/105 = 47.6\%$, $35/105 = 33.3\%$ and $20/105 = 19.0\%$.

**Part 5: recalibration.** Suppose past data give $\alpha = 0$ and $\beta = 1.15$. A contract trades at 10 cents.
- Log-odds of the price: $\ln(0.10/0.90) = -2.197$.
- Corrected log-odds: $1.15 \times (-2.197) = -2.527$.
- Corrected probability: $1/(1 + e^{2.527}) = 7.4\%$.

The 10-cent contract wins only about 7.4% of the time.

**Part 6: bet size.** You believe 70% and the price is 60 cents. Kelly says $f^* = (0.70 - 0.60)/(1 - 0.60) = 25\%$ of your wealth. In practice people bet a fraction of this, because their own 70% is uncertain.

## Common Mistakes

The three most common mistakes come first.

- **False precision.** "The market says 61.5%" ignores the spread, the fees and the thin book. Say "about 60%, give or take a few points".
- **Reading long-dated extremes as probabilities.** A 5-cent price on an event one year away mostly shows the cost of locked money. Correct for the time to resolution.
- **Judging the market by one outcome.** A 30% event that happens does not show that the price was wrong. Only calibration on many contracts can show that.
- **Using the last trade.** In a quiet market the last trade is stale. Use the live bid and ask.
- **Reading the headline, not the rules.** The price is the chance that the contract resolves YES under its rules.
- **Forgetting the insurance tilt.** Prices of events that hurt investors are above the true probability.
- **Adding raw prices across outcomes.** They add up to more than 100%. Rescale first.
- **"Price = what the average trader thinks."** That holds only under special assumptions about how traders bet.
- **Treating equal price moves as equal news.** Compare moves in log-odds.
- **Testing calibration on correlated contracts.** Many contracts on one event are not many observations.

## Python

```python
import numpy as np
from scipy.optimize import brentq
import statsmodels.api as sm

rng = np.random.default_rng(2)
logit = lambda x: np.log(x / (1 - x))
expit = lambda z: 1 / (1 + np.exp(-z))

# 1. Break-even: buy YES at 60 cents when the true chance is 70%
p, q = 0.60, 0.70
wins = rng.random(1_000_000) < q
print(f"average profit per contract {np.where(wins, 1 - p, -p).mean():.3f} (theory q - p = {q - p:.2f})")
print(f"Kelly stake as a share of wealth: {(q - p) / (1 - p):.2f}")

# 2. Which price clears the market? Beliefs differ, and the answer depends on how traders bet.
belief = rng.beta(2, 5, size=2_000)                # most traders think the event is unlikely
wealth = np.ones_like(belief)

def net_demand(price, gamma):
    """Total YES contracts wanted at this price by traders with risk aversion gamma (CRRA utility)."""
    k = (belief * (1 - price) / ((1 - belief) * price)) ** (1 / gamma)
    return np.sum(wealth * (k - 1) / ((1 - price) + k * price))

print(f"average belief {belief.mean():.3f}")
for gamma in (0.05, 1.0, 5.0):
    price = brentq(net_demand, 0.001, 0.999, args=(gamma,))
    print(f"  risk aversion {gamma:>4}: market price {price:.3f}")
manski = brentq(lambda x: (belief > x).mean() - x, 0.001, 0.999)
print(f"  bet-the-budget traders (Manski): price {manski:.3f}, bounds on the average belief "
      f"[{manski ** 2:.3f}, {2 * manski - manski ** 2:.3f}]")

# 3. Calibration: do contracts priced at x cents resolve YES x% of the time?
def recalibration_slope(n):
    price = rng.uniform(0.03, 0.97, n)
    won = rng.random(n) < expit(1.15 * logit(price))   # built-in bias: prices are too close to 50%
    fit = sm.Logit(won.astype(float), sm.add_constant(logit(price))).fit(disp=0)
    return fit.params[1], fit.bse[1]

for n in (20_000, 200):
    slope, se = recalibration_slope(n)
    print(f"{n:>6} contracts: recalibration slope {slope:.2f} +/- {2 * se:.2f} (true 1.15; 1.00 = calibrated)")

# 4. Odds formats: the same 40% chance
print(f"price 40c = decimal odds {1 / 0.40:.2f} = American odds +{100 * (1 - 0.40) / 0.40:.0f}")
```

Expected output:
```
average profit per contract 0.100 (theory q - p = 0.10)
Kelly stake as a share of wealth: 0.25
average belief 0.288
  risk aversion 0.05: market price 0.335
  risk aversion  1.0: market price 0.288
  risk aversion  5.0: market price 0.263
  bet-the-budget traders (Manski): price 0.339, bounds on the average belief [0.115, 0.563]
 20000 contracts: recalibration slope 1.15 +/- 0.03 (true 1.15; 1.00 = calibrated)
   200 contracts: recalibration slope 1.18 +/- 0.33 (true 1.15; 1.00 = calibrated)
price 40c = decimal odds 2.50 = American odds +150
```
What it shows:
- **Part 1.** Buying at 60 cents with a true chance of 70% earns 10 cents per contract. Kelly would stake 25% of wealth.
- **Part 2.** Traders with log utility (risk aversion 1) give a price equal to the average belief. Traders who are almost risk-neutral give the Manski price. That price is 5 points above the average belief here.
- **Part 3.** With 20,000 contracts the regression finds the built-in bias. With 200 contracts the band is ±0.33, so it cannot tell a slope of 1.15 from a slope of 1.
- **Part 4.** The same 40% chance in three odds formats.

## Why a Quant Cares

- **Prices are data.** Market-implied probabilities are inputs to macro and event models. You must know their biases before you use them ([[Macro Event Forecasting]]).
- **Model against market.** The core research design is "my probability minus the market's". The gaps in this note tell you which differences are a real edge ([[Project - Event Model vs Market]]).
- **The same wedge exists everywhere in finance.** Option-implied probabilities and futures-implied rate paths are risk-neutral too. The gap between implied and realised volatility is the same kind of premium ([[Variance Risk Premium]]).
- **Costs define the edge.** An edge inside the no-trade band is not an edge ([[Bid-Ask Spread Components]], [[Prediction Market Arbitrage]]).
- **Calibration is the scoreboard.** Forecasts and prices are both judged by calibration and scoring rules ([[Proper Scoring Rules and Calibration]]).
- **Research method.** Few and correlated events limit what you can prove. This shapes every backtest in this field ([[Backtesting Prediction Market Strategies]]).
- **Interviews.** Expect "the contract trades at 30 cents: what is the probability?" The good answer starts with 30% and then lists the gaps with their directions.

## Interview Questions

> [!question]- Explain from the basics why the price of a binary contract is read as a probability.
> The contract pays \$1 if the event happens. If I think the chance is $q$ and the price is $p$, my average profit from a buy is $q - p$. So I buy when the price is below my probability and sell when it is above. If traders agree on the probability, the only price with no trades left is that probability. So the price is the break-even chance, and 60 cents reads as 60%. This is exact for risk-neutral traders with no costs. In a real market it is a good first approximation.

> [!question]- YES is 58 bid and 62 ask, and the fee is 1 cent. What does the market tell you? You believe 65%. Do you trade?
> The mid says about 60%. But nobody with a belief from 57% to 63% has a reason to trade. So the market tells me "57 to 63", not "60". With a belief of 65% I buy at 62 and pay 1 cent. My expected profit is 2 cents per contract, about 3% of my outlay. Then I check the depth at 62, the time to resolution and the rules before I size the trade.

> [!question]- Traders have different beliefs. Is the price their average belief?
> Not in general. It depends on how they bet. Suppose they are risk-neutral and bet their whole budget. Then the price $\pi$ is where a share $\pi$ of the money believes in more than $\pi$. This is Manski's result. The average belief can then be anywhere from $\pi^2$ to $2\pi - \pi^2$. If they have log utility, each one bets in proportion to wealth and edge. Then the price is exactly the wealth-weighted average belief. Realistic cases are close to the second one. So the price is usually near the average belief, with less precision than people assume.

> [!question]- All traders know the true probability. Name reasons why the price can still differ from it.
> - **Insurance tilt.** If the event hurts most investors, they pay extra for the contract. The price is above the probability.
> - **Locked money.** Far from resolution, nobody pays 98 cents to make 2 cents in a year. So prices stay away from 0 and 100.
> - **Fees and spread.** Nobody corrects a gap that is smaller than the cost of a trade.
> - **Contract risk.** The rules can differ from the event, and the venue can fail.
>
> The first raises the price. The second pulls prices toward the middle. The third allows either sign.

> [!question]- "Recession next year" trades at 30 cents. Is the true probability more likely above or below 30%?
> Below, most likely. A recession is a bad time for almost every investor. A contract that pays then is insurance, and people pay a premium for insurance. In formula terms, the price is the true probability plus the covariance between the payoff and the value of an extra dollar. That covariance is positive here. I would also check the time to resolution and the spread before I put a number on the gap.

> [!question]- A contract on a nearly impossible event, one year away, trades at 5 cents. Does the market believe in a 5% chance?
> Probably not. To push the price down, someone must buy NO at 95 cents and wait a year for 5 cents. That is a return of 5.3%, about what cash pays, with some risk on top. So nobody does it, and the price stays at 5 cents. The price shows the cost of locked money more than a belief. The true chance can be far lower. I would compare with contracts that resolve sooner, and check if the venue pays interest on positions.

> [!question]- What breaks if you test calibration with 150 contracts from one election night?
> The contracts are not independent. One national polling error moves all of them in the same direction. So I have far fewer than 150 observations, and my standard errors are much too small. One night can make a well-calibrated market look biased, or the reverse. Three more problems come on top. Buckets with few contracts are noisy. The time of the price snapshot matters. And the choice of contracts can bias the sample. The fix is many separate events over time, a horizon fixed in advance, and standard errors grouped by event.

> [!question]- How do you turn raw market prices into probabilities for a model?
> I take the mid of the live quotes and keep the spread as a measure of doubt. I rescale outcomes of one event so that they add up to 1. I correct long-dated extreme prices for locked money. For macro events I allow for a risk premium. Then I recalibrate with data. I regress past outcomes on the log-odds of past prices, by market type and by time to resolution. I estimate that on older contracts and test it on newer ones. I report how many independent events are behind the estimate.

## Flashcards
#flashcards/prediction-markets

Why does a price of 60 cents read as a 60% chance?::A buyer's average profit is probability minus price. It is zero at 60%, so 60 cents is the break-even chance where buyers and sellers balance.

Expected profit of buying one YES at price $p$ with belief $q$::$q - p$ per contract.

What is the no-trade band?::Beliefs from bid minus fee to ask plus fee. A risk-neutral trader inside it does not trade, so the price is known only up to this band.

What does the Manski critique say?
?
With risk-neutral traders who bet their whole budget, the price $\pi$ satisfies $\pi = P(q_i > \pi)$. The average belief can be anywhere from $\pi^2$ to $2\pi - \pi^2$, so the price is not the mean belief.

When is the price exactly the wealth-weighted average belief?::When traders have log utility (they bet the Kelly way).

Why is the price of "recession" above its true probability?::The contract pays in bad times, so it is insurance. People pay a premium for it. The price is a risk-neutral probability.

Why are long-dated unlikely events overpriced?::Buying NO near 98 cents locks money for a small gain, so nobody does it. The YES price stays above the true chance.

How do you turn the prices of several outcomes into probabilities?::Divide each price by the sum of all prices, so that they add up to 1. The excess of the sum over 1 is the overround.

What is calibration, and how do you test it?::Contracts priced near $x$ cents should resolve YES about $x$% of the time. Group many resolved contracts by price and compare the price with the share of wins.

In a recalibration $\text{logit}(q) = \alpha + \beta\,\text{logit}(p)$, what does $\beta > 1$ mean?::Prices are too close to 50%. Cheap contracts win less often than priced, and expensive ones win more often.

Kelly stake for a YES contract::$f^* = (q - p)/(1 - p)$ of wealth.

Convert a price of 40 cents to decimal and American odds::Decimal $1/0.40 = 2.50$. American $+150$.

## Related
- [[Prediction Markets]]: what the contracts and the venues are.
- [[Event Contract Mechanics and Resolution]]: the rules that the price is really about.
- [[Favorite-Longshot Bias]]: the systematic gap at the extremes.
- [[Prediction Market Prices as Martingales]]: how prices should move over time.
- [[Prediction Market Efficiency]]: how well prices use information.
- [[Proper Scoring Rules and Calibration]]: how to score prices and forecasts.
- [[Prediction Market Arbitrage]]: prices that must fit together, and the costs that keep gaps open.
- [[Kelly Criterion and Bet Sizing]]: the betting rule behind the log-utility result.
- [[Risk-Neutral Pricing]] and [[Stochastic Discount Factor]]: why prices tilt toward feared outcomes.
- [[Pricing Event Contracts from Options]]: risk-neutral probabilities from option prices.
- [[Logistic Regression]]: the tool for recalibration.
- [[Limit Order Books]] and [[Bid-Ask Spread Components]]: bids, asks and the cost of a trade.
- [[Forecast Aggregation and Extremizing]]: other ways to combine many beliefs.

## Sources
- [[Interpreting the Predictions of Prediction Markets]]: Manski (2006). The price is a quantile-like summary of beliefs, with bounds on the mean belief.
- [[Prediction Markets (Wolfers and Zitzewitz 2004)]]: the standard introduction to reading prices as forecasts.
- J. Wolfers and E. Zitzewitz, "Interpreting Prediction Market Prices as Probabilities", NBER Working Paper 12200 (2006): the reply to Manski, with the log-utility result.
- S. Gjerstad, "Risk Aversion, Beliefs, and Prediction Market Equilibrium", working paper (2005).
- L. Page and R. Clemen, "Do Prediction Markets Produce Well-Calibrated Probability Forecasts?", *Economic Journal* (2013): calibration and the bias of long-dated prices.
- M. Ottaviani and P. Sørensen, "Price Reaction to Information with Heterogeneous Beliefs and Wealth Effects", *American Economic Review* (2015).
- [[Explaining the Favorite-Long Shot Bias]]: evidence and explanations for the bias at the extremes.
- [[Strictly Proper Scoring Rules, Prediction, and Estimation]]: the theory behind calibration and scoring.

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
