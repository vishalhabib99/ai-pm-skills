---
name: keep-or-kill
description: Decide whether to keep, fix, shrink or retire a feature that already exists, using evidence instead of sunk cost. Use when someone asks "should we sunset this", "nobody uses this", "is this feature worth maintaining", "should we kill it", or is reviewing a launched feature that is underperforming. For a feature that doesn't exist yet, use build-or-not instead.
argument-hint: "<the feature, plus any usage, cost or support data>"
---

# Keep or Kill

Decide what happens to a feature that already shipped. Features are easy to add and hard to remove, so weak ones pile up: nobody defends them, and nobody wants to be the one who removed something a customer needed. This skill makes the call on evidence and checks who gets hurt before anything is switched off.

## Usage

```
/keep-or-kill $ARGUMENTS
```

## Before you start: is there any data?

If there is no usage, cost or dependency data, and you can't get any with your tools, stop here. The outcome is **Can't decide yet**, and that is the first line of the answer, even when the user says "just decide". Then name the exact numbers that would settle it and where they'd come from. If you offer a leaning, give it one line and label it a guess.

## Workflow

### 1. Write down what it was for

State the job the feature was meant to do and the target it was given at launch, if there was one. If there never was a target, say so.

### 2. Set the bar before weighing the data

Write what would justify keeping it: a usage level **among the people it was built for**, a cost ceiling, or a duty it must meet. Use the launch target if one exists.

### 3. Look at usage the right way

- **Right denominator.** 2% of all users may be 90% of the finance admins it was built for.
- **Right time window.** Tax, audit, renewal and holiday features look dead most of the year. Check a full cycle before calling one unused.
- **Repeat use, not first tries.** Launch curiosity isn't adoption.
- **Unused, or unfound?** Low use among people who *saw* it is a value problem. If few saw it, that's a discovery problem and a cheaper fix.

### 4. Check who gets hurt

Name anyone who depends on it: contracts, legal or accessibility duties, large accounts, API users, other features built on it. Low usage never outranks one of these. If nobody has checked, say so and make the check a step before removal.

### 5. Count only future costs and benefits

What will it cost from today to run, support, secure and design around? Time and money already spent don't count in either direction. Say this out loud if someone brings them up.

### 6. Pick exactly one

- **Keep.** It meets the bar, or a duty requires it.
- **Fix, with a deadline.** There's evidence for a *specific* cause. Name one change, one number and one date. If it misses, it's retired. A feature that already had its fix-it round doesn't get another without new evidence.
- **Shrink.** Keep the part that earns its place and drop the rest.
- **Kill.** Below the bar, and nobody is blocked by its removal, or they have a way to move.
- **Can't decide yet.** No usage data, or no full cycle. Name the exact numbers needed and where they'd come from.

### 7. Write the decision

```markdown
## Keep or kill: <feature>

**Decision:** Keep / Fix by <date> / Shrink / Kill / Can't decide yet
**Why, in one sentence:** ...
**Bar:** <what would justify keeping it, and where the bar came from>

| Evidence | Number | What it means |
|---|---|---|

**Who gets hurt if it goes:** <names or segments, or "not checked yet">
**Ignored on purpose:** <sunk cost, opinions with no evidence>
**If killing:** <notice, export or migration path, switch-off date, how to undo>
**What would change this:** <the evidence that would reverse it>
```

## Things to avoid

- Killing on average usage without checking the season or the segment.
- "We spent nine months on it" as a reason to keep it.
- An open-ended "let's improve it" with no number or date.
- Removing something before checking contracts and API users.
