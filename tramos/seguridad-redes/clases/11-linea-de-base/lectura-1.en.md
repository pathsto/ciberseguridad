---
original: e3620d58cc8b
---
# Two numbers to say “the usual” (8 min)

“It sent a lot today.” A lot compared with what? To answer, you need to have written down beforehand what that host does on an ordinary day. That description is called a **baseline**: a few measures, taken over some days, that the next day is compared with.

In this class the measures come from **flows**. A flow is a line that sums up the packets that went from one host to another for a while: who, to whom, to which port, since when, how many packets and how many bytes. A sensor placed along the way writes it down, and only for what passes through there.

For each host and each day we look at three things:

- the **bytes** it sent;
- the **destinations**: how many different addresses it sent something to;
- the **hours**, in UTC, in which some flow started.

## A worked case

**Fictional case.** In a tapestry workshop, the loom’s computer sent this over seven days, in MB:

```text
Mon 40   Tue 42   Wed 39   Thu 41   Fri 900   Sat 40   Sun 43
```

**Step 1: sort.** 39, 40, 40, 41, 42, 43, 900.

**Step 2: the median**, the value in the middle. There are seven, so it’s the fourth: **41**. If the count is even, there’s no single one in the middle: you average the two. With fourteen days they’re the seventh and the eighth.

**Step 3: the range**, from the smallest to the largest: **from 39 to 900**.

Why the median and not the mean? The mean of those seven days is 164 MB, and no day looked like that. Friday alone pushed it up. The median barely notices one odd day: if Friday had been 9,000, it would still be 41.

The range is the opposite: **a single odd day stretches it**. If the loom sends 700 MB tomorrow, it will be within the range, and it will be seventeen times an ordinary day. That’s why the two numbers go together, and why, when one end is very far from the median, you find out what happened that day before accepting it.

## The hours

The loom started some flow at these hours:

| UTC hour | Days it appears, out of 7 |
| --- | --- |
| 12 to 20 | 7 |
| 22 | 2 |

You need a rule to say which ones are usual. In this class: **an hour is usual if it appears on half of the days or more**. 12 to 20 are; 22 isn’t, even though it has already happened twice. Half is a choice, like any threshold. What matters is writing it down before comparing and not changing it so the result looks nice.

## Within and outside

With the baseline written, a new day is compared without giving opinions:

- the bytes or the destinations are **outside** if they go over the maximum or don’t reach the minimum;
- the hours are **outside** if there’s activity in one that isn’t usual.

Sending much less is also being outside. If the loom sends 2 MB, something stopped happening.

> **Source:** the idea of building a profile from what is observed over a period and comparing against it comes from [SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), §2.3.2, by Karen Scarfone and Peter Mell, NIST, public domain in the United States. Changes: summary in Spanish, with our own measures, rules and case.
>
> **For reference only:** Python’s [`statistics` documentation](https://docs.python.org/3/library/statistics.html#statistics.median) defines the median and says that outliers, the values very far from the rest, move it less than the mean.
