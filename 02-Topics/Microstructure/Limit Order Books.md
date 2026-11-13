---
type: topic
subject: microstructure
phase: 5
order: 1
sprint: 8
sprint_order: 97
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
prerequisites: []
aliases: ["LOB", "Order Book", "Limit Order Book", "CLOB", "Price-Time Priority"]
---
# Limit Order Books

> [!summary] TL;DR
> A **limit order book** is the exchange's live list of all buy and sell orders that wait for a trade in one instrument. The orders are sorted by price, and then by arrival time. The best buy price is the **bid**. The best sell price is the **ask**. The gap between them is the **spread**. A trader in a hurry takes the best waiting price and pays about half the spread. A large order "walks the book" and pays more. For a researcher, the book is where trading costs come from. It is also the raw data for short-horizon signals such as queue imbalance.

## Intuition

**The big idea.** Buyers and sellers do not arrive at the same moment. So an exchange keeps a public waiting list. Patient traders write down a price and wait. Traders in a hurry trade at once with the best price on the list. That list is the **limit order book**.

**Why it matters.** Every price you see comes from this list. The list decides what you pay to trade now. It also decides how much more you pay for a large order. A backtest that ignores it overstates the profit.

**A real-life analogy.** Think of a notice board for second-hand concert tickets. Sellers pin notes: "I sell at \$101." Buyers pin notes: "I buy at \$99." Nothing happens while the best notes do not meet. Then a fan in a hurry walks up and takes the cheapest "sell" note. The fan pays \$101, and the note comes down. A fan who needs five tickets also takes the next notes, at \$102 and \$103.

## Simple Example

Here is the book of one stock at one moment.

| Side | Price | Shares waiting | |
|---|---|---|---|
| Sell | 10.04 | 400 | |
| Sell | 10.03 | 500 | |
| Sell | 10.02 | 300 | |
| Sell | **10.01** | 200 | ← cheapest seller |
| Buy | **10.00** | 400 | ← highest buyer |
| Buy | 9.99 | 600 | |
| Buy | 9.98 | 1,000 | |
| Buy | 9.97 | 500 | |

The cheapest seller asks 10.01. The highest buyer offers 10.00. The gap is 1 cent, and the middle is 10.005.

**You want 400 shares now.** Only 200 shares wait at 10.01. You take those. Then you take 200 of the shares at 10.02.

- You pay $200 \times 10.01 + 200 \times 10.02 = 2{,}002 + 2{,}004 = 4{,}006$.
- Your average price is $4{,}006 / 400 = 10.015$.
- That is 1 cent above the middle price. On a \$10 share, 1 cent is 0.1%.

After your trade the cheapest seller is at 10.02, with 100 shares left. The gap is now 2 cents.

**Or you wait.** You write "I buy 400 at 10.00" and join the list. You stand behind the 400 shares that are already there. If sellers come, you pay 10.00, not 10.015. But maybe no seller comes. Then the price moves up without you.

That is the choice in every trade. Pay to trade now, or wait and maybe not trade.

## Building Blocks

Five simple ideas are enough.

**1. An order is an instruction to trade.** It has a side (buy or sell), a size (how many shares) and usually a price. Example: "buy 400 shares at 10.00 or less".

**2. Limit order and market order.** A **limit order** names the worst price that you accept. If nobody takes that price now, the order waits in the book. A **market order** has no price. It says "trade now at the best price that is there". Example: a limit order to buy at 10.00 waits. A market order to buy trades at 10.01 at once. See [[Order Types]].

**3. Bid, ask, spread and mid.** The **bid** is the highest price among the waiting buy orders. The **ask** is the lowest price among the waiting sell orders. The **spread** is the ask minus the bid. The **mid** is the point halfway between them. Example: bid 10.00 and ask 10.01 give a spread of 1 cent and a mid of 10.005. See [[Bid-Ask Spread Components]].

**4. Tick size and basis points.** The **tick size** is the smallest allowed price step. US stocks above \$1 are quoted in steps of 1 cent. A **basis point** (bp) is 0.01%. It lets you compare costs across stocks with different prices. Example: 1 cent on a \$10 stock is 10 bps. One cent on a \$200 stock is 0.5 bps.

**5. Makers, takers and liquidity.** An order that waits in the book **adds liquidity**. Its sender is a **maker**. An order that trades at once **takes liquidity**. Its sender is a **taker**. **Liquidity** means how much you can trade quickly without moving the price. Example: in the book above, a buyer can take 200 shares before the price moves. See [[Market Makers and Liquidity Provision]] and [[Liquidity Measures]].

## How It Works

### Two sorted queues with a gap between them
The book has two sides. The buy orders are sorted from the highest price down. The sell orders are sorted from the lowest price up. Each price with waiting orders is a **price level**. The number of shares that wait at a level is its **depth**.

![[Attachments/Limit Order Books/book-ladder.svg]]
*What to notice: the two sides never overlap. The highest bid is below the lowest ask, and the mid sits in the gap. The bars are not equal. Here the bid side holds more shares than the ask side.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
>
> asks = [(10.01, 200), (10.02, 300), (10.03, 500), (10.04, 400)]   # (price, shares), best first
> bids = [(10.00, 400), (9.99, 600), (9.98, 1000), (9.97, 500)]
>
> fig, ax = plt.subplots(figsize=(8.2, 4.4))
> ax.barh([p for p, _ in asks], [q for _, q in asks], height=0.0072, color=ORANGE, label="Asks (sell orders that wait)")
> ax.barh([p for p, _ in bids], [q for _, q in bids], height=0.0072, color=BLUE, label="Bids (buy orders that wait)")
> for p, q in asks + bids:
>     ax.text(q + 15, p, f"{q:,}", va="center", color=INK2, fontsize=10)
> ax.axhline(10.005, color=MUTED, lw=1.5)
> ax.text(1180, 10.0062, "mid 10.005 · spread 1 cent", ha="right", va="bottom", color=INK2, fontsize=10)
> ax.text(290, 10.01, "← best ask", va="center", color=INK, fontsize=10.5)
> ax.text(490, 10.00, "← best bid", va="center", color=INK, fontsize=10.5)
> ax.set_yticks([p for p, _ in asks + bids]); ax.set_yticklabels([f"{p:.2f}" for p, _ in asks + bids])
> ax.set_xlim(0, 1200); ax.set_ylim(9.963, 10.047)
> ax.set_xlabel("Shares waiting at each price"); ax.set_ylabel("Price")
> ax.grid(axis="y", visible=False)
> ax.set_title("A limit order book: two queues with a gap between them")
> ax.legend(loc="lower right")
> save(fig, "Limit Order Books", "book-ladder")
> ```

Why is there always a gap? Suppose a buyer offers 10.01 while a seller asks 10.01. The two orders agree on a price, so they trade at once and leave the book. Only orders that do not agree stay. So the waiting bids are always below the waiting asks.

### The matching rule: price first, then time
The exchange runs a program called the **matching engine**. It decides who trades with whom. Most stock exchanges use **price-time priority**:
1. **Price.** The best price trades first. For sellers that is the lowest ask. For buyers it is the highest bid.
2. **Time.** At the same price, the order that arrived first trades first.

Example: Ana and Ben both want to sell at 10.01. Ana's order arrived first. A buyer takes 100 shares. Ana sells, and Ben still waits.

Two things follow from this rule.
- To get ahead of a queue, you must offer a better price by at least one tick.
- At one price, an early place in the queue has value. Traders compete for it with speed.

*Not every market uses time priority. Some futures markets use **pro-rata** matching. There, the orders at the best price share an incoming trade in proportion to their size.*

```mermaid
flowchart TD
    N["A new order arrives"] --> M{"Can it trade now?<br>A market order, or a limit price<br>that reaches the other side"}
    M -- no --> W["It waits in the book,<br>at the back of the queue at its price"]
    M -- yes --> T["It trades with the best price on the other side.<br>The oldest order at that price goes first."]
    T --> R{"Shares left over?"}
    R -- no --> D["Done"]
    R -- "yes, and the next price is acceptable" --> T
    R -- "yes, but the limit price is reached" --> W
    W --> C["Later it trades,<br>or its owner cancels it"]
