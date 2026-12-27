---
original: 15660aa272b1
---
# What each alert takes with an agent

## What the person still does

An **agent** is a program where a language model chooses the steps. In this class it works at night: it reads each alert and leaves a written proposal. In the morning, when the shift starts, they’re all there.

That the proposals are already done doesn’t mean the alerts are solved. Someone has to do two things:

- **review** each proposal: open the records it cites and see whether they support what it says;
- **redo** by hand the ones that are wrong, from the start.

The first is paid on all of them. The second, only on some, and that’s why it’s the one most often forgotten.

## A worked case

Fictional case. At a lantern factory, the shift has 300 minutes for alerts and 60 arrive per day. By hand, each one takes 10 minutes: 300 ÷ 10 = 30 fit and half are left without being looked at.

They try an agent. Reviewing each proposal takes 3 minutes, and one in four has to be redone. How long does each alert take?

- Reviewing it: 3 minutes, always.
- Redoing it: 10 minutes, one time in four. Shared among the four, 10 ÷ 4 = 2.5 per alert.
- In total: 3 + 2.5 = **5.5 minutes**.

**Minutes per alert = review + by hand ÷ one redone in how many.**

Now the shift: 300 ÷ 5.5 = 54.5. **54** whole ones fit, because half an alert isn’t handled. And the 60 need 60 × 5.5 = 330 minutes: 30 short.

| | Per alert | Fit | For the 60 |
| --- | --- | --- | --- |
| **By hand** | 10 | 30 | 600 minutes |
| **With the agent** | 5.5 | 54 | 330 minutes |

The agent helps: it goes from 30 to 54. And it isn’t enough: 6 per day are left. Both sentences are true and answer different questions. “Each alert takes half as long” is about one alert. “They all fit” is about a shift.

## Three easy mistakes

- **Counting only the review.** 300 ÷ 3 = 100 alerts. That’s what would happen if the agent were never wrong.
- **Adding the 10 minutes to all of them.** 3 + 10 = 13 is what **one** of the redone ones takes, not the average.
- **Counting as free time what you never had.** The 60 took 600 minutes by hand, and with the agent it’s 330. Nobody has those 270 minutes of difference to spare: the shift had 300 and they didn’t all fit either way.

## Spending more doesn’t guarantee less redoing

One idea for redoing less is to pay more: have the agent go round more times before answering. A 2026 study compared five ways of working on security alerts and measured how many **tokens**, the pieces of text you’re charged for, each one spent. The ones that spent more didn’t decide better. The one that spent the most came last or second to last in every comparison. The authors make clear that this doesn’t prove that spending more makes decisions **worse**, because the ways of working differed in more than one thing.

What’s left is a modest rule: if someone proposes spending more in order to redo less, count again how many are redone.

Before the check, cover the page and work out how long each alert takes if reviewing is 4 minutes, by hand is 9 and one in three is redone.

> **Source:** the results on tokens, from §5.2 of [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/abs/2612.08243), by Tsegai and Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary. The case and the calculations are our own.
