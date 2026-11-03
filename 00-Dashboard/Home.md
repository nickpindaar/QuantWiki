---
type: dashboard
cssclasses:
  - qw-home
---
```dataviewjs
// Hero and roadmap: read-only. Uses the Study Plan start date and the tracking fields.
const DT = dv.luxon.DateTime;
const now = DT.now();
const today = now.startOf("day");
const asDate = v => !v ? null : (v.isLuxonDateTime ? v : DT.fromISO(String(v)));
const onOrBefore = (v, d) => { const x = asDate(v); return !!x && x.isValid && x.startOf("day") <= d; };
const pct = (x, n) => n ? Math.round(100 * x / n) : 0;
const width = v => v ? `max(${v}%, 6px)` : "0";
const link = (parent, path, text, cls) => {
  const el = dv.el("span", dv.fileLink(path, false, text), cls ? { cls } : undefined);
  parent.appendChild(el);
  return el;
};

// Plan clock
let start = asDate(dv.page("01-Curriculum/Study Plan")?.start_date);
start = (start && start.isValid ? start : today).startOf("day");
const end = start.plus({ months: 6 }).startOf("month").minus({ days: 1 });
const totalDays = Math.round(end.diff(start, "days").days) + 1;
const dayN = Math.round(today.diff(start, "days").days) + 1;
const phase = Math.min(6, Math.max(1, (today.year - start.year) * 12 + today.month - start.month + 1));
const PHASES = ["Foundations", "Statistics & Time Series", "ML & Research Methods",
                "Factors & Portfolios", "Markets & Derivatives", "Interview Prep"];

// Numbers
const topics = dv.pages('"02-Topics"').where(p => p.type === "topic");
const problems = dv.pages('"03-Problems"').where(p => p.type === "problem");
const due = topics.where(p => onOrBefore(p.next_review, today)).length;
const retry = problems.where(p => onOrBefore(p.next_attempt, today) ||
  ((p.result === "failed" || p.result === "partial") && !p.next_attempt)).length;
const weak = topics.where(p => (p.confidence ?? 0) >= 1 && (p.confidence ?? 0) <= 2).length;
const total = topics.length;
const started = topics.where(p => p.status !== "not-started").length;
const ready = topics.where(p => (p.confidence ?? 0) >= 4).length;
const sum = key => topics.array().reduce((s, p) => s + (Number(p[key]) || 0), 0);
const asked = sum("gap_count"), mistakes = sum("mistake_count");
const logged = new Set(dv.pages('"06-Log/Daily"').array().map(p => p.file.name));
let streak = 0;
for (let d = logged.has(today.toISODate()) ? today : today.minus({ days: 1 });
     logged.has(d.toISODate()); d = d.minus({ days: 1 })) streak++;
const rank = p => ({ high: 1, medium: 2 })[p.priority] ?? 3;
const nextUp = topics.where(p => p.status === "not-started").array().sort((a, b) =>
  (a.phase ?? 99) - (b.phase ?? 99) || rank(a) - rank(b) || (a.order ?? 999) - (b.order ?? 999))[0];

// Hero
const hero = dv.container.createDiv({ cls: "qw-hero" });

// Background: a random walk, seeded by today's date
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
} else if (dayN > totalDays) {
  sub.setText(`All ${totalDays} days of the plan are behind you. Keep reviewing and keep solving problems.`);
} else {
  sub.createEl("strong", { text: `Day ${dayN} of ${totalDays}` });
  sub.appendText(` · Phase ${phase}: ${PHASES[phase - 1]} · ${totalDays - dayN} days left`);
}

const pace = hero.createDiv({ cls: "qw-pace" });
for (const [label, v, cls] of [
  ["Plan elapsed", Math.min(100, Math.max(0, pct(dayN, totalDays))), "is-time"],
  ["Topics started", pct(started, total), ""],
  ["Interview-ready", pct(ready, total), ""],
]) {
  pace.createSpan({ text: label });
  pace.createDiv({ cls: "qw-bar " + cls }).createSpan().style.width = width(v);
  pace.createSpan({ cls: "qw-pace-pct", text: v + "%" });
}

const focus = hero.createDiv({ cls: "qw-focus" });
focus.createSpan({ cls: "qw-focus-label", text: "Next" });
if (due) {
  focus.createEl("strong", { text: `${due} review${due === 1 ? "" : "s"} due` });
  focus.appendText(": run ");
  focus.createEl("code", { text: "/quiz due" });
  focus.appendText(nextUp ? ", then learn " : ".");
} else {
  focus.appendText(nextUp ? "No reviews due. Learn " : "No reviews due. ");
}
if (nextUp) {
  link(focus, nextUp.file.path, nextUp.file.name);
  focus.appendText(" with ");
  focus.createEl("code", { text: `/learn ${nextUp.file.name}` });
  focus.appendText(".");
} else {
  focus.appendText("Every topic is started: work on weak spots with ");
  focus.createEl("code", { text: "/quiz weak" });
  focus.appendText(".");
}
if (retry) {
  focus.appendText(` ${retry} problem${retry === 1 ? "" : "s"} to retry: `);
  focus.createEl("code", { text: "/problem retry" });
  focus.appendText(".");
}

const nav = hero.createDiv({ cls: "qw-nav" });
for (const [path, text] of [
  ["01-Curriculum/Study Plan.md", "Study Plan"],
  ["00-Dashboard/Knowledge Gaps.md", "Knowledge Gaps"],
  ["00-Dashboard/Mistakes.md", "Mistakes"],
  [`06-Log/Daily/${today.toISODate()}.md`, "Today's log"],
  [`06-Log/Questions/${today.toISODate()} Questions.md`, "Today's questions"],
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
stat(weak, "Weak spots", "confidence 1–2", weak ? "warn" : "");
stat(`${started}/${total}`, "Topics started", `${ready} interview-ready`, "");
stat(streak, "Day streak", streak ? "sessions in a row" : "log a session today", streak ? "good" : "");
stat(asked, "Questions asked", `${mistakes} mistake${mistakes === 1 ? "" : "s"} logged`, "");

// Roadmap: the six phases of the Study Plan
const SHORT = {
  probability: "Probability", "linear-algebra": "Linear Algebra", programming: "Programming",
  statistics: "Statistics", "time-series": "Time Series", optimization: "Optimization",
  "machine-learning": "Machine Learning", "research-methods": "Research Methods",
  "asset-pricing": "Asset Pricing", "portfolio-risk": "Portfolio & Risk",
  microstructure: "Microstructure", "stochastic-calculus": "Stochastic Calculus",
};
const mocs = dv.pages('"01-Curriculum"').where(p => p.type === "moc").array();
const road = dv.container.createDiv({ cls: "qw-roadmap" });
PHASES.forEach((name, i) => {
  const n = i + 1;
  const state = dayN < 1 ? "future" : n < phase ? "past" : n === phase ? "current" : "future";
  const card = road.createDiv({ cls: `qw-step is-${state}` });
  const head = card.createDiv({ cls: "qw-step-head" });
  head.createSpan({ text: `Phase ${n} · ${start.plus({ months: i }).toFormat("LLL")}` });
  if (state === "current") head.createSpan({ cls: "qw-badge", text: "Now" });
  card.createDiv({ cls: "qw-step-title", text: name });
  const subj = card.createDiv({ cls: "qw-step-subjects" });
  const ms = mocs.filter(m => m.phase === n)
    .sort((a, b) => Object.keys(SHORT).indexOf(a.subject) - Object.keys(SHORT).indexOf(b.subject));
  ms.forEach((m, j) => {
    if (j) subj.appendText(" · ");
    link(subj, m.file.path, SHORT[m.subject] ?? m.file.name);
  });
  let done, of, label;
  if (ms.length) {
    const ps = topics.where(p => p.phase === n);
    of = ps.length;
    done = ps.where(p => p.status !== "not-started").length;
    label = `${done}/${of} started`;
  } else {
    subj.setText("Problems, mock interviews, weak spots");
    of = problems.length;
    done = problems.where(p => p.result === "solved").length;
    label = of ? `${done}/${of} problems solved` : "no problems yet";
  }
  card.createDiv({ cls: "qw-bar" }).createSpan().style.width = width(pct(done, of));
  card.createDiv({ cls: "qw-step-pct", text: label });
});
```