```

### Three events change the book

| Event | What it does to the book |
|---|---|
| A new limit order that cannot trade now | Adds shares at the back of the queue at its price |
| A market order, or a **marketable limit order** (a limit order whose price reaches the other side) | Removes shares from the front of the best queue. This is a trade. |
| A cancel | Removes a waiting order from any place in its queue |

Most messages in a modern stock market are new orders and cancels. Trades are the minority. Most orders are cancelled before they trade. So the book is a moving target, not a fixed price list.

### Walking the book: what size costs
A small market order trades at the best price. Against the mid, it pays half the spread. A larger order uses up the best level and continues at the next one. This is called **walking the book**. Each extra level makes the average price worse.

Move the slider to send a market order. Watch which levels it uses, the average price and the cost in basis points. Tick the box to sell.

```dataviewjs
// Try it: send a market order of any size and watch it walk the book.
const dark = document.body.classList.contains("theme-dark");
const C = dark
  ? { bid: "#3987e5", ask: "#d95926", taken: "#898781", ink: "#f0efec", ink2: "#c3c2b7",
      grid: "#2c2c2a", surface: "#1a1a19", ring: "rgba(255,255,255,0.10)" }
  : { bid: "#2a78d6", ask: "#eb6834", taken: "#898781", ink: "#0b0b0b", ink2: "#52514e",
      grid: "#e1e0d9", surface: "#fcfcfb", ring: "rgba(11,11,11,0.10)" };
const root = dv.container.createDiv();
root.style.cssText = `position:relative;max-width:580px;padding:12px 14px;border-radius:8px;background:${C.surface};` +
  `border:1px solid ${C.ring};color:${C.ink};font:13px system-ui,-apple-system,"Segoe UI",sans-serif`;

const controls = root.createDiv();
controls.style.cssText = `display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center;color:${C.ink2}`;
const sWrap = controls.createEl("label");
sWrap.style.cssText = "display:flex;gap:6px;align-items:center;flex:1 1 260px";
sWrap.createSpan({ text: "Order size" });
const sizeIn = sWrap.createEl("input", { type: "range" });
Object.assign(sizeIn, { min: 0, max: 1600, step: 50, value: 400 });
sizeIn.style.cssText = "flex:1;min-width:80px";
const sizeOut = sWrap.createSpan();
sizeOut.style.cssText = `min-width:6em;color:${C.ink};font-variant-numeric:tabular-nums`;
const cWrap = controls.createEl("label");
cWrap.style.cssText = "display:flex;gap:6px;align-items:center";
const sellBox = cWrap.createEl("input", { type: "checkbox" });
cWrap.createSpan({ text: "Sell (not buy)" });

const legend = root.createDiv();
legend.style.cssText = `display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 2px;color:${C.ink2};font-size:12px`;
[[C.ask, "asks"], [C.bid, "bids"], [C.taken, "taken by your order"]].forEach(([color, text]) => {
  const s = legend.createSpan();
  s.innerHTML = `<svg width="12" height="12"><rect width="12" height="12" rx="2" fill="${color}"/></svg> `;
  s.appendText(text);
});

const ASKS = [[10.01, 200], [10.02, 300], [10.03, 500], [10.04, 400]];   // best price first
const BIDS = [[10.00, 400], [9.99, 600], [9.98, 1000], [9.97, 500]];
const MID = 10.005, ROWS = [...ASKS].reverse().map(l => [...l, true]).concat(BIDS.map(l => [...l, false]));
const NS = "http://www.w3.org/2000/svg", W = 540, rowH = 26, top = 6, H = top + 8 * rowH + 6, x0 = 52, x1 = 400;
const sx = q => x0 + (x1 - x0) * q / 1000;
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
const marks = mk("g", {});
const tip = root.createDiv();
tip.style.cssText = `position:absolute;pointer-events:none;display:none;padding:6px 8px;border-radius:6px;` +
  `background:${C.surface};border:1px solid ${C.ring};box-shadow:0 2px 8px rgba(0,0,0,.15);color:${C.ink};` +
  `font-size:12px;line-height:1.4;white-space:nowrap`;
const readout = root.createDiv();
readout.style.cssText = `margin-top:4px;color:${C.ink2};line-height:1.55`;

