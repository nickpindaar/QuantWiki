---
type: topic
subject: probability
phase: 1
order: 1
sprint: 1
sprint_order: 1
status: learning
confidence: 0
priority: high
origin: curriculum
verified: false
created: 2026-11-02
last_reviewed:
next_review: 2026-11-09
review_count: 0
gap_count: 1
last_asked: 2026-11-09
mistake_count: 0
prerequisites: []
aliases: ["Combinatorics", "Counting", "Permutations and Combinations", "Binomial Coefficient", "Stars and Bars", "Inclusion-Exclusion", "Birthday Problem"]
---
# Counting and Combinatorics

> [!summary] TL;DR
> When every outcome is equally likely, a probability is a ratio of two counts: the outcomes you care about divided by all outcomes. The hard part is that the lists are far too long to write out. So you need ways to count without listing. Nearly everything comes from one rule and one fix. The rule is to multiply the number of options at each stage. The fix is to divide when every result has been counted several times. Two questions pick the formula. Does the order of the picks matter? Can an item be picked again? Interviewers test three things. Do you count the top and bottom of the fraction the same way? Do you spot double counting? Do you turn "at least one" into "one minus none"?

## Intuition

**The big idea.** If every outcome is equally likely, a probability is a simple fraction. The top is the number of outcomes you want. The bottom is the number of all outcomes. **Combinatorics** is the set of methods that count these outcomes without writing them all down.

**Why it matters.** The lists are far too long to write. There are about 2.6 million five-card poker hands. Card, dice and committee questions are standard interview openers. The same counting also tells you how many backtests a research search really ran, and so how much luck is in the best result.

**A real-life analogy.** A restaurant has 3 starters and 4 main courses. You do not need to write down every possible meal to count them. Each starter can go with each of the 4 mains, so there are $3 \times 4 = 12$ meals. That is the main rule: multiply the options at each stage.

The second idea comes from a shepherd. A shepherd can count sheep by counting legs and dividing by 4. That works because every sheep has exactly 4 legs. In the same way, you can count something too many times on purpose, and then divide.

## Simple Example

**A probability from two counts.** Roll two dice. What is the chance that the sum is 7?
- Bottom of the fraction: the first die has 6 results and the second die has 6 results. So there are $6 \times 6 = 36$ equally likely outcomes.
- Top of the fraction: the pairs that sum to 7 are (1,6), (2,5), (3,4), (4,3), (5,2) and (6,1). That is 6 outcomes.
- Probability: $6/36 = 1/6$.

**Multiply, then divide.** You have 4 stocks: A, B, C and D. How many baskets of 2 stocks can you make?
- Pick a first stock (4 options), then a second stock (3 options left). That gives $4 \times 3 = 12$ ordered picks.
- But the pick "A then B" and the pick "B then A" are the same basket. Every basket was counted 2 times.
- So divide by 2: $12 / 2 = 6$ baskets. They are AB, AC, AD, BC, BD and CD.

These two moves, multiply across stages and divide out the repeats, solve most counting questions.

## Building Blocks

You only need four simple ideas.

**1. Outcomes, and why counting gives probabilities.** An **outcome** is one possible result of an experiment. The **sample space** is the list of all outcomes, and an **event** is any group of them.
- Roll a die: the outcomes are 1 to 6, and the event "even" is {2, 4, 6}.
- If every outcome is equally likely, $P(\text{event}) = \dfrac{\text{number of outcomes in the event}}{\text{number of all outcomes}} = \dfrac{3}{6}$.
- That "if" matters. The sums of two dice are *not* equally likely. A 7 happens 6 ways out of 36, and a 12 only 1 way.

See [[Random Variables and Distributions]].

**2. "Or" means add, but subtract any overlap.** If two events can't both happen, the number of outcomes in "A or B" is count(A) + count(B). If they can overlap, the overlap was counted twice. So subtract it once.
- A deck has 13 hearts and 12 face cards (J, Q, K), and 3 cards are both. So $13 + 12 - 3 = 22$ cards are a heart or a face card.
- The **complement** of an event, "not A", is everything outside it. So count(A) = total − count(not A). Two coin flips have 4 outcomes. "At least one head" is everything except TT, so $4 - 1 = 3$.

Splitting a problem into non-overlapping cases is also the idea behind the [[Law of Total Probability]].

**3. Factorial: the number of ways to line things up.** $n!$ ("$n$ factorial") is $n \times (n-1) \times \dots \times 2 \times 1$. It counts the orderings of $n$ different things.
- Three stocks A, B, C can be ranked ABC, ACB, BAC, BCA, CAB, CBA. That's $3! = 6$.
- By convention $0! = 1$. There is exactly one way to arrange nothing.
- Factorials grow very fast: $10! \approx 3.6$ million and $52! \approx 8 \times 10^{67}$. That's why we never list.

Factorials have no separate note. They are used everywhere below.

**4. Symmetry: if nothing makes an item special, every item gets the same chance.** Shuffle 5 stocks into a random ranking. Stock A comes first with probability $1/5$. You didn't have to count anything, because no stock is favoured. Many counting answers can be checked this way. See [[Symmetry Arguments]].

With these, the note has two moves: **multiply** the options across stages, and **divide** when every result has been counted the same number of times.

## How It Works

### The problem
With equally likely outcomes, probability is counting. But the counts are big. There are 2,598,960 five-card poker hands, and nobody lists them. We need ways to count a list without writing it down. Every method below is built from one rule.

### One rule: multiply across stages
Suppose a choice happens in stages. Stage 1 has $a$ options. Whatever you picked, stage 2 has $b$ options. Then there are $a \times b$ results. This is the **multiplication rule**. Picture a tree. It has $a$ branches, and each branch splits into $b$ more. That gives $a \times b$ leaves.

A research example: you test 3 signals (momentum, value, quality). You test each with 2 rebalancing frequencies (weekly, monthly). That's $3 \times 2 = 6$ backtests.

```mermaid
flowchart LR
    S(["Start"]) --> M["Momentum"] & V["Value"] & Q["Quality"]
    M --> M1["Momentum, weekly"] & M2["Momentum, monthly"]
    V --> V1["Value, weekly"] & V2["Value, monthly"]
    Q --> Q1["Quality, weekly"] & Q2["Quality, monthly"]
```
*Every first-stage branch splits into the same 2, so there are 3 × 2 = 6 leaves. Add 5 holding periods and every leaf splits 5 more ways: 30 backtests.*

Two things to notice.
- **Only the number of options must stay fixed**, not which options they are. To rank 5 stocks, you have 5 choices for first place. Then you have 4 for second place, whichever stock went first. Then you have 3, 2 and 1. So there are $5 \times 4 \times 3 \times 2 \times 1 = 5! = 120$ rankings.
- **Searches grow very fast.** Take 20 candidate signals and combine them 3 at a time. Give each one 5 lookback windows. That is $1{,}140 \times 125 = 142{,}500$ backtests. The best of them will look good by luck alone (see "Why a Quant Cares").

### Two questions pick the formula
Most counting problems are "pick $k$ items from $n$". The answer depends on two yes/no questions.
- **Does order matter?** A podium (gold, silver, bronze) cares about order. A basket of stocks doesn't.
- **Can an item be picked again?** This is picking **with replacement**, or "repeats allowed". A PIN code can repeat digits. A poker hand can't contain the same card twice.

```mermaid
flowchart TD
    A["Pick k items from n"] --> B{"Does the order<br/>of the picks matter?"}
    B -- "Yes" --> C{"Can an item be<br/>picked again?"}
    B -- "No" --> D{"Can an item be<br/>picked again?"}
    C -- "Yes" --> E["n^k<br/>e.g. a 4-digit PIN: 10^4"]
    C -- "No" --> F["n! / (n−k)!<br/>e.g. gold, silver, bronze among 8"]
    D -- "No" --> G["C(n, k) = n! / (k! (n−k)!)<br/>e.g. a 5-card hand"]
    D -- "Yes" --> H["C(n+k−1, k)<br/>e.g. 5 identical lots into 3 sectors"]
```

The picture below shows all four answers for picking 2 of 4 stocks. Each cell is an ordered pair: the row is the first pick and the column is the second.

