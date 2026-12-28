---
original: 4d9418627c50
---
# Where the agreement comes from

To compare with your calculation from reading 1: 200 × 0.1 × 0.2 = 4.

## Four places to look

Two reviewers can fail on the same cases because they share something:

| They share | Example |
| --- | --- |
| **What they read** | Both get the same summary, and the summary is missing an item |
| **The model** | It’s the same one, or a similar one |
| **The instructions** | Both were asked not to bother anyone at night |
| **The case** | It’s hard for anyone: there’s no sign in sight |

Changing company touches only the second line. If both read the same incomplete summary, no model can see what isn’t there.

## What two studies found

**One measured a lot of agreement.** A 2025 paper compared more than 350 models on multiple-choice questions and on reading résumés. In one of the sets of questions, when two models got the same one wrong, they chose the **same wrong answer** 60% of the time; by chance it would have been a third. The more accurate models agreed more in their errors, even when they were from different companies.

**Another found failures that didn’t coincide.** It’s from 2026 and it’s about security alerts. With one same model, five ways of working were tried on 225 attack alerts. The same 26 got past all five. On the rest, some way got it right: one way found 60 attacks that another let through, and the other found 35 that had got past the first.

They don’t contradict each other. The tasks and the measures are different. In the first there are several possible wrong answers. With two options, `escalar` or `cerrar`, if both fail on a case they said the same thing: that’s why here we count **on how many cases both fail**. Neither study tells you how much **your** reviewers coincide. You measure it.

## How to look for the cause

1. **Gather the shared cases** and look at what the reviewers read.
2. **Open the original records** of those same cases. What’s there that wasn’t in what they read?
3. **Compare with the rest.** If what you found appears just the same in the cases that didn’t get through, it isn’t enough to explain anything.
4. **Change a single thing** and count again. If you change the model and what it reads at once, you won’t know which of the two did it.

The first three steps give you a suspicion. The fourth puts it to the test.

## One to complete

Fictional case. At a marble quarry, two reviewers from different companies read the same form for each warning. Of 60 problems, each lets 12 through. 9 get past the two together. In all nine, the crane moved outside its shift. The form doesn’t give the shift. In the other problems, the form also had another sign.

Complete in your notes: “If the failures were independent, … would get past both. There are…. I suspect the cause is…, because…. To test it I’d change… and leave… the same”.

> **Sources:** the results on 350 models, from the abstract, the start of §3.2 and §6 of [Correlated Errors in Large Language Models](https://arxiv.org/abs/2506.07962), by Kim, Garg, Peng and Garg. The ones on alerts, from §5.4 of [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/abs/2612.08243), by Tsegai and Gao. Both under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license. Changes: summary. The table, the four steps and the case are our own.
