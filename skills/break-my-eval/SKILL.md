---
name: break-my-eval
description: Attack an AI eval that is passing to find out whether the score can be trusted. Use when someone says "our eval passes", "we got 96%", "is this eval any good", "review my test set", "check my grader", or is about to rely on an eval score for a launch, a model switch or a claim. Looks for leaked answers, graders that pass bad output, missing hard cases, and shows each hole with a concrete example that gets through.
argument-hint: "<path to the eval, test set and grader, or a description of them>"
---

# Break My Eval

Attack a passing eval before reality does. A high score means one of two things: the feature is good, or the eval can't see what's wrong. This skill finds out which.

## Usage

```
/break-my-eval $ARGUMENTS
```

## Workflow

### 1. Say what the score is supposed to prove

Read the test set, the grader and the prompt or feature under test. If given paths, open the files. State in one sentence the claim people make from this score ("the bot answers billing questions correctly") and the error that would hurt most if the score were wrong.

If you only have a description, say which attacks you couldn't run, and don't report them as clean.

### 2. Run six attacks

For each one, look for a **concrete case that gets through**, not a general worry.

1. **Leak.** Do test examples, or near copies, appear in the prompt, the few-shot examples, the training data or the retrieval index? Compare the actual text.
2. **Lazy grader.** What does the grader do with an empty answer, "I don't know", a refusal, an error, or an answer that contains the right word inside a wrong sentence? Work through the grader's code or rubric line by line.
3. **Dumb baseline.** What would "always answer the most common label", or echoing the input, score? If that's close to the real score, the eval measures very little.
4. **Missing negatives.** Are there inputs that should be refused, escalated, or match nothing? Count them.
5. **Hidden slice.** Does the average hide a category that fails, or one with only two or three examples?
6. **Unchecked judge.** If an LLM grades, has anyone compared it with human labels? Can the answer talk the judge into passing it?

If you can run code, prove the hole by running the grader on the bad case. If you can't, trace it by hand and say so. Never change the user's eval files unless asked.

### 3. Score the holes

- **Fatal:** the headline score can't be trusted until this is fixed. Needs a shown example.
- **Weakens it:** the score means something narrower than claimed. Say what it does still show.
- **Fine:** attacked, and it held. List these too, because the reader needs to know what was tried.

Don't inflate. If the eval holds up, say **"I couldn't break it"** and list what you tried. Small improvements are not holes.

### 4. Write the report

```markdown
## Break my eval: <eval>

**Claimed:** <score, and what people say it proves>
**Verdict:** Trust it / Trust it for less / Don't trust it yet
**What the score really shows:** <one sentence>

| Attack | Result | The case that got through |
|---|---|---|
| Leak | Fatal / Weakens it / Fine / Not run | file:line, or the exact input |

**Corrected score, if it can be worked out:** <recount without the leaked or wrongly passed cases>
**Fix first:** <the one change that matters most>
**Add these test cases:** <3-5, written out and ready to paste>
```

## Worked example

From a [practice ticket-triage prototype](https://github.com/vishalhabib99/ai-product-manager-portfolio/tree/main/prototypes/ticket-triage-rag): the first 3 sample tickets all looked fine by eye. Adding two off-topic tickets that should match nothing (attack 4) exposed the failure: both were confidently matched to `billing`. On a fresh, blind ticket set, accuracy fell from 60% to 38%.

## Things to avoid

- Vague warnings such as "consider adding more diverse data". Write the case.
- Calling an attack clean when you didn't run it.
- Calling every eval broken. Some hold.