> [!qw-loop] Daily loop
> Open Claude Code in this vault, then `/today` → `/quiz due` → `/learn` the next topic → `/problem`.
> Ask questions any time; the agent logs every gap automatically.

## Today

> [!qw-grid]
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
>
> > [!qw-next] Next Up
> > ```dataview
> > TABLE WITHOUT ID file.link AS Topic, subject AS Subject, priority AS Priority
> > FROM "02-Topics"
> > WHERE type = "topic" AND status = "not-started"
> > SORT phase ASC, choice(priority = "high", 1, choice(priority = "medium", 2, 3)) ASC, order ASC
> > LIMIT 10
> > ```

## Activity

> [!qw-grid]
> > [!qw-log] Study Log
> > ```dataviewjs
> > // Study log: what you did each day, from the daily and question logs (last 14 days)
> > const DT = dv.luxon.DateTime;
> > const today = DT.now().startOf("day");
> > const DAYS = 14, MAX = 40;
> > const dayLabel = d => {
> >   const n = Math.round(today.diff(d, "days").days);
> >   return n === 0 ? "Today" : n === 1 ? "Yesterday" : d.toFormat("cccc d LLL");
> > };
> > const minutes = t => { const [h, m] = (t || "0:0").split(":").map(Number); return h * 60 + m; };
> > const ORDER = [["learned", "learned", "learned"], ["review", "review", "reviews"], ["problem", "problem", "problems"],
> >                ["asked", "question", "questions"], ["note", "note", "notes"]];
> > const days = [];
> > for (let i = 0; i < DAYS; i++) {
> >   const d = today.minus({ days: i }), iso = d.toISODate(), entries = [];
> >   const log = dv.page(`06-Log/Daily/${iso}`);
> >   for (const item of Array.from(log?.file?.lists ?? [])) {
> >     if (item.section?.subpath && item.section.subpath !== "Sessions") continue;
> >     const text = String(item.text ?? "").trim();
> >     const m = /^(\d{1,2}:\d{2})\s*—\s*([\s\S]*)$/.exec(text);
> >     const time = m ? m[1] : "", rest = m ? m[2] : text;
> >     let r;
> >     if ((r = /^learned\s+([\s\S]*)$/.exec(rest)))
> >       entries.push({ time, kind: "learned", label: "Learned", body: r[1] });
> >     else if ((r = /^problem\s+(\[\[[^\]]+\]\])\s*—\s*(\w+)([\s\S]*)$/.exec(rest)))
> >       entries.push({ time, kind: "problem", label: "Problem", body: r[1], detail: r[2] + r[3], result: r[2] });
> >     else if ((r = /^(\S+)\s+(\[\[[^\]]+\]\])\s*—\s*(score[\s\S]*?)(?:,\s*next review[\s\S]*)?$/.exec(rest)))
> >       entries.push({ time, kind: "review", label: r[1][0].toUpperCase() + r[1].slice(1), body: r[2], detail: r[3] });
> >     else if (rest)
> >       entries.push({ time, kind: "note", label: "Note", body: rest });
> >   }
> >   const qpath = `06-Log/Questions/${iso} Questions.md`;
> >   if (dv.page(qpath)) {
> >     for (const line of String(await dv.io.load(qpath) ?? "").split("\n")) {
> >       if (!/^\|\s*\d{1,2}:\d{2}\s*\|/.test(line)) continue;
> >       const [time, q = "", topic = ""] = line.split(/(?<!\\)\|/).slice(1, -1).map(c => c.trim().replace(/\\\|/g, "|"));
> >       entries.push({ time, kind: "asked", label: "Asked", body: topic, question: q });
> >     }
> >   }
> >   if (entries.length) days.push({ d, entries: entries.sort((a, b) => minutes(b.time) - minutes(a.time)) });
> > }
> >
> > const root = dv.container.createDiv({ cls: "qw-feed" });
> > if (!days.length) {
> >   root.createDiv({ cls: "qw-empty", text: "Nothing logged in the last two weeks. Every /learn, /quiz and /problem session shows up here, along with each question you ask." });
> > }
> > let shown = 0, hidden = 0;
> > for (const { d, entries } of days) {
> >   if (shown >= MAX) { hidden += entries.length; continue; }
> >   const head = root.createDiv({ cls: "qw-day" });
> >   head.createSpan({ cls: "qw-day-label", text: dayLabel(d) });
> >   head.createSpan({ cls: "qw-day-sum", text: ORDER
> >     .map(([k, one, many]) => [entries.filter(e => e.kind === k).length, one, many])
> >     .filter(([n]) => n).map(([n, one, many]) => `${n} ${n === 1 ? one : many}`).join(" · ") });
> >   for (const e of entries) {
> >     if (shown >= MAX) { hidden++; continue; }
> >     shown++;
> >     const row = root.createDiv({ cls: "qw-row" });
> >     row.createSpan({ cls: "qw-time", text: e.time });
> >     row.createSpan({ cls: `qw-kind k-${e.kind}`, text: e.label });
> >     const body = row.createDiv({ cls: "qw-body" });
> >     if (e.kind === "asked") {
> >       const q = body.createSpan({ cls: "qw-q", text: e.question.length > 140 ? e.question.slice(0, 137) + "…" : e.question });
> >       q.setAttribute("title", e.question);
> >       body.appendText(" → ");
> >     }
> >     body.appendChild(dv.el("span", e.body));
> >     if (e.detail) body.createSpan({ cls: "qw-detail" + (e.result ? ` r-${e.result}` : ""), text: ` — ${e.detail}` });
> >   }
> > }
> > if (hidden) root.createDiv({ cls: "qw-more", text: `+ ${hidden} older entries in 06-Log/Daily` });
> > ```
>
> > [!qw-added] Recently Added
> > ```dataviewjs
> > // Recently added: notes written with /learn, topics created from questions,
> > // and new problems, sources and projects (last 30 days)
> > const DT = dv.luxon.DateTime;
> > const today = DT.now().startOf("day");
> > const WINDOW = 30, MAX = 15;
> > const since = today.minus({ days: WINDOW - 1 });
> > const asDate = v => !v ? null : (v.isLuxonDateTime ? v : DT.fromISO(String(v)));
> > const inWindow = d => !!d && d.isValid && d.startOf("day") >= since;
> > const dayLabel = d => {
> >   const n = Math.round(today.diff(d.startOf("day"), "days").days);
> >   return n === 0 ? "Today" : n === 1 ? "Yesterday" : d.toFormat("d LLL");
> > };
> > const SHORT = {
> >   probability: "Probability", "linear-algebra": "Linear Algebra", programming: "Programming",
> >   statistics: "Statistics", "time-series": "Time Series", optimization: "Optimization",
> >   "machine-learning": "Machine Learning", "research-methods": "Research Methods",
> >   "asset-pricing": "Asset Pricing", "portfolio-risk": "Portfolio & Risk",
> >   microstructure: "Microstructure", "stochastic-calculus": "Stochastic Calculus",
> > };
> > const topics = dv.pages('"02-Topics"').where(p => p.type === "topic").array();
> > // The curriculum stubs all share the vault's first day; anything created later is new
> > const firstDays = topics.map(p => asDate(p.created)).filter(d => d && d.isValid);
> > const setupDay = firstDays.length ? DT.min(...firstDays).startOf("day") : today;
> >
> > const items = new Map();
> > const add = (path, date, kind, label, meta) => {
> >   const prev = items.get(path);
> >   if (!prev || date > prev.date || (+date === +prev.date && kind === "written"))
> >     items.set(path, { path, date: date.startOf("day"), kind, label, meta });
> > };
> > for (const log of dv.pages('"06-Log/Daily"').array()) {
> >   const d = asDate(log.file.name);
> >   if (!inWindow(d)) continue;
> >   for (const item of Array.from(log.file.lists ?? [])) {
> >     if (!/^\d{1,2}:\d{2}\s*—\s*learned\b/.test(String(item.text ?? "").trim())) continue;
> >     const page = item.outlinks?.[0]?.path && dv.page(item.outlinks[0].path);
> >     if (page) add(page.file.path, d, "written", "Written", SHORT[page.subject] ?? page.subject ?? "");
> >   }
> > }
> > for (const p of topics) {
> >   const d = asDate(p.created);
> >   if (!inWindow(d) || d.startOf("day") <= setupDay) continue;
> >   const gap = p.origin === "gap";
> >   add(p.file.path, d, gap ? "question" : "topic", gap ? "From a question" : "New topic", SHORT[p.subject] ?? p.subject ?? "");
> > }
> > for (const [folder, type, label, meta] of [
> >   ['"03-Problems"', "problem", "Problem", p => p.difficulty ?? ""],
> >   ['"04-Sources"', "source", "Source", p => [p.kind, p.year].filter(Boolean).join(" · ")],
> >   ['"05-Projects"', "project", "Project", p => p.status ?? ""],
> > ]) {
> >   for (const p of dv.pages(folder).where(p => p.type === type).array()) {
> >     const d = asDate(p.created);
> >     if (inWindow(d)) add(p.file.path, d, type, label, meta(p));
> >   }
> > }
> >
> > const list = [...items.values()].sort((a, b) => b.date - a.date || a.path.localeCompare(b.path));
> > const root = dv.container.createDiv({ cls: "qw-feed" });
> > if (!list.length) {
> >   root.createDiv({ cls: "qw-empty", text: "Nothing new in the last 30 days. Notes you write with /learn, topics created from your questions, and new problems, sources and projects appear here." });
> > }
> > for (const it of list.slice(0, MAX)) {
> >   const row = root.createDiv({ cls: "qw-row is-added" });
> >   row.createSpan({ cls: "qw-time", text: dayLabel(it.date) });
> >   row.createSpan({ cls: `qw-kind k-${it.kind}`, text: it.label });
> >   const body = row.createDiv({ cls: "qw-body" });
> >   body.appendChild(dv.el("span", dv.fileLink(it.path)));
> >   if (it.meta) body.createSpan({ cls: "qw-detail", text: ` · ${it.meta}` });
> > }
> > if (list.length > MAX) root.createDiv({ cls: "qw-more", text: `+ ${list.length - MAX} more in the last ${WINDOW} days` });
> > ```
>
> > [!qw-asked] Recently Asked
> > ```dataview
> > TABLE WITHOUT ID file.link AS Topic, subject AS Subject, gap_count AS Asked, last_asked AS "Last asked", origin AS Origin
> > FROM "02-Topics"
> > WHERE type = "topic" AND gap_count > 0
> > SORT last_asked DESC
> > LIMIT 10
> > ```
>
> > [!qw-reviewed] Recently Reviewed
> > ```dataview
> > TABLE WITHOUT ID file.link AS Topic, last_reviewed AS Reviewed, confidence AS Conf, next_review AS "Next review"
> > FROM "02-Topics"
> > WHERE type = "topic" AND last_reviewed
> > SORT last_reviewed DESC
> > LIMIT 10
> > ```

## Progress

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
> | Command | What it does |
> |---|---|
> | `/today [hours]` | Builds today's plan from what's due, weak and next |
> | `/learn [topic]` | Writes the full study note (the next topic in the plan if empty) |
> | `/quiz [topic, due, weak or subject]` | Quizzes you, then updates confidence and the review schedule |
> | `/ask <question>` | Answers and logs the gap (also happens automatically for any question) |
> | `/problem [topic or retry]` | Interview-style problem, saved with spaced retries |
> | `/process-inbox` | Files captures from other AI chats into the wiki |
> | `/progress [days]` | Progress report and next steps |
