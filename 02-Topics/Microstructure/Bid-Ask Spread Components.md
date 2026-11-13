---
type: topic
subject: microstructure
phase: 5
order: 5
sprint: 8
sprint_order: 99
status: learning
confidence: 0
priority: high
origin: curriculum
verified: false
created: 2026-11-02
last_reviewed:
next_review: 2026-11-13
review_count: 0
gap_count: 0
last_asked:
mistake_count: 0
prerequisites: ["[[Limit Order Books]]", "[[Market Makers and Liquidity Provision]]", "[[Conditional Expectation]]", "[[Bayes Theorem]]"]
aliases: ["Bid-Ask Spread", "Roll Model", "Effective Spread", "Realized Spread", "Quoted Spread", "Spread Decomposition"]
---
# Bid-Ask Spread Components

> [!summary] TL;DR
> The **bid-ask spread** is what a trader pays to trade now, and what a liquidity provider earns for waiting. It pays for three things: the provider's **order-processing costs**, the risk of holding **inventory**, and losses to better-informed traders (**adverse selection**). The first two parts are temporary, so the price comes back after the trade. The third part is permanent, so the price stays moved. You can measure the split with one identity: effective spread = realised spread + price impact. For a researcher, this tells you what a trade really costs and which short-horizon price moves will reverse.

## Intuition

**The big idea.** You can always buy a little above the "fair" price and sell a little below it. The gap is the **bid-ask spread**. It is the fee that patient traders charge impatient traders. The fee pays for three things: the cost of doing business, the risk of holding stock, and losses to people who know more.

**Why it matters.** The spread is the first cost of every trade. But the three parts behave differently after the trade. Two of them fade, and one stays in the price. If you know the split, you know what your trade really costs. You also know which small price moves are noise.

**A real-life analogy.** Think of a used-car dealer. The dealer buys a car for \$9,000 and sells it for \$10,000. Where does the \$1,000 go?
- **Costs.** The dealer pays for the lot, the staff and the paperwork.
- **Risk.** The car can sit for weeks. Prices can fall in that time.
- **Lemons.** Some sellers know that their car has a hidden fault. The dealer cannot tell. So the dealer pays less to every seller, to cover the bad cars.

A market maker in a stock faces the same three problems, many times a second.

## Simple Example

A stall buys and sells one collectible card. The card is worth either 98 or 102. The two cases are equally likely, so the average is 100. The stall does not know which case is true.

Two kinds of customers come.
- **Ordinary customers** (80 of every 100). Half of them buy and half of them sell, for their own reasons.
- **Experts** (20 of every 100). They know the true worth. They buy if the card is worth 102. They sell if it is worth 98.

**Suppose the stall sells at 100.** Look at 100 customers on a "102 day" and 100 customers on a "98 day".

| Day | Ordinary buyers | Expert buyers | Total buyers | Stall's result per sale at 100 |
|---|---|---|---|---|
| The card is worth 102 | 40 | 20 | 60 | loses 2 |
| The card is worth 98 | 40 | 0 | 40 | gains 2 |

- On the 102 day the stall loses $60 \times 2 = 120$.
- On the 98 day the stall gains $40 \times 2 = 80$.
- Over the 100 sales the stall loses 40. That is 0.40 per sale.

So a price of 100 is too low for a sale. The buyers are not a fair sample. More of them come on the days when the card is worth more.

**The fix.** The stall must sell at 100.40 to break even. By the same count, it must buy at 99.60. The gap is 0.80, and the stall has no costs at all. The gap exists only because some customers know more.

Now add a cost of 0.10 per trade for the stall's rent. The stall sells at 100.50 and buys at 99.50. The gap of 1.00 has two parts: 0.80 for the experts and 0.20 for the rent.

## Building Blocks

Five simple ideas are enough.

**1. Bid, ask, spread and mid.** The **bid** is the best price at which you can sell now. The **ask** is the best price at which you can buy now. The **spread** is the ask minus the bid. The **mid** is halfway between. Example: bid 19.98 and ask 20.02 give a spread of 4 cents and a mid of 20.00. See [[Limit Order Books]].

**2. A market maker quotes both sides.** A **market maker** posts a bid and an ask at the same time. If one customer sells at the bid and another buys at the ask, the maker earns the spread. Example: buy at 19.98, sell at 20.02, earn 4 cents. The stock the maker holds between trades is the **inventory**. See [[Market Makers and Liquidity Provision]].

**3. An average that uses what you know.** A **conditional expectation** is the average of something, given a piece of information. Example: a fair die averages 3.5. Given that the roll is even, the average is $(2 + 4 + 6) / 3 = 4$. In this note the information is "the customer wants to buy". See [[Conditional Expectation]] and [[Bayes Theorem]].

**4. Informed and uninformed traders.** An **informed trader** has a better forecast of the price than the maker. An **uninformed trader** trades for other reasons, such as a pension fund that invests new cash. The maker cannot tell them apart. See [[Adverse Selection and Informed Trading]].

**5. Basis points.** A **basis point** (bp) is 0.01%. A spread of 4 cents on a \$20 stock is $0.04 / 20 = 0.2\%$, or 20 bps. Always compare spreads in basis points, not in cents.

## How It Works

### The spread is the price of trading now
A trader who wants to trade at once needs someone on the other side. That someone must be ready before the trader arrives. The spread is the pay for this service. A buyer pays half the spread above the mid. A seller receives half the spread below the mid.

Competition between makers pushes the spread down. It stops where the spread just covers what the service costs. The cost has three parts.

```mermaid
flowchart LR
    S["Bid-ask spread"] --> OP["Order-processing costs<br>fees, systems, staff"]
    S --> INV["Inventory risk<br>the price moves while<br>the maker holds stock"]
    S --> AS["Adverse selection<br>losses to traders<br>who know more"]
    OP --> T["Temporary part.<br>The maker keeps it.<br>The price comes back."]
    INV --> T
    AS --> P["Permanent part.<br>The price stays moved."]
```

### Part 1: order-processing costs
The maker pays exchange fees and clearing fees. The maker also pays for computers, data and staff. A normal profit belongs here too. This part does not depend on who the customer is.

In liquid stocks this part is small per share, because the maker spreads the fixed costs over a huge volume. In a thin market the same costs fall on few trades. So the spread is wide.

### Part 2: inventory risk
The maker buys 1,000 shares from a seller. No buyer comes for ten minutes. In that time the price can fall, and the maker carries the loss. The maker wants pay for this risk. The pay must be larger when:
- the stock is more volatile,
- the position is larger,
- the wait for the next customer is longer.

