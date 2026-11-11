<%*
const mocs = app.vault.getMarkdownFiles()
  .filter(f => f.path.startsWith("01-Curriculum/"))
  .map(f => app.metadataCache.getFileCache(f)?.frontmatter)
  .filter(fm => fm && fm.type === "moc")
  .sort((a, b) => a.phase - b.phase);
const moc = await tp.system.suggester(mocs.map(m => m.subject), mocs, true, "Subject");
let title = tp.file.title;
if (title.startsWith("Untitled")) title = await tp.system.prompt("Topic title", "", true);
await tp.file.move(`02-Topics/${moc.folder}/${title}`);
-%>
---
type: topic
subject: <% moc.subject %>
phase: <% moc.phase %>
order: 999
status: not-started
confidence: 0
priority: medium
origin: curriculum
verified: false
created: <% tp.date.now("YYYY-MM-DD") %>
last_reviewed:
next_review:
review_count: 0
gap_count: 0
last_asked:
mistake_count: 0
prerequisites: []
aliases: []
---
# <% title %>

> [!summary] TL;DR
> 

## Intuition

## Simple Example

## Building Blocks

## How It Works

## Definition and Key Results

## Derivation

## Worked Example

## Common Mistakes

## Python
```python
```

## Why a Quant Cares

## Interview Questions
> [!question]- Question
> Answer

## Flashcards
#flashcards/<% moc.subject %>

## Related

## Sources

## My Notes

## Questions I've Asked

## Mistakes

## Review History
| Date | Method | Score | Confidence | Notes |
|---|---|---|---|---|
