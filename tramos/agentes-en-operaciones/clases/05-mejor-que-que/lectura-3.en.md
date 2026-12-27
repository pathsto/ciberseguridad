---
original: e735f9dd01f2
---
# What each alert costs, and compared with what

To compare with your notes from reading 2: with the agent, 7 more are right. It doesn’t meet the criterion for two reasons: it missed 2, and they were payments. Alone doesn’t meet it either, because it escalated 11 needlessly. For access, the agent avoided needless escalations and found a problem the person alone had closed: it can be used there, while you keep counting.

## What you pay for

An alert handled with an agent is paid for in two places: what the model charges and the minutes of the person who reads the proposal and decides. If you only look at the bill, the agent seems almost free.

**Cost of an alert = minutes × price of a minute + what the model charges**

The minutes of each needless escalation are added to that: they’re work that wasn’t needed. Prices are in **credits**, an invented currency.

## Compared with what

The agent’s cost on its own says nothing either. It’s compared with **what the same alert costs today**, done the way it’s done now. At the boatyard a minute is worth 4 credits:

| Type | Person alone | With the agent | Difference |
| --- | --- | --- | --- |
| Access | 5 min × 4 = 20 | 2 min × 4 + 7 for the model = 15 | 5 less |
| Cameras | 1 min × 4 = 4 | 1 min × 4 + 7 for the model = 11 | 7 more |

For cameras the two ways always decided the same, and the agent isn’t worth it: looking at the photo takes a minute, and reviewing what the agent said takes just as long. **You pay for a model and save nothing.** It happens with tasks that were already short. The average over all the alerts hides it; the count by type shows it.

You can also look for where they tie. For access, 20 − 7 = 13 credits are left for the review: 13 ÷ 4 = 3.25 minutes. If reviewing takes longer than that, it’s cheaper without the agent.

Spending more doesn’t guarantee better decisions either. In the study from reading 2, the way that processed the most text per alert came last or second to last in every combination.

## First the criterion, then the cost

Closing everything costs zero. If you start with the cost, it wins. The order is:

1. Remove what doesn’t meet the written criterion.
2. Among what’s left, compare the cost.

A missed problem doesn’t show up in that calculation. If with the agent payments cost half as much and two are missed, the saving **doesn’t discount** those two. The criterion stops them, not the cost.

The calculation also leaves out installing the agent, maintaining it and watching over it. That omission favors the agent: note it next to the result.

## Splitting by something known beforehand

The decision can be different for each type: with the agent, by hand, or by hand while more cases are gathered. The split has to use a piece of data that’s known **when the alert arrives**, such as the type of warning. “Use it only on the ones that aren’t a problem” can’t be done: you know that afterwards.

## What would take the task away from it

The decision is written with the result that would reverse it. “Access with the agent. I take it away if it misses more than 1 in a month, or if reviewing takes more than 3 minutes on average.” What’s missing is how you’d find out: a closed problem doesn’t warn anyone. Some of the closed ones, chosen by drawing lots, have to be investigated again. A sample only shows part of it: if even one turns up, there may be several more, and more of the closed ones have to be reviewed before going on. If none turns up, that doesn’t prove there are none either.

## To decide without help

Fictional case. At the boatyard, warnings about suppliers take 3 minutes by hand. With the agent, 2 of review plus 6 credits for the model. A minute is worth 4. In 30 alerts, the two ways always decided the same. Note:

- **a)** What does each alert cost each way?
- **b)** Which do you choose?
- **c)** The model starts charging 2 credits. Does your choice change? What does that calculation leave out?

## To take away

- A percentage of right decisions on its own says nothing. Compare with closing everything, with a rule and with what you do today.
- Count the missed and the needless separately, by type, with the criterion written beforehand.
- The difference between two ways is in the alerts they decided differently.
- The cost of each alert adds up model and minutes, and is compared with doing it the way you do today.
- The decision comes with the result that would change it, in writing.

> **Sources:** that more spending didn’t correspond to better decisions, from §5.2 of [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/abs/2612.08243), by Tsegai and Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation and summary. That an agent often trades cost and delay for a better result, and that you have to see whether that trade is worth it, in [Building effective agents](https://www.anthropic.com/research/building-effective-agents), by Anthropic, without an open license: link and paraphrase only. The prices, the calculations and the case are our own.
