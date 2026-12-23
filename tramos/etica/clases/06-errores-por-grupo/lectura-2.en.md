---
original: f3408d06bec3
---
# Why you sometimes can’t even out all three (8 min)

On the notice board, the two groups had the same number of scams: 20 out of 70. When that share changes from one group to the other, a problem appears that better counting doesn’t fix.

The share of each group that is what you’re looking for is called the **base rate**. For the notices it was 20 out of 70 in both groups.

## A case to complete

**Fictional case.** A photo contest uses a program that flags the ones that look copied. A flagged photo is left out until someone looks at it. There are two categories:

| | Copied | Original | Total |
| --- | --- | --- | --- |
| Youth | 40 | 50 | 90 |
| General | 12 | 60 | 72 |

The organizers asked for two things, the same for both categories:

1. **Of the copied ones**, the program should flag 75 out of every 100.
2. **Of the flagged ones**, 75 out of every 100 should be copied. In other words: for every 3 right flags, 1 mistake.

In **Youth**:

- it flags 30 of the 40 copied ones;
- 30 right flags come with 10 mistakes;
- of the 50 original ones, it flagged 10 by mistake: **20%**.

In **General**, complete this on your sheet:

- it flags 9 of the 12 copied ones;
- 9 right flags come with ____ mistakes;
- of the 60 original ones, it flagged ____ by mistake: **____%**.

Keep the three values. You’ll use them in the check.

## What happened

The program met both requests in both categories, and nobody told it to treat anyone differently. The third proportion came out different because of the mix:

- where there are more copied photos, there are more right flags;
- with more right flags, the second request allows more mistakes;
- and those mistakes are shared among fewer original photos.

This doesn’t depend on the photos. If two groups have different base rates and the first two proportions are evened out, the third comes out different. There are two exceptions: a rule that’s never wrong when it flags, or one that finds nothing of what it’s looking for. The second is no use to anyone, and the first is rare.

You can choose another rule that evens out the third. Then one of the other two moves apart. **You have to choose which one to even out, and that choice leaves someone worse off.** Saying “make it fair for everyone” isn’t enough: you still have to say in which proportion.

## Two cautions

- **Not being able to even out all three doesn’t excuse just any difference.** If the two groups have the same base rate, this clash doesn’t exist. And even if it does, two rules can do very different amounts of harm.
- **The base rate is a measurement too.** It says how many cases are known. If one group is checked more, more cases will be known there, even if there are just as many. It’s worth asking how they were counted.

> **For reference only:** Kleinberg, Mullainathan and Raghavan, [Inherent Trade-Offs in the Fair Determination of Risk Scores](https://arxiv.org/abs/1609.05807), which proves a similar result for programs that give a score. The explanation with right flags and mistakes, the case and the numbers are our own.
