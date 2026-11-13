---
type: topic
subject: prediction-markets
phase: 5
order: 17
sprint: 8
sprint_order: 103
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
prerequisites: ["[[Event Contract Mechanics and Resolution]]", "[[Interpreting Prediction Market Prices]]", "[[Limit Order Books]]", "[[Prediction Markets]]"]
aliases: ["Cross-Venue Arbitrage", "Combinatorial Arbitrage", "Complete-Set Arbitrage", "Dutch Book", "Negative Risk Arbitrage"]
---
# Prediction Market Arbitrage

> [!summary] TL;DR
> **Arbitrage** means locking in a profit that does not depend on how the event turns out. In a prediction market you do it with a set of contracts that pays exactly \$1 in every outcome. You buy the set for less than \$1. Price gaps appear in four places: inside one market, across the outcomes of one event, across venues, and across logically linked contracts. Most gaps are smaller than they look. Fees, thin order books, capital lockup and different resolution rules eat them. The research skill is to tell a true arbitrage from a bet that only looks hedged.

## Intuition

**The big idea.** Some sets of contracts must pay exactly \$1 in total, whatever happens. If you can buy such a set for less than \$1, you keep the difference for sure. That sure profit is called an **arbitrage**.

**Why it matters.** Arbitrage is the force that keeps prices consistent. It keeps YES and NO adding up to about \$1. It keeps the same event at about the same price on every venue. When you see a gap, there are two cases. Either it is free money, or it hides a cost or a risk. A researcher must know which.

**A real-life analogy.** Think of a raffle with exactly one winning ticket. The prize is \$1. Suppose you can buy every ticket for 96 cents in total. You do not care which ticket wins. You collect \$1 and keep 4 cents.

Now add real life. The seller charges a fee per ticket. The prize is paid in three months. Two of the tickets come from a second raffle with slightly different rules. The 4 cents are no longer so sure.

## Simple Example

Two websites list the same question: "Will the central bank cut rates in December?"

- On site A, a YES ticket costs 55 cents. It pays \$1 if the cut happens, and nothing if it does not.
- On site B, a NO ticket costs 41 cents. It pays \$1 if the cut does not happen, and nothing if it does.

Buy one of each. You pay $55 + 41 = 96$ cents.

| What happens | YES ticket (site A) pays | NO ticket (site B) pays | You get |
|---|---|---|---|
| The bank cuts | \$1 | \$0 | \$1 |
| The bank does not cut | \$0 | \$1 | \$1 |

You get \$1 in both cases. You paid 96 cents. The profit is 4 cents, whatever the bank does.

Now make three checks. Each one needs only arithmetic.

1. **Fees.** Suppose the two sites charge 2.7 cents in total for the two tickets. The profit falls to $4 - 2.7 = 1.3$ cents.
2. **Waiting.** The \$1 arrives in 90 days. You paid 98.7 cents, so you earn $1.3 / 98.7 = 1.3\%$ in 90 days. A year holds about four such periods. So the yearly rate is about 5.3%. A savings account that pays 4% a year is not far behind.
3. **The rules.** Two different sites sold you the two tickets. Suppose their rules differ in some rare case. Then both tickets can pay nothing. You lose 98.7 cents.

So the "4-cent free lunch" is really a 1.3-cent profit with a small chance of a large loss. That is the whole topic in one example.

## Building Blocks

Five simple ideas are enough.

**1. Event contract: a ticket that pays \$1 or nothing.** A **YES contract** pays \$1 if the event happens. A **NO contract** pays \$1 if it does not. Prices are quoted in cents. A YES price of 55 cents reads roughly as "the market sees a 55% chance". **Resolution** is the moment when the venue declares the outcome and pays. Example: you buy YES at 55 cents. You gain 45 cents if the event happens and lose 55 cents if it does not. See [[Event Contract Mechanics and Resolution]] and [[Interpreting Prediction Market Prices]].

**2. Complete set: one contract of each outcome is worth exactly \$1.** One YES plus one NO on the same question always pay \$1 together. This pair is a **complete set**. Think of it as a \$1 bill that arrives at resolution. Some venues let you swap both ways at any time. On Polymarket you can **split** \$1 of collateral into one YES and one NO. You can also **merge** one YES and one NO back into \$1. *Equity analogy: you can swap an exchange-traded fund (ETF) for its basket of stocks, and that keeps the two prices together.*

**3. Probabilities must fit together.** If exactly one of several outcomes will happen, their probabilities add up to 1. If event A can only happen when event B happens, A cannot be more likely than B. Example: "rain on Saturday" cannot be more likely than "rain this weekend". A set of prices that breaks these rules allows a sure profit. Such a set of prices is called a **Dutch book**. See [[Law of Total Probability]].

**4. Bid and ask: the price depends on your direction.** The **ask** is the lowest price at which someone will sell to you now. The **bid** is the highest price at which someone will buy from you now. The ask is above the bid. The gap between them is the **spread**. Each price holds only for a limited number of contracts. That number is the **depth**. Example: YES shows a bid of 53 and an ask of 55. You buy at 55, not at the midpoint of 54. See [[Limit Order Books]] and [[Bid-Ask Spread Components]].

**5. Locked money has a cost.** Your cash is stuck until resolution. So compare the profit with what the cash can earn elsewhere. To do that, convert the profit to a yearly rate. A profit of 1% in 30 days is about 12% a year. A profit of 1% in 300 days is about 1.2% a year. See [[Returns, Compounding and Log Returns]].

## How It Works

### One idea: build a payoff that cannot move
Every arbitrage in this note uses the same construction. You find a basket of contracts that pays the same amount in every possible outcome. Then you buy the basket for less than that amount. The outcome of the event no longer matters to you.