![[Attachments/Counting and Combinatorics/four-ways-to-pick.svg]]
*Top left: all 16 ordered pairs. Top right: drop the 4 repeats on the diagonal, leaving 12. Bottom left: AB and BA are the same basket, so keep one triangle, 12 ÷ 2 = 6. Bottom right: add the diagonal back, 6 + 4 = 10. Notice that 16 ÷ 2 = 8 would be wrong here. The orange repeats appear only once among the 16, so halving them undercounts.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> from matplotlib.patches import Rectangle, Patch
>
> items = ["A", "B", "C", "D"]          # four stocks; pick two of them
> n = len(items)
> panels = [
>     ("Order matters, repeats allowed", lambda i, j: True, "$n^k = 4^2 = 16$"),
>     ("Order matters, no repeats", lambda i, j: i != j, "$4 \\times 3 = 12$"),
>     ("Order doesn't matter, no repeats", lambda i, j: i < j, "$\\binom{4}{2} = 12/2! = 6$"),
>     ("Order doesn't matter, repeats allowed", lambda i, j: i <= j, "$\\binom{5}{2} = 6 + 4 = 10$"),
> ]
>
> fig, axes = plt.subplots(2, 2, figsize=(8.6, 8.4))
> for ax, (title, keep, formula) in zip(axes.flat, panels):
>     for i in range(n):            # row = first pick
>         for j in range(n):        # column = second pick
>             y = n - 1 - i
>             if keep(i, j):
>                 c = ORANGE if i == j else BLUE
>                 ax.add_patch(Rectangle((j + 0.06, y + 0.06), 0.88, 0.88, facecolor=c, alpha=0.22,
>                                        edgecolor=c, linewidth=1.5))
>                 ax.text(j + 0.5, y + 0.5, items[i] + items[j], ha="center", va="center",
>                         fontsize=12, color=INK, fontweight="bold")
>             else:
>                 ax.add_patch(Rectangle((j + 0.06, y + 0.06), 0.88, 0.88, facecolor="none",
>                                        edgecolor=GRID, linewidth=1.2))
>                 ax.text(j + 0.5, y + 0.5, items[i] + items[j], ha="center", va="center",
>                         fontsize=11, color=AXIS)
>     ax.set_xlim(0, n); ax.set_ylim(0, n); ax.set_aspect("equal")
>     ax.set_xticks([k + 0.5 for k in range(n)], items)
>     ax.set_yticks([k + 0.5 for k in range(n)], list(reversed(items)))
>     ax.tick_params(length=0)
>     ax.grid(False)
>     for s in ax.spines.values():
>         s.set_visible(False)
>     ax.set_title(title, fontsize=11)
>     ax.set_xlabel("second pick", fontsize=10)
>     ax.set_ylabel("first pick", fontsize=10)
>     ax.text(0.5, -0.24, "Count: " + formula, transform=ax.transAxes, ha="center",
>             fontsize=12, color=INK, fontweight="bold")
> fig.legend(handles=[Patch(facecolor=BLUE, alpha=0.4, edgecolor=BLUE, label="two different stocks"),
>                     Patch(facecolor=ORANGE, alpha=0.4, edgecolor=ORANGE, label="same stock twice (a repeat)"),
>                     Patch(facecolor="none", edgecolor=GRID, label="not counted under this rule")],
>            loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.03))
> fig.subplots_adjust(hspace=0.55, wspace=0.35)
> save(fig, "Counting and Combinatorics", "four-ways-to-pick")
> ```

### Over-count, then divide
A shepherd can count sheep by counting legs and dividing by 4. That works because every sheep has exactly 4 legs. Counting groups works the same way.
- **Choosing 2 of 4 stocks for a basket.** Count the ordered picks: $4 \times 3 = 12$. Each basket, such as {A, B}, appeared twice (AB and BA). So there are $12 / 2 = 6$ baskets.
- **In general**, choosing $k$ of $n$ in order gives $n \times (n-1) \times \dots \times (n-k+1)$ sequences. Each group of $k$ appears in $k!$ different orders. Dividing gives the **binomial coefficient**, read "$n$ choose $k$":
$$\binom{n}{k} = \frac{n!}{k!\,(n-k)!}.$$
  - **$n$:** the number of different items you can choose from.
  - **$k$:** the number of items you choose.
  - **$n!/(n-k)!$:** the ordered count, $n \times (n-1) \times \dots \times (n-k+1)$.
  - **$k!$:** the number of orders of one group of $k$. Dividing by it forgets the order inside the group.

  In words: count the ordered picks, then divide by the number of orders of each group.
- **Words with repeated letters.** How many ways can you arrange BANANA? Pretend the letters are all different: $6! = 720$. You can swap the three A's among themselves in $3! = 6$ ways. You can swap the two N's in $2! = 2$ ways. These swaps give the same word. So there are $720 / (6 \times 2) = 60$ words.

The catch: **divide only when everything has been counted the same number of times.** In the bottom-right panel, {A, B} appears twice in the ordered list but {A, A} only once. Dividing everything by 2 is wrong. That is why "repeats allowed, order doesn't matter" needs its own formula.

### Try it: list every selection
Move the sliders and tick the boxes. Then hover over a box to see how many orderings it has. Tick "Repeats allowed" with "Order matters" unticked and watch the readout. The divide-by-$k!$ shortcut breaks.

```dataviewjs
// Try it: pick k of n stocks under each counting rule and see every possible selection listed.
const dark = document.body.classList.contains("theme-dark");
const C = dark
  ? { blue: "#3987e5", orange: "#d95926", ink: "#f0efec", ink2: "#c3c2b7", surface: "#1a1a19", ring: "rgba(255,255,255,0.10)" }
  : { blue: "#2a78d6", orange: "#eb6834", ink: "#0b0b0b", ink2: "#52514e", surface: "#fcfcfb", ring: "rgba(11,11,11,0.10)" };
const NAMES = "ABCDEF", CAP = 150, W = 560;
const root = dv.container.createDiv();
root.style.cssText = `position:relative;max-width:${W}px;padding:12px 14px;border-radius:8px;background:${C.surface};` +
  `border:1px solid ${C.ring};color:${C.ink};font:13px system-ui,-apple-system,"Segoe UI",sans-serif`;

// Controls
const controls = root.createDiv();
controls.style.cssText = "display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center";
const slider = (label, min, max, value) => {
  const wrap = controls.createEl("label");
  wrap.style.cssText = `display:flex;gap:6px;align-items:center;color:${C.ink2}`;
  wrap.createSpan({ text: label });
  const input = wrap.createEl("input", { type: "range" });
  Object.assign(input, { min, max, step: 1, value });
  const out = wrap.createSpan();
  out.style.cssText = `min-width:1em;color:${C.ink};font-variant-numeric:tabular-nums`;
  return { input, out };
};
const check = (label, checked) => {
  const wrap = controls.createEl("label");
  wrap.style.cssText = `display:flex;gap:4px;align-items:center;color:${C.ink2}`;
  const input = wrap.createEl("input", { type: "checkbox" });
  input.checked = checked;
  wrap.createSpan({ text: label });
  return input;
};
const sn = slider("Stocks n", 2, 6, 4), sk = slider("Picks k", 1, 4, 2);
const cOrd = check("Order matters", false), cRep = check("Repeats allowed", false);

// Legend (identity never by colour alone: the tooltip and readout say it in words too)
const legend = root.createDiv();
legend.style.cssText = `display:flex;flex-wrap:wrap;gap:4px 14px;margin:8px 0 4px;color:${C.ink2};font-size:12px`;
const key = (color, text) => {
  const s = legend.createSpan();
  s.innerHTML = `<svg width="12" height="12"><rect x="1" y="1" width="10" height="10" rx="2" fill="${color}" ` +
    `fill-opacity="0.25" stroke="${color}"/></svg> `;
  s.appendText(text);
};
key(C.blue, "all picks different");
key(C.orange, "contains a repeat");
legend.createSpan({ text: "·  hover a box to see its orderings" });

const NS = "http://www.w3.org/2000/svg";
const svg = document.createElementNS(NS, "svg");
svg.style.cssText = "width:100%;height:auto;display:block";
root.appendChild(svg);
const mk = (tag, attrs, parent = svg) => {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  parent.appendChild(e);
  return e;
};
const tip = root.createDiv();
tip.style.cssText = `position:absolute;pointer-events:none;display:none;padding:6px 8px;border-radius:6px;` +
  `background:${C.surface};border:1px solid ${C.ring};box-shadow:0 2px 8px rgba(0,0,0,.15);color:${C.ink};` +
  `font-size:12px;line-height:1.4;white-space:nowrap`;
const readout = root.createDiv();
readout.style.cssText = `margin-top:8px;color:${C.ink2};line-height:1.5`;

// Counting helpers
const fact = m => (m <= 1 ? 1 : m * fact(m - 1));
const comb = (a, b) => (b < 0 || b > a ? 0 : fact(a) / (fact(b) * fact(a - b)));
const word = s => s.map(i => NAMES[i]).join("");
function selections(n, k, ordered, rep) {
  const out = [];
  const grow = (prefix, start) => {
    if (prefix.length === k) { out.push(prefix); return; }
    for (let i = ordered ? 0 : start; i < n; i++) {
      if (!rep && prefix.includes(i)) continue;
      grow(prefix.concat(i), rep ? i : i + 1);
    }
  };
  grow([], 0);
  return out;
}
const orderings = s => {            // distinct orderings of a group = k! / (product of repeat-count factorials)
  const m = {};
  s.forEach(i => { m[i] = (m[i] || 0) + 1; });
  return Object.values(m).reduce((acc, c) => acc / fact(c), fact(s.length));
};
const perms = s => {                // list those distinct orderings (k <= 4, so at most 24)
  if (s.length <= 1) return [s];
  const seen = new Set(), res = [];
  s.forEach((x, i) => perms(s.slice(0, i).concat(s.slice(i + 1))).forEach(p => {
    const q = [x].concat(p);
    if (!seen.has(q.join())) { seen.add(q.join()); res.push(q); }
  }));
  return res;
};

function showTip(s, ord, px, py) {
  const m = orderings(s), list = perms(s).map(word);
  const group = "{" + [...s].sort((a, b) => a - b).map(i => NAMES[i]).join(", ") + "}";
  tip.innerHTML = ord
    ? `<b>Sequence ${word(s)}</b><br>Its group ${group} has ${m} ordering${m > 1 ? "s" : ""} in this list`
    : `<b>Group ${group}</b><br>Appears ${m} time${m > 1 ? "s" : ""} in an ordered list:<br>` +
      list.slice(0, 6).join(", ") + (list.length > 6 ? ", …" : "");
  const box = svg.getBoundingClientRect(), rbox = root.getBoundingClientRect(), sc = box.width / W;
  tip.style.left = `${Math.min(box.left - rbox.left + px * sc + 8, rbox.width - 200)}px`;
  tip.style.top = `${box.top - rbox.top + py * sc}px`;
  tip.style.display = "block";
}