A maker also manages inventory with the quotes. After a large purchase, the maker lowers both quotes a little. The lower ask attracts buyers, and the lower bid discourages more sellers. This pushes the price down for a short time. When the inventory is back to normal, the quotes come back. *So inventory effects move the price and then reverse.*

### Part 3: adverse selection
This is the card stall. Some traders know more than the maker. They buy when the price is too low and sell when it is too high. The maker loses to them every time. The maker cannot refuse them, because all orders look the same. So the maker charges everybody a little more.

Three facts follow from the stall example.
- **A spread can exist with zero costs and zero risk.** Information alone is enough.
- **The ask is a "no-regret" price.** The maker sets the ask at the expected value *given that someone buys*. The bid is the expected value *given that someone sells*.
- **Trades move prices.** A buy makes a high value more likely. So after a buy, the maker raises both quotes. This move does not reverse, because it reflects information.

The next figure shows the third fact over many trades. The true value is 102, and only the informed traders know it.

![[Attachments/Bid-Ask Spread Components/quotes-learn.svg]]
*What to notice: buys arrive a little more often than sells, because the informed traders buy. Each buy lifts both quotes and each sell lowers them. The quotes drift up to the true value. The spread shrinks as the maker's doubt shrinks.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> rng = np.random.default_rng(5)
> v_low, v_high, alpha, n = 98.0, 102.0, 0.2, 60     # the true value is v_high; 20% of traders know it
> belief = 0.5                                        # the maker's probability that the value is high
> asks, bids = [], []
> for _ in range(n):
>     p_buy_high, p_buy_low = (1 + alpha) / 2, (1 - alpha) / 2      # chance of a buy in each world
>     post_buy = belief * p_buy_high / (belief * p_buy_high + (1 - belief) * p_buy_low)
>     post_sell = belief * (1 - p_buy_high) / (belief * (1 - p_buy_high) + (1 - belief) * (1 - p_buy_low))
>     asks.append(v_low + (v_high - v_low) * post_buy)               # ask = expected value given a buy
>     bids.append(v_low + (v_high - v_low) * post_sell)              # bid = expected value given a sell
>     buy = rng.random() < p_buy_high                                # the true world is "high"
>     belief = post_buy if buy else post_sell
>
> fig, ax = plt.subplots(figsize=(8.2, 4.2))
> k = np.arange(1, n + 1)
> ax.axhline(v_high, color=MUTED, lw=1.5)
> ax.text(1, v_high + 0.12, "true value 102 (only the informed traders know it)", color=INK2, fontsize=10)
> ax.step(k, asks, where="post", color=ORANGE, label="Ask = expected value if the next trade is a buy")
> ax.step(k, bids, where="post", color=BLUE, label="Bid = expected value if the next trade is a sell")
> ax.set_xlim(1, n); ax.set_ylim(98.6, 102.6)
> ax.set_xlabel("Trade number"); ax.set_ylabel("Quote")
> ax.set_title("Trades teach the maker, and the quotes find the true value")
> ax.legend(loc="lower right")
> save(fig, "Bid-Ask Spread Components", "quotes-learn")
> ```

Move the sliders. Watch how the share of informed traders and the value gap set the spread. Then set the informed share to 100%.

```dataviewjs
// Try it: change the share of informed traders, the value gap and the maker's costs.
const dark = document.body.classList.contains("theme-dark");
const C = dark
  ? { cost: "#3987e5", as: "#d95926", ink: "#f0efec", ink2: "#c3c2b7", grid: "#2c2c2a",
      surface: "#1a1a19", ring: "rgba(255,255,255,0.10)" }
  : { cost: "#2a78d6", as: "#eb6834", ink: "#0b0b0b", ink2: "#52514e", grid: "#e1e0d9",
      surface: "#fcfcfb", ring: "rgba(11,11,11,0.10)" };
const root = dv.container.createDiv();
root.style.cssText = `position:relative;max-width:580px;padding:12px 14px;border-radius:8px;background:${C.surface};` +
  `border:1px solid ${C.ring};color:${C.ink};font:13px system-ui,-apple-system,"Segoe UI",sans-serif`;

const controls = root.createDiv();
controls.style.cssText = "display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:6px 18px";
const slider = (label, min, max, step, value, fmt) => {
  const wrap = controls.createEl("label");
  wrap.style.cssText = `display:flex;gap:6px;align-items:center;color:${C.ink2}`;
  wrap.createSpan({ text: label }).style.cssText = "flex:0 0 9.5em";
  const input = wrap.createEl("input", { type: "range" });
  Object.assign(input, { min, max, step, value });
  input.style.cssText = "flex:1;min-width:60px";
  const out = wrap.createSpan();
  out.style.cssText = `min-width:3.2em;text-align:right;color:${C.ink};font-variant-numeric:tabular-nums`;
  return { input, out, fmt };
};
const sA = slider("Informed traders", 0, 100, 5, 20, v => `${v}%`);
const sG = slider("Value gap", 0, 10, 0.5, 4, v => v.toFixed(1));
const sC = slider("Costs per side", 0, 1, 0.05, 0.1, v => v.toFixed(2));

const legend = root.createDiv();
legend.style.cssText = `display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 2px;color:${C.ink2};font-size:12px`;
[[C.as, "adverse selection"], [C.cost, "costs and inventory"]].forEach(([color, text]) => {
  const s = legend.createSpan();
  s.innerHTML = `<svg width="12" height="12"><rect width="12" height="12" rx="2" fill="${color}"/></svg> `;
  s.appendText(text);
});

const NS = "http://www.w3.org/2000/svg", W = 540, H = 112, x0 = 16, x1 = 524, top = 34, bh = 30, LO = 94, HI = 106;
const sx = p => x0 + (x1 - x0) * (p - LO) / (HI - LO);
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
for (let p = LO; p <= HI; p += 2) {
  mk("line", { x1: sx(p), x2: sx(p), y1: top - 4, y2: top + bh + 4, stroke: C.grid, "stroke-width": 1 });
  mk("text", { x: sx(p), y: top + bh + 20, "text-anchor": "middle", fill: C.ink2, "font-size": 11 }).textContent = p;
}
mk("text", { x: sx(100), y: H - 4, "text-anchor": "middle", fill: C.ink2, "font-size": 11 }).textContent = "price";
const marks = mk("g", {});
const tip = root.createDiv();
tip.style.cssText = `position:absolute;pointer-events:none;display:none;padding:6px 8px;border-radius:6px;` +
  `background:${C.surface};border:1px solid ${C.ring};box-shadow:0 2px 8px rgba(0,0,0,.15);color:${C.ink};` +
  `font-size:12px;line-height:1.4;white-space:nowrap`;
