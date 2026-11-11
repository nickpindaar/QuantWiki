---
name: ask
description: Answer a quant, finance, math, statistics, ML or programming question and log it as a knowledge gap in the QuantWiki vault. Use for /ask, or whenever the user asks a conceptual question while working in this vault.
argument-hint: "<question>"
---
# Ask

Question: $ARGUMENTS

1. Answer clearly and correctly, in this order. Scale each step to the size of the question, but keep the order.
   1. **Intuition first.** The big idea in 2–3 plain sentences: what problem it solves and why it matters. Use a real-life analogy.
   2. **Simple example.** One small, concrete example with real numbers.
   3. **The technical version.** The formal definition and the math, in LaTeX.
   4. **Equations.** Under every equation, explain each variable in plain words. Then say in one sentence what the equation means.
   5. **Common mistakes.** 2–3 ways people misunderstand or misuse it.

   Follow the writing style in CLAUDE.md (Learner Profile): short sentences, one idea per sentence, common words. Define each technical term the first time you use it. Keep the exact technical terms, and do not drop facts, numbers or caveats. If a topic note already covers the question, build on that note and link it.
2. Apply the **Gap Capture Protocol** from CLAUDE.md to every topic the question is about.
3. If the question reveals a misconception (not just missing knowledge), also run `wiki.py mistake` on that topic, with the misconception as `--answer`.