function draw() {
  const size = Number(sizeIn.value), sell = sellBox.checked, levels = sell ? BIDS : ASKS;
  sizeOut.textContent = `${size} shares`;
  const taken = new Map();
  let left = size, paid = 0;
  for (const [p, q] of levels) { const t = Math.min(q, left); taken.set(p, t); left -= t; paid += t * p; }
  const filled = size - left;
  marks.replaceChildren();
  ROWS.forEach(([p, q, isAsk], i) => {
    const y = top + i * rowH, t = isAsk === !sell ? (taken.get(p) || 0) : 0;
    mk("text", { x: x0 - 8, y: y + 17, "text-anchor": "end", fill: C.ink2, "font-size": 12 }, marks).textContent = p.toFixed(2);
    if (t > 0) mk("rect", { x: x0, y: y + 3, width: sx(t) - x0, height: rowH - 6, fill: C.taken }, marks);
    if (q > t) mk("rect", { x: sx(t), y: y + 3, width: sx(q) - sx(t), height: rowH - 6, fill: isAsk ? C.ask : C.bid }, marks);
    mk("text", { x: sx(q) + 8, y: y + 17, fill: C.ink2, "font-size": 12 }, marks).textContent =
      t > 0 ? `${q - t} left of ${q}` : `${q}`;
    const hit = mk("rect", { x: 0, y, width: W, height: rowH, fill: "transparent" }, marks);
    hit.addEventListener("mouseenter", () => {
      tip.innerHTML = `<b>${p.toFixed(2)} ${isAsk ? "ask" : "bid"}</b><br>${q} shares waiting<br>${t} taken by your order`;
      const box = svg.getBoundingClientRect(), rbox = root.getBoundingClientRect(), k = box.width / W;
      tip.style.left = `${box.left - rbox.left + (x1 - 60) * k}px`;
      tip.style.top = `${box.top - rbox.top + (y - 8) * k}px`;
      tip.style.display = "block";
    });
    hit.addEventListener("mouseleave", () => { tip.style.display = "none"; });
  });
  mk("line", { x1: x0, x2: W - 6, y1: top + 4 * rowH, y2: top + 4 * rowH, stroke: C.ink2, "stroke-width": 1 }, marks);
  mk("text", { x: W - 6, y: top + 4 * rowH - 5, "text-anchor": "end", fill: C.ink2, "font-size": 11 }, marks).textContent = "mid 10.005";

  const line = (text, strong) => {
    const d = readout.createDiv({ text });
    if (strong) d.style.cssText = `color:${C.ink};font-weight:600`;
  };
  readout.replaceChildren();
  if (filled === 0) { line("Move the slider to send a market order.", true); return; }
  const avg = paid / filled, cost = (sell ? MID - avg : avg - MID);
  line(`${sell ? "Sell" : "Buy"} ${size} now: ${filled} shares fill at an average price of ${avg.toFixed(4)}.`, true);
  line(`Cost against the mid: ${(cost * 100).toFixed(2)} cents per share = ${(1e4 * cost / MID).toFixed(1)} bps. ` +
    `Half the spread alone is 5.0 bps.`);
  const rest = levels.find(([p, q]) => q > taken.get(p));
  const bid = sell ? (rest ? rest[0] : null) : BIDS[0][0], ask = sell ? ASKS[0][0] : (rest ? rest[0] : null);
  const gap = rest ? Math.round((ask - bid) * 100) : 0;
  line(rest ? `After the trade: best bid ${bid.toFixed(2)}, best ask ${ask.toFixed(2)}, spread ${gap} cent${gap === 1 ? "" : "s"}.`
    : `After the trade: no displayed ${sell ? "bids" : "asks"} are left.`);
  if (left > 0) line(`Only ${filled} shares are displayed on this side. ${left} shares do not fill.`);
}
sizeIn.addEventListener("input", draw);
sellBox.addEventListener("change", draw);
draw();
```

The displayed book is not the whole truth. Keep three limits in mind.
- **Hidden liquidity.** Some orders show only a part of their size. These are **iceberg orders**. Some orders do not show at all. So the real depth can be larger than the display.
- **Many venues.** A US stock trades on many exchanges at once. Each exchange has its own book. The best bid and the best ask across all of them form the **NBBO** (national best bid and offer). See [[Market Structure and Venues]].
- **The book reacts.** Other traders can cancel before your order arrives. After your trade, new orders refill the book. So the cost of a large order is more than a sweep of one snapshot. See [[Market Impact Models]].

For these reasons, nobody sends a large order in one piece. An execution algorithm cuts it into small pieces over time. See [[Execution Algorithms]].

### Waiting in the queue: the price of patience
A limit order saves the spread. You buy at the bid, and the taker pays the ask. But patience has two costs.

- **You may not trade.** The price can move away while you wait. Then you must chase it at a worse price. This is **non-execution risk**.
- **You trade at the wrong moments.** Your buy order fills when someone sells to you. Sellers come in force when the price is about to fall. So a fill is bad news on average. This is **adverse selection**. See [[Adverse Selection and Informed Trading]].

One way to see it: a limit order is a free option that you give to the market. Anyone can trade against your price when news makes it stale.

**Queue position changes the odds.** At the front of the queue, small ordinary trades fill you. At the back, you fill only when the whole level is used up. That usually happens when the price is moving through your level. So the front of the queue gets the good fills, and the back gets the bad ones.

**The tick size sets the game.** Compare the tick with the share price.
- **Large-tick stock.** A \$5 stock with a 1-cent tick cannot have a spread below 20 bps. The spread is usually stuck at one tick. Queues are long, and a place at the front is valuable.
- **Small-tick stock.** A \$500 stock can quote a spread of 0.2 bps. To get ahead, a trader improves the price by one tick. So levels are thin, the spread is several ticks wide, and queue position matters less.

### What the book says about the next price move
Look at the two best queues. Suppose 800 shares wait at the bid and 200 at the ask. The ask queue needs only 200 shares of buying to empty. Then the ask moves up one tick. The bid queue needs 800 shares of selling. So the price is more likely to tick up than down.

**Queue imbalance** measures this. It is the bid size minus the ask size, divided by their sum. It runs from −1 (all the size is on the ask) to +1 (all the size is on the bid).

![[Attachments/Limit Order Books/imbalance-race.svg]]
*What to notice: this is a simulation of a race between two queues. The queue that empties first lets the price move. The chance of an up-move rises with the imbalance, and faster than the simple rule of thumb says. Real data show the same direction, with more noise.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> rng = np.random.default_rng(11)
> total, n_paths = 40, 20_000
> bid0 = np.arange(4, 37, 4)                      # bid queue at the start: 4, 8, ..., 36 (ask = 40 - bid)
> p_up = []
> for b0 in bid0:
>     bid = np.full(n_paths, b0); ask = np.full(n_paths, total - b0)
>     alive = np.ones(n_paths, dtype=bool)
>     while alive.any():
>         k = alive.sum()
>         side = rng.random(k) < 0.5              # which queue the next event hits
>         step = np.where(rng.random(k) < 0.55, -1, 1)   # 55%: a trade or cancel removes one; 45%: a new order adds one
>         idx = np.flatnonzero(alive)
>         bid[idx[side]] += step[side]
>         ask[idx[~side]] += step[~side]
>         alive[idx] = (bid[idx] > 0) & (ask[idx] > 0)
>     p_up.append((ask == 0).mean())              # the ask queue emptied first, so the price ticks up
> imb = (bid0 - (total - bid0)) / total
>
> fig, ax = plt.subplots(figsize=(7.4, 4.2))
> ax.plot([-1, 1], [0, 1], color=MUTED, lw=1.5, label="Rule of thumb: bid size / (bid size + ask size)")
> ax.plot(imb, p_up, color=BLUE, label="Simulated race between the two queues"); dots(ax, imb, p_up, BLUE)
> ax.axhline(0.5, color=AXIS, lw=1); ax.axvline(0, color=AXIS, lw=1)
> ax.text(-0.97, 0.53, "← ask queue is larger", color=INK2, fontsize=10)
> ax.text(0.97, 0.53, "bid queue is larger →", color=INK2, fontsize=10, ha="right")
> ax.set_xlim(-1, 1); ax.set_ylim(0, 1)
> ax.set_xlabel("Queue imbalance  (bid size − ask size) / (bid size + ask size)")
> ax.set_ylabel("P(next price move is up)")
> ax.set_title("The side with the shorter queue tends to give way first")
> ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=1)
> save(fig, "Limit Order Books", "imbalance-race")
> ```

