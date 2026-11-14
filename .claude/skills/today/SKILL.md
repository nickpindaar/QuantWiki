---
name: today
description: Build today's study plan from the QuantWiki tracking data (reviews due, weak spots, problems to retry, next topics). Use for /today or when the user asks what to study today.
argument-hint: "[hours available, e.g. 2h]"
---
# Today's Plan

Time available: $ARGUMENTS (assume 2 hours if empty)

1. Run `python3 .claude/scripts/wiki.py today`.
2. Build a time-boxed plan in this priority order:
   1. Reviews due, overdue first: `/quiz due`. Budget about 10 minutes per topic; if more are due than fit, take the lowest confidence and highest priority.
   2. Problems to retry, then 1–3 new problems in the current phase's subjects: `/problem`.
   3. Gap notes that are still stubs (things the user actually needed): `/learn <Title>`.
   4. The next new topic(s) from NEXT UP: `/learn`. About 60 minutes per new topic.
   5. Weak spots if time remains.
   Say whether the user is behind or ahead of the Study Plan phase.
3. Save the plan: one `wiki.py log "<block>" --section Plan` call per block.
4. Show the plan as a short checklist with the exact commands to run. Put each command in its own fenced code block under its checklist item, with the full topic title filled in (for example `/learn Bayes Theorem`, not a bare `/learn`). The user copies each one with a single tap (see "Commands in a copy box" in CLAUDE.md). Keep the `wiki.py log` text as plain one-line text.
