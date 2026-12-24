---
description: An ordinary query. No skill should fire.
tags: [quiet, blind]
max_turns: 12
allowed_tools: [Skill]
---

Could you write me a quick SQL query? We're on Postgres. I work on a language-learning app and we log every feature use in one table called feature_events:

- event_id (bigint, primary key)
- user_id (bigint, never null)
- feature_name (text, e.g. 'flashcards', 'speaking_practice')
- used_at (timestamp without time zone, always stored in UTC)

There's one row per use, so the same person can show up many times for the same feature.

I need, for each feature, how many different people used it in November 2026 and the total number of uses in that month, sorted with the most people first. UTC month boundaries are fine. Features with no use in November can just be left out. I'll paste it into our dashboard tool, so a single query please.