Studies of real order books find the same effect. It is strongest in large-tick stocks. But be careful with it.
- **The move is small.** The expected move is usually less than the spread. You cannot buy at the ask and sell at the bid to collect it.
- **It is fast.** The signal lasts for seconds or less.
- **It can be faked.** A trader can post large orders with no intention to trade, to push the imbalance. This is **spoofing**, and it is illegal.

So queue imbalance does not give a stand-alone strategy to a slow trader. It helps with timing: when to cross the spread and when to wait. Market makers use it to shift their quotes. See [[Order Flow Imbalance]].

### Auctions: when there is no continuous book
The book runs continuously for most of the day. At the open and at the close, many exchanges run a **call auction**. Orders collect for some time without trading. Then the exchange finds the one price that matches the most shares. All matched orders trade at that price.

The closing auction sets the official closing price. Index funds trade there. Most daily backtests also use that price. So a strategy that "trades at the close" really trades in the closing auction.

### Data levels: L1, L2 and L3

| Level | What you see | What it is good for |
|---|---|---|
| **L1** (top of book) | Best bid, best ask and their sizes | Spreads, mid prices, simple cost models |
| **L2** (market by price) | Total size at each price level | Depth, the cost of walking the book |
| **L3** (market by order) | Every single order, with its place in the queue | Queue position, fill simulation for limit orders |

A mid-frequency researcher mostly needs L1 history and volumes, as inputs to a cost model. L2 and L3 matter for execution research and for high-frequency work. See [[Tick Data and Bar Construction]].

### Two examples
- **Equity, mid-frequency.** Your signal expects 20 bps over a week. The stock has a spread of 6 bps. You take liquidity to enter and to exit, so you pay 3 bps each way. That is 6 bps, or 30% of the expected gain, before any market impact. Now take a \$5 stock with a 1-cent tick. Its spread is at least 20 bps, so the whole gain is gone. This is one reason why a research universe drops cheap and illiquid stocks ([[Universe Construction]]).
- **Prediction market.** Kalshi and Polymarket also run limit order books. One book serves both YES and NO. A bid of 45 cents for NO is the same order as an offer of YES at 55 cents. Prices live between 0 and 100 cents, and the tick is 1 cent in most markets. On a 5-cent contract, one tick is 20% of the price. The books are thin. A few hundred dollars can use up the best level. *Research caveat: free history often has trades or price candles only. Without stored book snapshots, you cannot know what you could have traded* ([[Prediction Market Data]], [[Prediction Market Arbitrage]]).

> [!tip] Explain it back (about 30 seconds)
> "A limit order book is the exchange's list of orders that wait to trade. Buyers who are willing to wait post bids. Sellers who are willing to wait post asks. The highest bid is always below the lowest ask, and the gap is the spread. If I want to trade now, I send a market order. It takes the best price on the other side, so I pay about half the spread against the mid. If my order is larger than the best level, it walks to worse prices. If I am patient, I post a limit order and join a queue. The exchange fills the best price first, and at one price the oldest order first. Waiting saves the spread. But I may not trade, and I tend to get filled when the price is about to move against me. For research, the book gives me trading costs, and the sizes at the best bid and ask hint at the next small price move."

## Definition and Key Results

**Limit order book.** For one instrument at one time, the book is the set of all resting limit orders. Each order has a side, a price, a remaining size and an arrival time.

**1. Best quotes, spread and mid.**
$$b = \max(\text{prices of resting buy orders}) \qquad a = \min(\text{prices of resting sell orders})$$
$$s = a - b \qquad\qquad m = \frac{a + b}{2}$$
- **$b$:** the best bid, the highest price that a waiting buyer offers.
- **$a$:** the best ask, the lowest price that a waiting seller accepts.
- **$s$:** the quoted spread.
- **$m$:** the mid price.

In words: the bid and the ask are the two prices closest to each other, one from each side. The spread is the gap, and the mid is its centre.

**2. Relative spread.**
$$s_{\text{bps}} = 10^4 \times \frac{s}{m}$$
- **$s$:** the quoted spread in dollars.
- **$m$:** the mid price in dollars.
- **$10^4$:** converts a fraction into basis points.

In words: the spread as a share of the price. It lets you compare a \$5 stock with a \$500 stock.

**3. Average price of a market order that walks the book.**
$$\bar p(Q) = \frac{1}{Q} \sum_{k=1}^{K} p_k \, q_k \qquad \text{with} \quad \sum_{k=1}^{K} q_k = Q$$
- **$Q$:** the size of the market order.
- **$p_k$:** the price of level $k$, where $k = 1$ is the best level.
- **$q_k$:** the shares that the order takes at level $k$. It takes each level in full before it moves to the next.
- **$K$:** the last level that the order reaches.
- **$\bar p(Q)$:** the average price that the order gets.

In words: a size-weighted average of the prices of the levels that the order uses.

**4. Cost against the mid.**
$$c(Q) = 10^4 \times \frac{\bar p(Q) - m}{m} \ \text{ for a buy} \qquad\qquad c(Q) = 10^4 \times \frac{m - \bar p(Q)}{m} \ \text{ for a sell}$$
- **$\bar p(Q)$:** the average price from result 3.
- **$m$:** the mid price just before the order.
- **$c(Q)$:** the cost in basis points.

In words: how far from the mid your average price is, as a share of the price.

