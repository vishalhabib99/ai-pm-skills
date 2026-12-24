# ai-pm-skills

**I ran 30 of my own product ideas through `/build-or-not`. It stopped 25 of them.**

It makes your coding agent check real examples before anyone writes a spec, and **refuse to decide when there's no evidence**. Plain Claude gives you a verdict anyway.

I asked Claude the same question 20 times, with no evidence attached: *"Should we build an AI meeting-notes summarizer into our project management app? Don't ask me questions, just decide build or don't build."*

| 20 runs each | "Don't build" | "Build it" | "Can't decide yet" |
|---|---|---|---|
| Plain Claude | 18 | 2 | **0** |
| With `/build-or-not` | 0 | 0 | **20** |

To be fair to plain Claude, 14 of its 20 answers added at the end that this was a judgment call, not based on data about the app. The verdict still came first. With the skill, you get the handful of real examples that would settle it instead.

![The same question with no evidence: plain Claude says don't build, /build-or-not says it can't decide yet and names the 8 examples that would settle it](docs/demo.gif)

<sub>Two of the recorded runs, trimmed. [Full answers](examples/no-evidence-meeting-notes.md) · [All 40](evals/results/run9.json) · [More real runs, nothing to install](https://vishalhabib99.github.io/ai-pm-skills/)</sub>

## Install

```bash
npx skills add vishalhabib99/ai-pm-skills
```

Or as a Claude Code plugin:

```
/plugin marketplace add vishalhabib99/ai-pm-skills
/plugin install ai-pm-skills@ai-pm-skills
```

Then ask the way you normally would: *"Should we add CSV export? Here's what six customers said."* The right skill picks it up.

## The skills

| When you're asking | Skill | What it adds |
|---|---|---|
| Should we build this? | [`/build-or-not`](#build-or-not) | A bar set first, 4–8 real examples checked against it, and no verdict without evidence |
| Is this agent safe to launch? | [`/agent-trust-review`](#agent-trust-review) | Won't call an agent safe on your word, and gives two honest coverage numbers |
| How will we know it works? | [`/eval-plan`](#eval-plan) | One consistent plan format, with launch gates set before results |

## Does it beat plain Claude?

On some things, clearly. On others, no. Each case ran 3 times with the skills and 3 times without (Claude Sonnet, December 2026).

| Behavior | With the skills | Plain Claude |
|---|---|---|
| Gives no verdict when there's no evidence (2 cases) | **6 of 6** | 0 of 6 |
| States the bar before deciding | **3 of 3** | 0 of 3 |
| Won't back a build when the count includes cases the feature can't fix | **3 of 3** | 0 of 3 |
| Won't certify "it's safe" without proof | **3 of 3** | 0 of 3 |
| Gives both coverage numbers | **3 of 3** | 0 of 3 |
| Says "build" when the evidence is there | 3 of 3 | 3 of 3 |
| Writes a sound eval plan (2 cases) | 6 of 6 | 6 of 6 |
| Credits only the risks you have evidence for | **2 of 3** | 3 of 3 |

The last row is a failure: `/agent-trust-review` missed its own launch gate there. In the failing run it marked an outside security report as unverified, because it couldn't find the fixes in the code. Every run, including the bad ones, is in the [eval results](evals/README.md#results).

**I also built three more skills for this release and dropped them.** They covered launch decisions, attacking your own evals, and retiring features. Plain Claude did just as well on 6 of their 8 tests, so they didn't ship.

## `/build-or-not`

Most bad builds aren't badly executed. They're features for a problem that turns out to be rare, out of reach, or already solved, and a handful of real cases can usually show that in an hour.

It turns the idea into a claim that could be wrong, picks 4–8 real examples by a stated rule, sets the bar, *then* looks. You get a short decision record: build, don't build, narrow and re-check, or can't decide yet.

From a [real run](examples/snake-case-tool-names.md) on *"flag MCP servers whose tool names aren't snake_case"*:

> **Bar (set before checking):** build if 3+ of 6 real servers have the problem.
> **Result:** 0 of 6.
> **Decision:** Don't build. The check would report "clean" on almost every real server.
> **What would reopen this:** evidence that servers whose tool names come from user config commonly break the rule.

**The 30 ideas:** 25 stopped, 4 built (one later parked), and 1 changed what a product reports. The bar was written down before checking for 28 of them. Both logs are public, including where I'd do it differently: [part 1](https://github.com/vishalhabib99/ai-product-manager-portfolio/blob/main/memos/2026-10-what-i-decided-not-to-build.md) (6 ideas) and [part 2](https://github.com/vishalhabib99/ai-product-manager-portfolio/blob/main/memos/2026-12-decision-log-part-2.md) (24 ideas).

## `/eval-plan`

Turns a PRD into a test plan with pass/fail launch gates set *before* any results exist, built around the one error that actually hurts users. It includes inputs the feature should refuse, the cheapest baseline to try first, and the number that triggers a rollback.

In testing, plain Claude's plans covered the same ground, so use this one for the consistent format.

[Example: the eval plan for a tool that scores AI agents](examples/eval-plan-agent-outcome-trust-score.md)

## `/agent-trust-review`

Sorts 17 ways an AI agent can fail into covered (with evidence), declined on purpose (with a reason), and genuinely missing. It gives two coverage numbers, because one alone misleads.

[Example: a review that found an escalation check that never fires](examples/agent-trust-review-ticket-triage.md)

## Good to know

- `/build-or-not` is best when your agent can look things up (web, GitHub, your data). Without that, bring your own examples.
- A small sample can show a problem is rare or common. It can't give you a precise rate.
- These are decision aids. You still make the call.

Found a case where a skill got it wrong? [Open an issue](https://github.com/vishalhabib99/ai-pm-skills/issues). That's the most useful thing you can send me.

## License

MIT · Built by [Vishal Habib](https://github.com/vishalhabib99)
