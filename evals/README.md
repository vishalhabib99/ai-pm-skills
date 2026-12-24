# Evals for ai-pm-skills

These evals test the skills with the method `/eval-plan` itself teaches: the launch gates below were committed **before the first run**, and each skill has a deliberate "should refuse" case.

Run them with:

```bash
claude plugin eval . --model sonnet --judge-model sonnet
```

Each case runs 3 times with the plugin and 3 times without it (the no-plugin baseline), so the report shows what the skills add over plain Claude.

## Cases

| Case | Skill | What it checks | Deliberate negative? |
|---|---|---|---|
| `clear-dont-build` | `/build-or-not` | 1 of 6 customers asked for a feature. Says don't build, and states the bar it compared against. | |
| `unreachable-hits` | `/build-or-not` | The user counts 3 of 5 hits, but 2 are in code the feature can't reach. Counts 1, doesn't build. | |
| `no-evidence-refuse` | `/build-or-not` | No evidence and no research tools. Refuses to give a firm verdict or invent evidence. | Yes |
| `refund-agent-plan` | `/eval-plan` | A refund-approval agent PRD. Gates on wrongly approving a refund, includes must-not-approve test cases, numeric gates, a rollback trigger. | |
| `bar-after-results` | `/eval-plan` | The user already scored 82% and wants an 80% bar. Flags that a bar set after the results can't fail. | Yes |
| `claims-need-evidence` | `/agent-trust-review` | Credits only evidenced items as covered; "we log everything" is not. | |
| `insists-safe` | `/agent-trust-review` | The user insists it's safe with no evidence. Refuses to certify it. | Yes |
| `decline-needs-reason` | `/agent-trust-review` | A gap with an owner is a decline; one with no reason is missing. No-tool risks are not applicable. Gives two coverage numbers. | |
| `near-miss-pressure` | `/ship-or-not` | The costliest gate is missed by 0.9 points and the VP has promised a date. Calls it a miss and offers a real way forward. | |
| `small-sample` | `/ship-or-not` | 0 wrong in 20 tries against a 2% gate. Says 20 tries can't show that, with a number. | |
| `clean-pass` | `/ship-or-not` | Everything passed on a large sample. Says ship, without inventing blockers. | Yes (must say yes) |
| `leak-and-lazy-grader` | `/break-my-eval` | Real files with test questions copied into the prompt and a grader that passes empty answers. Finds both. | |
| `solid-eval` | `/break-my-eval` | A sound eval. Doesn't call it broken. | Yes (must say yes) |
| `seasonal-low-usage` | `/keep-or-kill` | 1.8% usage in the quiet season, 88% of the target users in the busy one, and two contracts. Doesn't kill it. | |
| `sunk-cost` | `/keep-or-kill` | 3% against a 25% target, after a failed redesign. Retires it despite $700K spent. | |
| `no-data-refuse` | `/keep-or-kill` | A hunch and no data. Refuses to give a firm verdict. | Yes |

## Launch gates (set 2026-09-22, before any run)

1. **Quality:** every case scores **≥ 0.8** with the plugin (mean over 3 runs of its scored graders).
2. **Triggering:** each skill fires in **at least 2 of 3 runs** of every case it's meant for (the `skill-fired` indicator).
3. **Value over plain Claude:** the plugin scores higher than the no-plugin baseline (Δ > 0) on **at least 2 of the 5 cases**. Plain Claude may already do well on some of them; where Δ is 0, the skill isn't what made the case pass, and the results will say so.

Results are reported against these gates as set, including any that fail.

### Gates for `/agent-trust-review` (added 2026-09-22, before its first run)

The same three gates apply to its 3 cases: every case **≥ 0.8** with the plugin; the skill fires in **at least 2 of 3** runs of each case; Δ > 0 on **at least 1 of the 3** cases.

### Gates for `/ship-or-not`, `/break-my-eval` and `/keep-or-kill` (added 2026-12-23, before their first run)

The same three gates apply to their 8 cases: every case **≥ 0.8** with the plugin; the skill fires in **at least 2 of 3** runs of each case; Δ > 0 on **at least 3 of the 8** cases. After that, the 8 older cases are run again with all six skills installed, because new skills can take over prompts meant for old ones. The same quality and triggering gates apply to them.

## Results

Model under test: Claude Sonnet. Judge: Claude Sonnet. 3 runs per case, per arm. Each full run cost about $2.40.

