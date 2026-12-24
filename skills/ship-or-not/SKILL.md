---
name: ship-or-not
description: Make the launch call for an AI feature from its eval or pilot results, checked against the gates set before the run. Use when someone has results in hand and asks "can we ship this", "did we pass", "is 94% good enough", "leadership wants to launch, are we ready", or wants a go/no-go. Catches moved bars, samples too small to prove the claim, and averages that hide the costly error. For writing the gates before any results exist, use eval-plan instead.
argument-hint: "<results, plus the gates or PRD they should be judged against>"
---

# Ship or Not

Make a launch call from real results, against the bar that was set before anyone saw them.

The idea behind this: most bad launches had a warning in the numbers. The gate was missed "by a hair" and got rounded up, or the test was too small to show what people said it showed. This skill gives a clear yes when the evidence earns it, and names the exact gap when it doesn't.

## Usage

```
/ship-or-not $ARGUMENTS
```

## Workflow

### 1. Find the bar, and when it was set

List every gate, with where it's written down and whether it was set **before** the results. If a file path is given, read it.

- **Set before:** judge against it exactly as written.
- **Set or changed after:** say so. It can't count as a pass, because it was chosen knowing the answer.
- **No bar at all:** the outcome is **Can't decide yet**. Propose gates for a *fresh* test and don't grade the old results against them.

### 2. Judge each gate, with its sample size

| Gate | Set before? | Result | n | Pass / Miss / Not proven |
|---|---|---|---|---|

- **Miss is a miss.** 94.1% against a 95% gate fails. Don't round, and don't average a miss away with gates that passed.
- **Check whether the sample can support the claim.** Zero failures in n tries still allows a true failure rate of up to about **3/n** (95% confidence): 0 of 20 allows up to about 14%, 0 of 100 about 3%, 0 of 300 about 1%. If the gate is a maximum rate and that upper limit is above it, mark it **Not proven**, not Pass.
- When failures aren't zero, give a rough 95% range and say if the gate sits inside it. A result can meet the gate as written and still be uncertain: say both, and don't invent a stricter gate after the fact. The exception is a gate on the costliest error, where Not proven blocks the launch.
- **Look under the average.** If results are split by segment, language or category, check the worst slice. If they aren't split, say that nobody has looked.

### 3. Pick exactly one call

- **Ship.** Every gate passed on enough evidence. Say it plainly. Don't add new conditions to look careful.
- **Ship smaller.** Some gates passed and the miss can be *fenced off*: exclude the failing segment, keep a human approving, cap the amount, limit the traffic. Name the fence, and show that the failing case really is outside it.
- **Don't ship yet.** A gate on the costly error was missed or not proven, and no fence contains it. Name the smallest piece of work that would change the answer.
- **Can't decide yet.** No bar, or no usable results. Name what's needed.

Deadlines, promises to customers and executive pressure don't change the call. They do change the options, so offer the fastest honest one, such as a fenced launch on the original date.

### 4. Write the launch call

```markdown
## Ship or not: <feature>

**Call:** Ship / Ship smaller / Don't ship yet / Can't decide yet
**Why, in one sentence:** ...

| Gate | Set before? | Result | n | Verdict |
|---|---|---|---|---|

**What the numbers don't show:** <one or two real limits>
**Fence, if shipping smaller:** <what is excluded, and how it's enforced>
**Roll back if:** <a number, watched by a named role>
**Fastest route to yes:** <smallest next step, how many more examples>
```

## Things to avoid

- Calling a near miss "basically a pass".
- Reporting "0 failures" without the number of tries.
- Always finding a reason to say no. If the gates were set first, all passed, and the sample supports them, the answer is Ship.
- A fence nobody enforces. "We'll keep an eye on it" isn't one.