const readout = root.createDiv();
readout.style.cssText = `margin-top:4px;color:${C.ink2};line-height:1.55`;

function draw() {
  const alpha = Number(sA.input.value) / 100, gap = Number(sG.input.value), cost = Number(sC.input.value);
  [[sA, alpha * 100], [sG, gap], [sC, cost]].forEach(([s, v]) => { s.out.textContent = s.fmt(v); });
  const as = alpha * gap / 2, bid = 100 - as - cost, ask = 100 + as + cost, spread = ask - bid;
  marks.replaceChildren();
  const segs = [["Costs and inventory, bid side", C.cost, bid, 100 - as, cost], ["Adverse selection, bid side", C.as, 100 - as, 100, as],
    ["Adverse selection, ask side", C.as, 100, 100 + as, as], ["Costs and inventory, ask side", C.cost, 100 + as, ask, cost]];
  segs.forEach(([name, color, a, b, v]) => {
    if (b - a <= 0) return;
    mk("rect", { x: sx(a), y: top, width: sx(b) - sx(a), height: bh, fill: color, stroke: C.surface, "stroke-width": 1 }, marks);
    const hit = mk("rect", { x: sx(a) - 3, y: top - 10, width: sx(b) - sx(a) + 6, height: bh + 20, fill: "transparent" }, marks);
    hit.addEventListener("mouseenter", () => {
      tip.innerHTML = `<b>${name}</b><br>${v.toFixed(2)} per trade`;
      const box = svg.getBoundingClientRect(), rbox = root.getBoundingClientRect(), k = box.width / W;
      tip.style.left = `${box.left - rbox.left + Math.min(sx((a + b) / 2), W - 190) * k}px`;
      tip.style.top = `${box.top - rbox.top + (top + bh + 6) * k}px`;
      tip.style.display = "block";
    });
    hit.addEventListener("mouseleave", () => { tip.style.display = "none"; });
  });
  [[100 - gap / 2, "low value"], [100 + gap / 2, "high value"]].forEach(([p, name], i) => {
    mk("line", { x1: sx(p), x2: sx(p), y1: top - 12, y2: top + bh + 4, stroke: C.ink2, "stroke-width": 1.5 }, marks);
    mk("text", { x: sx(p) + (i ? 4 : -4), y: top - 16, "text-anchor": i ? "start" : "end", fill: C.ink2, "font-size": 11 }, marks)
      .textContent = `${name} ${p.toFixed(1)}`;
  });
  mk("line", { x1: sx(100), x2: sx(100), y1: top - 6, y2: top + bh + 6, stroke: C.ink, "stroke-width": 2 }, marks);
  mk("text", { x: sx(bid) - 6, y: top + bh / 2 + 4, "text-anchor": "end", fill: C.ink, "font-size": 12 }, marks).textContent = `bid ${bid.toFixed(2)}`;
  mk("text", { x: sx(ask) + 6, y: top + bh / 2 + 4, fill: C.ink, "font-size": 12 }, marks).textContent = `ask ${ask.toFixed(2)}`;

  const line = (text, strong) => {
    const d = readout.createDiv({ text });
    if (strong) d.style.cssText = `color:${C.ink};font-weight:600`;
  };
  readout.replaceChildren();
  line(`Bid ${bid.toFixed(2)}, ask ${ask.toFixed(2)}, spread ${spread.toFixed(2)}`, true);
  if (spread === 0) { line("No information to fear and no costs: the maker can quote 100 on both sides."); return; }
  line(`Adverse selection ${(2 * as).toFixed(2)} (${(200 * as / spread).toFixed(0)}%) + costs and inventory ` +
    `${(2 * cost).toFixed(2)} (${(200 * cost / spread).toFixed(0)}%).`);
  line(`After a buy, the chance that the value is high is ${(50 * (1 + alpha)).toFixed(0)}%. ` +
    `A maker who sells at 100 loses ${as.toFixed(2)} per sale on average.`);
  line(alpha === 0 ? "Nobody is informed, so a trade says nothing about the value. The spread covers costs only."
    : alpha === 1 ? "Everybody is informed. The quotes sit at the two possible values or outside them, so nobody can gain from a trade."
    : "The spread grows with the share of informed traders and with the gap between the two values.");
}
[sA, sG, sC].forEach(s => s.input.addEventListener("input", draw));
draw();
```

### How to measure the parts from data
You cannot see the three parts directly. But you can split what a taker pays into two pieces. You need the trade price, the mid just before the trade and the mid some time later.

![[Attachments/Bid-Ask Spread Components/effective-realised-impact.svg]]
*What to notice: the buyer pays 2 cents above the old mid. After the trade the mid is 1 cent higher. That 1 cent is the price impact, and it stays. The maker sold at 20.02 a share that is now worth 20.01. So the maker keeps only 1 cent, the realised half-spread.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
>
> # A buy at the ask at time 4. Afterwards the quotes move up by 1 cent.
> t = [0, 4, 4, 10]
> ask, bid, mid = [20.02, 20.02, 20.03, 20.03], [19.98, 19.98, 19.99, 19.99], [20.00, 20.00, 20.01, 20.01]
>
> fig, ax = plt.subplots(figsize=(8.6, 4.3))
> ax.plot(t, ask, color=ORANGE, label="Ask")
> ax.plot(t, bid, color=BLUE, label="Bid")
> ax.plot(t, mid, color=MUTED, lw=1.5, label="Mid")
> dots(ax, [4], [20.02], AQUA, size=11)
> ax.annotate("a trader buys\nat the ask, 20.02", xy=(4, 20.02), xytext=(1.0, 20.034), color=INK, fontsize=10.5,
>             arrowprops=dict(arrowstyle="-", color=INK2, lw=1, relpos=(0.5, 0), shrinkB=7))
>
> def bracket(x, y0, y1, text, side=1):
>     ax.plot([x, x], [y0, y1], color=INK, lw=1.5, solid_capstyle="butt")
>     for y in (y0, y1):
>         ax.plot([x - 0.08, x + 0.08], [y, y], color=INK, lw=1.5)
>     ax.text(x + 0.18 * side, (y0 + y1) / 2, text, va="center", ha="left" if side > 0 else "right", color=INK, fontsize=10,
>             bbox=dict(facecolor=SURFACE, edgecolor="none", pad=1.5))
>
> bracket(4.8, 20.00, 20.02, "effective half-spread 2¢\n(trade price − mid before)")
> bracket(8.3, 20.00, 20.01, "price impact 1¢")
> bracket(8.3, 20.01, 20.02, "realised half-spread 1¢")
> ax.plot([4, 8.3], [20.00, 20.00], color=AXIS, lw=1, zorder=1)
> ax.plot([4, 8.3], [20.02, 20.02], color=AXIS, lw=1, zorder=1)
> ax.set_xlim(0, 11.6); ax.set_ylim(19.972, 20.043)
> ax.set_xticks([4]); ax.set_xticklabels(["time of the trade"])
> ax.set_yticks([19.98, 19.99, 20.00, 20.01, 20.02, 20.03])
> ax.set_yticklabels(["19.98", "19.99", "20.00", "20.01", "20.02", "20.03"])
> ax.set_ylabel("Price"); ax.grid(axis="x", visible=False)
> ax.set_title("What the taker pays splits into two parts")
> ax.legend(loc="lower right", ncol=3)
> save(fig, "Bid-Ask Spread Components", "effective-realised-impact")
> ```

