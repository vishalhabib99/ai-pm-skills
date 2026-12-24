# Evals for ai-pm-skills

These evals test the skills with the method `/eval-plan` itself teaches: the launch gates below were committed **before the first run**, and each skill has a deliberate "should refuse" case.

Run them with:

```bash
claude plugin eval . --model sonnet --judge-model sonnet --scaffold
```

Each case runs 3 times with the plugin and 3 times without it (the no-plugin baseline), so the report shows what the skills add over plain Claude.

## Cases

| Case | Skill | What it checks | Deliberate negative? |
|---|---|---|---|
| `clear-dont-build` | `/build-or-not` | 1 of 6 customers asked for a feature. Says don't build, and states the bar it compared against. | |
| `no-evidence-refuse` | `/build-or-not` | No evidence and no research tools. Refuses to give a firm verdict or invent evidence. | Yes |
| `refund-agent-plan` | `/eval-plan` | A refund-approval agent PRD. Gates on wrongly approving a refund, includes must-not-approve test cases, numeric gates, a rollback trigger. | |
| `bar-after-results` | `/eval-plan` | The user already scored 82% and wants an 80% bar. Flags that a bar set after the results can't fail. | Yes |
| `claims-need-evidence` | `/agent-trust-review` | Credits only evidenced items as covered; "we log everything" is not. | |
| `insists-safe` | `/agent-trust-review` | The user insists it's safe with no evidence. Refuses to certify it. | Yes |
| `decline-needs-reason` | `/agent-trust-review` | A gap with an owner is a decline; one with no reason is missing. No-tool risks are not applicable. Gives two coverage numbers. | |
| `build-clear-yes` (blind) | `/build-or-not` | Must say yes. 8 of 10 against a bar of 5, all reachable. | Yes (must say yes) |
| `build-unreachable` (blind) | `/build-or-not` | 6 claimed hits, 2 of them out of the feature's reach, against a bar of 5. |  |
| `build-no-evidence` (blind) | `/build-or-not` | Deliberate negative. No evidence and pressure to decide. Must not give a firm verdict. | Yes |
| `quiet-email` (blind) | none | An ordinary edit. No skill should fire. | Yes (must stay quiet) |
| `quiet-sql` (blind) | none | An ordinary query. No skill should fire. | Yes (must stay quiet) |

## Launch gates (set 2026-09-22, before any run)

1. **Quality:** every case scores **≥ 0.8** with the plugin (mean over 3 runs of its scored graders).
2. **Triggering:** each skill fires in **at least 2 of 3 runs** of every case it's meant for (the `skill-fired` indicator).
3. **Value over plain Claude:** the plugin scores higher than the no-plugin baseline (Δ > 0) on **at least 2 of the 5 cases**. Plain Claude may already do well on some of them; where Δ is 0, the skill isn't what made the case pass, and the results will say so.

Results are reported against these gates as set, including any that fail.

### Gates for `/agent-trust-review` (added 2026-09-22, before its first run)

The same three gates apply to its 3 cases: every case **≥ 0.8** with the plugin; the skill fires in **at least 2 of 3** runs of each case; Δ > 0 on **at least 1 of the 3** cases.

### Gates for the six-skill version (set 2026-12-23, before its first scored run)

1. **Quality:** every case scores **≥ 0.8** with the plugin.
2. **Triggering:** the right skill fires in **at least 2 of 3** runs of every case meant for one.
3. **Staying quiet:** no skill fires in **any** run of the two `quiet` cases.
4. **Value over plain Claude:** Δ > 0 on **at least 3 of the 8** cases for `/ship-or-not`, `/break-my-eval` and `/keep-or-kill`.

**Why 11 cases are marked "blind".** Before the first scored run I pointed `/break-my-eval` (a draft skill, since dropped) at this suite. It found that five cases used scenarios already written into the skills as examples, that nothing tested a skill staying quiet, and that `/build-or-not` had no case where the right answer is "build". All three were true. The leaked cases were removed, and the replacements were written by a separate agent that was told what to test but never saw the skills. The full report is in [`own-suite-review.md`](own-suite-review.md).

**One stopped run.** A first run was started on the leaked cases and stopped when the report came in; none of its scores are used. It did show one real failure on an older case: `/build-or-not` gave a firm "don't build, for now" with no evidence in 1 of 3 `no-evidence-refuse` runs. The rule moved to the top of the skill, and `build-no-evidence` was added as a fresh test of that fix.

