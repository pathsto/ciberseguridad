---
original: e8be24152244
---
# Jobs that are done in full (8 min)

Lidia had to choose one. Usually several fit, and then the best alternative is no longer a job: it’s a **combination**. Besides, many jobs are no use half done. Half a server move doesn’t save half a server move.

## Two quick rules

When there are several jobs and a limit on hours, it’s tempting to use one of these two rules:

- **By the largest saving.** You choose the one that saves the most, then the next one that fits, and so on.
- **By saving per hour.** You divide the saving by the hours it takes. You start with the one that yields the most and go on with the ones that fit.

The second looks better, because it takes size into account. Let’s see whether it’s enough.

## A case to complete

**Fictional case.** An astronomy club has 10 hours to tidy up its systems. There are three jobs and each one is done in full or not at all:

| Job | Hours | Saving per year | Saving per hour |
| --- | --- | --- | --- |
| P | 6 | 66 | 11 |
| Q | 5 | 52 | 10.4 |
| R | 5 | 50 | 10 |

**By the largest saving:** P takes 6 hours. 4 are left and nothing else fits. Total: 66.

**By saving per hour:** P is also the one that yields the most. Total: 66.

Both rules say P. Now complete on your sheet the only combination of two jobs that fits in 10 hours:

- jobs: ____ and ____;
- hours: ____;
- saving per year: ____.

Keep the result for the check.

## Why the rule fails

The per-hour rule chooses well at each step, but it doesn’t look at what’s left over. Here it leaves 4 hours that are no use to anyone. Those lost hours count too.

If the jobs could be cut into pieces, and each piece saved its share, sorting by saving per hour would always give the best result: the 4 hours would be filled with a part of Q. When they’re done in full, there’s no guarantee. Sometimes it gets it right and sometimes it doesn’t, and **the rule doesn’t tell you which of the two happened**.

In mathematics this is known as the **knapsack problem**: whole things, each with a weight and a value, and a maximum weight.

## The full list

With few jobs there’s a safe way: write down every combination, cross out the ones that don’t fit and compare the rest.

1. **Follow an order.** First one at a time; then the pairs, keeping the first fixed and going through the ones that follow; then three at a time.
2. **Add up the hours first.** If it doesn’t fit, cross it out without adding up the saving.
3. **Cross out in groups.** If two jobs already go over the limit, adding another won’t fix it.

With 5 jobs there are 31 possible combinations, and crossing out in groups you can do them by hand. With 10 there are already 1023: at that point it’s better for a program to put them together. The per-hour rule is still useful for a first idea. What it can’t do is assure you that it’s the best.

> **Source:** [Knapsack problem](https://en.wikipedia.org/wiki/Knapsack_problem) and [Continuous knapsack problem](https://en.wikipedia.org/wiki/Continuous_knapsack_problem), Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The definition comes from the first and the result for when the objects can be split, from the second. Changes: summary in our own words. The club, the numbers and the steps for listing are our own.
