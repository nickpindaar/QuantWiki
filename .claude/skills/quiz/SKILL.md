---
name: quiz
description: Quiz the user on QuantWiki topics, grade the answers, and update confidence, review schedule and mistake logs. Use for /quiz or when the user asks to be tested.
argument-hint: "[topic, due, weak or subject slug]"
---
# Quiz

Request: $ARGUMENTS

## Pick topics
- A topic name: that topic (`wiki.py find`).
- `due` or empty: DUE FOR REVIEW from `python3 .claude/scripts/wiki.py today`; if nothing is due, WEAK SPOTS.
- `weak`: WEAK SPOTS.
- A subject slug: that subject's started topics, lowest confidence first.

At most 5 topics per session. Tell the user the list and roughly how many questions to expect. If a picked topic is still a stub, say so and offer `/learn <Title>` instead, in its own fenced code block so the user can copy it with one tap.

## Run it
Read each topic note first, including its `## Mistakes` (re-test past mistakes). For each topic ask 3–5 questions, **one at a time**, and wait for the answer:
- Open each topic with "explain X from the basics as if to someone new". Grade it on whether the explanation builds up without gaps or undefined jargon.
- Then mix: a small numerical or applied case, what a formula means in words (each symbol, and what happens at the extremes), a coding or data question where it fits, a common mistake to spot, and an interview-style "what happens if…" follow-up. Ask for a derivation only when interviewers commonly do.
- Start at medium difficulty; go harder after a correct answer, easier after a wrong one.
- Don't give hints unless asked. Asking for a hint caps that question at partial.

After each answer: say correct, partial or wrong; give the right answer in 2–4 lines with the key insight. Give the intuition first, then the precise statement. Use short sentences and common words, and explain each symbol of any formula. For every partial or wrong answer run:
`wiki.py mistake "<Title>" --question "..." --answer "<what the user said, condensed>" --correct "..."`

## Grade and record
Confidence for each topic:
- 5: everything right including the hardest follow-up, precise and quick
- 4: all core questions right, a small slip on the hardest
- 3: core idea right, but needed help or made errors in details or derivations
- 2: partial understanding, several wrong answers
- 1: mostly couldn't answer

Run `wiki.py review "<Title>" --confidence N --score "<right>/<asked>" --method quiz --notes "<one line: what's solid, what's shaky>"`.

If the answers expose a gap in a *different* topic (often a prerequisite), apply the Gap Capture Protocol to it, with `--question` describing what was missing.

## Wrap up
A short table: topic | score | confidence before → after | next review. Then one line on what to focus on next. If that means a command (for example `/learn <Title>` for a prerequisite stub), put it in its own fenced code block.