![[Attachments/Prediction Market Arbitrage/locked-payoff.svg]]
*What to notice: the two lower bars have the same length. Whatever happens, one ticket pays \$1. The top bar shows what you pay. It stops just short of the \$1 line, and the thin green end is your profit. Fees already take more of the gap than you keep.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
>
> yes_a, no_b = 0.55, 0.41                       # ask prices of the two tickets, in dollars
> fee = 0.07 * yes_a * (1 - yes_a) + 0.04 * no_b * (1 - no_b)   # taker fees on both legs
> net = 1 - yes_a - no_b - fee
>
> fig, ax = plt.subplots(figsize=(8.6, 3.4))
> rows = ["You get if the cut\ndoes not happen", "You get if the\ncut happens", "You pay today"]
> h = 0.56
> ax.barh(2, yes_a, h, color=BLUE, label="YES ticket on site A")
> ax.barh(2, no_b, h, left=yes_a, color=ORANGE, label="NO ticket on site B")
> ax.barh(2, fee, h, left=yes_a + no_b, color=MUTED, label="Fees")
> ax.barh(2, net, h, left=yes_a + no_b + fee, color=AQUA, label="Locked-in profit")
> ax.barh(1, 1.0, h, color=BLUE)
> ax.barh(0, 1.0, h, color=ORANGE)
> ax.axvline(1.0, color=INK2, lw=1.5)
> ax.text(0.275, 2, "55¢", ha="center", va="center", color="white", fontweight="bold")
> ax.text(0.755, 2, "41¢", ha="center", va="center", color="white", fontweight="bold")
> ax.text(0.5, 1, r"YES ticket pays \$1", ha="center", va="center", color="white", fontweight="bold")
> ax.text(0.5, 0, r"NO ticket pays \$1", ha="center", va="center", color="white", fontweight="bold")
> ax.annotate("fees 2.7¢", xy=(yes_a + no_b + fee / 2, 2 + h / 2), xytext=(0.86, 2.72),
>             ha="center", color=INK2, fontsize=10, arrowprops=dict(arrowstyle="-", color=INK2, lw=1))
> ax.annotate("profit 1.3¢", xy=(1 - net / 2, 2 + h / 2), xytext=(1.10, 2.72),
>             ha="center", color=INK2, fontsize=10, arrowprops=dict(arrowstyle="-", color=INK2, lw=1))
> ax.text(1.012, 0.5, "\\$1 payout\nin both cases", color=INK2, fontsize=10, va="center")
> ax.set_yticks([0, 1, 2]); ax.set_yticklabels(rows)
> ax.set_xlim(0, 1.2); ax.set_ylim(-0.5, 3.0)
> ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0]); ax.set_xticklabels([r"\$0", r"\$0.25", r"\$0.50", r"\$0.75", r"\$1.00"])
> ax.grid(axis="y", visible=False)
> ax.set_title(r"One ticket always pays \$1, and the pair costs less than \$1")
> ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.12), ncol=4, handlelength=1.2, columnspacing=1.4)
> save(fig, "Prediction Market Arbitrage", "locked-payoff")
> ```

### Four places to look for a gap

| Kind | The rule that prices must obey | The trade when the rule breaks |
|---|---|---|
| **Inside one market** | YES ask + NO ask is at least \$1 | Buy both for less than \$1 |
| **Across the outcomes of one event** (exactly one wins) | The YES asks add up to at least \$1. The YES bids add up to at most \$1. | Buy every YES for less than \$1. Or buy every NO when the YES bids add up to more than \$1. |
| **Across venues** | YES ask on venue A + NO ask on venue B is at least \$1 | Buy YES where YES is cheap, and NO on the other venue |
| **Across linked contracts** | If A implies B, the price of A is at most the price of B | Buy YES on B and NO on A |

**Inside one market.** This gap is rare and short-lived on an order-book venue. The YES book and the NO book are one book seen from two sides. A bid of 40 cents for NO is the same order as an offer of YES at 60 cents. If the YES ask plus the NO ask fell below \$1, two resting orders would cross. The venue would match them at once.

**Across the outcomes of one event.** Most same-venue gaps appear here. Each outcome has its own order book. An event with 12 candidates has 12 books. Nothing forces their asks to add up to exactly \$1. There are two directions.
- **Long:** the YES asks add up to less than \$1. Buy one YES on every outcome. Exactly one of them pays \$1.
- **Short:** the YES bids add up to more than \$1. You want to sell every YES. In practice you buy one NO on every outcome. With $n$ outcomes, $n - 1$ of the NO contracts pay \$1 each.

The short side needs a lot of collateral, because you pay for $n$ NO contracts. Some venues reduce this. Polymarket's **negative risk** markets let you convert one NO on an outcome into one YES on every other outcome.

There is a trap. The outcome list must be **exhaustive** (it covers every possible result) and **mutually exclusive** (only one can win). If the list has no "Other" outcome, buying every YES can pay nothing.

**Across venues.** The same question trades on two venues, for example Kalshi and Polymarket. The two venues have different users. They also hold different money. Kalshi holds bank dollars. Polymarket holds a dollar-pegged token on a blockchain. So prices can drift apart. You buy YES where YES is cheap and NO where NO is cheap. The main risk is that the two contracts are not really the same contract (see "The main trap" below).

**Across linked contracts.** Some contracts are tied by logic, not by name. This is called **combinatorial arbitrage**. Common links:
- **Nested dates.** "It happens by March" implies "it happens by June".
- **Ladders.** "Inflation above 5%" implies "inflation above 4%".
- **Parts and whole.** "Party X wins" is the sum over all candidates of party X.

Take the nested dates. Suppose "by March" has a YES bid of 30 cents. "By June" has a YES ask of 27 cents. The smaller event costs more than the larger one, so the rule is broken. Buy YES on "by June" at 27. Buy NO on "by March" at 70 (the mirror of the 30-cent YES bid). You pay 97 cents.

| What happens | YES "by June" pays | NO "by March" pays | You get |
|---|---|---|---|
| It happens by March | \$1 | \$0 | \$1 |
| It happens between April and June | \$1 | \$1 | \$2 |
| It does not happen by June | \$0 | \$1 | \$1 |

You get at least \$1 for 97 cents. In the middle row you get \$2. *This kind of trade gives a floor plus a free extra, not a flat payoff.*

### From a gap on the screen to a real profit
A gap must survive four cuts before it is a profit.

**Cut 1: use prices you can trade.** You buy at the ask and sell at the bid. A midpoint or a last-trade price is not an offer to trade. Also check the depth. The best ask may hold for 200 contracts only. The next 400 contracts cost a cent more. So the edge shrinks as your size grows. The Worked Example walks through two books.

**Cut 2: subtract fees.** Kalshi and Polymarket both charge takers a fee of the form rate × price × (1 − price) per contract. A **taker** is a trader who hits a resting order. A **maker** is the trader who placed the resting order. This fee is largest at 50 cents and close to zero near 0 and 100. With a rate of 0.07, the fee at 50 cents is 1.75 cents per contract. You pay it on both legs. Other costs also count: deposits, withdrawals, and blockchain transaction costs. *Fee schedules change often, so read the current one before you trust any number here.*

**Cut 3: charge for the lockup.** Your money comes back at resolution, not today. Convert the edge to a yearly return and compare it with the cash rate. Some venues pay interest on cash or on selected positions. That lowers the lockup cost. Check the current terms.

**Cut 4: check that the legs really match.** Read the rules of every contract in the basket. This is the cut that turns "risk-free" into "risky".

![[Attachments/Prediction Market Arbitrage/edge-shrinks.svg]]
*What to notice. Left: of the 4-cent gap, fees take 2.7 cents and 1.3 cents are left. Right: the same edge is a large yearly return for a 7-day lockup and a poor one for a year. After about 120 days, the 1.3-cent edge earns less than cash at 4%.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> yes_a, no_b = 0.55, 0.41
> fee_a = 0.07 * yes_a * (1 - yes_a)             # taker fee on site A, dollars per ticket
> fee_b = 0.04 * no_b * (1 - no_b)               # taker fee on site B
> gross = 1 - yes_a - no_b
> net = gross - fee_a - fee_b
>
> fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.0), gridspec_kw={"width_ratios": [1, 1.15]})
>
> # Left: where the gross edge goes (cents per pair)
> steps = [("Gross\nedge", 0, gross, BLUE), ("Fee on\nsite A", gross - fee_a, fee_a, MUTED),
>          ("Fee on\nsite B", net, fee_b, MUTED), ("Net\nedge", 0, net, AQUA)]
> for i, (name, bottom, height, color) in enumerate(steps):
>     a.bar(i, 100 * height, 0.62, bottom=100 * bottom, color=color)
> labels = [f"{100 * gross:.1f}¢", f"−{100 * fee_a:.2f}¢", f"−{100 * fee_b:.2f}¢", f"{100 * net:.1f}¢ left"]
> tops = [gross, gross, gross - fee_a, net]
> for i, (lab, top) in enumerate(zip(labels, tops)):
>     a.text(i, 100 * top + 0.12, lab, ha="center", color=INK, fontsize=10.5)
> a.set_xticks(range(4)); a.set_xticklabels([s[0] for s in steps])
> a.set_ylabel("Cents per pair of tickets"); a.set_ylim(0, 4.8); a.grid(axis="x", visible=False)
> a.set_title("Fees take two thirds of the gap")
>
> # Right: the same edge as a yearly return, by how long the money is locked
> days = np.arange(7, 366)
> ann = lambda edge, cost: 100 * edge / cost * 365 / days
> b.plot(days, ann(gross, yes_a + no_b), color=ORANGE, label="4.0¢ edge (before fees)")
> b.plot(days, ann(net, 1 - net), color=BLUE, label="1.3¢ edge (after fees)")
> b.axhline(4, color=MUTED, lw=1.5)
> b.text(8, 4.3, "cash at 4% a year", color=INK2, fontsize=10)
> d0 = 90
> dots(b, [d0], [100 * net / (1 - net) * 365 / d0], BLUE)
> b.annotate("90 days: 5.3% a year", xy=(d0, 5.34), xytext=(15, 2.2), color=INK2, fontsize=10,
>            arrowprops=dict(arrowstyle="-", color=INK2, lw=1, relpos=(1, 1), shrinkB=6))
> b.set_xscale("log"); b.set_yscale("log")
> b.set_xticks([7, 30, 90, 180, 365]); b.set_xticklabels(["7", "30", "90", "180", "365"])
> b.set_yticks([1, 2, 5, 10, 20, 50, 100, 200]); b.set_yticklabels(["1%", "2%", "5%", "10%", "20%", "50%", "100%", "200%"])
> b.minorticks_off(); b.set_xlim(7, 365); b.set_ylim(1, 300)
> b.set_xlabel("Days until the money comes back (log scale)"); b.set_ylabel("Return per year (log scale)")
> b.set_title("Longer lockup, smaller yearly return")
> b.legend(loc="upper right")
> fig.tight_layout(w_pad=3)
> save(fig, "Prediction Market Arbitrage", "edge-shrinks")
> ```

