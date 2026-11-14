---
type: dashboard
cssclasses:
  - qw-home
---
```dataviewjs
// Hero: date, plan clock, next step, quick links and four numbers. Read-only.
const DT = dv.luxon.DateTime;
const now = DT.now(), today = now.startOf("day");
const asDate = v => !v ? null : (v.isLuxonDateTime ? v : DT.fromISO(String(v)));
const onOrBefore = (v, d) => { const x = asDate(v); return !!x && x.isValid && x.startOf("day") <= d; };
const link = (parent, path, text, cls) => {
  const el = dv.el("span", dv.fileLink(path, false, text), cls ? { cls } : undefined);
  parent.appendChild(el);
  return el;
};

// A command in a box with a copy button: one tap copies it, ready to paste into Claude
const cmd = (parent, text) => {
  const box = parent.createSpan({ cls: "qw-cmd" });
  box.createEl("code", { text });
  const btn = box.createEl("button", { cls: "qw-copy", text: "Copy", attr: { "aria-label": `Copy ${text}` } });
  btn.addEventListener("click", async () => {
    try { await navigator.clipboard.writeText(text); btn.setText("Copied"); }
    catch (e) { btn.setText("Copy failed"); }
    setTimeout(() => btn.setText("Copy"), 1500);
  });
  return box;
};

// Plan clock: Essentials Sprint, then a buffer week, then Deepening (all dates from the Study Plan frontmatter)
const plan = dv.page("01-Curriculum/Study Plan") ?? {};
const valid = d => !!d && d.isValid;
let start = asDate(plan.start_date);
start = (valid(start) ? start : today).startOf("day");
const end = start.plus({ months: 6 }).startOf("month").minus({ days: 1 });
const totalDays = Math.round(end.diff(start, "days").days) + 1;
const dayN = Math.round(today.diff(start, "days").days) + 1;
const sprintStart = valid(asDate(plan.sprint_start)) ? asDate(plan.sprint_start).startOf("day") : null;
const sprintWeeks = Number(plan.sprint_weeks) || 0;
const sprintEnd = sprintStart && sprintWeeks ? sprintStart.plus({ days: 7 * sprintWeeks - 1 }) : null;
const deepStart = valid(asDate(plan.deepening_start)) ? asDate(plan.deepening_start).startOf("day") : null;
const phaseDays = Number(plan.phase_days) || 30;
const THEMES = Array.from(plan.sprint_themes ?? []);
const PHASES = ["Foundations", "Statistics & Time Series", "ML & Research Methods",
                "Factors & Portfolios", "Microstructure & Prediction Markets", "Stochastic Calculus & Interview Prep"];
const stage = !sprintEnd ? "classic" : today < sprintStart ? "before" : today <= sprintEnd ? "sprint"
            : deepStart && today < deepStart ? "buffer" : "deep";
const sprintDay = sprintStart ? Math.round(today.diff(sprintStart, "days").days) : 0;  // 0 on the first day
const sprintWeek = Math.floor(sprintDay / 7) + 1;
const phase = stage === "deep" && deepStart
  ? Math.min(6, Math.max(1, Math.floor(Math.round(today.diff(deepStart, "days").days) / phaseDays) + 1))
  : Math.min(6, Math.max(1, (today.year - start.year) * 12 + today.month - start.month + 1));

// Numbers
const topics = dv.pages('"02-Topics"').where(p => p.type === "topic");
const problems = dv.pages('"03-Problems"').where(p => p.type === "problem");
const due = topics.where(p => onOrBefore(p.next_review, today)).length;
const retry = problems.where(p => onOrBefore(p.next_attempt, today) ||
  ((p.result === "failed" || p.result === "partial") && !p.next_attempt)).length;
const started = topics.where(p => p.status !== "not-started").length;
const ready = topics.where(p => (p.confidence ?? 0) >= 4).length;
const logged = new Set(dv.pages('"06-Log/Daily"').array().map(p => p.file.name));
let streak = 0;
for (let d = logged.has(today.toISODate()) ? today : today.minus({ days: 1 });
     logged.has(d.toISODate()); d = d.minus({ days: 1 })) streak++;
const ess = topics.where(p => (Number(p.sprint) || 0) > 0);  // Essentials Sprint topics
const essStarted = ess.where(p => p.status !== "not-started").length;
const essExpected = stage !== "sprint" ? 0
  : ess.where(p => p.sprint < sprintWeek).length
    + Math.round(ess.where(p => p.sprint === sprintWeek).length * (sprintDay % 7 + 1) / 7);
const essGap = essStarted - essExpected;
const rank = p => ({ high: 1, medium: 2 })[p.priority] ?? 3;
const nextUp = topics.where(p => p.status === "not-started").array().sort((a, b) =>
  (a.sprint_order ?? 9999) - (b.sprint_order ?? 9999) || (a.phase ?? 99) - (b.phase ?? 99) ||
  rank(a) - rank(b) || (a.order ?? 999) - (b.order ?? 999))[0];

const hero = dv.container.createDiv({ cls: "qw-hero" });

// Background: a faint random walk, seeded by today's date
let seed = Number(today.toFormat("yyyyLLdd"));
const rand = () => (seed = (seed * 1664525 + 1013904223) % 4294967296) / 4294967296;
const N = 120, W = 1000, H = 200, ys = [];
for (let i = 0, y = 0; i < N; i++) ys.push(y += rand() + rand() + rand() - 1.5 + 0.05);
const lo = Math.min(...ys), hi = Math.max(...ys);
const pts = ys.map((v, i) =>
  `${(i * W / (N - 1)).toFixed(1)},${(H - 8 - (v - lo) / ((hi - lo) || 1) * (H - 24)).toFixed(1)}`);
const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
const gid = "qw-walk-" + Math.random().toString(36).slice(2, 8);
svg.setAttribute("class", "qw-hero-walk");
svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
svg.setAttribute("preserveAspectRatio", "none");
svg.innerHTML =
  `<defs><linearGradient id="${gid}" x1="0" y1="0" x2="0" y2="1">` +
  `<stop offset="0" stop-color="currentColor" stop-opacity="0.2"/>` +
  `<stop offset="1" stop-color="currentColor" stop-opacity="0"/></linearGradient></defs>` +
  `<path d="M${pts.join(" L")} L${W},${H} L0,${H} Z" fill="url(#${gid})"/>` +
  `<path class="qw-walk-line" d="M${pts.join(" L")}"/>`;
hero.appendChild(svg);

const greet = now.hour < 5 ? "Burning the midnight oil" : now.hour < 12 ? "Good morning"
            : now.hour < 18 ? "Good afternoon" : "Good evening";
hero.createDiv({ cls: "qw-eyebrow", text: `${greet} · ${now.toFormat("cccc d LLLL yyyy")}` });
hero.createDiv({ cls: "qw-title", text: "Quant Research Prep" });

const sub = hero.createDiv({ cls: "qw-subtitle" });
if (dayN < 1) {
  sub.setText(`The plan starts on ${start.toFormat("cccc d LLLL")}, in ${1 - dayN} day${dayN === 0 ? "" : "s"}.`);
} else if (stage === "before") {
  sub.setText(`The Essentials Sprint starts on ${sprintStart.toFormat("cccc d LLLL")}.`);
} else if (stage === "sprint") {
  sub.createEl("strong", { text: `Essentials Sprint · week ${sprintWeek} of ${sprintWeeks}` });
  sub.appendText(`${THEMES[sprintWeek - 1] ? ": " + THEMES[sprintWeek - 1] : ""} · day ${sprintDay + 1} of ${7 * sprintWeeks}`);
} else if (stage === "buffer") {
  sub.createEl("strong", { text: "Buffer week" });
  sub.appendText(`: catch up, weak spots and mock interviews · Deepening starts ${deepStart.toFormat("cccc d LLLL")}`);
} else if (stage === "deep") {
  sub.createEl("strong", { text: `Deepening · Phase ${phase}` });
  sub.appendText(`: ${PHASES[phase - 1]} · day ${dayN} of the plan`);
} else if (dayN > totalDays) {
  sub.setText(`All ${totalDays} days of the plan are behind you. Keep reviewing and keep solving problems.`);
} else {
  sub.createEl("strong", { text: `Day ${dayN} of ${totalDays}` });
  sub.appendText(` · Phase ${phase}: ${PHASES[phase - 1]}`);
}

const focus = hero.createDiv({ cls: "qw-focus" });
focus.createSpan({ cls: "qw-focus-label", text: "Next" });
if (due) {
  focus.createEl("strong", { text: `${due} review${due === 1 ? "" : "s"} due` });
  focus.appendText(": run ");
  cmd(focus, "/quiz due");
  focus.appendText(nextUp ? ", then learn " : ".");
} else {
  focus.appendText(nextUp ? "No reviews due. Learn " : "No reviews due. ");
}
if (nextUp) {
  link(focus, nextUp.file.path, nextUp.file.name);
  focus.appendText(" with ");
  cmd(focus, `/learn ${nextUp.file.name}`);
  focus.appendText(".");
} else {
  focus.appendText("Every topic is started: work on weak spots with ");
  cmd(focus, "/quiz weak");
  focus.appendText(".");
}

const nav = hero.createDiv({ cls: "qw-nav" });
for (const [path, text] of [
  ["01-Curriculum/Study Plan.md", "Study Plan"],
  ["00-Dashboard/Knowledge Gaps.md", "Knowledge Gaps"],
  ["00-Dashboard/Mistakes.md", "Mistakes"],
  [`06-Log/Daily/${today.toISODate()}.md`, "Today's log"],
]) if (dv.page(path)) link(nav, path, text, "qw-pill");

const stats = hero.createDiv({ cls: "qw-stats" });
const stat = (value, label, note, mod) => {
  const t = stats.createDiv({ cls: mod ? `qw-stat is-${mod}` : "qw-stat" });
  t.createDiv({ cls: "qw-stat-value", text: String(value) });
  t.createDiv({ cls: "qw-stat-label", text: label });
  t.createDiv({ cls: "qw-stat-note", text: note });
};
stat(due, "Reviews due", due ? "/quiz due" : "all clear", due ? "hot" : "");
stat(retry, "Problems to retry", retry ? "/problem retry" : "none waiting", retry ? "hot" : "");
if (stage === "sprint" || stage === "buffer" || stage === "before") {
  const pace = stage === "sprint"
    ? (essGap === 0 ? "on pace" : `${Math.abs(essGap)} ${essGap > 0 ? "ahead" : "behind"}`)
    : `${ess.length - essStarted} not started`;
  stat(`${essStarted}/${ess.length}`, "Sprint essentials", pace,
       stage === "sprint" ? (essGap <= -4 ? "hot" : essGap >= 0 ? "good" : "") : "");
} else {
  stat(`${started}/${topics.length}`, "Topics started", `${ready} interview-ready`, "");
}
stat(streak, "Day streak", streak ? "sessions in a row" : "log a session today", streak ? "good" : "");
```

