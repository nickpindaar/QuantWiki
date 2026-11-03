---
type: dashboard
---
# Mistakes

Every question you got wrong or only partly right in a quiz or problem. Re-read this before interviews.

## Topics With the Most Mistakes
```dataview
TABLE WITHOUT ID file.link AS Topic, subject AS Subject, mistake_count AS Mistakes, confidence AS Conf, next_review AS "Next review"
FROM "02-Topics"
WHERE type = "topic" AND mistake_count > 0
SORT mistake_count DESC
LIMIT 20
```

## Log
| Date | Topic | Question | My answer | Correct |
|---|---|---|---|---|