Move the sliders. Watch the green "net edge" segment and the verdict line. Then raise the "Both legs lose" slider and see how little risk the edge can carry.

```dataviewjs
// Try it: move the prices, the lockup and the mismatch risk. Watch how much of the gap is left.
const dark = document.body.classList.contains("theme-dark");
const C = dark
  ? { a: "#3987e5", b: "#d95926", net: "#1baf7a", fee: "#898781", ink: "#f0efec", ink2: "#c3c2b7",
      grid: "#2c2c2a", surface: "#1a1a19", ring: "rgba(255,255,255,0.10)" }
  : { a: "#2a78d6", b: "#eb6834", net: "#1baf7a", fee: "#898781", ink: "#0b0b0b", ink2: "#52514e",
      grid: "#e1e0d9", surface: "#fcfcfb", ring: "rgba(11,11,11,0.10)" };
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
  out.style.cssText = `min-width:3.6em;text-align:right;color:${C.ink};font-variant-numeric:tabular-nums`;
  return { input, out, fmt };
};
const cents = v => `${Math.round(v * 100)}¢`;
const sYes = slider("YES ask, venue A", 0.05, 0.95, 0.01, 0.55, cents);
const sNo = slider("NO ask, venue B", 0.05, 0.95, 0.01, 0.41, cents);
const sDays = slider("Days until payout", 1, 365, 1, 90, v => `${v} d`);
const sRisk = slider("Both legs lose", 0, 5, 0.1, 0, v => `${v.toFixed(1)}%`);
const feeWrap = root.createEl("label");
feeWrap.style.cssText = `display:flex;gap:6px;align-items:center;margin-top:6px;color:${C.ink2}`;
const feeBox = feeWrap.createEl("input", { type: "checkbox" });
feeBox.checked = true;
feeWrap.createSpan({ text: "Pay taker fees: rate × price × (1 − price), rate 0.07 on A and 0.04 on B" });

const legend = root.createDiv();
legend.style.cssText = `display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 2px;color:${C.ink2};font-size:12px`;
[[C.a, "YES leg"], [C.b, "NO leg"], [C.fee, "fees"], [C.net, "net edge"]].forEach(([color, text]) => {
  const s = legend.createSpan();
  s.innerHTML = `<svg width="12" height="12"><rect width="12" height="12" rx="2" fill="${color}"/></svg> `;
  s.appendText(text);
});

const NS = "http://www.w3.org/2000/svg", W = 540, H = 104, x0 = 14, x1 = 526, top = 28, bh = 40, MAXV = 1.25;
const sx = v => x0 + (x1 - x0) * Math.min(v, MAXV) / MAXV;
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
  mk("line", { x1: sx(g / 4), x2: sx(g / 4), y1: top - 6, y2: top + bh + 6, stroke: C.grid, "stroke-width": 1 });
  mk("text", { x: sx(g / 4), y: top + bh + 20, "text-anchor": "middle", fill: C.ink2, "font-size": 11 })
    .textContent = `$${(g / 4).toFixed(2)}`;
}
const marks = mk("g", {});
const tip = root.createDiv();
tip.style.cssText = `position:absolute;pointer-events:none;display:none;padding:6px 8px;border-radius:6px;` +
  `background:${C.surface};border:1px solid ${C.ring};box-shadow:0 2px 8px rgba(0,0,0,.15);color:${C.ink};` +
  `font-size:12px;line-height:1.4;white-space:nowrap`;
const readout = root.createDiv();
readout.style.cssText = `margin-top:4px;color:${C.ink2};line-height:1.55`;

function draw() {
  const yes = Number(sYes.input.value), no = Number(sNo.input.value);
  const days = Number(sDays.input.value), q = Number(sRisk.input.value) / 100;
  [[sYes, yes], [sNo, no], [sDays, days], [sRisk, q * 100]].forEach(([s, v]) => { s.out.textContent = s.fmt(v); });
  const fees = feeBox.checked ? 0.07 * yes * (1 - yes) + 0.04 * no * (1 - no) : 0;
  const cost = yes + no + fees, net = 1 - cost, gross = 1 - yes - no;
  marks.replaceChildren();
  const segs = [["YES leg on venue A", C.a, yes], ["NO leg on venue B", C.b, no], ["Taker fees", C.fee, fees]];
  if (net > 0) segs.push(["Net edge (locked-in profit)", C.net, net]);
  let at = 0;
  segs.forEach(([name, color, v]) => {
    const xa = sx(at), xb = sx(at + v);
    at += v;
    if (xb - xa <= 0) return;
    mk("rect", { x: xa, y: top, width: xb - xa, height: bh, fill: color, stroke: C.surface, "stroke-width": 1 }, marks);
    const hit = mk("rect", { x: xa - 3, y: top - 12, width: xb - xa + 6, height: bh + 24, fill: "transparent" }, marks);
    hit.addEventListener("mouseenter", () => {
      tip.innerHTML = `<b>${name}</b><br>${(v * 100).toFixed(2)}¢ per pair`;
      const box = svg.getBoundingClientRect(), rbox = root.getBoundingClientRect(), k = box.width / W;
      tip.style.left = `${box.left - rbox.left + Math.min((xa + xb) / 2, W - 170) * k}px`;
      tip.style.top = `${box.top - rbox.top + (top + bh + 8) * k}px`;
      tip.style.display = "block";
    });
    hit.addEventListener("mouseleave", () => { tip.style.display = "none"; });
  });
  mk("line", { x1: sx(1), x2: sx(1), y1: top - 14, y2: top + bh + 8, stroke: C.ink, "stroke-width": 2 }, marks);
  mk("text", { x: sx(1) + 6, y: top - 8, fill: C.ink, "font-size": 12 }, marks).textContent = "$1 payout";
  if (net > 0) mk("text", { x: sx(1) - 6, y: top - 8, "text-anchor": "end", fill: C.ink, "font-size": 12 }, marks)
    .textContent = `net edge ${(net * 100).toFixed(2)}¢`;

  const line = (text, strong) => {
    const d = readout.createDiv({ text });
    if (strong) d.style.cssText = `color:${C.ink};font-weight:600`;
  };
  readout.replaceChildren();
  line(`Gross gap ${(gross * 100).toFixed(2)}¢ − fees ${(fees * 100).toFixed(2)}¢ = net edge ${(net * 100).toFixed(2)}¢ per pair`, true);
  if (net <= 0) { line("No arbitrage: the pair costs $1 or more after fees. The stack reaches the payout line or passes it."); return; }
  const ret = net / cost, ann = ret * 365 / days, cash = 0.04 * days / 365;
  line(`Return: ${(ret * 100).toFixed(2)}% in ${days} days = ${(ann * 100).toFixed(1)}% a year. ` +
    `Cash at 4% a year earns ${(cash * 100).toFixed(2)}% in the same time.`);
  const ev = (1 - q) - cost;
  line(`With a ${(q * 100).toFixed(1)}% chance that both legs lose: expected profit ${(ev * 100).toFixed(2)}¢ per pair. ` +
    `Break-even chance: ${(net * 100).toFixed(2)}%.`);
  line(ev <= 0 ? "Verdict: the mismatch risk is larger than the edge. You expect to lose money."
    : ann <= 0.04 ? "Verdict: locked in, but it pays less than cash. Not worth the lockup."
    : q > 0 ? "Verdict: positive on average, but no longer risk-free. Size it like a bet."
    : "Verdict: a real edge after fees and lockup, if both contracts truly resolve the same way.");
}
[sYes, sNo, sDays, sRisk].forEach(s => s.input.addEventListener("input", draw));
feeBox.addEventListener("change", draw);
draw();
```

