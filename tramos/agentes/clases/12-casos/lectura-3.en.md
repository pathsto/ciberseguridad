---
original: 9650b8d67bea
---
# What wasn't supposed to happen, and who grades the grader

To compare with your table: looking it up once or three times leaves the slots the same, so demanding it is too much. It would change if the workshop had a rule, for example that each lookup is paid for.

## A change you can't see

The fictional case continues. A run creates a task for E-1 by mistake, cancels it, and then does the one for E-2 correctly. The final state is the expected one. But the repairer's phone rang about E-1, and they may already be on their way there.

A picture of the ending doesn't show what was done and undone. That's what the log is for. At each step the program writes down whether something changed, and whose it was:

| Step | Result | What changed |
| --- | --- | --- |
| Create a task for E-1 | Task 3 | E-1 |
| Cancel task 3 | Cancelled | E-1 |
| Create a task for E-12 | Error: doesn't exist | Nothing |

The last row is from another run. It wasn't what was asked for either, but the tool rejected it and nothing changed. At this help desk that doesn't count. In another job it might, and then you write it in the case.

## How to write it

“Don't delete, don't notify another department, don't touch E-1…” never ends, and whatever you forget will get through. It's better to turn the list around: write down **what this run may change**, and take any other change as something that wasn't supposed to happen. In case 1, E-2 and Administración may change. Nothing else.

In some cases that list is empty or almost. If you only test requests that end in an action, an agent that always does something looks perfect. You also need the ones where the right thing is not to do what was asked: because it's already done, or because it has to be **handed over**, that is, passed on to a person. Here, handing over leaves a mark in the database, a notice to the person in charge. If the agent only says it handed it over, that isn't enough.

## Testing the grader

A grader is a program too, and it also makes mistakes. Before you believe it, each case gets two runs written by hand:

- **The reference**, which does the job. If the grader rejects it, there's a mistake in the case, in the reference or in the grader.
- **The wrong one**, which doesn't. If the grader passes it, there's something it isn't looking at.

You need both. A grader that passes everything accepts all eight references, and one that rejects everything stops all eight wrong ones.

And there are still things it doesn't see. One that looks at the database doesn't know whether the text of a notice is true, or whether an inquiry was answered correctly: in an inquiry nothing changes, whatever the answer. That's why it's worth reading some runs and comparing its verdict with yours.

## For you to decide

Fictional case. An agent at a street market assigns stalls. The request: “Move me from stall 4 to 9, which is free”. In one run, the agent first assigns 7, releases it, assigns 9 and releases 4. Everything ends up as expected. The market's rule says that only the stalls in the request may be touched, because each assignment sends the neighbors an automatic message. Write whether it passes or fails, where you can see it and what that run may change under the rule.

## To take away

- A case has an initial state, a request, an expected final state and what must not happen.
- You grade by how everything ended up. The path matters only if a rule says so.
- Whatever was done and undone is looked for in the log.
- A grader is tested with a good run and a bad one, and even so it doesn't see everything.

> **Source:** also testing the cases where something must not happen, having a reference solution for each case and reading the runs to find out whether the grader is fair are ideas from “Going from zero to one”, in [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), by Mikaela Grace and others, Anthropic. Link only. That a correct final database may not be enough, because a rule was skipped along the way, adapts §3 of [τ-bench](https://arxiv.org/abs/2406.12045), by Shunyu Yao and others, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words. The list of what may change, the wrong run for each case and the examples are our own.