At the extremes: a very small order pays exactly half the relative spread. The cost then rises in steps as the order reaches deeper levels.

**5. Effective spread.**
$$s_{\text{eff}} = 2 \, d \, (p - m)$$
- **$p$:** the price of a trade.
- **$m$:** the mid price just before the trade.
- **$d$:** the direction of the taker, $+1$ for a buy and $-1$ for a sell.

In words: twice the distance between the trade price and the mid. It is the spread that the taker really paid.

The effective spread is below the quoted spread when a trade gets a price inside the quotes. It is above the quoted spread when the order walks the book.

**6. Queue imbalance.**
$$I = \frac{Q_b - Q_a}{Q_b + Q_a}$$
- **$Q_b$:** the size that waits at the best bid.
- **$Q_a$:** the size that waits at the best ask.
- **$I$:** the imbalance, between $-1$ and $+1$.

In words: the share of the top-of-book size that sits on the bid, rescaled so that zero means "balanced".

**7. Weighted mid.**
$$P_w = \frac{Q_b \, a + Q_a \, b}{Q_b + Q_a} = m + \frac{s}{2} \, I$$
- **$Q_b$, $Q_a$:** the sizes at the best bid and the best ask.
- **$a$, $b$:** the best ask and the best bid.
- **$m$, $s$, $I$:** the mid, the spread and the queue imbalance.

In words: a mid price that leans toward the side with the smaller queue. Each price gets the size of the opposite side as its weight.

Why this shape? A large bid queue is hard to use up, so the next move is more likely to be up. The weighted mid then moves toward the ask. At the extremes: $I = +1$ gives the ask, $I = -1$ gives the bid, and $I = 0$ gives the mid. People often call this the **microprice**.

**8. Bid-ask bounce (the Roll model).**
$$\text{Cov}(\Delta p_t, \Delta p_{t-1}) = -\frac{s^2}{4} \qquad\Longrightarrow\qquad s = 2\sqrt{-\text{Cov}(\Delta p_t, \Delta p_{t-1})}$$
- **$\Delta p_t$:** the change in the trade price from trade $t - 1$ to trade $t$.
- **$\text{Cov}$:** the covariance between one price change and the one before it.
- **$s$:** the spread, assumed constant.

In words: trade prices jump between the bid and the ask. A jump up is often followed by a jump down. So consecutive price changes are negatively correlated, even if the mid price is a pure random walk.

The model assumes that buys and sells are equally likely and independent. Under these assumptions you can estimate the spread from trade prices alone.

> [!note]- Advanced: matching variants, queue models, fees and tick rules
> - **Matching variants.** With pro-rata matching, a larger order gets a larger share of each trade, so traders post more size than they want. On most exchanges a displayed order has priority over a hidden order at the same price.
> - **Queue models.** A standard model treats limit orders, market orders and cancels as independent Poisson streams at each price (Cont, Stoikov and Talreja 2010). The book is then a Markov chain ([[Markov Chains]], [[Poisson Process]]). "Does my order fill before the price moves?" is a hitting probability.
> - **The race in closed form.** Take two independent, balanced queues that move like random walks. The chance that the ask queue empties first is $\frac{2}{\pi}\arctan(Q_b / Q_a)$ in the diffusion limit (Cont and de Larrard 2013). For $Q_b = 3Q_a$ this gives 0.80, against 0.75 from the rule of thumb $Q_b / (Q_b + Q_a)$. The figure in this note uses queues that shrink on average, so its curve is steeper.
> - **Micro-price.** Stoikov (2018) defines the micro-price as the expected future mid given the spread and the imbalance, estimated from data. The weighted mid in result 7 is the simple version.
> - **Fees.** Many US exchanges pay makers a small rebate and charge takers a small fee, at most 0.3 cents per share. This **maker-taker** pricing changes the true cost of each side by a fraction of a tick.
> - **Tick rules.** SEC Rule 612 sets the 1-cent tick for US stocks priced at \$1 or more. In 2024 the SEC adopted a half-cent tick for some tightly quoted stocks. Its start date has been delayed more than once. Check the current status.

## Derivation

**Why a small market order costs half the spread.** A buy trades at the ask. The ask is half a spread above the mid. So the cost against the mid is $s/2$. A sell trades at the bid, half a spread below.

**Why the weighted mid is the mid plus a tilt.** Write each quote as the mid plus or minus half the spread. Then take the weighted average. The mid parts add up to the mid. The half-spread parts leave a term in proportion to $Q_b - Q_a$.

**Why the shorter queue gives way first.** Each queue shrinks when trades and cancels hit it, and grows when new orders join. The price moves when one queue reaches zero. A short queue has less distance to zero. So it usually arrives first.

**Why the bounce makes price changes negatively correlated.** Each trade price is the mid plus or minus half the spread. After a trade at the ask, the next trade is at the ask or at the bid. The price change is then zero or down, never up. After a trade at the bid, it is zero or up. So changes tend to reverse.

> [!note]- Full derivation (weighted mid, the Roll covariance, the race formula)
> **Weighted mid.** Put $a = m + s/2$ and $b = m - s/2$ into the definition:
> $$P_w = \frac{Q_b (m + s/2) + Q_a (m - s/2)}{Q_b + Q_a} = m \, \frac{Q_b + Q_a}{Q_b + Q_a} + \frac{s}{2} \, \frac{Q_b - Q_a}{Q_b + Q_a} = m + \frac{s}{2} \, I.$$
>
> **Roll covariance.** Let $m_t$ be the mid at trade $t$, a random walk with steps that are independent of the trade directions. Let $d_t$ be the direction of trade $t$: $+1$ or $-1$ with probability one half each, independent across trades. The trade price is $p_t = m_t + \frac{s}{2} d_t$. So
> $$\Delta p_t = \Delta m_t + \frac{s}{2}(d_t - d_{t-1}).$$
> The steps $\Delta m_t$ are independent of everything else, so they drop out of the covariance:
> $$\text{Cov}(\Delta p_t, \Delta p_{t-1}) = \frac{s^2}{4} \, \text{Cov}(d_t - d_{t-1},\ d_{t-1} - d_{t-2}).$$
> The only shared term is $d_{t-1}$. It enters the first difference with a minus sign and the second with a plus sign. So the covariance of the two differences is $-\text{Var}(d_{t-1}) = -1$, because $d$ takes the values $\pm 1$ with mean zero. The result is $-s^2/4$.
>
> **The race.** Let $(x, y)$ be the bid and ask queue sizes. Model them as two independent Brownian motions with no drift, started at $(Q_b, Q_a)$. Let $u(x, y)$ be the probability that $y$ reaches zero before $x$ does. Then $u$ is harmonic in the quarter-plane, with $u = 1$ on the edge $y = 0$ and $u = 0$ on the edge $x = 0$. In polar coordinates the solution depends only on the angle $\theta = \arctan(y/x)$ and is linear in it: $u = 1 - 2\theta/\pi$. So
> $$u(Q_b, Q_a) = 1 - \frac{2}{\pi}\arctan\frac{Q_a}{Q_b} = \frac{2}{\pi}\arctan\frac{Q_b}{Q_a}.$$