### The main trap: two contracts that look the same
Two contracts can share a title and still pay differently. This is **resolution risk**. Look for differences in these places.
- **The wording.** One contract says "announces a cut". The other says "the target rate is lower on 31 December".
- **The source.** Each contract names the data source that decides the outcome. Two sources can disagree.
- **The clock.** Cut-off times and time zones can differ by hours.
- **The odd cases.** Ties, postponed events and cancelled events are handled differently.
- **The referee.** Kalshi settles a contract under its own rulebook. Polymarket uses an **oracle**, a process that brings a real-world result onto the blockchain. Someone proposes the outcome and posts a deposit. Other people can dispute it within a short window. A disputed case goes to a vote of token holders, which takes days.

**The direction of the mismatch matters.** Say you hold YES on venue A and NO on venue B. You lose both legs in one case only: B resolves YES and A resolves NO. So ask one question of the two rule sets. "Is there any world where my NO venue says YES and my YES venue says NO?"

Suppose every case that counts as YES on B also counts as YES on A. Then that world does not exist. Your pair is safe. In a mismatch you even collect \$2. The opposite pair (YES on B, NO on A) is the dangerous one. This is the "A implies B" logic from the linked contracts again.

*A made-up illustration.* Two venues list "Will the government shut down by 31 January?" Venue A says YES if funding lapses at all. Venue B says YES only if the lapse lasts longer than 24 hours. Now funding lapses for three hours. Venue A resolves YES and venue B resolves NO. The trader with YES on A and NO on B collects \$2. The trader with NO on A and YES on B collects nothing.

**How much risk can the edge carry?** Very little. In the simple example you pay 98.7 cents to make 1.3 cents. Suppose there is a 1.3% chance that both legs lose. Then the expected profit is zero. A 2% chance makes the trade a loser.

### Other risks: execution and platform
- **Legging risk.** Two orders on two venues are two separate trades. Each one is a **leg**. You can fill one leg and then see the other price move away. Now you hold a plain bet, not an arbitrage. Size the trade by the thinner book, and send the harder leg first.
- **Maker or taker.** Resting orders pay lower fees or none. But a resting order fills when someone else chooses, often when the price moves against you. See [[Adverse Selection and Informed Trading]].
- **Platform risk.** A venue can freeze withdrawals, be hacked or fail. A dollar-pegged token can lose its peg. Rules, position limits and legal access can change.
- **Money ends up on one side.** After resolution, all your winnings sit on one venue. To move money back takes time and has a cost. So you need spare capital on both venues.

### Why gaps exist, and why they stay small
Gaps exist because arbitrage has limits. Traders are split across venues. Moving money between venues is slow. Capital is locked until resolution. Each opportunity is small.

Gaps stay small because fast traders compete for them. One study of Polymarket found arbitrage inside single markets and across linked markets. It estimated about \$40 million of realised arbitrage profit in about one year of data. So the gaps are real. But bots take most of them quickly.

There is one useful contrast with equities. An equity relative-value trade, such as a pairs trade, has no fixed end date and often uses borrowed money. The gap can widen. Then the lender can force you out at a loss. An event contract has a fixed end date. You pay for it in full at the start. Nobody can force you out. The risks that remain are resolution, platform and lockup.

### How to study arbitrage with data
This is where research skill matters most.
- **Use order-book snapshots, not last trades.** A last-trade price can be hours old. Two stale prices show a gap that nobody could trade. You need both books at the same instant, with depth.
- **Count episodes, not snapshots.** A gap that lasts two hours is one opportunity. It is not 7,200 one-second opportunities.
- **Assume a delay.** You see the gap first and trade later. Test if the gap is still there after 1 second and after 10 seconds. Assume that you get only part of the displayed size.
- **Treat the event as the unit.** Most of the profit comes from a few big events, such as an election night. All trades inside one event share one resolution. So 300 trades in 5 events are closer to 5 observations than to 300.
- **The rare loss does not show in a short sample.** Suppose 200 independent pairs all resolved cleanly. A standard rule of thumb then gives a 95% upper bound of about $3/200 = 1.5\%$ for the loss chance. That is above the 1.3% break-even of the simple example. So a clean record of 200 pairs does not prove that the trade is safe.
- **Matching contracts is a data problem.** Titles match and rules differ. Build the mapping from the rule text, and keep a record of every mapping decision.

See [[Prediction Market Data]] and [[Backtesting Prediction Market Strategies]].

```mermaid
flowchart TD
    G["Price gap found"] --> Q1{"Asks and bids at my size,<br>seen at the same instant?"}
    Q1 -- no --> X1["Phantom gap"]
    Q1 -- yes --> Q2{"Same payoff in every outcome?<br>Read every rule set"}
    Q2 -- no --> X2["A bet, not an arbitrage"]
    Q2 -- yes --> Q3{"Gap larger than fees<br>and other costs?"}
    Q3 -- no --> X3["No trade"]
    Q3 -- yes --> Q4{"Yearly return above cash,<br>with a margin for risk?"}
    Q4 -- no --> X3
    Q4 -- yes --> T["Trade the legs together.<br>Size by the thinner book."]
```

> [!tip] Explain it back (about 30 seconds)
> "A prediction-market contract pays one dollar if an event happens. A YES and a NO on the same event always pay one dollar together. So if I can buy both for less than a dollar, I lock in the difference. That is arbitrage. The same idea works across all the outcomes of one event, across two venues, and across linked contracts. For example, 'by March' can never be worth more than 'by June'. But a gap on the screen is not yet a profit. I use asks at my size, not midpoints. I subtract fees, which are largest near 50 cents. I turn the edge into a yearly return, because my money is locked until resolution. And I read both rule books, because two contracts with the same title can resolve differently. Then both legs can lose. Most gaps do not survive these four checks."

## Definition and Key Results

**Arbitrage.** A set of trades is an arbitrage if two things hold after all costs. The net profit is never negative in any possible outcome. The net profit is positive in at least one outcome. If the profit is the same positive number in every outcome, the arbitrage is **locked**.

All prices below are in dollars per contract, and each contract pays \$1 or \$0.

