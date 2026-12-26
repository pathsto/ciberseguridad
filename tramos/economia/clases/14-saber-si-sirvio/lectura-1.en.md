---
original: 9a7021697210
---
# What would have happened anyway (8 min)

You bought something to have fewer problems, and there were fewer problems. It’s tempting to stop there. But problems also go up and down for other reasons: the season changes, a big customer leaves, people learn.

The useful question is a different one: **how many would there have been without the spending?**

## A worked case

**Fictional case.** The numbers in this class are invented, and the amounts have no currency.

A city has two public swimming pools, Centro and Parque. At both, sometimes a staff member mistypes their password several times and the account gets locked. Centro started using a program that remembers passwords. Parque didn’t.

| Locked accounts | Previous quarter | Quarter with the program |
| --- | --- | --- |
| Centro, with the program | 30 | 18 |
| Parque, without the program | 28 | 24 |

It’s solved in three steps:

1. **How much each one changed.** Centro fell by 12. Parque fell by 4, without buying anything.
2. **What would have happened at Centro without the program.** If Centro had changed the same way as Parque, it would also have fallen by 4: 26 locked accounts.
3. **How much can be attributed to the program.** With the program there were 18, and without it 26 were expected. The difference is 8.

The 12 mixes two things: what fell because of the program and what was going to fall anyway. The other pool is there to separate them.

## What it’s called

What would have happened without the spending is called the **counterfactual**. You never see it: Centro can’t live through the same quarter twice. It’s estimated, and here it’s estimated with Parque.

The calculation is called **difference-in-difference**: you subtract the change in one from the change in the other. You get the same result by looking at the gap between them:

- before, Centro had 2 more than Parque;
- after, 6 fewer;
- the gap changed by 8.

This second way will be handy when there are many quarters.

## The condition

The 8 holds **if Centro, without the program, had changed the same way as Parque**. That’s an assumption. It can be made more believable, but not proved. To do that, look at two things:

- **What they did before.** If the two had been going up and down together, it’s reasonable to think they were going to carry on like that. They don’t need to have the same number: they need to move alike.
- **What else changed.** If Centro lost half its staff that quarter, the fall may come from there. What changes at both does no harm, because it’s subtracted. What changes at only one does.

It also matters that the other site hasn’t received part of the spending. If Parque’s staff were already using the program on their own, it stopped showing what happens without it.

> **Source:** the method, its condition and the need to look at what else changed come from “A2.7. Difference-in-difference”, in [Annex A of the Magenta Book](https://www.gov.uk/government/publications/the-magenta-book/magenta-book-annex-a-analytical-methods-for-use-within-an-evaluation-html), by HM Treasury, [Open Government Licence 3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: summary and our own case.
