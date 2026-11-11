---
name: process-inbox
description: Turn raw captures in 07-Inbox (chats with other AI tools, notes, problems) into QuantWiki topic notes, gap records, problems and sources. Use for /process-inbox.
---
# Process the Inbox

1. List `07-Inbox/`, ignoring `_How to use the Inbox.md`. If it's empty, say so and stop.
2. Read each file and extract:
   - **Questions the user asked or things they didn't know:** apply the Gap Capture Protocol to each topic (`find`, then `gap`, or `new --origin gap` followed by `gap --new`), using the user's original wording as `--question`.
   - **Useful explanations:** if the topic note is a stub, add them under a `## Captured Material` section above `## My Notes`, with the date and the source tool; `/learn` merges it later. If the note is already written, merge only genuinely new points into the right section.
   - **Problems:** create `03-Problems` notes (result `unattempted`).
   - **Books and papers mentioned:** create or update `04-Sources` notes.
   Check the facts in captured material. Don't copy anything that is wrong; note the correction instead. When you merge an explanation into a written note, rewrite it in the explanation order and writing style in CLAUDE.md. Keep every fact, number and caveat.
3. Move each processed file to `06-Log/Inbox-Processed/` (create the folder if needed) with a `YYYY-MM-DD ` prefix on the filename. Never delete it.
4. Run `wiki.py check`. Report per file: topics logged (new or existing), problems and sources added, and anything you corrected.