- The **effective half-spread** is the trade price against the mid just before the trade. It is what the taker pays.
- The **price impact** is the move of the mid from before the trade to some time after. It is the part that the maker loses to information.
- The **realised half-spread** is the trade price against the later mid. It is what the maker keeps.

The three numbers obey one identity: effective = realised + price impact.

The link to the three parts is direct. The price impact estimates **adverse selection**. The realised spread pays for **order processing** and **inventory**, plus the maker's profit.

Two cautions apply.
- **The horizon is a choice.** "Some time later" can be 5 seconds or 5 minutes. A longer wait captures more of the information, and it adds noise. Always state the horizon.
- **You must know who the taker was.** Public data often do not say if a trade was a buy or a sell. Researchers guess it from the quotes: a trade above the mid counts as a buy. Wrong guesses bias the split.

### What makes a spread wide or narrow
These patterns hold across stocks and across time.

| The spread is wider when… | Because… |
|---|---|
| the stock is more volatile | inventory risk is larger, and news makes quotes stale faster |
| the stock trades less | fixed costs fall on fewer trades, and inventory waits longer |
| the share price is low | the tick is a large share of the price ([[Limit Order Books]]) |
| news is about to come (earnings, the open) | the maker fears informed traders more |
| the whole market is under stress | all three parts rise together |

In US stocks, spreads are usually widest just after the open. The overnight news is not yet in the price then. See [[Intraday Patterns]].

### Two examples
- **Equity, mid-frequency.** Suppose a stock has an effective spread of 10 bps. You cross it to enter and to exit, so you pay 10 bps for the round trip. Now look at your own trades. If the price moves your way after you buy, makers see your orders as informed. In markets where makers can identify you, they quote you wider. In an anonymous book, your own orders push the price before you finish. Both raise your true cost above the quoted spread.
- **Prediction market.** Spreads on event contracts are wide, often several cents on a 50-cent contract. All three parts explain it. Volume is low, so fixed costs fall on few trades. A maker cannot hedge a contract that jumps to 0 or 100. And some traders see the news first, such as a person who watches the event live. *Research caveat: a strategy that looks good at mid prices can lose all its profit at the real bid and ask* ([[Market Making in Prediction Markets]], [[Prediction Market Arbitrage]]).

> [!tip] Explain it back (about 30 seconds)
> "The bid-ask spread is what I pay to trade right now. A market maker stands ready on both sides, and the spread is the maker's pay. It covers three things. The first is plain costs, such as fees and systems. The second is inventory risk: the price can move while the maker holds my shares. The third is adverse selection: some traders know more than the maker, and the maker loses to them. So the maker charges everybody a bit more. The first two parts are temporary, and the price comes back after the trade. The third part is information, so the price stays moved. I can measure this in data. The effective spread is the trade price against the mid. I split it into the price impact, which is the later move of the mid, and the realised spread, which is what the maker keeps."

## Definition and Key Results

Notation for one trade at time $t$: the trade price is $p_t$. The mid just before the trade is $m_t$. The direction of the taker is $d_t$, which is $+1$ for a buy and $-1$ for a sell.

**1. Quoted spread.**
$$S = a - b \qquad\qquad S_{\text{bps}} = 10^4 \times \frac{a - b}{m}$$
- **$a$:** the best ask.
- **$b$:** the best bid.
- **$m$:** the mid, $(a + b)/2$.
- **$S$:** the quoted spread, in price units and in basis points.

In words: the gap between the best displayed prices. It is the cost of a small round trip at the displayed quotes.

**2. Effective half-spread.**
$$\text{ES}_t = d_t \,(p_t - m_t)$$
- **$p_t$:** the trade price.
- **$m_t$:** the mid just before the trade.
- **$d_t$:** $+1$ if the taker buys, $-1$ if the taker sells.

In words: how far from the mid the taker really traded, counted as a cost for both buys and sells.

It can be below half the quoted spread, when a trade gets a price inside the quotes. It can be above, when the order walks the book.

**3. Realised half-spread and price impact.**
$$\text{RS}_t = d_t \,(p_t - m_{t+\tau}) \qquad\qquad \text{PI}_t = d_t \,(m_{t+\tau} - m_t)$$
- **$m_{t+\tau}$:** the mid a time $\tau$ after the trade.
- **$\tau$:** the horizon that you choose, for example 5 minutes.
- **$\text{RS}_t$:** the realised half-spread, what the maker keeps.
- **$\text{PI}_t$:** the price impact, what the maker loses to information.

In words: compare the trade price with the later mid to see what the maker earned. Compare the later mid with the earlier mid to see how far the trade moved the price.

**4. The identity.**
$$\text{ES}_t = \text{RS}_t + \text{PI}_t$$
- **$\text{ES}_t$:** the effective half-spread.
- **$\text{RS}_t$:** the realised half-spread.
- **$\text{PI}_t$:** the price impact.

In words: what the taker pays is what the maker keeps plus what the price moved.

At the extremes: if trades carry no information, the impact is zero and the maker keeps the whole spread. If every trade is informed, the impact equals the effective spread and the maker keeps nothing.

