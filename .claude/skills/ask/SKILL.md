---
name: ask
description: Answer a quant, finance, math, statistics, ML or programming question and log it as a knowledge gap in the QuantWiki vault. Use for /ask, or whenever the user asks a conceptual question while working in this vault.
argument-hint: "<question>"
---
# Ask

Question: $ARGUMENTS

1. Answer clearly and correctly: intuition first, then the precise statement, then a short example. Formulas in LaTeX. If a topic note already covers it, build on that note and link it.
2. Apply the **Gap Capture Protocol** from CLAUDE.md to every topic the question is about.
3. If the question reveals a misconception (not just missing knowledge), also run `wiki.py mistake` on that topic, with the misconception as `--answer`.
