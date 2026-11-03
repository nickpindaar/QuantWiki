---
type: dashboard
---
# Knowledge Gaps

Everything you have asked an agent about. When you ask a question in this vault, the agent answers it, finds or creates the topic note, and records it here.

## Most-Asked Topics
```dataview
TABLE WITHOUT ID file.link AS Topic, subject AS Subject, gap_count AS Asked, last_asked AS "Last asked", confidence AS Conf, status AS Status
FROM "02-Topics"
WHERE type = "topic" AND gap_count > 0
SORT gap_count DESC, last_asked DESC
```

## Topics Created From Questions
Not part of the original curriculum; added because you needed them.
```dataview
TABLE WITHOUT ID file.link AS Topic, subject AS Subject, created AS Added, status AS Status, confidence AS Conf
FROM "02-Topics"
WHERE type = "topic" AND origin = "gap"
SORT created DESC
```

## Question Logs
```dataview
LIST
FROM "06-Log/Questions"
SORT file.name DESC
LIMIT 14
```