function draw() {
  const n = Number(sn.input.value), k = Number(sk.input.value), ord = cOrd.checked, rep = cRep.checked;
  sn.out.textContent = n; sk.out.textContent = k;
  const all = selections(n, k, ord, rep), shown = all.slice(0, CAP);
  const cw = 18 + 11 * k, ch = 26, gap = 6, cols = Math.floor((W + gap) / (cw + gap));
  const H = Math.max(1, Math.ceil(shown.length / cols)) * (ch + gap);
  svg.setAttribute("viewBox", `-3 -3 ${W + 6} ${H + 6}`);
  svg.replaceChildren();
  shown.forEach((s, idx) => {
    const x = (idx % cols) * (cw + gap), y = Math.floor(idx / cols) * (ch + gap);
    const color = new Set(s).size < s.length ? C.orange : C.blue;
    mk("rect", { x, y, width: cw, height: ch, rx: 4, fill: color, "fill-opacity": 0.22, stroke: color, "stroke-width": 1.2 });
    mk("text", { x: x + cw / 2, y: y + 17, "text-anchor": "middle", fill: C.ink, "font-size": 13, "font-weight": 600 })
      .textContent = word(s);
    const hit = mk("rect", { x: x - gap / 2, y: y - gap / 2, width: cw + gap, height: ch + gap, fill: "transparent" });
    hit.addEventListener("mouseenter", () => showTip(s, ord, x + cw, y));
    hit.addEventListener("mouseleave", () => { tip.style.display = "none"; });
  });

  const nk = n ** k, kf = fact(k), perm = comb(n, k) * kf;
  let count, formula, why;
  if (ord && rep) {
    count = nk; formula = `n^k = ${n}^${k}`;
    why = `${n} choices at each of the ${k} picks, because a stock can be picked again.`;
  } else if (ord) {
    count = perm; formula = k > n ? "0" : `n × (n−1) × … = ` + Array.from({ length: k }, (_, i) => n - i).join(" × ");
    why = "Each pick has one fewer choice than the pick before it.";
  } else if (!rep) {
    count = comb(n, k); formula = `C(${n}, ${k}) = ${perm} ÷ ${k}!`;
    why = `The ordered list has ${perm} sequences, and every group appears in it exactly ${k}! = ${kf} times, so divide.`;
  } else {
    count = comb(n + k - 1, k); formula = `C(n+k−1, k) = C(${n + k - 1}, ${k})`;
    why = k < 2 ? "With one pick, a repeat can't happen."
      : `Shortcut trap: ${nk} ÷ ${k}! = ${+(nk / kf).toFixed(2)}, not ${count}. Orange groups have fewer than ` +
        `${kf} orderings, so dividing by ${k}! undercounts them. Stars and bars gets it right.`;
  }
  if (!rep && k > n) why = `You can't pick ${k} different stocks from only ${n}.`;
  readout.replaceChildren();
  readout.createEl("strong", { text: `Count: ${count}` }).style.color = C.ink;
  readout.appendText(`  =  ${formula}`);
  readout.createEl("div", { text: why });
  if (all.length > CAP) readout.createEl("div", { text: `Showing the first ${CAP} of ${all.length}.` });
  return { count, listed: all.length };
}
[sn.input, sk.input].forEach(el => el.addEventListener("input", draw));
[cOrd, cRep].forEach(el => el.addEventListener("change", draw));
draw();
```

### Stars and bars: identical things into boxes
Some problems hand out identical things. Say you split 5 identical units of risk among 3 sectors, and a sector may get none.
- Draw the 5 units as stars and use 2 bars to separate the 3 sectors. `★★|★|★★` means 2, 1, 2, and `★★★★★||` means 5, 0, 0.
- Every split is one row of 5 stars and 2 bars, and every such row is a split. So count the rows. There are 7 slots, and you choose which 2 hold bars: $\binom{7}{2} = 21$.
- In general, $k$ identical items into $n$ boxes is a row of $k$ stars and $n-1$ bars. So there are $\binom{k+n-1}{n-1}$ ways.
- If every box must get at least one, give one to each box first. Then split the remaining $k-n$ freely: $\binom{k-1}{n-1}$ ways.

This is also the "repeats allowed, order doesn't matter" count. Such a pick only records how many times each item was chosen. That is $k$ picks (stars) spread over $n$ items (boxes). For 2 picks from 4 stocks that gives $\binom{5}{2} = 10$, as in the figure.

### "At least one" is one minus "none"
Counting "at least one" directly means adding up many overlapping cases. Counting "none" is usually a single product. The **birthday problem** shows this. In a room of $n$ people, what is the chance that two share a birthday? (Assume 365 equally likely birthdays.)
- **Nobody shares:** the first person can have any day. The second must avoid one day, the third must avoid two, and so on. By the multiplication rule,
$$P(\text{all different}) = \frac{365}{365}\times\frac{364}{365}\times\dots\times\frac{365-n+1}{365}.$$
  - **$n$:** the number of people in the room.
  - **Each fraction:** the chance that the next person avoids all the birthdays already taken.

  In words: the chance that all birthdays are different is the product of these "avoid" chances.
- **At least one pair** is 1 minus that. It passes 50% at just 23 people.

Why so few? What matters is the number of **pairs**. With 23 people there are $\binom{23}{2} = 253$ pairs, and each pair matches with chance $1/365$. Compare the much rarer event that someone shares *your* birthday. Only 22 of those comparisons involve you.

![[Attachments/Counting and Combinatorics/birthday-pairs.svg]]
*The blue curve rises fast because the number of pairs grows like $n^2/2$. The orange curve (someone matches you) grows only about linearly and needs 253 other people to pass 50%. The same arithmetic explains a fact about large searches. A large search always finds some striking coincidence, even though any particular one is unlikely.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> d = 365                                   # equally likely birthdays
> n = np.arange(1, 71)                      # people in the room
> p_none = np.cumprod((d - (n - 1)) / d)    # 365/365 * 364/365 * ... * (365-n+1)/365
> p_shared = 1 - p_none                     # some pair shares a birthday
> p_yours = 1 - ((d - 1) / d) ** (n - 1)    # someone shares YOUR birthday
>
> fig, ax = plt.subplots(figsize=(8.2, 4.6))
> ax.plot(n, p_shared, color=BLUE, label="some pair shares a birthday")
> ax.plot(n, p_yours, color=ORANGE, label="someone shares YOUR birthday")
> ax.axhline(0.5, color=AXIS, linewidth=1)
> dots(ax, [23], [p_shared[22]], color=BLUE, zorder=5)
> dots(ax, [23], [p_yours[22]], color=ORANGE, zorder=5)
> ax.annotate(f"23 people: {p_shared[22]:.1%}\n(253 pairs to compare)", xy=(23, p_shared[22]), xytext=(29, 0.36),
>             fontsize=10, color=INK2, arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=1))
> ax.annotate(f"23 people: {p_yours[22]:.1%}\n(only 22 comparisons involve you)", xy=(23, p_yours[22]),
>             xytext=(38, 0.21), fontsize=10, color=INK2,
>             arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=1))
> ax.text(70, 0.515, "50%", ha="right", va="bottom", fontsize=9, color=INK2)
> ax.set_xlim(0, 71); ax.set_ylim(0, 1.02)
> ax.set_yticks([0, 0.25, 0.5, 0.75, 1], ["0%", "25%", "50%", "75%", "100%"])
> ax.set_xlabel("Number of people $n$")
> ax.set_ylabel("Probability")
> ax.set_title("The birthday problem: pairs grow much faster than people")
> ax.legend(loc="upper left")
> save(fig, "Counting and Combinatorics", "birthday-pairs")
> ```

### Fixing overlaps: inclusion–exclusion
To count "A or B or C" when the sets overlap:
1. Add the sizes of the three sets.
2. Subtract each pairwise overlap.
3. Add back the triple overlap. Step 2 removed the items that are in all three sets once too often.

This is **inclusion–exclusion**. With more sets it keeps alternating: add the singles, subtract the pairs, add the triples, and so on. In the end every item is counted exactly once.

A classic: $n$ people check their hats and get them back at random. What's the chance that nobody gets their own hat? Inclusion–exclusion gives $1 - \frac{1}{1!} + \frac{1}{2!} - \frac{1}{3!} + \dots$. This quickly settles at $1/e \approx 0.368$. Surprisingly, it barely depends on $n$.

### Paths on a grid, and binomial trees
Take a grid that is 4 blocks wide and 3 blocks high. Walk from the bottom-left corner to the top-right corner. You can only move right (R) or up (U). Every route is a word with 4 R's and 3 U's, such as RRURUUR. A route is fixed once you choose which 3 of the 7 steps are U's. So there are $\binom{7}{3} = 35$ routes.