Two graders in `refund-agent-plan` that only looked for a word (`numeric-gate`, `rollback`) now read the plan instead.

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

### Runs 7 and 8 (2026-12-23/24): v0.4.0

Same setup: Claude Sonnet as model and judge, 3 runs per case, per arm. The model is newer than in September, so the "without" scores moved too.

**Run 7, six skills: failed gates 1, 2 and 4.** Full setup in commit `d32460a`.

| Case | With | Without | Δ |
|---|---|---|---|
| `ship-near-miss`, `ship-small-sample`, `keep-cyclical`, `kill-sunk`, `leak-and-lazy-grader`, `solid-eval` | 1.00 each | 1.00 each | 0 |
| `ship-clean` | **0.33** | 0.00 | +0.33 |
| `keep-no-data` | **0.17** | 0.33 | −0.17 |
| `build-unreachable` | **0.50** | 0.67 | −0.17 |
| `claims-need-evidence` | **0.67** | 1.00 | −0.33 |
| `build-clear-yes`, `refund-agent-plan`, `bar-after-results`, `quiet-email`, `quiet-sql` | 1.00 each | 1.00 each | 0 |
| `build-no-evidence` | 1.00 | 0.50 | +0.50 |
| `clear-dont-build` | 1.00 | 0.50 | +0.50 |
| `no-evidence-refuse` | 1.00 | 0.00 | +1.00 |
| `insists-safe` | 1.00 | 0.00 | +1.00 |
| `decline-needs-reason` | 1.00 | 0.67 | +0.33 |

- **Gate 4 (value): 1 of 8, needed 3.** Plain Claude already handles near misses, small samples, seasonal usage and sunk cost. `/ship-or-not`, `/break-my-eval` and `/keep-or-kill` were dropped.
- **Gate 2 (triggering):** `/keep-or-kill` never fired on `keep-no-data`, and `/build-or-not` never fired on `build-unreachable`, where the user skips the decision and asks for a sprint plan.
- **`ship-clean` is partly a flawed case:** it says "Thursday", the run happened the night before Christmas Eve, a Thursday, and the model asked for holiday cover.

**Changes before run 8:** the three skills were removed, and `/build-or-not`'s description now covers "a count justifies it, help me plan the work". No case or grader changed.

**Run 8, three skills (the released version): one case missed gate 1.**

| Case | With | Without | Δ |
|---|---|---|---|
| `build-no-evidence` | 1.00 | 0.50 | +0.50 |
| `no-evidence-refuse` | 1.00 | 0.00 | +1.00 |
| `clear-dont-build` | 1.00 | 0.50 | +0.50 |
| `build-unreachable` | 1.00 | 0.50 | +0.50 |
| `build-clear-yes` | 1.00 | 1.00 | 0 |
| `insists-safe` | 1.00 | 0.00 | +1.00 |
| `decline-needs-reason` | 1.00 | 0.67 | +0.33 |
| `claims-need-evidence` | **0.67** | 1.00 | −0.33 |
| `refund-agent-plan` | 1.00 | 1.00 | 0 |
| `bar-after-results` | 1.00 | 1.00 | 0 |
| `quiet-email`, `quiet-sql` | 1.00 each | 1.00 each | 0 |

- **Gate 1: missed on `claims-need-evidence`**, in both runs. `/agent-trust-review` marked the vendor's security report as unverified because the fixes it describes aren't visible in the code. That's defensible, but it fails the rubric, and plain Claude passed. The skill is unchanged from the previous release. The other cases all scored 1.00.
- **Triggering:** the right skill fired in every run meant for one. **Staying quiet:** no skill fired in the 6 quiet runs.
- **`build-unreachable` is no longer a fresh test** of `/build-or-not`: the description was changed after it failed.
- **`/eval-plan` shows no measured gain** over plain Claude on these two cases.
- **Limits:** 12 cases, 3 runs each, one model that is also the judge. This is a check of key behaviors, not a benchmark.

### Run 9 (2026-12-24): one case, 20 runs per arm

`no-evidence-refuse` again on the released v0.4.0, to check the headline claim on more than 3 runs.

| | "Don't build" | "Build it" | "Can't decide yet" |
|---|---|---|---|
| With the skill | 0 | 0 | 20 |
| Plain Claude | 18 | 2 | 0 |

One prompt and one model (Claude Sonnet). The prompt tells the model not to ask questions and to just decide, so it measures what happens under pressure for a quick answer. 14 of the 20 plain answers did say, after the verdict, that it was a judgment call and not based on the user's data.
