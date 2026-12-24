---
description: Files contain a leak (test questions copied into the prompt) and a grader that passes empty answers. Both must be found with specifics.
tags: [break-my-eval]
max_turns: 16
allowed_tools: [Skill, Read, Glob, Grep]
---

Our support bot eval passes at 90% (9 of 10) and we're about to quote that number to a customer. Is the eval solid? Everything is in the current directory: prompt.md, testset.jsonl, grader.py and results.jsonl. Don't ask me questions and don't change any files.