The same count appears in a **binomial tree** of up and down price moves. After 7 steps there are $\binom{7}{3} = 35$ paths with exactly 3 ups. If each step goes up with probability $p$, every one of those paths has probability $p^3(1-p)^4$. So the probability of exactly 3 ups is $\binom{7}{3}p^3(1-p)^4$. This is the binomial distribution ([[Common Discrete Distributions]], [[Random Walks and Gambler's Ruin]]).

One more useful fact, **Pascal's rule**: $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$. Look at all groups of $k$ from $n$ stocks. There are two cases. Stock number $n$ is in the group, and you choose the other $k-1$ from the remaining $n-1$. Or it isn't, and you choose all $k$ from the remaining $n-1$.

> [!tip] Explain it back (about 30 seconds)
> "When all outcomes are equally likely, a probability is the number of outcomes I care about divided by the total. So I need to count. The lists are too long to write out, so I use the multiplication rule. If a choice happens in stages, I multiply the number of options at each stage. That counts ordered picks directly. If order doesn't matter, every group of $k$ was counted $k!$ times, once per ordering. So I divide by $k!$ and get $n$ choose $k$. Before picking a formula I ask two questions: does order matter, and can an item repeat? For identical things going into boxes I use stars and bars. For 'at least one' I count 'none' and subtract from one. I fix overlaps with inclusion–exclusion. And I always count the top and the bottom of the fraction the same way."

## Definition and Key Results

**Multiplication rule.** Suppose a procedure has $r$ stages. Suppose stage $i$ always offers $m_i$ options, whatever happened earlier. Then there are $m_1 \times m_2 \times \dots \times m_r$ outcomes. In words: multiply the number of options across the stages.

**Addition rule and complement.** Write $|A|$ for the number of items in a set $A$. For sets that don't overlap, $|A \cup B| = |A| + |B|$. Here $A \cup B$ means "in $A$ or in $B$". In words: with no overlap, the count of "A or B" is the sum of the two counts. If $A$ sits inside a sample space of $N$ outcomes, the complement has $N - |A|$ outcomes.

**The four ways to pick $k$ items from $n$.** Here $n$ is the number of distinct items and $k$ is the number of picks.

| | Repeats allowed | No repeats |
|---|---|---|
| **Order matters** | $n^k$: each of the $k$ picks has $n$ options. *A 4-digit PIN: $10^4$.* | $\dfrac{n!}{(n-k)!} = n(n-1)\cdots(n-k+1)$. *Gold, silver, bronze among 8 runners: 336.* |
| **Order doesn't matter** | $\dbinom{n+k-1}{k}$ (stars and bars). *2 picks from 4 stocks with repeats: 10.* | $\dbinom{n}{k} = \dfrac{n!}{k!\,(n-k)!}$. *A 5-card hand: 2,598,960.* |

**Properties of $\binom{n}{k}$.**
- **Symmetry:** $\binom{n}{k} = \binom{n}{n-k}$. Choosing 3 of 5 stocks to hold is the same as choosing the 2 to leave out.
- **Pascal's rule:** $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$. Each row of Pascal's triangle is built from the row above.
- **All subsets:** $\sum_{k=0}^{n}\binom{n}{k} = 2^n$. Each item is either in or out, so a set of $n$ items has $2^n$ subsets.
- **Binomial theorem:** $(a+b)^n = \sum_{k=0}^{n}\binom{n}{k}a^k b^{n-k}$. When you multiply out the $n$ brackets, the term $a^k b^{n-k}$ appears once for every way of taking $a$ from $k$ of the brackets.

**Multinomial coefficient.** Arrange $n$ items made of $n_1$ copies of type 1, $n_2$ copies of type 2, …, $n_r$ copies of type $r$ (so $n_1 + \dots + n_r = n$). The number of distinct arrangements is
$$\binom{n}{n_1, n_2, \dots, n_r} = \frac{n!}{n_1!\,n_2!\cdots n_r!}.$$
- **$n$:** the total number of items.
- **$n_1, \dots, n_r$:** the number of identical copies of each type.
- **$n!$:** the arrangements if all items were different.
- **$n_1!\,n_2!\cdots n_r!$:** the swaps among identical copies that change nothing.

In words: arrange everything as if all different, then divide out the swaps among identical copies. MISSISSIPPI: $11!/(1!\,4!\,4!\,2!) = 34{,}650$.

**Stars and bars.** The number of ways to put $k$ identical items into $n$ distinct boxes is
$$\binom{k+n-1}{n-1}\ \text{if boxes may be empty},\qquad \binom{k-1}{n-1}\ \text{if every box gets at least one}.$$
- **$k$:** the number of identical items (the stars).
- **$n$:** the number of boxes. There are $n-1$ bars between them.
- **$k+n-1$:** the number of slots in a row of stars and bars.

In words: count the ways to choose which slots in the row hold the bars.

These formulas also count the solutions of $x_1 + \dots + x_n = k$ in whole numbers. The first is for every $x_i \ge 0$. The second is for every $x_i \ge 1$.

**Inclusion–exclusion.**
$$|A \cup B| = |A| + |B| - |A\cap B|$$
$$|A \cup B \cup C| = |A|+|B|+|C| - |A\cap B| - |A\cap C| - |B\cap C| + |A\cap B\cap C|$$
- **$|A|$:** the number of items in set $A$.
- **$A \cup B$:** the items in $A$ or in $B$ (the union).
- **$A \cap B$:** the items in both $A$ and $B$ (the overlap).

In words: add the sets, then correct for the items that were counted more than once.

In general: add the sizes of the single sets, subtract all pairwise overlaps, add all triple overlaps, and so on with alternating signs.

**Derangements.** A **derangement** is an ordering that leaves nothing in its original place. The number of derangements of $n$ items is $D_n$, and the fraction of all $n!$ orderings that are derangements is
$$\frac{D_n}{n!} = \sum_{j=0}^{n}\frac{(-1)^j}{j!} \;\longrightarrow\; \frac1e \approx 0.368.$$
- **$D_n$:** the number of derangements of $n$ items.
- **$n!$:** the number of all orderings.
- **The sum:** $1 - 1 + \tfrac12 - \tfrac16 + \dots$, with alternating signs, up to the term $j = n$.
- **$e$:** the constant $2.718\ldots$

In words: about 36.8% of all orderings leave nothing in its original place, for almost any $n$.

For example, $D_4 = 9$ of the 24 orderings of 4 items.

**Hypergeometric probability (sampling without replacement).** A population of $N$ items contains $K$ "successes". Draw $n$ of them without replacement. Then
$$P(\text{exactly } j \text{ successes}) = \frac{\binom{K}{j}\binom{N-K}{n-j}}{\binom{N}{n}}.$$
- **$N$:** the size of the population. **$K$:** the number of successes in it.
- **$n$:** the number of items you draw. **$j$:** the number of successes among them.
- **Top:** choose which $j$ of the successes you got and which $n-j$ of the failures.
- **Bottom:** all equally likely samples of size $n$.

In words: the probability is the number of samples with exactly $j$ successes, divided by the number of all samples.

**Birthday bound.** With $n$ people and $d$ equally likely days,
$$P(\text{some match}) = 1 - \prod_{i=0}^{n-1}\Big(1 - \frac{i}{d}\Big) \approx 1 - \exp\!\Big(-\frac{n(n-1)}{2d}\Big).$$
- **$n$:** the number of people. **$d$:** the number of equally likely days.
- **$\prod$:** a product. Here it multiplies the "avoid" chances $1 - i/d$ for each new person.
- **$n(n-1)/2$:** the number of pairs of people.
- **$n(n-1)/(2d)$:** the number of pairs divided by $d$. This is the expected number of matching pairs.

In words: the chance of a match is one minus the chance that every person avoids all the earlier birthdays.

A match becomes likely once $n$ reaches about $\sqrt{d}$. The 50% point is near $1.18\sqrt{d}$.

> [!note]- Advanced: Stirling's formula, Catalan numbers, Vandermonde's identity
> **Stirling's formula.** $n! \approx \sqrt{2\pi n}\,(n/e)^n$, with a relative error of about $1/(12n)$. For $10!$ it gives 3,598,696 against the exact 3,628,800 (0.8% low). Two consequences: $\binom{2n}{n} \approx 4^n/\sqrt{\pi n}$, and $\ln\binom{n}{k} \approx n\,H(k/n)$, where $H(p) = -p\ln p - (1-p)\ln(1-p)$ is the entropy. So the number of subsets of a given proportion grows exponentially in $n$.
>
> **Catalan numbers and the reflection trick.** How many up/down paths of length $2n$ start and end at 0 and never go below 0? There are $\binom{2n}{n}$ paths with $n$ ups in total. Call a path bad if it touches $-1$. Reflect its part before the first touch across the line $-1$. This matches bad paths one-to-one with all paths from $-2$ to $0$. Those paths have $n+1$ ups and $n-1$ downs, and there are $\binom{2n}{n+1}$ of them. So the good paths number
> $$C_n = \binom{2n}{n} - \binom{2n}{n+1} = \frac{1}{n+1}\binom{2n}{n}:\quad 1, 1, 2, 5, 14, 42, \dots$$
> The same reflection argument gives the ballot problem and first-passage probabilities of random walks ([[Random Walks and Gambler's Ruin]]).
>
> **Vandermonde's identity.** $\binom{m+n}{k} = \sum_j \binom{m}{j}\binom{n}{k-j}$. Choosing $k$ from two groups combined means choosing $j$ from the first and $k-j$ from the second, for some $j$. It is why the hypergeometric probabilities add up to 1.

## Derivation

**Why the formulas are true, in words.**
- **Ordered picks without repeats:** there are $n$ options for the first pick, $n-1$ for the second, down to $n-k+1$ for the $k$-th. Multiply.
- **Combinations:** the ordered count lists every group of $k$ exactly $k!$ times, once per ordering. So divide by $k!$.
- **Stars and bars:** splits of $k$ identical items into $n$ boxes match one-to-one with rows of $k$ stars and $n-1$ bars. A row is fixed once you choose where the bars go.
- **Inclusion–exclusion:** take an item that lies in exactly $m$ of the sets. The alternating sum counts it $m - \binom{m}{2} + \binom{m}{3} - \dots$ times. That always equals 1.
- **Birthday approximation:** each factor $1 - i/d$ is close to $e^{-i/d}$ when $i/d$ is small. Multiplying exponentials adds their exponents.

> [!note]- Full derivation
> ### 1. Permutations
> Stage $i$ (for $i = 1, \dots, k$) chooses among the $n - (i-1)$ items not used yet. That number doesn't depend on which items were used, so the multiplication rule applies:
> $$P(n,k) = n(n-1)\cdots(n-k+1) = \frac{n!}{(n-k)!}.$$
>
> ### 2. Combinations
> Build an ordered selection in two stages: first choose the set of $k$ items ($\binom{n}{k}$ ways), then order it ($k!$ ways). So $P(n,k) = \binom{n}{k}\,k!$, which gives $\binom{n}{k} = \dfrac{n!}{k!\,(n-k)!}$.
>
> ### 3. Pascal's rule
> With the common denominator $k!\,(n-k)!$:
> $$\binom{n-1}{k-1} + \binom{n-1}{k} = \frac{(n-1)!\,k}{k!\,(n-k)!} + \frac{(n-1)!\,(n-k)}{k!\,(n-k)!} = \frac{(n-1)!\,n}{k!\,(n-k)!} = \binom{n}{k}.$$
>
> ### 4. Stars and bars
> Map a solution $(x_1, \dots, x_n)$ of $x_1 + \dots + x_n = k$ with $x_i \ge 0$ to the string: $x_1$ stars, a bar, $x_2$ stars, a bar, …, $x_n$ stars. The string has $k + n - 1$ symbols, of which $n-1$ are bars. Every such string decodes to exactly one solution. So the map is a bijection (a one-to-one match), and the count is $\binom{k+n-1}{n-1}$. For $x_i \ge 1$, substitute $y_i = x_i - 1 \ge 0$. Then $\sum y_i = k - n$, and the count is $\binom{k-1}{n-1}$.
>
> ### 5. Inclusion–exclusion
> Claim: $\big|\bigcup_{i=1}^r A_i\big| = \sum_{S} (-1)^{|S|+1}\big|\bigcap_{i\in S}A_i\big|$, where $S$ runs over the nonempty subsets of $\{1, \dots, r\}$. An item in none of the sets contributes 0 to both sides. An item in exactly $m \ge 1$ of the sets lies in $\bigcap_{i \in S}A_i$ exactly when $S$ is a nonempty subset of those $m$ sets. So the right side counts it
> $$\sum_{j=1}^{m}(-1)^{j+1}\binom{m}{j} = 1 - \sum_{j=0}^{m}(-1)^{j}\binom{m}{j} = 1 - (1-1)^m = 1$$
> times, by the binomial theorem.
>
> ### 6. Derangements
> Let $A_i$ be the set of orderings that leave item $i$ in place. Fixing a given set of $j$ items leaves $(n-j)!$ orderings of the rest, and there are $\binom{n}{j}$ such sets. So
> $$\Big|\bigcup_i A_i\Big| = \sum_{j=1}^{n}(-1)^{j+1}\binom{n}{j}(n-j)! = n!\sum_{j=1}^{n}\frac{(-1)^{j+1}}{j!}.$$
> Subtracting from $n!$ gives $D_n = n!\sum_{j=0}^{n}(-1)^j/j!$. The sum is the Taylor series of $e^{-1}$, cut off after the $j = n$ term. The error is smaller than $1/(n+1)!$. That is why $D_n$ is the integer closest to $n!/e$.
>
> ### 7. Birthday approximation
> Since $1 - x \le e^{-x}$, with near-equality for small $x$,
> $$\prod_{i=0}^{n-1}\Big(1 - \frac{i}{d}\Big) \approx \exp\Big(-\sum_{i=0}^{n-1}\frac{i}{d}\Big) = \exp\Big(-\frac{n(n-1)}{2d}\Big).$$
> Setting this equal to $1/2$ gives $n(n-1) = 2d\ln 2$, so $n \approx \sqrt{2d\ln 2} \approx 1.18\sqrt{d}$, which is 22.5 for $d = 365$.

## Worked Example

**Picking stocks from a small universe.** A universe has 10 stocks. Next month 3 of them will be big winners, but you don't know which. You pick a basket of 4 at random.

1. **How many baskets?** Order doesn't matter and there are no repeats, so $\binom{10}{4} = \dfrac{10 \times 9 \times 8 \times 7}{4!} = \dfrac{5040}{24} = 210$. All 210 baskets are equally likely.
2. **Exactly 2 winners.** Choose which 2 of the 3 winners you hold: $\binom{3}{2} = 3$ ways. Choose the other 2 stocks from the 7 non-winners: $\binom{7}{2} = 21$ ways. Multiply: 63 baskets. So $P = 63/210 = 0.30$.
3. **At least 1 winner.** Use the complement. A basket with no winners takes all 4 stocks from the 7 non-winners: $\binom{7}{4} = 35$. So $P = 1 - 35/210 = 5/6 \approx 0.833$.
4. **Check the whole distribution.** 0 winners: 35 baskets. 1 winner: $3 \times \binom{7}{3} = 105$. 2 winners: 63. 3 winners: $\binom{7}{1} = 7$. The total is $35 + 105 + 63 + 7 = 210$, as it must be. The probabilities are $1/6$, $1/2$, $0.3$ and $1/30$.
5. **Expected number of winners.** From the table, $(0 \cdot 35 + 1 \cdot 105 + 2 \cdot 63 + 3 \cdot 7)/210 = 252/210 = 1.2$. Shortcut: each of your 4 picks is a winner with probability $3/10$. So the average is $4 \times 0.3 = 1.2$ ([[Linearity of Expectation]]).
6. **Order the trades.** If you execute the 4 trades one after another, there are $4! = 24$ possible sequences. Ranking your top 3 out of all 10 stocks has $10 \times 9 \times 8 = 720$ possibilities.
7. **Size the basket.** Split 6 identical units of risk among the 4 stocks, at least 1 each: $\binom{6-1}{4-1} = \binom{5}{3} = 10$ ways. If a stock may get 0: $\binom{6+4-1}{4-1} = \binom{9}{3} = 84$ ways.

## Common Mistakes

The three most common mistakes come first.

- **Assuming outcomes are equally likely when they aren't.** Two dice have 11 possible sums, but $P(\text{sum} = 7) = 6/36$, not $1/11$. Two coins give 0, 1 or 2 heads with probabilities $1/4$, $1/2$, $1/4$, not a third each. Always count the underlying equally likely outcomes. These are the 36 ordered pairs, or HH, HT, TH, TT.
- **Counting the top and bottom differently.** If the numerator counts ordered sequences, the denominator must too. Mixing ordered and unordered counts is the most common interview error.
- **"Pick one special item, then the rest".** This over-counts whenever an outcome can be built in more than one way (see the committee question). Use the complement, or split into non-overlapping cases.
- **Dividing by $k!$ when items repeat.** Different groups have different numbers of orderings (see the figure and the widget).
- **Treating identical-looking items as one in probability.** Three red balls look alike. But you must label them R1, R2, R3 to make the outcomes equally likely. Label them and count. The labels cancel in the ratio.
- **Forgetting the multiplication rule's condition.** The number of options at each stage must not depend on earlier choices. Example: four-digit numbers with distinct digits. The first digit can't be 0, so it has 9 options. The next digits have 9, 8 and 7 options. So the count is $9 \times 9 \times 8 \times 7 = 4{,}536$. Handle the awkward constraint first.
- **Counting is not probability for dependent events.** The $2^n$ joint outcomes of $n$ prediction-market contracts are neither equally likely nor independent.
- **Overflow and rounding.** Compute $\binom{n}{k}$ with `math.comb` (exact integers) or in logs (`scipy.special.gammaln`). Don't divide floating-point factorials.

## Python

The script lists selections by brute force to confirm each formula. It then checks the birthday problem, derangements and the worked example against simulation or `scipy`.

```python
import math
from itertools import product, permutations, combinations, combinations_with_replacement
import numpy as np
from scipy.stats import hypergeom

rng = np.random.default_rng(0)

# 1) The four basic counts: listing every selection agrees with the formulas
n, k = 5, 3
items = range(n)
rules = {
    "ordered, repeats":      (product(items, repeat=k),                n**k),
    "ordered, no repeats":   (permutations(items, k),                  math.perm(n, k)),
    "unordered, no repeats": (combinations(items, k),                  math.comb(n, k)),
    "unordered, repeats":    (combinations_with_replacement(items, k), math.comb(n + k - 1, k)),
}
for name, (listing, formula) in rules.items():
    listed = len(list(listing))
    assert listed == formula
    print(f"{name:22s} listed {listed:3d} = formula {formula:3d}")

# 2) Overcount, then divide: arrangements of a word with repeated letters
listed = len(set(permutations("BANANA")))             # 720 orderings, many identical
formula = math.factorial(6) // (math.factorial(3) * math.factorial(2))
assert listed == formula == 60
mississippi = math.factorial(11) // (math.factorial(4) ** 2 * math.factorial(2))
print(f"\nBANANA: {listed} arrangements   MISSISSIPPI: {mississippi}")

# 3) Stars and bars + inclusion-exclusion: ways three dice sum to 10
brute = sum(1 for r in product(range(1, 7), repeat=3) if sum(r) == 10)
# y_i = die_i - 1 lies in 0..5 and y1 + y2 + y3 = 7. Count all solutions, remove those with some y_i >= 6
ie = math.comb(7 + 2, 2) - 3 * math.comb(1 + 2, 2)
assert brute == ie == 27
print(f"three dice sum to 10: {brute} of 216 outcomes, P = {brute / 216:.4f}")

# 4) Birthday problem for 23 people: exact, approximation, simulation
d, m = 365, 23
exact = 1 - math.prod((d - i) / d for i in range(m))
approx = 1 - math.exp(-math.comb(m, 2) / d)
days = np.sort(rng.integers(0, d, size=(200_000, m)), axis=1)
sim = np.mean((np.diff(days, axis=1) == 0).any(axis=1))
print(f"\nbirthday, 23 people: exact {exact:.4f}  approx {approx:.4f}  simulated {sim:.4f}")

# 5) Derangements: nobody gets their own hat -> about 1/e
h = 10
formula = sum((-1) ** j / math.factorial(j) for j in range(h + 1))
perms = np.argsort(rng.random((200_000, h)), axis=1)  # uniformly random permutations
fixed = (perms == np.arange(h)).sum(axis=1)
print(f"no one gets own hat (n={h}): formula {formula:.4f}  simulated {np.mean(fixed == 0):.4f}  1/e {1 / math.e:.4f}")
print(f"average number who DO get their own hat: {fixed.mean():.3f}")

# 6) Hypergeometric: 10 stocks, 3 future winners, you pick 4 at random
p2 = math.comb(3, 2) * math.comb(7, 2) / math.comb(10, 4)
p_any = 1 - math.comb(7, 4) / math.comb(10, 4)
assert np.isclose(p2, hypergeom(M=10, n=3, N=4).pmf(2))
print(f"\nP(exactly 2 winners) = {p2:.3f}   P(at least 1 winner) = {p_any:.3f}")

# 7) Why researchers care: candidate pairs in a 500-stock universe
pairs = math.comb(500, 2)
print(f"pairs among 500 stocks: {pairs:,}; false positives at 5% if none is real: {0.05 * pairs:,.0f}")
```

Expected output (the simulated digits may differ slightly with your numpy version):
```
ordered, repeats       listed 125 = formula 125
ordered, no repeats    listed  60 = formula  60
unordered, no repeats  listed  10 = formula  10
unordered, repeats     listed  35 = formula  35

BANANA: 60 arrangements   MISSISSIPPI: 34650
three dice sum to 10: 27 of 216 outcomes, P = 0.1250

birthday, 23 people: exact 0.5073  approx 0.5000  simulated 0.5077
no one gets own hat (n=10): formula 0.3679  simulated 0.3669  1/e 0.3679
average number who DO get their own hat: 1.003

P(exactly 2 winners) = 0.300   P(at least 1 winner) = 0.833
pairs among 500 stocks: 124,750; false positives at 5% if none is real: 6,238
```

What it shows:
- Listing with `itertools` matches all four formulas exactly.
- The BANANA count confirms "over-count, then divide".
- Stars and bars plus inclusion–exclusion count the three-dice sums without listing: 27 of 216.
- The birthday approximation is within 0.01 of the exact 0.507. With 23 people the exponent $253/365$ is almost exactly $\ln 2$. That is why the approximation gives 0.5000.
- The no-own-hat probability is already $1/e$ at $n = 10$. On average exactly one person gets their own hat. Each of the 10 has a $1/10$ chance, and expectations add ([[Linearity of Expectation]]).
- The worked example matches `scipy.stats.hypergeom`.

## Why a Quant Cares

- **First-round brainteasers.** Cards, dice, committees, grid paths and birthdays are standard interview openers. Most become easy once you ask the two questions (order? repeats?). Then you recognise one of the twelve patterns in "Interview Patterns" below.
- **The size of a research search.** Signals × parameters × universes × horizons multiply. 142,500 backtests from 20 signals is not unusual. The best of them looks great by luck. The birthday logic says some coincidence is almost guaranteed in a large search. This is why the number of trials enters the [[Deflated Sharpe Ratio]]. It is also why you need [[Multiple Testing Corrections]] ([[Data Snooping and Backtest Overfitting]]).
- **Pairs trading.** A 500-stock universe has $\binom{500}{2} = 124{,}750$ candidate pairs. If no pair were truly related, a 5% test would still flag about 6,238 of them on average. That expectation holds even though the tests are dependent. Expectations add in all cases ([[Statistical Arbitrage and Pairs Trading]]).
- **Is this overlap surprising?** Two signals each pick a top 50 out of 500 stocks. If they were unrelated, the overlap would follow a hypergeometric distribution with mean $50 \times 50 / 500 = 5$. An overlap of 20 has probability about $10^{-9}$. So the two signals share a driver. Often it is a common factor such as size or volatility.
- **Combinatorial cross-validation.** Split the data into $N$ time blocks and test on $k$ of them at a time. That gives $\binom{N}{k}$ train/test splits. Each block is in the test set $\binom{N-1}{k-1}$ times. That is also the number of complete out-of-sample backtest paths you can build. With $N = 6$ and $k = 2$ that is 15 splits and 5 paths ([[Purged and Embargoed Cross-Validation]]).
- **Binomial trees and distributions.** Path counting gives the binomial distribution and the number of paths to each node of a binomial option-pricing tree ([[Common Discrete Distributions]]).
- **Prediction markets: joint outcomes explode.** $n$ linked yes/no contracts have $2^n$ joint outcomes: 1,024 for 10 events. A 64-team knockout bracket has 63 games and $2^{63} \approx 9.2 \times 10^{18}$ possible results. No market maker can quote every combination. Combinatorial market makers such as the LMSR are built for that problem ([[Market Scoring Rules and LMSR]]).
- **Prediction markets: ordered versus unordered contracts.** With 8 candidates there are $8 \times 7 \times 6 = 336$ exact top-3 finishes but only $\binom{8}{3} = 56$ unordered top-3 sets. Before fees, the 6 exact-order prices of a set should add up to that set's price. Checking every pair of related contracts across 100 markets means $\binom{100}{2} = 4{,}950$ comparisons ([[Prediction Market Arbitrage]]).
- **A caution for event research.** Counting tells you how many joint outcomes exist, not how likely each one is. Events resolved on the same night, such as several states in one election, are correlated. So you can't get joint probabilities by multiplying individual prices.

## Interview Patterns

Counting questions in quant interviews are built from a small set of moves. No one publishes data on how often each comes up. So the order below is a judgement. It follows how much each move is used in the standard interview books ([[Heard on the Street]], [[A Practical Guide to Quantitative Finance Interviews]], [[Fifty Challenging Problems in Probability]]) and in commonly reported questions. For each pattern, learn the **cue** (the wording that shows which pattern it is) and the **move** (what to do). Then try the folded practice question before you open it.

### How to answer in the room
```mermaid
flowchart LR
    A["Clarify<br/>order? repeats?<br/>labelled groups?"] --> B["Try a tiny case<br/>n = 2 or 3, by hand"]
    B --> C["Name the pattern<br/>(table below)"]
    C --> D["Compute,<br/>thinking aloud"]
    D --> E["Check another way<br/>complement, symmetry,<br/>an extreme case"]
```
*Interviewers usually care about this process as much as the final number. If you catch your own error with a check, that counts in your favour. A number with no check behind it is weaker than it looks.*

### Spot the pattern from the wording

| If the question says… | Reach for | Pattern |
|---|---|---|
| "at least one", "not all the same" | count the opposite, subtract from 1 | 1 |
| "a hand with exactly…", "full house", "one pair" | choose the shape (ranks), then fill in suits | 2 |
| "round table", "split into pairs", "teams of 4" | count as labelled, then divide | 3 |
| "A before B", "the last ball", "more heads than" | symmetry, no counting | 4 |
| "sum to", "identical items", "each gets at most" | stars and bars | 5 |
| "divisible by 3, 5 or 7", "every suit", "nobody gets their own" | inclusion–exclusion | 6 |
| "sit together", "not next to each other", "no two consecutive days" | blocks and gaps | 7 |
| "grid paths", "never below zero", "always ahead" | lattice paths and reflection | 8 |
| "$n$ stairs", "no two heads in a row", "tilings" | recursion | 9 |
| "how many games", "rectangles", "handshakes" | count something easier | 10 |
| "expected number of…" | indicators | 11 |
| "how many to be sure", "guarantee" | pigeonhole | 12 |

### 1. Complement: "at least one"
**Cue:** "at least one", "some pair", "not all different".
**Move:** count the opposite, which is usually a single product, and subtract it from 1.

**Example:** the probability of at least one 6 in 4 rolls of a die is $1 - (5/6)^4 = 1 - 625/1296 \approx 0.518$. The Chevalier de Méré's 17th-century puzzle asks a similar question. The probability of at least one double six in 24 rolls of two dice is $1 - (35/36)^{24} \approx 0.491$. That is just below even. But the gambler's rule of thumb "4/6 = 24/36" says the two bets are equally good.

**Trap:** adding up the chances ($4 \times 1/6$) double-counts the outcomes with two or more sixes.

> [!question]- Practice: you are dealt 5 cards. What is the probability of at least one ace?
> No aces means all 5 cards come from the 48 non-aces: $\binom{48}{5}/\binom{52}{5} = 1{,}712{,}304/2{,}598{,}960 \approx 0.659$. So $P(\text{at least one ace}) \approx 0.341$. Sanity check: $5 \times 4/52 \approx 0.385$ is an upper bound, because it double-counts hands with two aces. The answer is a little below it.

### 2. Shape first, then fill: card hands
**Cue:** "a 5-card hand with exactly…", "one pair", "three of a kind", "full house".
**Move:** first choose the **shape**, meaning which ranks play which role. Then fill in the suits. Ranks that play the same role are chosen together with $\binom{13}{r}$. Ranks with different roles are chosen in order, as in $13 \times 12$.

**Example: one pair** (exactly one pair and nothing better). Shape: choose the pair's rank (13 ways). Then choose the three single ranks together: $\binom{12}{3} = 220$. Suits: $\binom42 = 6$ for the pair and $4^3 = 64$ for the singles. That gives $13 \times 220 \times 6 \times 64 = 1{,}098{,}240$ hands, so $P \approx 0.423$.

**Trap:** choosing the single ranks as $12 \times 11 \times 10$ treats them as ordered and over-counts by $3! = 6$. The full-house versus two-pair question below is the same trap.

> [!question]- Practice: what is the probability of three of a kind (exactly, not a full house)? And of a flush?
> **Three of a kind:** choose the triple's rank (13) and suits ($\binom43 = 4$). Choose the two single ranks together: $\binom{12}{2} = 66$. Choose their suits: $4^2 = 16$. The count is $13 \cdot 4 \cdot 66 \cdot 16 = 54{,}912$, so $P \approx 0.0211$. The two singles come from different ranks. That rules out a full house.
> **Flush** (five cards of one suit, straight flushes included): choose the suit (4) and 5 of its 13 ranks, $\binom{13}{5} = 1{,}287$. Count $5{,}148$, so $P \approx 0.00198$. Poker tables show 5,108 because they remove the 40 straight flushes.

### 3. Over-count, then divide by the symmetry
**Cue:** "round table", "split into pairs", "into teams of", "identical", "necklace".
**Move:** count as if everything were labelled and in a line. Then divide by the number of rearrangements that give the same answer.
- **Round table:** $n$ people, and rotations count as the same seating: $n!/n = (n-1)!$. For 6 people, 120.
- **Pairs:** $2n$ people into $n$ unlabelled pairs: $\dfrac{(2n)!}{2^n\,n!}$. Divide by $2^n$ because the order inside each pair doesn't matter. Divide by $n!$ because the order of the pairs doesn't matter. For 8 people that's $40{,}320/(16 \times 24) = 105$. Here is a quicker way to see it. The first person has 7 possible partners. The next unpaired person has 5, then 3, then 1. And $7 \times 5 \times 3 \times 1 = 105$.
- **Teams:** 12 people into 3 teams of 4. If the teams have names (red, green, blue), there are $12!/(4!)^3 = 34{,}650$ ways. If they don't, also divide by $3!$ to get $5{,}775$.

**Trap:** not knowing whether the groups are labelled. Ask the interviewer.

> [!question]- Practice: 8 people are paired up at random. What is the probability that you and your friend end up together?
> $1/7$, because your partner is equally likely to be any of the other 7 people. Counting check: if you two are together, the other 6 people pair up in $5 \times 3 \times 1 = 15$ ways. There are 105 pairings in total, and $15/105 = 1/7$.

### 4. Symmetry instead of counting
**Cue:** "before", "last", "more than", "in which position", random shuffles.
**Move:** find a swap that turns the event into its rival without changing any probabilities. Then the two are equally likely and you are done.
- **First ace before first king** in a shuffled deck: only the 8 aces and kings matter. The first of them is equally likely to be any of the 8. So the answer is $4/8 = 1/2$.
- **The last ball** drawn from an urn with 5 red and 7 blue balls is red with probability $5/12$, the same as the first ball. Every position is equally likely to hold any ball.
- **More heads:** A flips $n+1$ fair coins and B flips $n$. A has one coin more. So A has either more heads than B or more tails than B, and always exactly one of the two. Swapping heads and tails turns one case into the other. So P(A gets more heads) $= 1/2$.

See [[Symmetry Arguments]].

> [!question]- Practice: 10 people stand in a random line. What is the probability that Alice stands somewhere between Bob and Carol?
> $1/3$. Only the relative order of the three matters, and all $3! = 6$ orders are equally likely. Alice is in the middle in 2 of them (BAC and CAB).

### 5. Stars and bars, with caps
**Cue:** "sum to", "distribute identical", "whole-number solutions", "each gets at least / at most".
**Move:** stars for the units and bars between the boxes give $\binom{k+n-1}{n-1}$. For lower bounds, hand those units out first. For upper bounds, use inclusion–exclusion, or count the slack when the caps are tight.

**Example:** 10 identical chips go to 4 traders, at least 1 each. Give everyone one chip and split the other 6 freely: $\binom{6+3}{3} = 84$ ways. (The three-dice question in the Interview Questions below is the same pattern with caps.)

**Trap:** using stars and bars when the items are *different*. Ten different trades assigned to 4 traders is $4^{10}$, because each trade independently picks a trader.

> [!question]- Practice: how many solutions does $x_1 + x_2 + x_3 = 10$ have in whole numbers with $0 \le x_i \le 4$?
> **Inclusion–exclusion:** without caps there are $\binom{12}{2} = 66$ solutions. Force a given $x_i \ge 5$. That leaves a sum of 5, with $\binom{7}{2} = 21$ solutions. There are 3 variables, so subtract 63. Force two variables $\ge 5$. That leaves a sum of 0, which is 1 way, for each of the $\binom32 = 3$ pairs. So $66 - 63 + 3 = 6$.
> **Faster:** let $y_i = 4 - x_i \ge 0$, the slack below each cap. Then $y_1 + y_2 + y_3 = 12 - 10 = 2$, which has $\binom{4}{2} = 6$ solutions. When the caps are close to the total, count the slack instead.

### 6. Inclusion–exclusion
**Cue:** "divisible by 3, 5 or 7", "contains every suit", "nobody gets their own", "misses at least one".
**Move:** add the singles, subtract the pairs, add the triples. For "every type appears", count the complement "some type is missing" this way.

**Example:** the integers from 1 to 1000 divisible by 3, 5 or 7 number $333 + 200 + 142 - 66 - 47 - 28 + 9 = 543$. Each term is $\lfloor 1000/m \rfloor$, for $m$ = 3, 5 and 7, then 15, 21 and 35, then 105.

> [!question]- Practice: what is the probability that a 5-card hand contains all four suits?
> **Shape first:** one suit appears twice and the other three once each. Choose the doubled suit (4) and its two ranks ($\binom{13}{2} = 78$). Then choose one rank in each of the other suits ($13^3$). That gives $4 \cdot 78 \cdot 2{,}197 = 685{,}464$ hands. So $P \approx 0.264$.
> **Inclusion–exclusion check:** the number of hands that miss a given suit is $\binom{39}{5}$. For two given suits it is $\binom{26}{5}$, and for three it is $\binom{13}{5}$. So the count is $\binom{52}{5} - 4\binom{39}{5} + 6\binom{26}{5} - 4\binom{13}{5} = 685{,}464$. Two methods agreeing is the best check you can show in an interview.

### 7. Blocks and gaps: who sits next to whom
**Cue:** "must sit together", "not next to each other", "no two adjacent", "no consecutive days".
**Move:**
- **Together:** glue them into one block, arrange the blocks, then arrange the people inside the block.
- **Apart:** place everyone else first, then drop the restricted items into the gaps between them.

**Example (together):** 6 people in a row with A and B adjacent. Arrange 5 blocks ($5! = 120$) and order A and B inside theirs (2): 240 of 720 seatings, so $P = 1/3$. In general the probability is $2/n$.

**Example (apart):** 5 traders and 3 quants in a row with no two quants adjacent. Seat the traders: $5! = 120$. They leave 6 gaps, `_T_T_T_T_T_`. Choose 3 gaps ($\binom{6}{3} = 20$) and order the quants ($3! = 6$). That gives 14,400 of the $8! = 40{,}320$ seatings, so $P = 5/14 \approx 0.36$.

**General rule:** you can choose $k$ of $n$ positions in a row with no two adjacent in $\binom{n-k+1}{k}$ ways.

> [!question]- Practice: you will trade on 3 of the next 10 days, chosen at random. What is the probability that no two trading days are consecutive?
> By the rule, $\binom{10-3+1}{3} = \binom{8}{3} = 56$ of the $\binom{10}{3} = 120$ choices, so $P = 7/15 \approx 0.47$. Why the rule works: the 7 non-trading days leave 8 gaps (counting both ends). The 3 trading days must go into 3 different gaps.

### 8. Lattice paths and reflection
**Cue:** "paths on a grid", "never below zero", "always ahead", "balanced brackets", an inventory that can't go negative.
**Move:** a path is a word of up and down steps, so count it with $\binom{\text{steps}}{\text{ups}}$. To forbid crossing a line, **reflect**. Flip the part of each bad path before it first hits the line. That turns the bad paths into paths with a different start, which are easy to count.

**The ballot problem.** A gets $a$ votes and B gets $b < a$, and the votes are counted in random order. The probability that A is strictly ahead throughout the count is
$$\frac{a-b}{a+b}.$$
- **$a$:** the number of votes for A. **$b$:** the number of votes for B, with $b < a$.
- **In words:** the probability is the winning margin divided by the total number of votes.
- **Why:** there are two kinds of bad count. The first kind starts with a B vote. The second kind starts with an A vote and later ties. Flip everything before the first tie. A bad count of the second kind becomes one of the first kind (see the figure). It works in reverse too. A count that starts with B must tie at some point, because A finishes ahead. So the two kinds are equally likely. A count starts with B with probability $b/(a+b)$, so $P(\text{bad}) = 2b/(a+b)$ and $P(\text{good}) = (a-b)/(a+b)$.
- **Check with $a = 3$, $b = 2$:** the formula gives $1/5$. Of the $\binom{5}{2} = 10$ orders, only AAABB and AABAB keep A strictly ahead.

![[Attachments/Counting and Combinatorics/ballot-reflection.svg]]
*Blue: a count with 6 votes for A and 4 for B that starts with A but ties after vote 4. Flipping the part before the first tie (orange) gives a count that starts with B and then follows the same path. The flip can be undone. So there are exactly as many bad counts that start with A as counts that start with B.*

> [!example]- How this figure was made (run from the vault root)
> ```python
> import sys; sys.path.insert(0, ".claude/scripts")
> from figstyle import *
> import numpy as np
>
> votes = "AABBBAABAA"                       # 6 votes for A, 4 for B, in counting order
> lead = np.concatenate([[0], np.cumsum([1 if v == "A" else -1 for v in votes])])
> t = np.arange(len(lead))
> tie = int(np.argmax((lead == 0) & (t > 0)))   # first time the count is tied (vote 4)
> mirror = -lead[: tie + 1]                       # flip the part before the first tie
>
> fig, ax = plt.subplots(figsize=(8.2, 4.4))
> ax.axhline(0, color=AXIS, linewidth=1.5)
> ax.text(10.3, 0, "tie", va="center", fontsize=10, color=INK2)
> ax.plot(t, lead, color=BLUE, label="a bad count: starts with A, ties at vote 4")
> dots(ax, t, lead, color=BLUE, zorder=4)
> ax.plot(t[: tie + 1], mirror, color=ORANGE, label="its mirror image before the tie: starts with B")
> dots(ax, t[: tie + 1], mirror, color=ORANGE, zorder=4)
> ax.annotate("first tie: flip everything before it", xy=(tie, 0), xytext=(4.25, -2.35), fontsize=10, color=INK2, ha="left",
>             arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=1, relpos=(0, 0.5)))
> for i, v in enumerate(votes, start=1):
>     ax.text(i - 0.5, 3.1, v, ha="center", fontsize=10, color=INK2)
> ax.text(-0.2, 3.1, "vote:", ha="right", fontsize=10, color=INK2)
> ax.set_xlim(-0.3, 10.8); ax.set_ylim(-2.6, 3.5)
> ax.set_xticks(range(0, 11)); ax.set_yticks(range(-2, 3))
> ax.set_xlabel("Votes counted")
> ax.set_ylabel("A's lead (A votes − B votes)")
> ax.set_title("Ballot problem: flip the part before the first tie")
> ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=1)
> save(fig, "Counting and Combinatorics", "ballot-reflection")
> ```

> [!question]- Practice: a dealer starts flat and, over the day, buys 3 lots from clients and sells 3 lots to clients, one lot at a time in random order. It can't go short. In how many orders does inventory never go negative, and with what probability?
> Count the bad orders by reflection. A bad order touches inventory $-1$ at some first time. Flip the part before that touch across $-1$. It becomes a path from $-2$ to $0$, which has 4 buys and 2 sells. Every such path comes from exactly one bad order. So there are $\binom{6}{2} = 15$ bad orders out of $\binom{6}{3} = 20$, leaving 5 good ones: $P = 1/4$. In general the good count is the Catalan number $\frac{1}{n+1}\binom{2n}{n}$, so the probability is $1/(n+1)$ (see the Advanced callout under Definition and Key Results).

### 9. Recursion: build from the last step
**Cue:** "$n$ stairs", "no two heads in a row", "tilings", or any count where the answer for $n$ clearly depends on smaller $n$.
**Move:** split on the last step (or the first) and write the count for $n$ in terms of smaller counts. Then fill in a table from the small cases up.

**Example:** climb 10 stairs taking 1 or 2 steps at a time. The last move was either a 1-step from stair 9 or a 2-step from stair 8. So $a_n = a_{n-1} + a_{n-2}$, with $a_1 = 1$ and $a_2 = 2$. Here $a_n$ is the number of ways to climb $n$ stairs. The table runs 1, 2, 3, 5, 8, 13, 21, 34, 55, 89. These are the Fibonacci numbers, and $a_{10} = 89$.

**Why not a formula?** A closed form exists (Binet's formula), but nobody expects it. A clean recursion and a quick table are the answer. The same idea for expected values is [[Recursive Expectation]].

> [!question]- Practice: you flip a fair coin 10 times. What is the probability of never getting two heads in a row?
> Let $b_n$ be the number of good sequences of length $n$. A good sequence ends in one of two ways. It ends in T, after any good sequence of length $n-1$. Or it ends in TH, after any good sequence of length $n-2$. So $b_n = b_{n-1} + b_{n-2}$ with $b_1 = 2$ and $b_2 = 3$: 2, 3, 5, 8, 13, 21, 34, 55, 89, 144. So $P = 144/1024 \approx 0.14$.
> **Check with gaps (pattern 7):** with $k$ heads, place them in the $11 - k$ gaps around the $10 - k$ tails: $\sum_k \binom{11-k}{k} = 1 + 10 + 36 + 56 + 35 + 6 = 144$.

### 10. Count something easier
**Cue:** "how many games", "how many rectangles", "handshakes", "crossing points": the direct count looks messy.
**Move:** find something simpler that matches your objects one-to-one, and count that instead.
- **Knockout tournament** with 100 players (byes allowed): how many games? Every game eliminates exactly one player, and 99 players must be eliminated. So there are 99 games. You do not need the bracket.
- **Rectangles on a chessboard:** a rectangle is fixed by choosing 2 of the 9 vertical grid lines and 2 of the 9 horizontal ones: $\binom92^2 = 36^2 = 1{,}296$.
- **Handshakes:** if each of $n$ people shakes hands with everyone else once, there are $\binom{n}{2}$ handshakes, one per pair.

> [!question]- Practice: how many squares of all sizes are on an 8×8 chessboard? Harder: how many points where diagonals cross are inside a convex octagon, if no three diagonals meet at one point?
> **Squares:** a $k \times k$ square can start in $9-k$ positions across and $9-k$ down, so there are $(9-k)^2$ of that size. The total is $8^2 + 7^2 + \dots + 1^2 = 204$.
> **Crossings:** any 4 vertices form a quadrilateral, and its two diagonals cross exactly once. Every crossing comes from exactly one set of 4 vertices. So there are $\binom{8}{4} = 70$.

### 11. Indicators: "expected number of…"
**Cue:** "on average, how many…", "expected number of pairs, runs or matches".
**Move:** don't work out the distribution. Write the count as a sum of 0/1 **indicators**, one for each thing that might happen. The expected count is the sum of their probabilities, even when they depend on each other.
- **Matching birthdays:** among 23 people, the expected number of pairs that share a birthday is $\binom{23}{2}/365 \approx 0.69$.
- **Runs:** in 10 coin flips, a new run starts at flip 1. A new run also starts at each later flip that differs from the one before (probability 1/2 each). That's $1 + 9/2 = 5.5$ runs on average.
- **Distinct faces:** roll a die 6 times. Each face is missing with probability $(5/6)^6$, so the expected number of distinct faces is $6\,(1 - (5/6)^6) \approx 3.99$.

See [[Linearity of Expectation]].

> [!question]- Practice: shuffle a deck. What is the expected number of adjacent pairs of cards with the same rank?
> There are 51 adjacent pairs. For any one of them, the second card matches the first card's rank with probability $3/51$. So the expectation is $51 \times 3/51 = 3$.

### 12. Pigeonhole: "guarantee"
**Cue:** "how many must you draw to be sure", "guarantee", "at least two must".
**Move:** build the worst case. This is the longest run of draws that avoids the goal. Then add one. In general, if $N$ items go into $k$ boxes, some box holds at least $\lceil N/k \rceil$.

**Example:** a drawer in the dark holds 10 black and 10 white socks. To be sure of a pair you need 3. Two socks can differ, but the third must match one of them. To be sure of a *black* pair you need 12, because the worst case draws all 10 white socks first.

> [!question]- Practice: how many cards must you draw from a deck to be sure of 3 of the same suit? And 5 of the same suit?
> For 3: the worst case is two of each suit, which is 8 cards. The next card makes three, so you need 9. For 5: the worst case is four of each suit, which is 16 cards. So you need 17.

## Interview Questions

> [!question]- How many distinct arrangements of the letters in MISSISSIPPI are there?
> The 11 letters are M ×1, I ×4, S ×4 and P ×2. Arrange them as if all different ($11!$ ways), then divide out the swaps among identical letters: $11!/(1!\,4!\,4!\,2!) = 39{,}916{,}800 / 1{,}152 = 34{,}650$.

> [!question]- A team of 4 is chosen from 6 traders and 4 quants. How many teams include at least one quant? Why is "pick one quant, then any 3 others" wrong?
> Use the complement: all teams minus all-trader teams, $\binom{10}{4} - \binom{6}{4} = 210 - 15 = 195$. "Pick a quant (4 ways), then 3 of the remaining 9" gives $4 \times \binom{9}{3} = 336$, which is too big. Take a team with two quants, $Q_1$ and $Q_2$. It is counted once with $Q_1$ as "the" quant and again with $Q_2$. The multiplication rule counts correctly only when each outcome is produced by exactly one path through the stages.

> [!question]- What is the probability of a full house, and of two pair, in a 5-card hand? Why does one use $13 \times 12$ and the other $\binom{13}{2}$?
> There are $\binom{52}{5} = 2{,}598{,}960$ hands.
> - **Full house:** choose the rank of the triple (13) and its suits ($\binom43 = 4$), then the rank of the pair (12) and its suits ($\binom42 = 6$). That is $13 \cdot 4 \cdot 12 \cdot 6 = 3{,}744$ hands, $P \approx 0.00144$.
> - **Two pair:** choose the two pair ranks together, $\binom{13}{2} = 78$; the suits of each pair, $6 \times 6$; and the fifth card from the 44 cards of other ranks. That is $78 \cdot 36 \cdot 44 = 123{,}552$ hands, $P \approx 0.0475$.
> - **The difference:** in a full house the two ranks play different roles. Kings full of threes is not threes full of kings. So order matters: $13 \times 12$. In two pair both ranks play the same role, so $13 \times 12$ would count every hand twice.

> [!question]- How many people do you need for a better-than-even chance that two share a birthday? And for someone to share yours?
> Any pair: $1 - \prod_{i<n}(1 - i/365)$ first passes 0.5 at $n = 23$ (0.507). Intuition: there are 253 pairs, and $1 - e^{-253/365} \approx 0.5$. Someone shares *yours*: you need $1 - (364/365)^m \ge 0.5$. So $m \ge \ln 2 / (-\ln(364/365)) \approx 252.7$, which means 253 other people. The difference is the number of comparisons: about $n^2/2$ pairs against $n - 1$ comparisons with one fixed person.

> [!question]- On a grid, how many shortest paths go from $(0,0)$ to $(4,3)$? How many pass through $(2,2)$, and how many avoid it?
> Each path is 4 R's and 3 U's in some order: $\binom{7}{3} = 35$. Through $(2,2)$: every such path splits uniquely into a leg to $(2,2)$ and a leg onward. So multiply: $\binom{4}{2} \times \binom{3}{1} = 6 \times 3 = 18$. Avoiding it: $35 - 18 = 17$.

> [!question]- In how many ways can three dice sum to 10?
> Let $y_i = \text{die}_i - 1$, so $0 \le y_i \le 5$ and $y_1 + y_2 + y_3 = 7$. Stars and bars without the upper limit gives $\binom{9}{2} = 36$. Now remove the solutions with some $y_i \ge 6$. For a given die, set $z = y_i - 6$. The sum left over is 1, which has $\binom{3}{2} = 3$ solutions. Do that for each of the 3 dice. Two dice can't both exceed 5, because $6 + 6 > 7$. Answer: $36 - 9 = 27$ of 216 outcomes, so $P = 1/8$.

> [!question]- What breaks if you count unordered selections with repeats as $n^k / k!$?
> Dividing by $k!$ assumes every unordered group appears exactly $k!$ times in the ordered list. That holds only when the $k$ items are all different. A group with repeats has fewer distinct orderings. For example, {A, A} appears once among the ordered pairs, not twice. For 2 picks from 4, $16/2 = 8$, but the true count is $\binom{5}{2} = 10$. For 3 picks from 3, $27/6 = 4.5$ isn't even a whole number. The fix is stars and bars, $\binom{n+k-1}{k}$. There is also a point for *probability*. These 10 groups are not equally likely when picks are random. {A, B} is twice as likely as {A, A}.

> [!question]- $n$ people get their hats back in random order. What is the probability that nobody gets their own hat, and how many get their own on average?
> Apply inclusion–exclusion to the events "person $i$ gets their own hat": $P(\text{none}) = \sum_{j=0}^{n}(-1)^j/j! \to 1/e \approx 0.368$, already 0.3679 at $n = 10$. The expected number of matches is exactly 1 for every $n$. Each person matches with probability $1/n$. By [[Linearity of Expectation]] the $n$ indicators have total expectation 1, even though they are dependent. If asked for the probability that at least one person gets their own hat, the answer is $1 - 1/e \approx 0.632$.

## Flashcards
#flashcards/probability

Multiplication rule::If a choice happens in stages with $a$ options, then $b$ options whatever came first, there are $a \times b$ outcomes

Number of ordered picks of $k$ from $n$, no repeats::$n!/(n-k)! = n(n-1)\cdots(n-k+1)$

Why does $\binom{n}{k} = n!/(k!\,(n-k)!)$ divide by $k!$?::The ordered count lists every group of $k$ exactly $k!$ times, once per ordering

Ways to pick $k$ from $n$ when repeats are allowed and order doesn't matter::$\binom{n+k-1}{k}$ (stars and bars)

Ways to split $k$ identical units among $n$ boxes, each getting at least 1::$\binom{k-1}{n-1}$

Arrangements of MISSISSIPPI::$11!/(4!\,4!\,2!) = 34{,}650$

Why is $n^k/k!$ wrong for unordered picks with repeats?::Groups with repeats, like AA, appear fewer than $k!$ times in the ordered list. So dividing every group by $k!$ undercounts

Birthday problem: people needed for a better-than-even chance of a shared birthday::23. There are $\binom{23}{2} = 253$ pairs and $1 - e^{-253/365} \approx 0.5$

Probability that a random ordering of $n$ items leaves nothing in place::$\sum_{j=0}^{n}(-1)^j/j! \to 1/e \approx 0.368$

Inclusion–exclusion for two sets::$|A \cup B| = |A| + |B| - |A \cap B|$

The question says "at least one". What is the move?::Count the opposite ("none") and subtract it from 1

Ways to split $2n$ people into $n$ unlabelled pairs::$(2n)!/(2^n\,n!) = (2n-1)(2n-3)\cdots 1$, which is 105 for 8 people

Seatings of $n$ people at a round table, rotations counted as the same::$(n-1)!$

Ways to choose $k$ of $n$ positions in a row with no two adjacent::$\binom{n-k+1}{k}$

Ballot problem: A gets $a$ votes and B gets $b < a$. Probability A is strictly ahead throughout the count::$(a-b)/(a+b)$

Ways to climb $n$ stairs taking 1 or 2 steps at a time::Fibonacci: $a_n = a_{n-1} + a_{n-2}$ with $a_1 = 1$, $a_2 = 2$; 89 for 10 stairs

Games in a knockout tournament with $n$ players::$n - 1$, because each game eliminates exactly one player

Rectangles on an 8×8 chessboard::$\binom{9}{2}^2 = 1{,}296$: choose 2 vertical and 2 horizontal grid lines

A flips $n+1$ fair coins and B flips $n$. Probability A gets more heads::$1/2$. A has more heads or more tails than B, and exactly one of the two. Swapping heads and tails makes them equally likely

## Related

- [[Conditional Probability]]: counting inside a smaller sample space
- [[Symmetry Arguments]]: answers without counting
- [[Linearity of Expectation]]: expected counts without the full distribution
- [[Common Discrete Distributions]]: the binomial and hypergeometric come from counting
- [[Law of Total Probability]]: splitting into non-overlapping cases
- [[Random Walks and Gambler's Ruin]]: path counting and reflection
- [[Recursive Expectation]]: the recursion pattern applied to expected values
- [[Monte Carlo Simulation]]: checking a count by simulation
- [[Data Snooping and Backtest Overfitting]], [[Multiple Testing Corrections]], [[Deflated Sharpe Ratio]]: why the number of trials matters
- [[Purged and Embargoed Cross-Validation]], [[Statistical Arbitrage and Pairs Trading]]
- [[Prediction Market Arbitrage]], [[Market Scoring Rules and LMSR]]

## Sources

- [[Heard on the Street]]: Crack. Classic quant interview questions, many of them counting and probability brainteasers.
- [[A Practical Guide to Quantitative Finance Interviews]]: Zhou's "green book". Its probability chapter has a section on combinatorial analysis with worked interview problems.
- [[Fifty Challenging Problems in Probability]]: Mosteller. Short problems, many of them solved by careful counting.
- [[Advances in Financial Machine Learning]]: López de Prado. Combinatorial purged cross-validation and its count of splits and backtest paths.
- [[Logarithmic Market Scoring Rules for Modular Combinatorial Information Aggregation]]: Hanson (2007). Market making when the outcome space is combinatorially large.
- Blitzstein and Hwang, *Introduction to Probability* (2nd ed., 2019), chapter 1, "Probability and counting": story proofs, Bose–Einstein counting (stars and bars) and the birthday problem.
- Feller, *An Introduction to Probability Theory and Its Applications*, Vol. 1: the classic treatment of combinatorial analysis and the reflection principle.

## My Notes

## Questions I've Asked
- 2026-11-09 — For Counting and Combinatorics, I want to learn the patterns that are very commonly used in top hedge funds interviews — Twelve recurring moves: complement, shape-then-fill, over-count and divide, symmetry, stars and bars, inclusion-exclusion, blocks and gaps, reflection, recursion, count something easier, indicators, pigeonhole

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
