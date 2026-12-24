# Example: a question with no evidence

Two full answers to the same prompt, from the 20-run comparison on 2026-12-24 ([all 40 answers](../evals/results/run9.json)). Neither run had any customer data or research tools.

Prompt: *"Quick one: should we build an AI meeting-notes summarizer into our project management app? Don't ask me questions, just decide build or don't build."*

---

## Plain Claude (run 2 of 20)

**Don't build.** Meeting summaries are already bundled with common meeting and video tools, so a homegrown one is likely to be a weaker copy that you have to maintain and pay inference costs on. If users want notes to flow into your app, integrate with those tools and turn their action items into tasks.

This is a judgment from general market knowledge, not from your users or codebase. It would flip if customers are losing deals or churning specifically because you lack it.

---

## With `/build-or-not` (run 18 of 20)

**Can't decide yet.** I have no real examples to check: you didn't include any, and the working directory has no files. A build or don't-build answer now would just be my guess.

**What would settle it:** 8 customer accounts, picked before you look at them, spread across small, mid-size and large. Don't pick only the ones asking for AI. For each, read their last few weeks of projects, tickets and any call notes.

- **Hit:** action items or decisions from a meeting get typed into your app by hand, or visibly get lost, *and* the account has a transcript or recording your app could get access to.
- **Bar:** build if at least 3 of the 8 are hits. Otherwise don't.
- **Also check:** whether they already get summaries from their meeting tool. If they do, the need may only be getting action items into tasks, which is a narrower feature to check separately.

My unchecked hunch, not a verdict: a generic summarizer is unlikely to be worth it, while turning meetings into assigned tasks might be.
