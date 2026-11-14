---
name: learn
description: Write the full study note for a topic in the QuantWiki vault (or finish a stub) and start tracking it. Use for /learn or when the user asks to study, learn or be taught a topic.
argument-hint: "[topic name; empty = next topic in the plan]"
---
# Learn a Topic

Requested topic: $ARGUMENTS

1. **Pick the note.**
   - Empty request: run `python3 .claude/scripts/wiki.py today`; prefer the first GAP NOTES STILL STUBS entry, otherwise the first NEXT UP entry. Tell the user which one you picked.
   - Otherwise run `wiki.py find "<request>"`. One clear match: use it. Several plausible: ask. None: create it with `wiki.py new` (choose subject and MOC section; `--origin curriculum` if it clearly belongs to buy-side QR prep, else `--origin gap`).
2. **Read context:** the note, its subject MOC (to see neighbouring topics), and any notes in `prerequisites`. If an essential prerequisite is still `not-started`, say so in one line and offer to do it first, but don't block.
3. **Write the note** following "Body structure" in CLAUDE.md:
   - Put the content sections between the H1 title and `## My Notes`. Keep anything already there (for example from gap capture or `## Captured Material`), merging it in and improving it. Never touch the tracking sections.
   - Order: follow the explanation order in CLAUDE.md. `## Intuition` (the big idea in 2–3 plain sentences, the problem, why it matters, a real-life analogy), then `## Simple Example` (one small example with real numbers, arithmetic only), then `## Building Blocks` and `## How It Works`, then the technical version in `## Definition and Key Results`, then `## Common Mistakes` (the 2–3 most common first).
   - Equations: under every equation in the main text, add one line per symbol in plain words. Then add one sentence starting "In words:" that says what the equation means.
   - Style: about 80% of the way to ASD-STE100 Simplified Technical English (see "Writing style" in CLAUDE.md). Short sentences, 25 words at most. One idea per sentence. Common words. Define each technical term at first use. Keep the exact technical terms. Do not drop facts, numbers or caveats.
   - Level: complete and correct, aimed at what interviewers at systematic funds probe, but explained for someone who has never seen the topic. Put the full algebra in a folded callout in `## Derivation`, with every non-obvious step justified.
   - Before you finish, read the note again for style. Split every sentence that is longer than 25 words or holds two ideas.
   - Python: self-contained (numpy, pandas, scipy, statsmodels, scikit-learn only), synthetic data with a fixed seed, and it prints or asserts something that demonstrates the idea. Run it with `python3 - <<'EOF'` (a heredoc, so no file is written) and fix it until it works. State the expected output in the note.
   - Interview Questions: 4–8 folded callouts from easy to hard, including at least one "what breaks if…" question.
   - Flashcards: 5–10 atomic cards under `#flashcards/<subject>`.
   - Related: links to existing notes only (check with `wiki.py find`). Set `prerequisites` in the frontmatter (1–4 links) and add useful `aliases`.
   - Sources: link relevant `04-Sources` notes; give chapter references only when certain.
   - Remove the whole `> [!todo] Stub` callout, including the fenced `/learn` command lines inside it.
4. Run `wiki.py learned "<Title>"` (sets status and schedules the first quiz for tomorrow), then `wiki.py check` and fix anything it reports about this note.
5. Reply briefly: what the note covers (3–5 bullets), anything you were unsure about (so the user can verify it against a book), and the next step: read it in Obsidian, ask questions, quiz it tomorrow. End with two fenced code blocks, one command each, so the user can copy them with one tap (see "Commands in a copy box" in CLAUDE.md): `/quiz <Title>` for tomorrow, and `/learn <Next Title>` for the next topic (the first NEXT UP entry from `wiki.py today`).