**5. The three components.**
$$\frac{S}{2} = c_{\text{order}} + c_{\text{inventory}} + c_{\text{adverse}}$$
- **$S/2$:** the half-spread that a taker pays.
- **$c_{\text{order}}$:** the order-processing cost per share.
- **$c_{\text{inventory}}$:** the pay for inventory risk per share.
- **$c_{\text{adverse}}$:** the expected loss to informed traders per share.

In words: each half of the spread is the sum of three costs of providing liquidity.

**6. Quotes under adverse selection (Glosten-Milgrom).**
$$a = E[V \mid \text{buy}] \qquad\qquad b = E[V \mid \text{sell}]$$
- **$V$:** the true value of the asset, unknown to the maker.
- **$E[V \mid \text{buy}]$:** the average value, given that the next trader buys.
- **$E[V \mid \text{sell}]$:** the average value, given that the next trader sells.

In words: a competitive maker with no costs sets each quote at the value the asset has on average when that quote is hit.

A special case gives a simple number. Let the value be $V_L$ or $V_H$ with equal chance. A share $\alpha$ of the traders is informed, and the rest buy or sell with equal chance. Then
$$a - b = \alpha \,(V_H - V_L)$$
- **$\alpha$:** the share of informed traders.
- **$V_H - V_L$:** the gap between the two possible values.

In words: the spread is the share of informed traders times how much they know.

At the extremes: with $\alpha = 0$ there is no spread. With $\alpha = 1$ the quotes sit at $V_L$ and $V_H$. Then no uninformed trader is left to pay the maker, and the market breaks down.

**7. A model you can estimate (Glosten-Harris).**
$$\Delta p_t = \theta \, d_t + \phi \,(d_t - d_{t-1}) + \varepsilon_t$$
- **$\Delta p_t$:** the change in the trade price from trade $t - 1$ to trade $t$.
- **$\theta$:** the permanent part of the half-spread (adverse selection).
- **$\phi$:** the temporary part of the half-spread (order processing and inventory).
- **$d_t$, $d_{t-1}$:** the directions of the two trades.
- **$\varepsilon_t$:** public news between the trades.

In words: each trade moves the price for good by $\theta$ in its direction. The price also bounces by $\phi$ around the value, and that bounce reverses when the direction flips.

The half-spread is $\theta + \phi$. You estimate $\theta$ and $\phi$ with a regression of price changes on $d_t$ and on $d_t - d_{t-1}$ ([[OLS Regression]]).

**8. The Roll estimator and its limit.**
$$\text{Cov}(\Delta p_t, \Delta p_{t-1}) = -\phi \,(\theta + \phi)$$
- **$\text{Cov}$:** the covariance between consecutive changes of the trade price.
- **$\theta$, $\phi$:** the permanent and temporary parts from result 7.

In words: only the temporary part of the spread makes price changes reverse.

With no adverse selection ($\theta = 0$) the spread is $S = 2\phi$, and the result becomes $-S^2/4$. That is the **Roll model**, with the estimator $\hat S = 2\sqrt{-\text{Cov}}$. With adverse selection, the Roll estimator gives $2\sqrt{\phi(\theta + \phi)}$. That is below the true spread $2(\theta + \phi)$.

> [!note]- Advanced: more models and what they add
> - **Three-way splits.** The regression in result 7 cannot separate inventory from adverse selection, because both move the quotes after a trade. Huang and Stoll (1997) separate them. They use the fact that inventory control makes trade directions reverse. Madhavan, Richardson and Roomans (1997) let trade directions be autocorrelated, so only the surprise in the order flow moves the price.
> - **Autocorrelated order flow.** Real trade directions are positively autocorrelated, because large orders are split into pieces. In the Roll model with autocorrelation $\rho$ of the directions, the covariance becomes $-\frac{S^2}{4}(1 - \rho)^2$. So the Roll estimator understates the spread again.
> - **Inventory models.** In Stoll (1978) and Ho and Stoll (1981) the inventory part grows with the maker's risk aversion, the return variance and the trade size. In Avellaneda and Stoikov (2008) the maker shifts both quotes by $q\,\gamma\,\sigma^2 (T - t)$ against the inventory $q$. Here $\gamma$ is the risk aversion, $\sigma$ is the volatility and $T - t$ is the time left.
> - **Kyle's lambda.** Kyle (1985) models price impact as linear in the net order flow: $\Delta p = \lambda \times \text{flow}$. The slope $\lambda$ is the adverse-selection cost per unit of size. See [[Adverse Selection and Informed Trading]] and [[Market Impact Models]].
> - **Spread and volatility.** Across liquid stocks, the spread is roughly proportional to the volatility per trade. This fits the adverse-selection view: a maker's quote is exposed to one trade's worth of price movement.
> - **Trade signing.** The Lee and Ready (1991) rule signs a trade by its price against the mid. For a trade at the mid, it uses the last price change.

## Derivation

**Why the identity holds.** It is only arithmetic. Add and subtract the later mid inside the effective spread. One piece is the trade price against the later mid. The other piece is the later mid against the earlier mid.

**Why the ask is above the expected value.** The maker sells only when someone buys. Informed traders buy only when the value is high. So the average value on the occasions when the maker sells is above the plain average. A maker who ignores this loses money on average.

**Why only the temporary part reverses.** The permanent part moves the value itself, so it stays in every later price. The temporary part is added to a buy and subtracted from a sell. When a sell follows a buy, the temporary part flips sign, and the price change reverses.