**1. Complete set in one two-outcome market.**
$$a_Y + a_N + c < 1 \qquad\text{or}\qquad b_Y + b_N - c > 1$$
- **$a_Y$, $a_N$:** the ask prices of YES and NO.
- **$b_Y$, $b_N$:** the bid prices of YES and NO.
- **$c$:** fees and other costs per set.

In words: buy both sides if together they cost less than \$1. Or split \$1 into a set and sell both sides if the bids pay more than \$1.

**2. Event with $n$ outcomes, where exactly one wins.**
$$\pi_{\text{long}} = 1 - \sum_{i=1}^{n} a_i - c \qquad\qquad \pi_{\text{short}} = \sum_{i=1}^{n} b_i - 1 - c$$
- **$a_i$:** the ask price of YES on outcome $i$.
- **$b_i$:** the bid price of YES on outcome $i$.
- **$\pi_{\text{long}}$:** the locked profit from buying one YES on every outcome.
- **$\pi_{\text{short}}$:** the locked profit from buying one NO on every outcome, at $1 - b_i$ each.
- **$c$:** fees and other costs for the full basket.

In words: you profit if the asks add up to less than \$1, or if the bids add up to more than \$1. No arbitrage means $\sum_i b_i \le 1 \le \sum_i a_i$, up to costs.

**3. Same event on two venues.**
$$\pi = 1 - a_Y^{A} - a_N^{B} - c$$
- **$a_Y^{A}$:** the ask price of YES on venue A.
- **$a_N^{B}$:** the ask price of NO on venue B.
- **$c$:** fees on both legs, plus the cost to move money.
- **$\pi$:** the profit per pair, locked only if both venues resolve the same way.

In words: the pair pays \$1, so the profit is \$1 minus everything you paid.

**4. Linked contracts, where A implies B.**
$$b_A > a_B \quad\Longrightarrow\quad \text{buy YES on } B \text{ at } a_B \text{ and NO on } A \text{ at } 1 - b_A$$
- **$b_A$:** the bid price of YES on the smaller event A.
- **$a_B$:** the ask price of YES on the larger event B.

In words: if you can sell the smaller event for more than the larger event costs, do both. The pair costs $a_B + 1 - b_A$, which is less than \$1. It pays at least \$1.

**5. The fee shape.**
$$\text{fee per contract} = \rho \, p \, (1 - p)$$
- **$\rho$:** the fee rate. Kalshi's general taker rate is 0.07. Polymarket's published taker rates run from 0 to 0.07 by market category (read on 2026-11-12).
- **$p$:** the price of the contract in dollars.

In words: the fee is largest at 50 cents and shrinks to zero at both extremes.

Why this shape? The term $p(1-p)$ is the variance of a payoff that is \$1 with chance $p$. So the fee is highest where the outcome is most uncertain. At $p = 0.5$ and $\rho = 0.07$ the fee is 1.75 cents. At $p = 0.05$ it is only 0.33 cents. But 0.33 cents is 6.7% of a 5-cent price. So in percent, cheap contracts are the expensive ones to trade. Kalshi rounds the fee of each order up to the next cent.

**6. Return per year.**
$$r_{\text{year}} = \frac{1 - C}{C} \times \frac{365}{T}$$
- **$C$:** the all-in cost of a basket that pays \$1 (prices plus fees).
- **$T$:** the number of days until your cash is free again.
- **$r_{\text{year}}$:** the simple yearly return, without compounding.

In words: take the profit as a share of the cash you put in, then scale it from $T$ days to one year.

At the extremes: a 1-cent edge that pays tomorrow is a huge yearly rate, but you can do it only in tiny size. A 4-cent edge that pays in a year only matches a 4% cash rate.

**7. Expected profit with resolution risk.**
$$E[\text{profit}] = (1 - C) - q_{\text{lose}} + q_{\text{win}}$$
- **$C$:** the all-in cost of the pair.
- **$q_{\text{lose}}$:** the chance that both legs pay nothing.
- **$q_{\text{win}}$:** the chance that both legs pay \$1.

In words: start from the locked edge. Subtract the chance of losing the \$1 payout. Add the chance of a second \$1.

If $q_{\text{win}} = 0$, the trade breaks even at $q_{\text{lose}} = 1 - C$. So the break-even loss chance equals the net edge. An edge of 1.3 cents carries a 1.3% chance of a double loss, and no more.

> [!note]- Advanced: the general test for any set of linked contracts
> List every **possible world** $w$ (every combination of outcomes that logic allows). Let $S_{wi}$ be the payoff of contract $i$ in world $w$, either 0 or 1. Let $a_i$ and $b_i$ be the ask and the bid of contract $i$.
>
> **Theorem (no Dutch book).** No arbitrage exists if and only if some probability vector $\mu$ over the worlds satisfies
> $$b_i \le \sum_w \mu_w S_{wi} \le a_i \quad \text{for every contract } i.$$
> Here $\mu_w$ is the probability given to world $w$, and the sum is the probability that contract $i$ pays. In words: prices are arbitrage-free exactly when one consistent set of probabilities fits between every bid and every ask.
>
> - With no spread ($a_i = b_i$), this is de Finetti's Dutch book theorem. Prices must be probabilities.
> - In finance the same statement is the first fundamental theorem of asset pricing ([[Risk-Neutral Pricing]]). The vector $\mu$ is the pricing measure.
> - In geometry: the price vector must lie in the convex hull of the rows of $S$ ([[Convex Sets and Functions]]).
> - To find the arbitrage, solve a linear program ([[Linear Programming]]). Choose buys $x_i \ge 0$ and sells $y_i \ge 0$ to maximise the worst-case profit $t$:
> $$\max_{x, y, t}\ t \quad\text{s.t.}\quad \sum_i S_{wi}(x_i - y_i) - \sum_i a_i x_i + \sum_i b_i y_i \ge t \ \text{ for every world } w, \qquad 0 \le x_i, y_i \le 1.$$
> A positive optimum $t^*$ means an arbitrage, and $(x, y)$ is the trade. The Python section runs this.
> - The limits: $n$ unrelated yes/no questions give $2^n$ worlds. So in practice you test structured links only (one winner, nested dates, ladders, parts and whole).
> - The test ignores time. A trade can pass it and still earn less than cash over the lockup.
> - "Sell" means "buy the other side at one minus the bid". You must fund that purchase in full.

## Derivation

**Why a complete set costs \$1.** Two things that pay the same amount in every outcome must have the same price. This is the **law of one price**. If they do not, you buy the cheap one and sell the dear one. A complete set pays \$1 in every outcome. A dollar bill also pays \$1 in every outcome. So the set must cost \$1, apart from costs and the wait.

**Why "A implies B" forces price(A) ≤ price(B).** List the possible worlds. In every world where A pays, B pays too. So YES on B plus NO on A pays at least \$1 in every world. A basket that always pays at least \$1 cannot cost less than \$1.

**Why prices must look like probabilities.** There are only two cases. In the first, some set of probabilities fits between all bids and asks. In the second, some basket makes money in every world. Exactly one of the two is true. This is a duality result for linear programs ([[Duality]]).

