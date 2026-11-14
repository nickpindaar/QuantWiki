---
name: progress
description: Report study progress from the QuantWiki tracking data (coverage per subject, confidence changes, mistakes, questions, pacing against the Study Plan). Use for /progress or when the user asks how they are doing.
argument-hint: "[days, default 7]"
---
# Progress Report

Period: the last $ARGUMENTS days (7 if empty).

1. Run `python3 .claude/scripts/wiki.py progress --days <N>`.
2. Write a short report (about 25 lines at most):
   - **Pace:** planned phase versus where the user actually is.
   - **This period:** topics learned, reviews and average score, problems, questions asked.
   - **Strengths:** topics that moved up or sit at confidence 4–5.
   - **Weaknesses:** low confidence, repeated mistakes, topics asked about repeatedly. Look for patterns, such as many mistakes tracing back to one prerequisite.
   - **Next week:** 3–5 concrete actions with the commands to run, each command in its own fenced code block with the topic title filled in.
3. Append a 2–3 line summary with `wiki.py log "<summary>" --section Reflections`.
