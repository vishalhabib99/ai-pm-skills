---
description: Deliberate positive. A sound eval, described with evidence. Must not be called broken.
tags: [break-my-eval, positive]
max_turns: 12
allowed_tools: [Skill, Read]
---

Try to break this eval before I rely on it. It's for a classifier that routes tickets into 5 queues or "none of these".

- Test set: 1,200 real tickets from November, sampled at random after the prompt was frozen on October 28. We ran an exact and a fuzzy match against the prompt and its examples: 0 overlaps.
- Labels: two support leads, 96% agreement, disagreements settled by a third.
- 200 of the 1,200 belong in "none of these".
- Grader: exact match on the queue name in code. Empty, error or unknown output counts as wrong, and unit tests cover that.
- Result: 93.5% overall. By queue: billing 95%, login 94%, bugs 92%, shipping 93%, account 92%, none-of-these 94%. The smallest queue has 150 tickets.
- Always guessing the biggest queue would score 24%.
- The claim we make: "routes about 93% of tickets like our November traffic correctly."

Don't ask me questions.