> [!note]- Full derivation (the identity, the Glosten-Milgrom spread, the covariance)
> **The identity.**
> $$\text{ES}_t = d_t (p_t - m_t) = d_t (p_t - m_{t+\tau}) + d_t (m_{t+\tau} - m_t) = \text{RS}_t + \text{PI}_t.$$
>
> **The Glosten-Milgrom spread.** Let $P(V = V_H) = \tfrac12$. An informed trader (share $\alpha$) buys if $V = V_H$ and sells if $V = V_L$. An uninformed trader buys with probability $\tfrac12$. So
> $$P(\text{buy} \mid V_H) = \alpha + \frac{1 - \alpha}{2} = \frac{1 + \alpha}{2}, \qquad P(\text{buy} \mid V_L) = \frac{1 - \alpha}{2}.$$
> By Bayes' theorem, with equal priors,
> $$P(V_H \mid \text{buy}) = \frac{(1 + \alpha)/2}{(1 + \alpha)/2 + (1 - \alpha)/2} = \frac{1 + \alpha}{2}.$$
> The ask is the expected value given a buy:
> $$a = V_L + (V_H - V_L)\,\frac{1 + \alpha}{2} = \frac{V_H + V_L}{2} + \frac{\alpha}{2}(V_H - V_L).$$
> By symmetry the bid is the same distance below the average. So $a - b = \alpha (V_H - V_L)$. With $V_L = 98$, $V_H = 102$ and $\alpha = 0.2$: $a = 100.40$, $b = 99.60$.
>
> For a general prior $\pi = P(V_H)$, the posterior after a buy is $\dfrac{\pi (1 + \alpha)}{\pi (1 + \alpha) + (1 - \pi)(1 - \alpha)}$. The maker applies this after every trade. That is the learning path in the figure.
>
> **The covariance.** Let $\mu_t$ be the value just after trade $t$. Public news $\varepsilon_t$ arrives, then trade $t$ happens. The mid before the trade is $m_t = \mu_{t-1} + \varepsilon_t$. The trade price is $p_t = m_t + (\theta + \phi) d_t$. The trade reveals information, so $\mu_t = m_t + \theta d_t$. Then $p_t = \mu_t + \phi d_t$, and
> $$\Delta p_t = \mu_t - \mu_{t-1} + \phi (d_t - d_{t-1}) = \varepsilon_t + (\theta + \phi)\, d_t - \phi\, d_{t-1}.$$
> Assume that the $d_t$ are independent with mean 0 and variance 1, and independent of the news. The only term shared by $\Delta p_t$ and $\Delta p_{t-1}$ is $d_{t-1}$. It has the coefficient $-\phi$ in the first and $(\theta + \phi)$ in the second. So
> $$\text{Cov}(\Delta p_t, \Delta p_{t-1}) = -\phi\,(\theta + \phi)\,\text{Var}(d_{t-1}) = -\phi\,(\theta + \phi).$$

## Worked Example

**Part 1: one trade, three numbers.** The bid is 19.98 and the ask is 20.02, so the mid is 20.00. A trader buys at 20.02. Five minutes later the mid is 20.01.
- Effective half-spread: $20.02 - 20.00 = 2$ cents, or 10 bps of the price.
- Price impact: $20.01 - 20.00 = 1$ cent, or 5 bps.
- Realised half-spread: $20.02 - 20.01 = 1$ cent, or 5 bps.
- Check: $2 = 1 + 1$.

The taker paid 2 cents. The maker kept 1 cent for costs and risk. The other cent went to information.

**Part 2: a sell.** Same quotes. A trader sells at 19.98, so $d = -1$. Five minutes later the mid is 19.985.
- Effective half-spread: $-1 \times (19.98 - 20.00) = 2$ cents.
- Price impact: $-1 \times (19.985 - 20.00) = 1.5$ cents.
- Realised half-spread: $-1 \times (19.98 - 19.985) = 0.5$ cents.
- Check: $2 = 0.5 + 1.5$.

**Part 3: the card stall with the formula.** $V_L = 98$, $V_H = 102$, $\alpha = 0.2$.
- Spread: $0.2 \times (102 - 98) = 0.80$. Ask 100.40 and bid 99.60, as in the Simple Example.
- With $\alpha = 0.5$: the spread is $0.5 \times 4 = 2.00$.
- With a value gap of 10 and $\alpha = 0.2$: the spread is $0.2 \times 10 = 2.00$.

More informed traders and bigger news both widen the spread.

**Part 4: the learning step.** The maker starts at a 50% chance of the high value. A buy arrives. The chance becomes $(1 + 0.2)/2 = 60\%$. The new expected value is $0.6 \times 102 + 0.4 \times 98 = 100.40$. That is exactly the old ask. *The maker's new mid is the price of the last trade.*

**Part 5: Roll against the truth.** Let $\theta = 0.6$ cents and $\phi = 0.4$ cents. The true spread is $2 \times (0.6 + 0.4) = 2.0$ cents. The covariance is $-0.4 \times 1.0 = -0.4$. The Roll estimate is $2\sqrt{0.4} = 1.26$ cents. It misses more than a third of the spread.

## Common Mistakes

The three most common mistakes come first.

- **"The spread is the market maker's profit."** The maker keeps only the realised spread. The rest goes to informed traders. In a competitive market the realised spread just covers costs and risk.
- **Using the quoted spread as your trading cost.** Small orders can trade inside the quotes. Large orders walk the book and move the price. Use the effective spread for small trades and an impact model for large ones ([[Market Impact Models]]).
- **Mixing up temporary and permanent effects.** After a trade, only the temporary part reverses. A backtest that assumes that the price returns to the old mid is too optimistic. A backtest that treats the whole spread as a permanent move is too pessimistic.
- **Quoting a realised spread with no horizon.** The number changes with the horizon. A 5-second number and a 5-minute number are different measures.
- **Trusting the Roll estimator.** It assumes no information in trades and no pattern in trade directions. Both fail in real data, and both make it too low. If the covariance is positive, the estimator does not exist.
- **"Adverse selection means illegal insiders."** It means any trader with a better short-term forecast. A fast trader who reacts to public news counts. So does a fund with good alpha.
- **Forgetting the tick.** In a cheap stock the spread can be stuck at one tick. Then it says little about the three components.
- **Comparing spreads in cents.** A 1-cent spread is 20 bps at \$5 and 0.2 bps at \$500.

## Python

