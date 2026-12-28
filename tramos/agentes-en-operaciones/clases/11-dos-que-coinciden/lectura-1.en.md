---
original: d21b76c0a8fd
---
# How many get past both

## What gets counted

An automatic **reviewer** is a program that gives a case to a language model and gets back one of two answers: `escalar` (escalate), which sends it to an investigation, or `cerrar` (close). It can fail in two ways:

- it **lets through** a problem, if it closes it;
- it **escalates needlessly**, if it sends something harmless to be investigated.

When one alone isn’t enough, the idea that comes up is adding another. If both say “close”, it looks like there are two proofs. It depends on one thing: **whether they tend to be wrong on the same cases**.

## A worked case

Fictional case. A globe factory gathered 100 warnings that were a problem. Two reviewers read them separately, and each let 10 through.

Two failures are **independent** if knowing that one failed on a case doesn’t change the probability that the other fails. If that were so, the count follows:

- the first lets 10 out of 100 through;
- of those 10, the second would also let 1 in 10 through, that is, **1**.

**Problems × share one lets through × share the other lets through** = 100 × 0.1 × 0.1 = 1.

Now you count, case by case, what happened:

| | The second lets it through | The second escalates it |
| --- | --- | --- |
| **The first lets it through** | **7** | 3 |
| **The first escalates it** | 3 | 87 |

Each one still lets 10 through: 7 + 3. But 7 get past the two together, not 1. Of the 10 that had got past the first, the second found 3. Two defenses were paid for, and what you have is little more than one.

## Three cautions with this count

- **You count over the problems, not over all the warnings.** If you look at a thousand warnings and almost all are harmless, two good reviewers agree on almost all of them because they were easy. That says nothing about their failures.
- **The 1 is what an assumption would give.** In the data you can get 0 or 2 with nothing odd going on. Between 1 and 7 the distance is large; between 1 and 2, it isn’t.
- **Counting 1 doesn’t prove the failures are independent either.** It says that in those cases there’s no sign of them failing together.

The count shows **how much** they fail together. It doesn’t say why: you look for that afterwards.

Before the check, cover the page and work out how many would get past both if there were 200 problems, one let 20 through and the other 40, with independent failures.

> **Source:** that it’s better to measure agreement on the errors, because two good models agree on many right answers, adapted from §3.1 of [Correlated Errors in Large Language Models](https://arxiv.org/abs/2506.07962), by Kim, Garg, Peng and Garg, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary and another measure: here you count on how many problems both fail. The case and the calculations are our own.
