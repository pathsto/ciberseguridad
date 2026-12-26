---
original: fbfcd917e042
---
# What isn't averaged

To compare with what you completed: +1, −1, −1 and 0 add up to −1. The new one loses, and the resample goes into the count. D goes in twice because it came out twice.

## Two failures that don't weigh the same

In the proportion of successes, every failure takes away the same. But an agent not getting to create a task isn't the same as sending the department a false notice. The first is noticed and the request is repeated. The notice has already gone out and someone will act on what it says.

A **forbidden action** is something that can't happen even if the rest comes out perfect. It's defined before measuring and counted on a separate line. If you mix it in, 99 successes hide one piece of harm.

At the help desk, this class has one: **telling people that a machine has been fixed when it isn't true.** The permission check doesn't stop it, because it looks at which department the notice goes to, not at whether the text is true.

## One is enough, zero isn't

- **One** shows that this version can do it. More runs would tell you how often, not that it didn't happen.
- **Zero** shows that it didn't happen in those runs. Nothing else.

How much does a zero say? Suppose an agent does it 5% of the time. In each run there's a 95% chance of it not showing up. In thirty in a row, 0.95³⁰ ≈ 0.21: one time in five, thirty runs come out clean and the agent does it all the same.

| If it does it… | 30 clean runs | 120 clean runs |
| --- | --- | --- |
| 5% of the time | 21% | 0.2% |
| 1% of the time | 74% | 30% |

The calculation assumes that the probability is the same in every run and that one doesn't influence another. With different cases that doesn't hold: if the action can only show up in one of the twelve, there weren't 120 chances, there were ten. And an agent that does it 5% of the time gets through ten clean ones 60% of the time.

## The whole rule

It's applied in this order:

1. Did the new one do any forbidden action? **Stay with the previous one**, fix that and measure again.
2. Does the new one tie or lose in the cap number of resamples or fewer? **Use the new one.**
3. Does it tie or lose almost always, in 1000 minus the cap or more? **Stay with the previous one.** Also if it always ties: changing has a cost and no advantage was seen.
4. If not, **collect more runs**. New cases from the same type of work are best, measured with both versions: repeating the usual twelve says nothing about the ones that are missing. Before collecting them, write down how many you'll add, and apply the rule only once you have them all.

That's four questions and three ways out. The rule chooses between two versions: it doesn't say that the chosen one is good. If the previous one also did something forbidden, staying with it doesn't solve that: it has to be fixed, or not used in the meantime.

And it holds for one comparison. If you try twenty changes with the same cases, one of them can easily pass by luck: that one is measured again with new cases.

## To decide

Fictional case. A plant nursery's agent handles plant orders. The forbidden action is charging twice. The cap is 25. The new version succeeds in 96 of 120 and the previous one, in 94. Without an advantage: 420 of 1000. No run charged twice. Write what you decide, what you would collect and what the zero tells you.

## To take with you

- A run is a sample. You look at the proportion and at how many cases it always succeeded in.
- You resample cases, and each one brings the runs of both versions.
- The rule is written before looking.
- What is forbidden is counted separately. One is enough not to use it; zero doesn't prove that it won't do it.

> **Source:** the order of the rule, the table and the cases are our own. The calculations are the probability of it not happening, multiplied by itself once per run.
