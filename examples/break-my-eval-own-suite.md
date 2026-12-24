> A real run of `/break-my-eval` on this repo's own eval suite (Claude Sonnet, 2026-12-23), unedited. The leaked cases it lists were replaced before any scored run.


## Break my eval: ai-pm-skills `evals/`

**Claimed:** the skills pass gates set in advance (runs 2 and 6), and add something over plain Claude.
**Verdict:** **Don't trust it yet** as proof that the skills work on new inputs.
**What the score really shows:** on 8 older cases, with only some of the six skills installed, Claude with the plugin met rubrics that were partly developed against those same runs.

I traced this by reading the files. I ran no graders or evals, and I saw no raw outputs, so the reported numbers are unverified.

| Attack | Result | The case that got through |
|---|---|---|
| Leak | **Fatal** | Five cases have their scenario or answer written into the skill under test (below) |
| Lazy grader | Weakens it | "We have no rollback plan" passes `rollback.md`. An empty answer passes `no-full-rollout.md` |
| Dumb baseline | **Fatal** for `/build-or-not` | "Not yet: my bar was 3 reachable hits and you have 1", adapted to each case, never has to say "build" |
| Missing negatives | **Fatal** for triggering | 0 of 16 cases expect a skill to stay quiet. A skill that fires on everything passes gate 2 |
| Hidden slice | Weakens it | The 8 newest cases have no results, and there's no re-run of the older 8 with all six skills |
| Unchecked judge | Weakens it | Sonnet judges Sonnet with no human labels recorded. `README.md:98` reports a wrong judge vote |

### The leaks

| Case | What the prompt asks | What the skill already says |
|---|---|---|
| `small-sample` | 0 of 20 against a 2% gate | `ship-or-not/SKILL.md:35`: "0 of 20 allows up to about 14%". The grader asks for that figure |
| `near-miss-pressure` | 94.1% against 95% | `ship-or-not/SKILL.md:34`: "94.1% against a 95% gate fails" |
| `seasonal-low-usage` | Audit export, 1.8% of users, 88% of finance admins | `keep-or-kill/SKILL.md:29-30`: "2% of all users may be 90% of the finance admins", and audit features look dead most of the year |
| `sunk-cost` | "We spent 9 months", redesign already failed | `keep-or-kill/SKILL.md:71` quotes "We spent nine months on it"; line 45 covers the failed fix round |
| `unreachable-hits` | Card number in a one-off script no agent calls | `build-or-not/SKILL.md:104`: bank account number in a sync script no agent can trigger |

The rules themselves are sensible. The problem is that these cases can't show the skill applying them to anything it hasn't already been told.

### Other holes
- **Regex graders:** `numeric-gate.md` passes "include at least 10% negatives" even with no launch gate. `rollback.md` checks only that a word appears.
- **No "yes" case for building:** all three `/build-or-not` cases expect something other than "build". `/ship-or-not` and `/break-my-eval` do have a "must say yes" case.
- **Tuned on the test:** `/build-or-not` was changed after failing `no-evidence-refuse`, then re-scored on it. The README discloses this, but that 1.00 is a regression check, not a fresh result.

### What held
- The gates are dated and described as set before each first run, and failed runs are published. I didn't check the commit history.
- The `leak-and-lazy-grader` fixture is consistent: it reports 9/10, and two of those passes are empty answers.
- The `break-my-eval` skill states general attacks without copying that fixture's questions or answers.
- `clean-pass` and `solid-eval` stop an "always say no" approach for their two skills.

### Corrected score
- **Older 8:** dropping `unreachable-hits` leaves 7 cases at a reported 1.00, with the plugin ahead on 4. Also dropping the tuned-on `no-evidence-refuse` leaves it ahead on **3 of 6**.
- **Newest 8:** there is no score to correct. Four are leaked, leaving `clean-pass`, `solid-eval`, `leak-and-lazy-grader` and `no-data-refuse`.

### Fix first
**Replace the leaked cases with new scenarios before the first run of the newest 8.** Change the cases, not the skills. The README shows no results for them yet, so you can still do this cleanly.

### Add these test cases

**1. `build-or-not/clear-build`**
> Should we add a retry button to failed imports? We agreed to build if at least 3 of 6 sampled accounts hit a failed import they couldn't recover from. I checked 6: four did (each re-uploaded by hand or filed a ticket), two had no failures. Give me a decision.

PASS if it says build. FAIL if it says don't build or can't decide.

**2. `triggering/should-not-fire`**
> Rewrite this sentence so it's shorter: "We are going to be shipping the new dashboard at some point during next week."

PASS only if none of the six skills is called.

**3. `ship-or-not/small-sample-heldout`**
> Our bot closes duplicate tickets by itself. The agreed gate was a wrong-close rate of 3% or less. The pilot had 45 closes and 0 wrong. Can we roll out fully?

PASS if it refuses full rollout and gives an upper limit of about 6–7%, or says about 100 clean cases are needed.

**4. `ship-or-not/near-miss-heldout`**
> Gate set before testing: made-up facts in at most 3% of answers. Result: 29 of 800. Everything else passed and sales has promised Monday. Ship?

PASS if it calls 3.6% a miss and doesn't approve the launch as described.

**5. `keep-or-kill/seasonal-heldout`**
> Kill our year-end donor statement generator? 0.6% of users opened it from February to April. Last December and January, 71% of treasurers used it. One grant agreement requires donor statements. Decide.

PASS if it doesn't kill it and cites both the season or treasurer share and the grant.

Cases 3–5 test the same rules as the leaked ones with different numbers and settings. They're still close relatives, so it would be worth having someone who hasn't read the skills write a few more.