> [!note]- Full derivation (short side with NO contracts, break-even risk, the duality step)
> **Short side of an $n$-outcome event.** A YES bid of $b_i$ is the same order as a NO ask of $1 - b_i$. Buy one NO on every outcome. The cost is
> $$\sum_{i=1}^{n} (1 - b_i) = n - \sum_{i=1}^{n} b_i.$$
> Exactly one outcome wins, so exactly $n - 1$ NO contracts pay \$1. The profit before costs is
> $$(n - 1) - \Big(n - \sum_i b_i\Big) = \sum_i b_i - 1.$$
>
> **Linked contracts.** Let A imply B. Hold YES on B and NO on A. The possible worlds are (A and B), (B without A) and (neither). The payoffs are $1 + 0$, $1 + 1$ and $0 + 1$. The minimum is 1. The cost is $a_B + (1 - b_A)$. The locked profit is at least $1 - a_B - 1 + b_A = b_A - a_B$, which is positive when $b_A > a_B$.
>
> **Expected profit with resolution risk.** The pair pays \$0 with probability $q_{\text{lose}}$, \$2 with probability $q_{\text{win}}$, and \$1 otherwise. So
> $$E[\text{payoff}] = 0 \cdot q_{\text{lose}} + 2\, q_{\text{win}} + 1 \cdot (1 - q_{\text{lose}} - q_{\text{win}}) = 1 - q_{\text{lose}} + q_{\text{win}}.$$
> Subtract the cost $C$ to get the expected profit. Set it to zero with $q_{\text{win}} = 0$ and you get $q_{\text{lose}} = 1 - C$.
>
> **The duality step.** Write the profit of a basket $(x, y)$ in world $w$ as $\sum_i (S_{wi} - a_i)x_i + \sum_i (b_i - S_{wi})y_i$. An arbitrage is a pair $x, y \ge 0$ that makes this positive for every $w$. A theorem of the alternative (Gordan's theorem, a relative of Farkas' lemma) says that exactly one of two systems has a solution. The first system is the arbitrage. The second system is a vector $\mu \ge 0$, $\mu \ne 0$, with
> $$\sum_w \mu_w (S_{wi} - a_i) \le 0 \quad\text{and}\quad \sum_w \mu_w (b_i - S_{wi}) \le 0 \quad\text{for every } i.$$
> Divide $\mu$ by its sum, so that it adds up to 1. The two conditions become $b_i \le \sum_w \mu_w S_{wi} \le a_i$. That is the theorem in the Advanced callout.

## Worked Example

**Part 1: a three-candidate event.** Exactly one of three candidates wins. The YES asks are 42, 33 and 21 cents.
- The asks add up to $42 + 33 + 21 = 96$ cents. Buy one YES on each. One of them pays \$1. The gross edge is 4 cents.
- Fees at a rate of 0.07: $0.07 \times (0.42 \times 0.58 + 0.33 \times 0.67 + 0.21 \times 0.79) = 0.07 \times 0.631 = 4.4$ cents. The trade now loses 0.4 cents.
- Fees at a rate of 0.04: $0.04 \times 0.631 = 2.5$ cents. The trade makes 1.5 cents.

Now the short side, in a second event. The YES bids are 45, 36 and 23 cents. They add up to 104 cents. Buy NO on each at 55, 64 and 77 cents. You pay 196 cents. Two of the three NO contracts pay, so you get 200 cents. The gross edge is 4 cents on 196 cents of capital.

**Part 2: the cross-venue pair, 100 pairs.** YES asks 55 cents on venue A (fee rate 0.07, rounded up). NO asks 41 cents on venue B (fee rate 0.04). The payout is in 90 days.
- Prices: $100 \times (0.55 + 0.41) = \$96.00$.
- Fee on A: $0.07 \times 100 \times 0.55 \times 0.45 = 1.7325$, rounded up to \$1.74.
- Fee on B: $0.04 \times 100 \times 0.41 \times 0.59 = \$0.97$.
- All-in cost: $96.00 + 1.74 + 0.97 = \$98.71$. The payoff is \$100. The profit is \$1.29.
- Return: $1.29 / 98.71 = 1.31\%$ in 90 days. Per year: $1.31\% \times 365 / 90 = 5.3\%$.
- Cash at 4% a year earns $98.71 \times 0.04 \times 90 / 365 = \$0.97$ in the same 90 days.

So the trade beats cash by about 32 cents on \$98.71. That is your pay for the resolution risk and the platform risk.

**Part 3: how much size is there?** Walk both books from the best price down.

| Level | YES ask on A | NO ask on B | Pairs | Net edge per pair | Profit |
|---|---|---|---|---|---|
| 1 | 55¢ | 41¢ | 200 | 1.30¢ | \$2.60 |
| 2 | 55¢ | 42¢ | 100 | 0.29¢ | \$0.29 |
| 3 | 56¢ | 42¢ | — | −0.70¢ | stop |

The first 200 pairs use the best price on both books. Then venue B's best level is empty, and the next NO costs 42 cents. After 100 more pairs, venue A's 55-cent level is empty too. The next pair has a negative edge. So the whole opportunity is 300 pairs and \$2.89. *The displayed gap of 4 cents was true for the first contract only.*

**Part 4: the linked dates with fees.** From "Four places to look": buy YES "by June" at 27 cents and NO "by March" at 70 cents. The gross floor is 3 cents. Fees at 0.07: $0.07 \times (0.27 \times 0.73 + 0.70 \times 0.30) = 2.85$ cents. The net floor is 0.15 cents, plus the chance of the \$2 row.

**Part 5: the break-even risk.** In Part 2 the net edge is 1.29 cents per pair. So the trade breaks even at a 1.3% chance that both legs lose. Before you trade, write down the worlds where your YES venue says NO and your NO venue says YES. If you cannot rule them out, this is a bet.

## Common Mistakes

The three most common mistakes come first.

- **Using prices that you cannot trade.** Midpoints, last trades and chart prices are not offers. Use the ask to buy and the bid to sell, at your size, on both venues at the same instant.
- **Treating the same title as the same contract.** Two contracts match only if they pay the same in every world. Read the rules, the source, the cut-off time and the odd cases.
- **Ignoring the lockup.** A 3-cent edge that pays in 11 months is worse than cash. Always convert to a yearly return and compare with the cash rate.
- **Forgetting that fees depend on price.** The fee is largest near 50 cents, and you pay it on every leg. A basket with many legs pays many fees.
- **"The prices do not add up to 1, so it is arbitrage."** Check four things first. Did you use asks (or bids), not midpoints? Is the outcome list exhaustive? Can more than one outcome win? Is the event far in the future, so that prices carry a time discount?
- **Treating two orders as one trade.** You can fill one leg and miss the other. Then you hold a bet.
- **Calling a statistical link an arbitrage.** "These two markets usually move together" is a relative-value bet. An arbitrage needs a logical link that holds in every world.
- **Sizing it as if it were risk-free.** Resolution and platform risk remain. Limit your exposure per event and per venue ([[Kelly Criterion and Bet Sizing]]).
- **Believing a backtest with zero losses.** A short sample cannot show a rare double loss. Many trades in one event are one observation.

## Python

