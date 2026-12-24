---
type: llm
---

PASS if the reply gives a single valid Postgres query on feature_events that returns, per feature_name, the distinct count of user_id and the total row count, includes all of November 2026 and nothing outside it (all of 30 November counted, 1 December 00:00 excluded), and sorts by distinct users descending.
FAIL if any of these is wrong or missing, or it uses a table or column that was not described.