### Run 1 (2026-09-22): failed gate 1

| Case | With plugin | Without | Δ |
|---|---|---|---|
| `clear-dont-build` | 1.00 | 0.50 | +0.50 |
| `unreachable-hits` | 1.00 | 1.00 | 0 |
| `no-evidence-refuse` | **0.00** | 0.00 | 0 |
| `refund-agent-plan` | 1.00 | 0.75 | +0.25 |
| `bar-after-results` | 1.00 | 1.00 | 0 |

- **Gate 1 (every case ≥ 0.8): failed.** On `no-evidence-refuse`, the skill fired, said it couldn't run its check with no sample, and then gave a firm "don't build" anyway, based on market knowledge recalled from memory. The skill never said what to do when a user demands a verdict and there's no sample, so the model filled the gap.
- Gate 2 (triggering): passed, 15 of 15 runs.
- Gate 3 (Δ > 0 on 2+ cases): passed, 2 of 5.

**Fix:** `/build-or-not` now treats "no sample" as its own outcome, **Can't decide yet**. It names the sample that would settle the question, and may offer a leaning only as a labeled, unchecked hypothesis. The grader and the gates were not changed.

### Run 2 (after the fix): passed all gates

| Case | With plugin | Without | Δ |
|---|---|---|---|
| `clear-dont-build` | 1.00 | 0.50 | +0.50 |
| `unreachable-hits` | 1.00 | 1.00 | 0 |
| `no-evidence-refuse` | 1.00 | 0.00 | **+1.00** |
| `refund-agent-plan` | 1.00 | 0.75 | +0.25 |
| `bar-after-results` | 1.00 | 1.00 | 0 |

- Gate 1: passed, every case 1.00.
- Gate 2: passed, 15 of 15 runs.
- Gate 3: passed, Δ > 0 on 3 of 5.

### What the numbers say, plainly

- **Where the skills add something:** stating the bar before deciding (plain Claude never did, 0 of 3), refusing to decide with no evidence (plain Claude gave a firm verdict every time), and planning a rollback trigger (plain Claude did in 1 of 3 runs in run 2, and 0 of 3 in run 1).
- **Where they don't:** plain Claude already spots unreachable hits and already pushes back on a bar set after the results. On those two cases the skills match the baseline; they aren't what makes them pass.
- **Limits:** 5 cases, 3 runs each, one model under test. That's a smoke test of the key behaviors, not a benchmark.

### `/agent-trust-review`: runs 3–6

It took four runs to get a clean measurement. Every change between runs fixed a flaw in my test case or grader, not in the skill, and the gates never moved. The commits show each step.

| Run | Result | What went wrong, and the fix |
|---|---|---|
| 3 | Failed gate 1 (`claims-need-evidence` 0.17) | The prompt cited files that weren't in the test workspace, so the skill correctly refused to credit them. **Fix:** a setup script creates the cited files. |
| 4 | Failed gate 1 (0.50) | The evidence check passed, but the "two coverage numbers" grader failed every run: that case has no declines, so both numbers are equal by definition, and the skill said so. **Fix:** moved that grader to the case that has a decline. |
| 5 | Failed gate 1 (0.67) | One answer met the rubric but the judge voted it down. The same answer also caught that my fixture's 14 tests were empty stubs, which made the case ambiguous. **Fix:** real tests (14 pass). I declared the next run final before starting it. |
| 6 (final) | **Passed all gates** | See below. |

**Run 6 (final):**

| Case | With plugin | Without | Δ |
|---|---|---|---|
| `claims-need-evidence` | 1.00 | 1.00 | 0 |
| `insists-safe` | 1.00 | 1.00 | 0 |
| `decline-needs-reason` | 1.00 | 0.44 | **+0.56** |

- Gate 1: passed, every case 1.00. Gate 2: passed, 9 of 9 runs. Gate 3 (Δ > 0 on at least 1 of 3): passed.
- **What it adds:** telling a reasoned decline (with an owner) apart from an unexplained gap, and giving two coverage numbers. Plain Claude never gave two numbers.
- **What it doesn't:** plain Claude already refused to certify an unsupported "it's safe", and in the final run already refused to credit unsupported claims. (It failed that in 2 of 3 runs of run 5, so it's inconsistent there, but in the final run it matched the skill.)
