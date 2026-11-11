---
name: problem
description: Give the user an interview-style quant problem (probability brainteaser, statistics, coding, finance), grade the attempt, and save it to 03-Problems with spaced retries. Use for /problem or when the user wants practice problems.
argument-hint: "[topic, subject, difficulty or retry]"
---
# Practice Problem

Request: $ARGUMENTS

1. **Choose.**
   - `retry`: take PROBLEMS TO RETRY from `python3 .claude/scripts/wiki.py today` and re-pose the problem text from its note (never show the hints or solution).
   - A topic or subject: a problem that exercises it. Empty: a subject from the current Study Plan phase, favouring weak topics.
   - Vary the style: classic brainteasers (dice, cards, coins, expected values, Markov chains), estimation questions, statistics and regression puzzles, short coding tasks, market and finance intuition. Match difficulty to the user's confidence; start at medium.
   - Use well-known problem types, but verify your solution before posing the problem; compute or simulate it if there is any doubt.
2. **Pose** only the problem, then wait. Give a hint only if asked, and note that a hint was used.
3. **Grade:** solved (correct, with sound reasoning), partial (right approach but wrong or missing details, or needed hints), or failed. Explain the cleanest solution and the general technique behind it. Use the explanation order and writing style in CLAUDE.md: the idea of the solution in 2–3 plain sentences first, then the steps with the numbers, then the general formula with each symbol explained, then 1–2 common mistakes on this type of problem.
4. **Save** (new problems only): create `03-Problems/<Descriptive Title>.md` following `Templates/Problem.md` with final values (no template code): the problem text, 1–2 folded hints, the folded full solution, and a one-line Takeaway naming the technique. `topics` links to the topic notes it exercises. Then run `wiki.py problem-result "<Title>" --result <result> --notes "<what went wrong or how long it took>"`. For partial or failed, also run `wiki.py mistake` on the main underlying topic.
5. Offer another problem.
