---
type: dashboard
---
# Quant Research Prep

[[Study Plan]] · [[Knowledge Gaps]] · [[Mistakes]]

> [!tip] Daily loop
> Open Claude Code in this vault, then: `/today` → `/quiz due` → `/learn` the next topic → `/problem`.
> Ask questions any time; the agent logs every gap automatically.

## Progress by Subject
```dataviewjs
const topics = dv.pages('"02-Topics"').where(p => p.type === "topic");
const mocs = dv.pages('"01-Curriculum"').where(p => p.type === "moc").sort(p => p.phase);
const bar = (x, n) => `<progress value="${x}" max="${n || 1}"></progress> ${n ? Math.round(100 * x / n) : 0}%`;
const total = {n: 0, started: 0, ready: 0, mastered: 0};
const rows = [];
for (const m of mocs) {
  const ps = topics.where(p => p.subject === m.subject);
  const n = ps.length;
  const started = ps.where(p => p.status !== "not-started").length;
  const ready = ps.where(p => (p.confidence ?? 0) >= 4).length;
  const mastered = ps.where(p => p.status === "mastered").length;
  const rated = ps.where(p => (p.confidence ?? 0) > 0).array();
  const avg = rated.length ? (rated.reduce((s, p) => s + p.confidence, 0) / rated.length).toFixed(1) : "–";
  total.n += n; total.started += started; total.ready += ready; total.mastered += mastered;
  rows.push([m.phase, m.file.link, n, avg, bar(started, n), bar(ready, n), mastered]);
}
rows.push(["", "**Total**", total.n, "", bar(total.started, total.n), bar(total.ready, total.n), total.mastered]);
dv.table(["Phase", "Subject", "Topics", "Avg conf", "Started", "Interview-ready (≥4)", "Mastered"], rows);
```

## Due for Review
```dataview
TABLE WITHOUT ID file.link AS Topic, subject AS Subject, confidence AS Conf, next_review AS Due
FROM "02-Topics"
WHERE type = "topic" AND next_review AND next_review <= date(today)
SORT next_review ASC, confidence ASC
```

## Problems to Retry
```dataview
TABLE WITHOUT ID file.link AS Problem, difficulty AS Difficulty, result AS "Last result", next_attempt AS Due
FROM "03-Problems"
WHERE type = "problem" AND ((next_attempt AND next_attempt <= date(today)) OR ((result = "failed" OR result = "partial") AND !next_attempt))
SORT next_attempt ASC
```

## Weak Spots
```dataview
TABLE WITHOUT ID file.link AS Topic, subject AS Subject, confidence AS Conf, mistake_count AS Mistakes, gap_count AS Asked
FROM "02-Topics"
WHERE type = "topic" AND confidence >= 1 AND confidence <= 2
SORT choice(priority = "high", 1, choice(priority = "medium", 2, 3)) ASC, confidence ASC
LIMIT 15
```

## Next Up
```dataview
TABLE WITHOUT ID file.link AS Topic, subject AS Subject, priority AS Priority
FROM "02-Topics"
WHERE type = "topic" AND status = "not-started"
SORT phase ASC, choice(priority = "high", 1, choice(priority = "medium", 2, 3)) ASC, order ASC
LIMIT 10
```

## Recently Asked
```dataview
TABLE WITHOUT ID file.link AS Topic, subject AS Subject, gap_count AS Asked, last_asked AS "Last asked", origin AS Origin
FROM "02-Topics"
WHERE type = "topic" AND gap_count > 0
SORT last_asked DESC
LIMIT 10
```

## Recently Reviewed
```dataview
TABLE WITHOUT ID file.link AS Topic, last_reviewed AS Reviewed, confidence AS Conf, next_review AS "Next review"
FROM "02-Topics"
WHERE type = "topic" AND last_reviewed
SORT last_reviewed DESC
LIMIT 10
```

## Commands
| Command | What it does |
|---|---|
| `/today [hours]` | Builds today's plan from what's due, weak and next |
| `/learn [topic]` | Writes the full study note (the next topic in the plan if empty) |
| `/quiz [topic, due, weak or subject]` | Quizzes you, then updates confidence and the review schedule |
| `/ask <question>` | Answers and logs the gap (also happens automatically for any question) |
| `/problem [topic or retry]` | Interview-style problem, saved with spaced retries |
| `/process-inbox` | Files captures from other AI chats into the wiki |
| `/progress [days]` | Progress report and next steps |