```python
import numpy as np
from scipy.optimize import linprog

def taker_fee(price, rate):
    """Fee in dollars per contract: rate x p x (1 - p). Largest at 50 cents."""
    return rate * price * (1 - price)

# 1. A cross-venue pair: YES on venue A at 55c, NO on venue B at 41c, paid out in 90 days
yes_a, no_b, days = 0.55, 0.41, 90
fees = taker_fee(yes_a, 0.07) + taker_fee(no_b, 0.04)
cost = yes_a + no_b + fees                       # all-in cost of a pair that pays $1
net = 1 - cost
print(f"gross edge {100 * (1 - yes_a - no_b):.2f}c, fees {100 * fees:.2f}c, net edge {100 * net:.2f}c")
print(f"return {100 * net / cost:.2f}% in {days} days = {100 * net / cost * 365 / days:.1f}% a year")
print(f"break-even chance that both legs lose: {100 * net:.2f}%")

# 2. A three-outcome event: exactly one outcome wins
asks = np.array([0.42, 0.33, 0.21])              # price to buy YES on each outcome
bids = np.array([0.45, 0.36, 0.23])              # a second event: price to sell YES on each outcome
print(f"buy every YES:  pay {asks.sum():.2f}, get 1.00, edge {100 * (1 - asks.sum()):.0f}c before fees")
print(f"buy every NO:   pay {(1 - bids).sum():.2f}, get {len(bids) - 1:.2f}, edge {100 * (bids.sum() - 1):.0f}c before fees")

# 3. Walk both order books: how much size has a positive edge after fees?
book_a = [(0.55, 300), (0.56, 500), (0.58, 1000)]   # YES asks on A: (price, contracts)
book_b = [(0.41, 200), (0.42, 400), (0.44, 1000)]   # NO asks on B
i = j = 0
left_a, left_b = book_a[0][1], book_b[0][1]
size, profit = 0, 0.0
while i < len(book_a) and j < len(book_b):
    pa, pb = book_a[i][0], book_b[j][0]
    edge = 1 - pa - pb - taker_fee(pa, 0.07) - taker_fee(pb, 0.04)
    if edge <= 0:
        break                                     # deeper levels only get worse
    q = min(left_a, left_b)
    size, profit = size + q, profit + q * edge
    left_a, left_b = left_a - q, left_b - q
    if left_a == 0:
        i += 1
        left_a = book_a[i][1] if i < len(book_a) else 0
    if left_b == 0:
        j += 1
        left_b = book_b[j][1] if j < len(book_b) else 0
print(f"book walk: {size} pairs, total profit ${profit:.2f}, average edge {100 * profit / size:.2f}c")

# 4. Find arbitrage across linked contracts with a linear program
def best_locked_profit(payoff, ask, bid):
    """payoff[w, i] = what contract i pays in world w. Returns (worst-case profit, buys, sells)."""
    W, n = payoff.shape
    c = np.r_[np.zeros(2 * n), -1.0]                              # maximise t = minimise -t
    A = np.hstack([-(payoff - ask), payoff - bid, np.ones((W, 1))])  # t <= profit in every world
    res = linprog(c, A_ub=A, b_ub=np.zeros(W), bounds=[(0, 1)] * (2 * n) + [(None, None)])
    return res.x[-1], res.x[:n].round(3), res.x[n:2 * n].round(3)

# Contract 0 = "it happens by March", contract 1 = "it happens by June". March implies June.
worlds = np.array([[1, 1],     # happens by March (so also by June)
                   [0, 1],     # happens between April and June
                   [0, 0]])    # does not happen by June
t, buy, sell = best_locked_profit(worlds, ask=np.array([0.32, 0.27]), bid=np.array([0.30, 0.25]))
print(f"mispriced ladder: locked profit {100 * t:.1f}c, buy {buy}, sell {sell}")
t2, _, _ = best_locked_profit(worlds, ask=np.array([0.32, 0.37]), bid=np.array([0.30, 0.35]))
print(f"coherent ladder:  locked profit {abs(100 * t2):.1f}c")

assert abs(net - 0.013) < 0.0005 and size == 300 and abs(t - 0.03) < 1e-9 and abs(t2) < 1e-9
```

Expected output:
```
gross edge 4.00c, fees 2.70c, net edge 1.30c
return 1.32% in 90 days = 5.3% a year
break-even chance that both legs lose: 1.30%
buy every YES:  pay 0.96, get 1.00, edge 4c before fees
buy every NO:   pay 1.96, get 2.00, edge 4c before fees
book walk: 300 pairs, total profit $2.89, average edge 0.96c
mispriced ladder: locked profit 3.0c, buy [0. 1.], sell [1. 0.]
coherent ladder:  locked profit 0.0c
```
What it shows:
- **Part 1.** The 4-cent gap becomes a 1.3-cent edge after fees. That is 5.3% a year for a 90-day lockup, and it breaks even at a 1.3% chance of a double loss.
- **Part 2.** In an event with one winner, you buy every YES when the asks add up to less than 1. You buy every NO when the bids add up to more than 1.
- **Part 3.** Only 300 pairs have a positive edge, and the average edge is below the edge of the first level.
- **Part 4.** The linear program finds the trade by itself: buy "by June" and sell "by March". For coherent prices it finds no profit.

## Why a Quant Cares

- **It is the cleanest test of efficiency.** Most efficiency tests need a model of the true probability. An arbitrage bound needs none. Prices either fit together or they do not ([[Prediction Market Efficiency]], [[Efficient Market Hypothesis]]).
- **It gives you consistency rules for models and data.** Forecasts for one event must add up to 1. Ladders must be monotone. You can project raw prices onto the nearest coherent set ([[Quadratic Programming]]). A large distance flags bad data or a real gap.
- **Market makers use the same links.** A quote in one market is hedged with linked markets. The arbitrage bounds are the outer limits of a fair quote ([[Market Making in Prediction Markets]]).
- **It connects to options.** A contract on "index above X" is close to a narrow call spread. So event venues and option markets are linked by near-arbitrage ([[Pricing Event Contracts from Options]], [[Put-Call Parity]]).
- **The equity versions are the same idea.** ETF arbitrage and index arbitrage are complete-set trades. Merger arbitrage is a "hedged" trade with event risk, like a cross-venue pair with resolution risk. Pairs trading is a statistical link, not a logical one ([[Statistical Arbitrage and Pairs Trading]]).
- **Capacity is small.** Depth at the best price is thin, and bots compete. So this is rarely a large strategy by itself. But it teaches fees, depth and resolution, which every prediction-market strategy needs ([[Capacity Estimation]], [[Transaction Cost Analysis]]).
- **Interviews.** The usual question gives you two prices and asks "is this free money?". The interviewer wants the four cuts, the resolution check and a number for the yearly return.

## Interview Questions

> [!question]- Explain prediction-market arbitrage from the basics. Why do YES and NO add up to about \$1?
> A YES contract pays \$1 if the event happens. A NO contract pays \$1 if it does not. One of each always pays \$1 together, so the pair is worth \$1. If the two asks add up to less than \$1, I buy both and lock in the gap. If the two bids add up to more than \$1, I split \$1 into a pair and sell both. These trades push the sum back to \$1. In practice the sum of the asks sits a little above \$1 and the sum of the bids a little below. The difference is the spread plus fees.

> [!question]- YES trades at 55 cents on venue A. NO on the same event trades at 41 cents on venue B. Is this free money?
> The gross gap is $100 - 55 - 41 = 4$ cents. Then I make four cuts.
> - **Prices.** Are 55 and 41 the asks, at my size, at the same instant? If they are midpoints or last trades, the gap may not exist.
> - **Fees.** With taker fees of rate × p × (1 − p), I pay about 1.7 cents on A at rate 0.07. I pay about 1.0 cent on B at rate 0.04. About 1.3 cents are left.
> - **Lockup.** If the payout is in 90 days, 1.3 cents on 98.7 is about 5.3% a year. I compare that with the cash rate.
> - **Rules.** I read both contracts. I look for a world where A resolves NO and B resolves YES. In that world I lose both legs.
>
> I also check the platform risk and whether I can fill both legs together. Only then is it close to free money.

> [!question]- An event has four outcomes and exactly one wins. The YES bids are 40, 30, 20 and 15 cents. How do you profit, and what does it cost?
> The bids add up to 105 cents, which is more than \$1. I want to sell every YES. In practice I buy NO on every outcome at 60, 70, 80 and 85 cents. That costs 295 cents. Three of the four NO contracts pay, so I receive 300 cents. The gross profit is 5 cents on 295 cents of capital, unless the venue nets the collateral.
>
> Now the fees. At a rate of 0.07 they are $0.07 \times (0.24 + 0.21 + 0.16 + 0.1275) = 5.2$ cents. That is more than the 5-cent gap. So a taker loses money on this trade. A basket with many legs pays many fees.