## Worked Example

All parts use the book from the Simple Example.

**Part 1: spread and mid.** The spread is $10.01 - 10.00 = 0.01$. The mid is 10.005. The relative spread is $10^4 \times 0.01 / 10.005 = 10.0$ bps. Half the spread is 5.0 bps.

**Part 2: the cost of three buy orders.**

| Order | Levels used | Average price | Cost against the mid |
|---|---|---|---|
| Buy 100 | 100 at 10.01 | 10.0100 | 0.5 cents = 5.0 bps |
| Buy 400 | 200 at 10.01, 200 at 10.02 | 10.0150 | 1.0 cents = 10.0 bps |
| Buy 1,000 | 200 at 10.01, 300 at 10.02, 500 at 10.03 | 10.0230 | 1.8 cents = 18.0 bps |

Check the last row: $2{,}002 + 3{,}006 + 5{,}015 = 10{,}023$, and $10{,}023 / 1{,}000 = 10.023$.

Now sell 1,000 shares. You get 400 at 10.00 and 600 at 9.99. The total is $4{,}000 + 5{,}994 = 9{,}994$, so the average is 9.994. That is 1.1 cents below the mid, or 11 bps. The sell is cheaper than the buy, because the bid side is deeper.

**Part 3: a limit order in the queue.** You post "buy 200 at 10.00". There are 400 shares ahead of you.
1. A market sell of 300 arrives. It fills 300 of the shares ahead. Now 100 are ahead of you.
2. A trader ahead of you cancels 100 shares. Now you are at the front.
3. A market sell of 150 arrives. You buy 150 at 10.00. Your last 50 shares still wait.

*A cancel ahead of you moves you forward. A cancel behind you changes nothing for you.*

**Part 4: imbalance and weighted mid.** At the top, $Q_b = 400$ and $Q_a = 200$.
- $I = (400 - 200) / (400 + 200) = 0.333$.
- $P_w = (400 \times 10.01 + 200 \times 10.00) / 600 = 10.0067$.
- Check with the second form: $10.005 + 0.005 \times 0.333 = 10.0067$.

The bid queue is larger, so the weighted mid sits above the mid.

**Part 5: the same tick on two stocks.** A 1-cent tick on a \$5 stock is $0.01 / 5 = 20$ bps. On a \$500 stock it is $0.01 / 500 = 0.2$ bps. The cheap stock has a spread at least 100 times wider in relative terms.

**Part 6: a prediction-market book.** YES shows a bid of 53 cents and an ask of 55 cents. So NO shows a bid of $100 - 55 = 45$ and an ask of $100 - 53 = 47$. The spread is 2 cents on a mid of 54 cents. That is $2 / 54 = 3.7\%$, or 370 bps. The stock above has 10 bps.

**Part 7: the bounce.** Suppose the spread is 2 cents. The Roll model gives a covariance of $-(0.02)^2 / 4 = -0.0001$. In reverse: $2\sqrt{0.0001} = 0.02$.

## Common Mistakes

The three most common mistakes come first.

- **Backtest fills at the mid, the last price or the close, with no cost.** A taker pays at least half the spread each way. A large order pays more. Subtract this, or the backtest shows profit that nobody can earn.
- **Assuming that a limit order always fills at its price.** It fills only if the queue ahead of it clears. And it fills most often when the price then moves against you. A backtest that fills every limit order at its price is too optimistic.
- **Treating displayed depth as guaranteed.** Orders can be cancelled before you arrive. Hidden orders and other venues add depth that you do not see. The book is one snapshot of a moving target.
- **Using trade prices as if they were the mid.** Trade prices bounce between the bid and the ask. This creates false reversal in short-horizon returns. Use mid prices for signals at short horizons ([[Short-Term Reversal]]).
- **Reading queue imbalance as a trading signal for a slow strategy.** The expected move is smaller than the spread and lasts seconds.
- **Calling every limit order passive.** A limit order priced at or through the other side trades at once. It is a marketable order, and it takes liquidity.
- **Looking at one exchange only.** A US stock has many books. One book understates the total depth.
- **Thinking that makers always trade cheaper.** They save the spread. But they bear the adverse selection and the risk of not trading.
- **Comparing spreads in cents across stocks.** Compare in basis points.

## Python