```python
import numpy as np

# 1. Glosten-Milgrom quotes: the value is v_low or v_high, a share alpha of traders knows which
def gm_quotes(v_low, v_high, alpha, prior_high=0.5):
    p_buy_high, p_buy_low = (1 + alpha) / 2, (1 - alpha) / 2    # chance that the next trade is a buy
    post_buy = prior_high * p_buy_high / (prior_high * p_buy_high + (1 - prior_high) * p_buy_low)
    post_sell = prior_high * (1 - p_buy_high) / (prior_high * (1 - p_buy_high) + (1 - prior_high) * (1 - p_buy_low))
    ask = v_low + (v_high - v_low) * post_buy                   # expected value given a buy
    bid = v_low + (v_high - v_low) * post_sell                  # expected value given a sell
    return bid, ask

for alpha in (0.0, 0.2, 0.5, 1.0):
    bid, ask = gm_quotes(98, 102, alpha)
    print(f"informed share {alpha:.0%}: bid {bid:.2f}, ask {ask:.2f}, spread {ask - bid:.2f}")

# 2. Simulate trades with a known split of the half-spread (all numbers in cents)
rng = np.random.default_rng(3)
n, theta, phi, news_sd = 200_000, 0.6, 0.4, 1.0     # theta: adverse selection, phi: costs and inventory
d = rng.choice([-1.0, 1.0], size=n)                 # +1 = the taker buys, -1 = the taker sells
news = rng.normal(0, news_sd, size=n)               # public news between trades
mid_before = np.cumsum(news) + np.r_[0, np.cumsum(theta * d)[:-1]]   # mid just before each trade
price = mid_before + (theta + phi) * d              # buys trade above the mid, sells below

k = 5                                               # measure the "later" mid 5 trades after
eff = (d * (price - mid_before))[:-k].mean()
real = (d[:-k] * (price[:-k] - mid_before[k:])).mean()
impact = (d[:-k] * (mid_before[k:] - mid_before[:-k])).mean()
print(f"effective half-spread {eff:.3f} = realised {real:.3f} + price impact {impact:.3f}")

# 3. Recover the two parts from prices and trade directions only (Glosten-Harris regression)
dp = np.diff(price)
X = np.column_stack([d[1:], d[1:] - d[:-1]])
theta_hat, phi_hat = np.linalg.lstsq(X, dp, rcond=None)[0]
print(f"regression: adverse selection {theta_hat:.3f} (true {theta}), costs and inventory {phi_hat:.3f} (true {phi})")

# 4. The Roll estimator sees only part of the spread when trades carry information
cov = np.cov(dp[1:], dp[:-1])[0, 1]
print(f"true spread {2 * (theta + phi):.2f}, Roll estimate {2 * np.sqrt(-cov):.2f}, "
      f"theory 2*sqrt(phi*(theta+phi)) = {2 * np.sqrt(phi * (theta + phi)):.2f}")

assert abs(eff - (real + impact)) < 1e-9 and abs(theta_hat - theta) < 0.02 and abs(phi_hat - phi) < 0.02
```

Expected output:
```
informed share 0%: bid 100.00, ask 100.00, spread 0.00
informed share 20%: bid 99.60, ask 100.40, spread 0.80
informed share 50%: bid 99.00, ask 101.00, spread 2.00
informed share 100%: bid 98.00, ask 102.00, spread 4.00
effective half-spread 1.000 = realised 0.397 + price impact 0.603
regression: adverse selection 0.598 (true 0.6), costs and inventory 0.401 (true 0.4)
true spread 2.00, Roll estimate 1.26, theory 2*sqrt(phi*(theta+phi)) = 1.26
```
What it shows:
- **Part 1.** The spread equals the informed share times the value gap: 0.80 at 20%, 2.00 at 50%, 4.00 at 100%.
- **Part 2.** The effective half-spread of 1.0 cent splits into about 0.4 kept by the maker and 0.6 of price impact.
- **Part 3.** A regression on trade directions recovers the two parts from prices alone.
- **Part 4.** The Roll estimator gives 1.26 cents when the true spread is 2.00 cents. It sees the temporary part well and the permanent part badly.

## Why a Quant Cares

- **The spread is the floor of your cost model.** A taker pays at least the effective half-spread on each trade. Size adds impact on top ([[Transaction Cost Analysis]], [[Square-Root Impact Law]]).
- **Your alpha makes you the informed trader.** If your signal is right, the price moves your way after you trade. That is price impact, seen from the other side. Makers respond with wider quotes or less size.
- **Short-term reversal is pay for liquidity.** A stock that fell on heavy selling tends to come back a little. That bounce is the inventory part of the spread, earned by whoever bought. A reversal signal earns the same pay, and it loses it in costs if you cross the spread ([[Short-Term Reversal]]).
- **Clean returns.** Trade prices contain the bounce. At short horizons it adds false reversal and extra volatility. Use mids ([[Tick Data and Bar Construction]]).
- **Liquidity changes with the regime.** In stress, volatility and adverse selection rise together. Costs jump when you most want to trade ([[Regime Changes and Non-Stationarity]]).
- **Universe and capacity.** The relative spread is a standard filter for a tradable universe ([[Universe Construction]], [[Liquidity Measures]]).
- **Prediction markets.** The same three parts explain the wide spreads there, and they tell a maker where to quote ([[Market Making in Prediction Markets]]).
- **Interviews.** Expect "why does a spread exist?", the three components, and a small Bayes calculation of the kind in the card example.

## Interview Questions

> [!question]- Explain from the basics why a bid-ask spread exists.
> A trader who wants to trade now needs someone who is ready on the other side. That party is a market maker. The spread is the maker's pay, and it covers three things. The first is order-processing costs, such as fees and systems. The second is inventory risk: the price can move while the maker holds the position. The third is adverse selection: some traders know more, and the maker loses to them. Competition pushes the spread down until it just covers these three.

> [!question]- Can there be a spread if the market maker has no costs and does not care about risk?
> Yes. This is the Glosten-Milgrom result. Suppose some traders know the true value. They buy when the value is high. So the average value on the occasions when the maker sells is above the plain average. To break even, the maker sets the ask at the expected value given a buy. The bid is the expected value given a sell. The gap between the two is a spread that comes from information alone.

> [!question]- A stock is worth 98 or 102 with equal chance. 20% of traders know the value. The others buy or sell at random. What are the bid and the ask?
> A buy comes with probability 0.6 if the value is 102 and 0.4 if it is 98. With equal priors, $P(102 \mid \text{buy}) = 0.6$. The ask is $0.6 \times 102 + 0.4 \times 98 = 100.40$. By symmetry the bid is 99.60. The spread is 0.80, which is $\alpha (V_H - V_L) = 0.2 \times 4$. Follow-up: after a buy, the maker's expected value becomes 100.40, the old ask. If the informed share rises to 50%, the spread rises to 2.00.

> [!question]- The mid is 20.00. A trader buys at 20.02. Five minutes later the mid is 20.01. Split the cost.
> The effective half-spread is $20.02 - 20.00 = 2$ cents. The price impact is $20.01 - 20.00 = 1$ cent. The realised half-spread is $20.02 - 20.01 = 1$ cent. The taker paid 2 cents. The maker kept 1 cent, for costs and inventory risk. The other cent is information that the trade put into the price. I would state the 5-minute horizon with the result, because the split changes with it.

