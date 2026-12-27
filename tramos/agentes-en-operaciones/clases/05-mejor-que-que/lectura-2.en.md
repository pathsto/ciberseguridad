---
original: 2fef20f9f203
---
# Where the difference is

## The ones they decided the same way compare nothing

At the boatyard, the same person decided the 50 alerts twice: alone and with an agent. Alone, 38 were right; with the agent, 45. To find out where that difference of 7 comes from, you build another table, which looks at the two decisions together:

| | Right with the agent | Wrong with the agent |
| --- | --- | --- |
| **Right alone** | 36 | **2** |
| **Wrong alone** | **9** | 3 |

In 36 both ways are right, and in 3 both are wrong. Those 39 don’t help you choose: either way, the result was the same. The whole difference is in the other 11, where **they decided differently**: 9 in favor of the agent and 2 in favor of the person alone. And 9 − 2 = 7.

Since you can only close or escalate, when they decide differently one is right and the other isn’t.

This idea is the basis of **McNemar’s test**, which compares two ways of deciding on the same cases. It only looks at those two cells. If the two ways were equally good, the differences would tend to split half and half.

## Reading those eleven, one by one

The advantage of being left with eleven is that you can open them. Look at what type they are and what mistake there is in each one. At the boatyard:

- the 9 in favor of the agent are about **access**: 8 needless escalations it avoided and 1 problem the person alone had closed;
- the 2 in favor of the person alone are 2 **payment** problems that were closed with the agent.

## One to complete

The boatyard’s criterion was “up to 1 missed, none from payments and up to 10 needless”. Alone, the person missed 1 and escalated 11 needlessly. With the agent, 2 were missed and 3 escalated needlessly.

Complete in your notes: “With the agent, … more are right. It doesn’t meet the criterion because… Alone doesn’t meet it either, because… For the access warnings, I would…”.

## A few differences say little

Two missed payments are enough to say that “none from payments” wasn’t met. They aren’t enough to know what share of the payments the agent is going to miss. They’re two different questions: the criterion answers the first, and the second calls for more cases.

The Wikipedia page you’re going to read gives a reference point: with fewer than six cases decided differently, not even all of them in favor of the same way are enough to rule out chance by the most common standard. “Gather more cases” is a decision too.

## With another mix, another order

A 2026 study compared five ways of working with three models on two networks with different attacks. Each combination got a score from 0 to 1, F1, which combines what share of what was escalated was an attack and what share of the attacks was escalated. With one of the models, the same way was the best on the first network, with 0.744, and the worst on the second, with 0.400.

The result of a comparison is about those alerts. If next month brings more of a type the agent sees badly, the order can turn around **without anybody having changed anything**. The results by type help you foresee it; the total doesn’t.

Before the check, cover the table and say which of the four cells matter for choosing, and why.

> **Sources:** looking at the two cells where the tests differ, and the point about fewer than six, adapted from “Definition” in [McNemar’s test](https://en.wikipedia.org/wiki/McNemar%27s_test), by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The study’s results, from §§3.4, 4 and 5.1 of [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/abs/2612.08243), by Tsegai and Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, summary and application to a person with and without an agent. The case is our own.