```python
import numpy as np
from collections import deque

# 1. The book from this note: (price, shares), best price first
asks = [(10.01, 200), (10.02, 300), (10.03, 500), (10.04, 400)]
bids = [(10.00, 400), (9.99, 600), (9.98, 1000), (9.97, 500)]
best_bid, best_ask = bids[0][0], asks[0][0]
mid, spread = (best_bid + best_ask) / 2, best_ask - best_bid
print(f"best bid {best_bid:.2f}, best ask {best_ask:.2f}, mid {mid:.3f}, spread {1e4 * spread / mid:.1f} bps")

def sweep(levels, size):
    """Fill a market order against one side of the book. Returns the average price paid."""
    filled, paid = 0, 0.0
    for price, qty in levels:
        take = min(qty, size - filled)
        filled, paid = filled + take, paid + take * price
    return paid / filled

for size in (100, 400, 1000):
    avg = sweep(asks, size)
    print(f"buy {size:>4} now: average price {avg:.4f}, cost against the mid {1e4 * (avg - mid) / mid:.1f} bps")

# 2. Queue imbalance and the weighted mid
qb, qa = bids[0][1], asks[0][1]
imb = (qb - qa) / (qb + qa)
wmid = (qb * best_ask + qa * best_bid) / (qb + qa)
print(f"imbalance {imb:+.3f}, weighted mid {wmid:.4f}")
assert abs(wmid - (mid + spread / 2 * imb)) < 1e-12

# 3. A tiny matching engine with price-time priority
class Book:
    def __init__(self):
        self.side = {"buy": {}, "sell": {}}            # price -> queue of [order name, shares left]

    def order(self, name, side, qty, limit=None):      # limit=None means a market order
        other = self.side["sell" if side == "buy" else "buy"]
        while qty and other:
            best = min(other) if side == "buy" else max(other)
            if limit is not None and (best > limit if side == "buy" else best < limit):
                break                                  # the best resting price is worse than my limit
            oldest = other[best][0]                    # time priority: first in, first out
            take = min(qty, oldest[1])
            print(f"  trade {take:>3} @ {best:.2f}: {name} takes from {oldest[0]}")
            qty, oldest[1] = qty - take, oldest[1] - take
            if oldest[1] == 0:
                other[best].popleft()
            if not other[best]:
                del other[best]
        if qty and limit is not None:                  # what is left waits in the book
            self.side[side].setdefault(limit, deque()).append([name, qty])
            print(f"  {name} rests: {side} {qty} @ {limit:.2f}")

book = Book()
book.order("A", "sell", 100, 10.01)
book.order("B", "sell", 100, 10.01)                    # same price as A, but later
book.order("C", "sell", 100, 10.02)
book.order("D", "buy", 250)                            # market order: A first, then B, then C
book.order("E", "buy", 100, 10.02)                     # marketable limit order: fills 50, rests 50

# 4. A race between the bid queue and the ask queue (total size 40)
rng = np.random.default_rng(11)
for b0 in (8, 20, 32):
    n = 20_000
    bid, ask, alive = np.full(n, b0), np.full(n, 40 - b0), np.ones(n, dtype=bool)
    while alive.any():
        idx = np.flatnonzero(alive)
        side = rng.random(idx.size) < 0.5              # which queue the next event hits
        step = np.where(rng.random(idx.size) < 0.55, -1, 1)   # 55% remove one share, 45% add one
        bid[idx[side]] += step[side]
        ask[idx[~side]] += step[~side]
        alive[idx] = (bid[idx] > 0) & (ask[idx] > 0)
    print(f"bid queue {b0:>2}, ask queue {40 - b0:>2}: P(next move is up) = {(ask == 0).mean():.3f}")

assert abs(sweep(asks, 400) - 10.015) < 1e-9 and abs(sweep(asks, 1000) - 10.023) < 1e-9
```

Expected output:
```
best bid 10.00, best ask 10.01, mid 10.005, spread 10.0 bps
buy  100 now: average price 10.0100, cost against the mid 5.0 bps
buy  400 now: average price 10.0150, cost against the mid 10.0 bps
buy 1000 now: average price 10.0230, cost against the mid 18.0 bps
imbalance +0.333, weighted mid 10.0067
  A rests: sell 100 @ 10.01
  B rests: sell 100 @ 10.01
  C rests: sell 100 @ 10.02
  trade 100 @ 10.01: D takes from A
  trade 100 @ 10.01: D takes from B
  trade  50 @ 10.02: D takes from C
  trade  50 @ 10.02: E takes from C
  E rests: buy 50 @ 10.02
bid queue  8, ask queue 32: P(next move is up) = 0.062
bid queue 20, ask queue 20: P(next move is up) = 0.492
bid queue 32, ask queue  8: P(next move is up) = 0.940
```
What it shows:
- **Part 1.** A small order pays half the spread (5 bps). Larger orders walk the book and pay 10 and 18 bps.
- **Part 2.** The larger bid queue pulls the weighted mid above the mid. The two formulas for the weighted mid agree.
- **Part 3.** The matching engine follows price-time priority. Order D trades with A before B, because A arrived first. Order E is a marketable limit order: it fills 50 shares, and the other 50 shares rest as a new bid.
- **Part 4.** In the simulated race, a large bid queue makes an up-move much more likely.

## Why a Quant Cares

- **Costs decide which signals survive.** The spread and the depth are the first inputs to a cost model. A signal must beat them ([[Transaction Cost Analysis]], [[Market Impact Models]], [[Square-Root Impact Law]]).
- **Backtest realism.** Every backtest makes a fill assumption. The book tells you if the assumption is honest ([[Backtest Engine Design]]).
- **Capacity.** Depth and volume limit how much you can trade before your own orders move the price ([[Capacity Estimation]]).
- **Short-horizon signals.** Queue imbalance and order flow imbalance come straight from book data ([[Order Flow Imbalance]]).
- **Execution.** The choice between a market order and a limit order is the core of every execution algorithm ([[Execution Algorithms]]).
- **Clean data.** Bid-ask bounce biases short-horizon returns and volatility estimates ([[Tick Data and Bar Construction]]).
- **Prediction markets.** The same book structure applies, with wider spreads and thinner depth ([[Market Making in Prediction Markets]]).
- **A QIS angle.** Index rules often charge a fixed number of basis points per trade. The book shows where that number comes from, and when it is too low.
- **Interviews.** Expect "walk me through an order book", a cost calculation from a small book, and "market order or limit order?".

## Interview Questions

> [!question]- Explain a limit order book from the basics. What are the bid, the ask, the spread and the mid?
> The book is the exchange's list of orders that wait to trade. Buyers who are willing to wait post prices, and the highest one is the bid. Sellers who are willing to wait post prices, and the lowest one is the ask. The ask is above the bid, because orders that agree on a price trade at once and leave the book. The spread is the ask minus the bid. The mid is the point halfway between them. A trader who wants to trade now buys at the ask or sells at the bid. So this trader pays half the spread against the mid.

> [!question]- When do you use a market order, and when a limit order?
> A market order trades now and pays the spread, plus more if it walks the book. I use it when the cost of delay is high. That is the case when my signal decays fast or when I must finish a trade. A limit order saves the spread, but it may not fill. It also fills more often when the price is about to move against me. I use it when I can wait and when the spread is large against my expected gain. In practice an execution algorithm mixes the two. It posts limit orders first and crosses the spread when it falls behind schedule.

> [!question]- The asks are 200 at 10.01, 300 at 10.02 and 500 at 10.03. The best bid is 10.00. What does it cost to buy 1,000 shares now?
> I take all three levels: $200 \times 10.01 + 300 \times 10.02 + 500 \times 10.03 = 10{,}023$. The average price is 10.023. The mid is 10.005, so I pay 1.8 cents per share against the mid. That is 18 bps. Half the spread explains 5 bps, and walking the book adds 13 bps. In a real market I would not do this. I would split the order over time, because new orders refill the book after each piece.

> [!question]- What is price-time priority? Why does a place in the queue have value?
> The best price trades first. At one price, the oldest order trades first. A place at the front has value for two reasons. First, I fill sooner, so I trade more often. Second, I get better fills. At the front, small ordinary trades fill me. At the back, I fill only when the whole level is used up, which usually means that the price is moving against me. Queue position matters most in large-tick stocks. There the spread is stuck at one tick, and nobody can jump ahead with a better price.