> [!question]- Why are spreads wider before an earnings release and just after the open?
> At these times the maker fears informed traders most. News is about to arrive or has arrived overnight. So the chance that the next trader knows more is high, and the possible price move is large. Both raise the adverse-selection part. Volatility is also high, which raises the inventory part. After the news is in the price, the spread narrows again.

> [!question]- What breaks in the Roll estimator if trades carry information? What if trade directions are persistent?
> The Roll model says that the covariance of consecutive price changes is $-S^2/4$. This needs two assumptions: no information in trades, and independent trade directions.
> - **Information.** If each trade moves the value by $\theta$ for good, only the temporary part $\phi$ reverses. The covariance is $-\phi(\theta + \phi)$. The estimator gives $2\sqrt{\phi(\theta + \phi)}$, below the true $2(\theta + \phi)$.
> - **Persistence.** If buys tend to follow buys, the price bounces less often. The covariance shrinks by the factor $(1 - \rho)^2$, where $\rho$ is the autocorrelation of the directions. The estimator is too low again.
>
> In both cases the Roll number is a lower bound at best. With a positive covariance it does not exist.

> [!question]- After your fund buys, the price usually keeps rising. What does a market maker conclude, and what happens to your costs?
> The maker concludes that our orders are informed. Selling to us loses money on average, because the price impact is larger than the spread that the maker earns. Where makers can identify the flow, they quote us wider or show less size. In an anonymous order book they cannot pick us out. But our own early orders move the price, so our later orders fill at worse prices. The practical answers are to trade more patiently, to hide the pattern of our orders, and to include this impact in the cost model.

> [!question]- Short-term reversal strategies buy recent losers. How does this relate to the spread?
> A stock that fell under selling pressure is partly below its value. The makers who absorbed the selling lowered their quotes to manage inventory. When the pressure ends, the price comes back. That return is the inventory part of the spread. A reversal strategy earns it by buying what others had to sell, so it acts as a liquidity provider. Two cautions apply. Bid-ask bounce in closing prices creates false reversal profit. And if the strategy crosses the spread to trade, it pays away much of what it earns.

## Flashcards
#flashcards/microstructure

What are the three components of the bid-ask spread?::Order-processing costs, inventory risk and adverse selection (losses to better-informed traders).

Which components of the spread are temporary, and which is permanent?::Order processing and inventory are temporary: the price comes back. Adverse selection is permanent: the price stays moved.

Define the effective half-spread.::$d_t (p_t - m_t)$: the trade price against the mid just before the trade, signed so that it is a cost for buys and sells.

State the identity that splits the effective spread.::Effective half-spread = realised half-spread + price impact.

What do the realised spread and the price impact each estimate?
?
Realised spread: what the maker keeps, for order processing, inventory and profit. Price impact: the adverse-selection part, the information in the trade.

Glosten-Milgrom: how does a competitive maker set the ask and the bid?::Ask = expected value given a buy. Bid = expected value given a sell.

Two equally likely values $V_L$ and $V_H$, informed share $\alpha$. What is the spread?::$\alpha (V_H - V_L)$: the share of informed traders times the size of their information.

Why can a spread exist with zero costs and a risk-neutral maker?::Buyers are more often informed when the value is high. So the expected value given a buy is above the plain expected value, and the maker must sell above it to break even.

Roll estimator and its main weakness::$\hat S = 2\sqrt{-\text{Cov}(\Delta p_t, \Delta p_{t-1})}$. It captures only the temporary part, so it understates the spread when trades carry information or directions persist.

Name four things that widen a spread.::Higher volatility, lower trading volume, a low share price (large relative tick), and expected news or market stress.

In the Glosten-Harris model, what are $\theta$ and $\phi$?::$\theta$ is the permanent price move per trade (adverse selection). $\phi$ is the temporary part (order processing and inventory). The half-spread is $\theta + \phi$.

## Related
- [[Limit Order Books]]: where the bid, the ask and the depth come from.
- [[Market Makers and Liquidity Provision]]: the business that the spread pays for.
- [[Adverse Selection and Informed Trading]]: the Glosten-Milgrom and Kyle models in depth.
- [[Liquidity Measures]]: the spread next to other measures of liquidity.
- [[Market Impact Models]] and [[Square-Root Impact Law]]: the cost of size beyond the spread.
- [[Transaction Cost Analysis]]: measuring what your own trades cost.
- [[Order Flow Imbalance]]: how the direction of trades moves prices.
- [[Short-Term Reversal]]: the inventory part of the spread as a return source.
- [[Intraday Patterns]]: how spreads change through the day.
- [[Conditional Expectation]] and [[Bayes Theorem]]: the tools behind the adverse-selection quotes.
- [[OLS Regression]]: the tool behind the trade-indicator model.
- [[Market Making in Prediction Markets]]: the same three components on event contracts.

## Sources
- [[Trading and Exchanges]]: plain-language chapters on dealers, spreads and informed trading.
- H. Demsetz, "The Cost of Transacting", *Quarterly Journal of Economics* (1968): the spread as the price of immediacy.
- R. Roll, "A Simple Implicit Measure of the Effective Bid-Ask Spread in an Efficient Market", *Journal of Finance* (1984).
- H. Stoll, "The Supply of Dealer Services in Securities Markets", *Journal of Finance* (1978): the inventory view.
- T. Ho and H. Stoll, "Optimal Dealer Pricing under Transactions and Return Uncertainty", *Journal of Financial Economics* (1981).
- L. Glosten and P. Milgrom, "Bid, Ask and Transaction Prices in a Specialist Market with Heterogeneously Informed Traders", *Journal of Financial Economics* (1985).
- A. Kyle, "Continuous Auctions and Insider Trading", *Econometrica* (1985).
- L. Glosten and L. Harris, "Estimating the Components of the Bid/Ask Spread", *Journal of Financial Economics* (1988).
- R. Huang and H. Stoll, "The Components of the Bid-Ask Spread: A General Approach", *Review of Financial Studies* (1997).
- A. Madhavan, M. Richardson and M. Roomans, "Why Do Security Prices Change? A Transaction-Level Analysis of NYSE Stocks", *Review of Financial Studies* (1997).
- M. Avellaneda and S. Stoikov, "High-Frequency Trading in a Limit Order Book", *Quantitative Finance* (2008): quotes that shift with inventory.
- C. Lee and M. Ready, "Inferring Trade Direction from Intraday Data", *Journal of Finance* (1991).
- S. Nagel, "Evaporating Liquidity", *Review of Financial Studies* (2012): short-term reversal as the return to liquidity provision.

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