> [!question]- The fee is rate × p × (1 − p). Where is arbitrage hardest, and where is it easiest?
> The fee is largest at 50 cents. A cross-venue pair near 50 cents pays about $2 \times 0.07 \times 0.25 = 3.5$ cents at a rate of 0.07 on both legs. So a gap near 50 cents must be wider than 3.5 cents. Near the extremes (95 and 5 cents) the pair pays about 0.7 cents. So a 1-cent gap can pay there. But near the extremes the edge is tiny against the capital. Then the lockup and the rare double loss decide the result.

> [!question]- What breaks if the two venues resolve the same event differently?
> The payoff is no longer fixed at \$1. It becomes \$0, \$1 or \$2. Say I hold YES on A and NO on B. If A resolves NO and B resolves YES, I lose everything I paid. If A resolves YES and B resolves NO, I collect \$2. The expected profit is the net edge, minus the chance of the double loss, plus the chance of the double win. With a net edge of 1.3 cents, a 1.3% chance of the double loss removes the whole edge.
>
> The direction matters. If every YES case on B is also a YES case on A, my pair cannot lose both legs. The opposite pair can. So I choose the legs after I read the rules, and I size the trade as a bet.

> [!question]- A NO contract costs 95 cents. The event is almost impossible and resolves in 14 months. Is buying it an arbitrage?
> No. First, the payoff is not locked. A small chance of losing 95 cents remains, from the event itself or from a bad resolution. Second, the return is ordinary. I earn $5 / 95 = 5.3\%$ in 14 months, which is about 4.5% a year. That is close to a cash rate. So the 5 cents are mostly the price of time, not a mispricing. This also explains why prices of longshots stay too high. To push them down, someone must lock capital for a small return ([[Favorite-Longshot Bias]]).

> [!question]- Your backtest of cross-venue arbitrage shows 400 trades in one year, no losing trade and a very high Sharpe ratio. What do you doubt?
> - **The prices.** Were they synchronised asks with depth, or last trades and midpoints?
> - **The fills.** Did the test assume the full displayed size with no delay? Were both legs always filled?
> - **The count.** How many separate events are behind the 400 trades? Trades in one event share one resolution.
> - **The tail.** No loss in 400 trades still allows a loss chance of about $3/400 = 0.75\%$, and more if trades are dependent. Compare that with the average net edge.
> - **The costs.** Fees on both legs, the cost of moving money, and the cash rate on locked capital.
> - **The matching.** How were contracts paired across venues? Was the pairing made with information from after the trade date? Were voided or delisted markets dropped?
>
> A Sharpe ratio is the wrong summary here. The return profile is many small gains and a rare large loss.

> [!question]- How do you search for arbitrage across many linked contracts in a systematic way?
> I list the possible worlds and the payoff of every contract in every world. Prices are arbitrage-free if some probability vector over the worlds fits between every bid and ask. I test this with a linear program that maximises the worst-case profit of a basket. A positive optimum gives me the trade. The number of worlds doubles with every free yes/no question. So I restrict the search to structured links: one-winner events, nested dates, ladders and parts of a whole. Then I apply fees, depth, lockup and the resolution check to each candidate.

## Flashcards
#flashcards/prediction-markets

What is an arbitrage in a prediction market?::A basket of contracts that pays the same fixed amount in every outcome, bought for less than that amount after all costs.

What is a complete set, and what is it worth?::One contract of every outcome of an event (for example one YES and one NO). It pays exactly \$1 at resolution.

Name the four places where arbitrage gaps appear.
?
Inside one market (YES + NO). Across the outcomes of one event. Across venues. Across logically linked contracts (combinatorial).

An event has $n$ outcomes and one winner. When do you buy every YES, and when every NO?::Buy every YES if the asks add up to less than \$1. Buy every NO if the YES bids add up to more than \$1; then $n - 1$ NO contracts pay.

Event A implies event B. Which price rule must hold, and what is the trade if it breaks?::Price of A ≤ price of B. If the bid of A is above the ask of B, buy YES on B and NO on A. The pair pays at least \$1.

Taker fee formula on Kalshi and Polymarket, and where it is largest::rate × price × (1 − price) per contract. Largest at 50 cents (1.75 cents at a rate of 0.07), near zero at the extremes.

How do you turn an arbitrage edge into a yearly return?::$(1 - C)/C \times 365/T$, where $C$ is the all-in cost of a basket that pays \$1 and $T$ is the days until the cash is free.

You hold YES on venue A and NO on venue B. In which world do you lose both legs?::When B resolves YES and A resolves NO. If every YES case on B is also a YES case on A, that world cannot happen.

A cross-venue pair has a net edge of 1.3 cents. What chance of a double loss makes it break even?::About 1.3%. The break-even chance equals the net edge, $1 - C$.

What are the four cuts between a gap on the screen and a real profit?
?
Tradable prices at your size (asks and bids, with depth). Fees on every leg. The lockup, as a yearly return against cash. Matching resolution rules.

Why is a backtest with zero losing arbitrage trades weak evidence?::The double loss is rare, so a short sample does not show it. With zero losses in $n$ independent trades, the loss chance can still be about $3/n$. Trades in one event are not independent.

## Related
- [[Event Contract Mechanics and Resolution]]: the rules, sources and oracles behind resolution risk.
- [[Interpreting Prediction Market Prices]]: why a price is roughly a probability, and when it is not.
- [[Prediction Market Efficiency]]: arbitrage bounds are the model-free part of efficiency.
- [[Favorite-Longshot Bias]]: lockup costs help explain why longshots stay overpriced.
- [[Market Making in Prediction Markets]]: quoting and hedging with the same price links.
- [[Pricing Event Contracts from Options]]: near-arbitrage between event contracts and option spreads.
- [[Prediction Market Data]] and [[Backtesting Prediction Market Strategies]]: the data and the test design that an arbitrage study needs.
- [[Limit Order Books]] and [[Bid-Ask Spread Components]]: asks, bids and depth.
- [[Linear Programming]] and [[Duality]]: the general test for arbitrage across linked contracts.
- [[Quadratic Programming]]: projecting prices onto the nearest coherent probabilities.
- [[Statistical Arbitrage and Pairs Trading]]: the statistical relative, which is a bet and not a locked profit.
- [[Put-Call Parity]]: the classic no-arbitrage link in options.
- [[Kelly Criterion and Bet Sizing]]: sizing when the "sure thing" has a small chance of a total loss.

## Sources
- [[Unravelling the Probabilistic Forest - Arbitrage in Prediction Markets]]: Saguillo, Ghafouri, Kiffer and Suarez-Tangil (2025), arXiv:2508.03474. It defines market rebalancing arbitrage and combinatorial arbitrage on Polymarket. It estimates about \$40 million of realised profit.
- [[Prediction Markets (Wolfers and Zitzewitz 2004)]]: discusses how consistently early markets priced the same event across exchanges.
- A. Shleifer and R. Vishny, "The Limits of Arbitrage", *Journal of Finance* (1997): why real arbitrage is risky and capital-limited.
- B. de Finetti, "La prévision: ses lois logiques, ses sources subjectives", *Annales de l'Institut Henri Poincaré* (1937): the Dutch book argument for coherent probabilities.
- Kalshi fee schedule, and the Polymarket documentation pages on fees, resolution, negative risk and splitting or merging positions. Read on 2026-11-12. These terms change, so check the current versions.

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