## Today

> [!qw-grid]
> > [!qw-sprint] This Week in the Sprint
> > ```dataviewjs
> > // The current sprint week's topics; after the sprint, the essentials not yet started
> > const DT = dv.luxon.DateTime, today = DT.now().startOf("day");
> > const asDate = v => !v ? null : (v.isLuxonDateTime ? v : DT.fromISO(String(v)));
> > const plan = dv.page("01-Curriculum/Study Plan") ?? {};
> > const s0 = asDate(plan.sprint_start), weeks = Number(plan.sprint_weeks) || 0;
> > const themes = Array.from(plan.sprint_themes ?? []);
> > const ess = dv.pages('"02-Topics"').where(p => p.type === "topic" && (Number(p.sprint) || 0) > 0);
> > const head = ["#", "Topic", "Status", "Conf", "Next review"];
> > const row = p => [p.sprint_order, p.file.link, p.status, p.confidence, p.next_review];
> > if (!s0 || !s0.isValid || !weeks || !ess.length) {
> >   dv.paragraph("No Essentials Sprint is set up in the Study Plan.");
> > } else {
> >   const d = Math.round(today.diff(s0.startOf("day"), "days").days);
> >   if (d > 7 * weeks - 1) {
> >     const left = ess.where(p => p.status === "not-started").sort(p => p.sprint_order);
> >     dv.paragraph(left.length
> >       ? `The sprint is over. **${left.length} essentials** are not started yet; they come first in \`/today\`.`
> >       : "Sprint complete: every essential topic is started.");
> >     if (left.length) dv.table(head, left.limit(15).map(row));
> >   } else {
> >     const week = Math.max(1, Math.floor(d / 7) + 1);
> >     const ws = s0.startOf("day").plus({ days: 7 * (week - 1) });
> >     dv.paragraph(`${d < 0 ? "Starts " + s0.toFormat("d LLL") + " · " : ""}**Week ${week}** ` +
> >       `(${ws.toFormat("d LLL")}–${ws.plus({ days: 6 }).toFormat("d LLL")})` +
> >       `${themes[week - 1] ? ": " + themes[week - 1] : ""}`);
> >     dv.table(head, ess.where(p => p.sprint === week).sort(p => p.sprint_order).map(row));
> >   }
> > }
> > ```
>
> > [!qw-due] Due for Review
> > ```dataview
> > TABLE WITHOUT ID file.link AS Topic, subject AS Subject, confidence AS Conf, next_review AS Due
> > FROM "02-Topics"
> > WHERE type = "topic" AND next_review AND next_review <= date(today)
> > SORT next_review ASC, confidence ASC
> > ```
>
> > [!qw-retry] Problems to Retry
> > ```dataview
> > TABLE WITHOUT ID file.link AS Problem, difficulty AS Difficulty, result AS "Last result", next_attempt AS Due
> > FROM "03-Problems"
> > WHERE type = "problem" AND ((next_attempt AND next_attempt <= date(today)) OR ((result = "failed" OR result = "partial") AND !next_attempt))
> > SORT next_attempt ASC
> > ```
>
> > [!qw-weak] Weak Spots
> > ```dataview
> > TABLE WITHOUT ID file.link AS Topic, subject AS Subject, confidence AS Conf, mistake_count AS Mistakes, gap_count AS Asked
> > FROM "02-Topics"
> > WHERE type = "topic" AND confidence >= 1 AND confidence <= 2
> > SORT choice(priority = "high", 1, choice(priority = "medium", 2, 3)) ASC, confidence ASC
> > LIMIT 15
> > ```

## Recent Activity

> [!qw-log] Study Log
> ```dataviewjs
> // Study log: what you did each day, from the daily and question logs (last 14 days)
> const DT = dv.luxon.DateTime;
> const today = DT.now().startOf("day");
> const DAYS = 14, MAX = 40;
> const dayLabel = d => {
>   const n = Math.round(today.diff(d, "days").days);
>   return n === 0 ? "Today" : n === 1 ? "Yesterday" : d.toFormat("cccc d LLL");
> };
> const minutes = t => { const [h, m] = (t || "0:0").split(":").map(Number); return h * 60 + m; };
> const ORDER = [["learned", "learned", "learned"], ["review", "review", "reviews"], ["problem", "problem", "problems"],
>                ["asked", "question", "questions"], ["note", "note", "notes"]];
> const days = [];
> for (let i = 0; i < DAYS; i++) {
>   const d = today.minus({ days: i }), iso = d.toISODate(), entries = [];
>   const log = dv.page(`06-Log/Daily/${iso}`);
>   for (const item of Array.from(log?.file?.lists ?? [])) {
>     if (item.section?.subpath && item.section.subpath !== "Sessions") continue;
>     const text = String(item.text ?? "").trim();
>     const m = /^(\d{1,2}:\d{2})\s*—\s*([\s\S]*)$/.exec(text);
>     const time = m ? m[1] : "", rest = m ? m[2] : text;
>     let r;
>     if ((r = /^learned\s+([\s\S]*)$/.exec(rest)))
>       entries.push({ time, kind: "learned", label: "Learned", body: r[1] });
>     else if ((r = /^problem\s+(\[\[[^\]]+\]\])\s*—\s*(\w+)([\s\S]*)$/.exec(rest)))
>       entries.push({ time, kind: "problem", label: "Problem", body: r[1], detail: r[2] + r[3], result: r[2] });
>     else if ((r = /^(\S+)\s+(\[\[[^\]]+\]\])\s*—\s*(score[\s\S]*?)(?:,\s*next review[\s\S]*)?$/.exec(rest)))
>       entries.push({ time, kind: "review", label: r[1][0].toUpperCase() + r[1].slice(1), body: r[2], detail: r[3] });
>     else if (rest)
>       entries.push({ time, kind: "note", label: "Note", body: rest });
>   }
>   const qpath = `06-Log/Questions/${iso} Questions.md`;
>   if (dv.page(qpath)) {
>     for (const line of String(await dv.io.load(qpath) ?? "").split("\n")) {
>       if (!/^\|\s*\d{1,2}:\d{2}\s*\|/.test(line)) continue;
>       const [time, q = "", topic = ""] = line.split(/(?<!\\)\|/).slice(1, -1).map(c => c.trim().replace(/\\\|/g, "|"));
>       entries.push({ time, kind: "asked", label: "Asked", body: topic, question: q });
>     }
>   }
>   if (entries.length) days.push({ d, entries: entries.sort((a, b) => minutes(b.time) - minutes(a.time)) });
> }
> 
> const root = dv.container.createDiv({ cls: "qw-feed" });
> if (!days.length) {
>   root.createDiv({ cls: "qw-empty", text: "Nothing logged in the last two weeks. Every /learn, /quiz and /problem session shows up here, along with each question you ask." });
> }
> let shown = 0, hidden = 0;
> for (const { d, entries } of days) {
>   if (shown >= MAX) { hidden += entries.length; continue; }
>   const head = root.createDiv({ cls: "qw-day" });
>   head.createSpan({ cls: "qw-day-label", text: dayLabel(d) });
>   head.createSpan({ cls: "qw-day-sum", text: ORDER
>     .map(([k, one, many]) => [entries.filter(e => e.kind === k).length, one, many])
>     .filter(([n]) => n).map(([n, one, many]) => `${n} ${n === 1 ? one : many}`).join(" · ") });
>   for (const e of entries) {
>     if (shown >= MAX) { hidden++; continue; }
>     shown++;
>     const row = root.createDiv({ cls: "qw-row" });
>     row.createSpan({ cls: "qw-time", text: e.time });
>     row.createSpan({ cls: `qw-kind k-${e.kind}`, text: e.label });
>     const body = row.createDiv({ cls: "qw-body" });
>     if (e.kind === "asked") {
>       const q = body.createSpan({ cls: "qw-q", text: e.question.length > 140 ? e.question.slice(0, 137) + "…" : e.question });
>       q.setAttribute("title", e.question);
>       body.appendText(" → ");
>     }
>     body.appendChild(dv.el("span", e.body));
>     if (e.detail) body.createSpan({ cls: "qw-detail" + (e.result ? ` r-${e.result}` : ""), text: ` — ${e.detail}` });
>   }
> }
> if (hidden) root.createDiv({ cls: "qw-more", text: `+ ${hidden} older entries in 06-Log/Daily` });
> ```

## Progress

> [!qw-progress] Essentials Sprint by Week
> ```dataviewjs
> const DT = dv.luxon.DateTime;
> const asDate = v => !v ? null : (v.isLuxonDateTime ? v : DT.fromISO(String(v)));
> const plan = dv.page("01-Curriculum/Study Plan") ?? {};
> const s0 = asDate(plan.sprint_start), weeks = Number(plan.sprint_weeks) || 0;
> const themes = Array.from(plan.sprint_themes ?? []);
> const ess = dv.pages('"02-Topics"').where(p => p.type === "topic" && (Number(p.sprint) || 0) > 0);
> const bar = (x, n) => `<progress value="${x}" max="${n || 1}"></progress> ${n ? Math.round(100 * x / n) : 0}%`;
> if (!s0 || !s0.isValid || !weeks || !ess.length) {
>   dv.paragraph("No Essentials Sprint is set up in the Study Plan.");
> } else {
>   const rows = [], tot = { n: 0, s: 0, r: 0 };
>   for (let w = 1; w <= weeks; w++) {
>     const ps = ess.where(p => p.sprint === w);
>     const n = ps.length, s = ps.where(p => p.status !== "not-started").length;
>     const r = ps.where(p => (p.confidence ?? 0) >= 4).length;
>     tot.n += n; tot.s += s; tot.r += r;
>     const ws = s0.startOf("day").plus({ days: 7 * (w - 1) });
>     rows.push([w, `${ws.toFormat("d LLL")}–${ws.plus({ days: 6 }).toFormat("d LLL")}`, themes[w - 1] ?? "", n,
>                bar(s, n), bar(r, n)]);
>   }
>   rows.push(["", "", "**Total**", tot.n, bar(tot.s, tot.n), bar(tot.r, tot.n)]);
>   dv.table(["Week", "Dates", "Theme", "Topics", "Started", "Interview-ready (≥4)"], rows);
> }
> ```

> [!qw-progress] Progress by Subject
> ```dataviewjs
> const topics = dv.pages('"02-Topics"').where(p => p.type === "topic");
> const mocs = dv.pages('"01-Curriculum"').where(p => p.type === "moc").sort(p => p.phase);
> const bar = (x, n) => `<progress value="${x}" max="${n || 1}"></progress> ${n ? Math.round(100 * x / n) : 0}%`;
> const total = {n: 0, started: 0, ready: 0, mastered: 0};
> const rows = [];
> for (const m of mocs) {
>   const ps = topics.where(p => p.subject === m.subject);
>   const n = ps.length;
>   const started = ps.where(p => p.status !== "not-started").length;
>   const ready = ps.where(p => (p.confidence ?? 0) >= 4).length;
>   const mastered = ps.where(p => p.status === "mastered").length;
>   const rated = ps.where(p => (p.confidence ?? 0) > 0).array();
>   const avg = rated.length ? (rated.reduce((s, p) => s + p.confidence, 0) / rated.length).toFixed(1) : "–";
>   total.n += n; total.started += started; total.ready += ready; total.mastered += mastered;
>   rows.push([m.phase, m.file.link, n, avg, bar(started, n), bar(ready, n), mastered]);
> }
> rows.push(["", "**Total**", total.n, "", bar(total.started, total.n), bar(total.ready, total.n), total.mastered]);
> dv.table(["Phase", "Subject", "Topics", "Avg conf", "Started", "Interview-ready (≥4)", "Mastered"], rows);
> ```

> [!qw-commands]- Commands
> Daily loop: open Claude Code in this vault, then `/today` → `/quiz due` → `/learn` the next topic (two a day during the Essentials Sprint) → `/problem`. Ask questions any time; the agent logs every gap automatically.
>
> | Command | What it does |
> |---|---|
> | `/today [hours]` | Builds today's plan from what's due, weak and next |
> | `/learn [topic]` | Writes the full study note (the next topic in the plan if empty) |
> | `/quiz [topic, due, weak or subject]` | Quizzes you, then updates confidence and the review schedule |
> | `/ask <question>` | Answers and logs the gap (also happens automatically for any question) |
> | `/problem [topic or retry]` | Interview-style problem, saved with spaced retries |
> | `/process-inbox` | Files captures from other AI chats into the wiki |
> | `/progress [days]` | Progress report and next steps |