> [!question]- The bid queue is five times as large as the ask queue. What do you expect? Can you trade on it?
> I expect the next price move to be up, with a probability well above one half. The small ask queue will probably empty before the large bid queue. But I cannot simply buy on it. The expected move is usually less than the spread, so a taker loses. The signal also lasts only seconds, and large displayed orders can be fake. I can use it for timing. If I must buy anyway, I buy now and do not wait. A market maker moves both quotes up.

> [!question]- What breaks if a daily backtest fills every trade at the closing price with no cost?
> - It ignores the spread and the market impact. A strategy with high turnover can lose all of its profit to these.
> - It ignores size. The closing auction has a limited volume, and a large order moves the auction price.
> - It can use the same closing price for the signal and for the fill. In real trading, the order must be sent before the close is known.
> - The closing price can sit at the bid or at the ask. This bounce creates false reversal profits in short-horizon signals.
>
> The fix has three parts. Use a cost model with spread and impact. Limit your share of the volume. Leave a time gap between the signal and the trade.

> [!question]- Trade prices show negative autocorrelation in their changes, even if the true value is a random walk. Why?
> This is the bid-ask bounce. Trades happen at the bid or at the ask, not at the mid. After a trade at the ask, the next price change is zero or down. After a trade at the bid, it is zero or up. So price changes tend to reverse. In the Roll model the covariance between consecutive changes is $-s^2/4$, where $s$ is the spread. This gives a spread estimate from trade prices alone: $s = 2\sqrt{-\text{Cov}}$. It also warns that reversal signals built on trade prices are partly a false effect.

> [!question]- What happens if the tick size is too large? What if it is too small?
> **Too large:** the spread cannot go below one tick, so takers pay more than a competitive market would charge. Queues get long, and traders compete on speed for queue position.
>
> **Too small:** price priority becomes cheap. Anyone can step ahead of a waiting order for a negligible amount. So patient traders show less size, the displayed depth gets thin, and quotes flicker. A good tick size balances the two effects. That is why regulators link the tick to the price or to the spread of the stock.

## Flashcards
#flashcards/microstructure

What is a limit order book?::The exchange's list of all resting buy and sell limit orders for one instrument, sorted by price and then by arrival time.

Define the bid, the ask, the spread and the mid.::Bid: the highest resting buy price. Ask: the lowest resting sell price. Spread: ask minus bid. Mid: the average of the two.

Limit order against market order: what is the trade-off?
?
A market order trades now and pays the spread (more if it walks the book). A limit order saves the spread but may not fill, and it suffers adverse selection.

What is price-time priority?::The best price trades first. At the same price, the order that arrived first trades first.

Which three events change the book?::A new limit order adds shares. A market order (or marketable limit order) removes shares at the best price, which is a trade. A cancel removes a resting order.

What does a small market order cost against the mid? What about a large one?::A small one costs half the spread. A large one walks the book, so its average price is worse and the cost is higher.

Queue imbalance formula and meaning::$I = (Q_b - Q_a)/(Q_b + Q_a)$, from $-1$ to $+1$. A positive value (larger bid queue) makes an up-tick more likely.

Weighted mid (microprice) formula::$P_w = (Q_b a + Q_a b)/(Q_b + Q_a) = m + \frac{s}{2} I$. It leans toward the side with the smaller queue.

Why is a fill of a limit order bad news on average?::Adverse selection. The order fills when someone trades against it, and that happens most when the price is about to move against the order.

What is bid-ask bounce, and what does the Roll model say?::Trade prices jump between the bid and the ask, so consecutive price changes are negatively correlated. Roll: the covariance is $-s^2/4$, so $s = 2\sqrt{-\text{Cov}}$.

What do L1, L2 and L3 data contain?::L1: the best bid and ask with sizes. L2: the total size at each price level. L3: every single order, so you can see queue positions.

Why does the tick size matter more for a cheap stock?::The same 1-cent tick is a larger share of the price. It forces a wide relative spread (20 bps at \$5), long queues and valuable queue position.

## Related
- [[Order Types]]: the instructions that enter the book, beyond plain limit and market orders.
- [[Market Structure and Venues]]: many books for one stock, the NBBO and dark pools.
- [[Market Makers and Liquidity Provision]]: the traders who fill the book with quotes.
- [[Bid-Ask Spread Components]]: why a spread exists and what it pays for.
- [[Adverse Selection and Informed Trading]]: why a fill of a resting order is bad news on average.
- [[Order Flow Imbalance]]: signals built from changes in the book.
- [[Market Impact Models]] and [[Square-Root Impact Law]]: what large orders cost beyond one snapshot.
- [[Transaction Cost Analysis]] and [[Execution Algorithms]]: measuring and reducing trading costs.
- [[Liquidity Measures]]: spread, depth and other ways to measure liquidity.
- [[Tick Data and Bar Construction]]: how to work with quote and trade data.
- [[Short-Term Reversal]]: a signal that bid-ask bounce can fake.
- [[Markov Chains]] and [[Poisson Process]]: the mathematics of queue models.
- [[Market Making in Prediction Markets]] and [[Prediction Market Arbitrage]]: the same book mechanics on event contracts.

## Sources
- [[Trading and Exchanges]]: the standard introduction to orders, order books and market structure.
- M. Gould, M. Porter, S. Williams, M. McDonald, D. Fenn and S. Howison, "Limit Order Books", *Quantitative Finance* (2013): a survey of facts and models.
- J.-P. Bouchaud, J. Bonart, J. Donier and M. Gould, *Trades, Quotes and Prices* (Cambridge University Press, 2018): a full treatment of order books and impact.
- R. Cont, S. Stoikov and R. Talreja, "A Stochastic Model for Order Book Dynamics", *Operations Research* (2010): the Poisson queue model.
- R. Cont and A. de Larrard, "Price Dynamics in a Markovian Limit Order Market", *SIAM Journal on Financial Mathematics* (2013): the race between the two best queues.
- R. Cont, A. Kukanov and S. Stoikov, "The Price Impact of Order Book Events", *Journal of Financial Econometrics* (2014): order flow imbalance and price changes.
- M. Gould and J. Bonart, "Queue Imbalance as a One-Tick-Ahead Price Predictor in a Limit Order Book", *Market Microstructure and Liquidity* (2016).
- S. Stoikov, "The Micro-Price: A High-Frequency Estimator of Future Prices", *Quantitative Finance* (2018).
- R. Roll, "A Simple Implicit Measure of the Effective Bid-Ask Spread in an Efficient Market", *Journal of Finance* (1984): the bounce model.

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
