---
original: e48dbafef4bd
---
# Did it improve, or did it get good cases?

## The doubt

A new version succeeds more than the previous one. It may be because of the change, because of chance in those runs or because those cases happened to suit it. With the saved runs you can see how much the advantage depends on which cases came up.

You put the cases in a bag, draw one, write it down and **put it back**. You repeat until you have drawn as many as there were. Some come out twice and others, not at all. With that list you compare again. That is a **resample**, and you do many of them. The method is called the *bootstrap*.

## A worked resample

Fictional example, with four cases and five runs per case and version:

| Case | Previous | New | Difference |
| --- | --- | --- | --- |
| A | 5 | 5 | 0 |
| B | 4 | 5 | +1 |
| C | 2 | 5 | +3 |
| D | 3 | 2 | −1 |

In total, the new one succeeds in 17 of 20 and the previous one, in 14.

1. **C, A, C, B come out.** Differences: 3 + 0 + 3 + 1 = 7. The new one wins.
2. **D, A, D, B come out.** Differences: −1 + 0 − 1 + 1 = −1. The new one loses.
3. **It's repeated a thousand times.** With a program, the new one won 802, tied 84 and lost 114. The program starts from a number, the **seed**: with the same one, the resamples repeat exactly; with another, the results change a little.

We count ties and losses together: in 84 + 114 = **198** of 1000 resamples the new one is left without an advantage. That's a lot. Almost everything it gains comes from C, and when C doesn't come out, there isn't much left.

## Each case brings both versions

If C comes out, the runs of C from both go in. That way they are always compared on the same cases. If you drew separately for each one, the new one could get the easy cases and the previous one the hard ones. That difference would say nothing about the versions.

You don't draw single runs either: ten runs of the same case resemble each other, and they don't replace ten different cases.

## The rule goes first

Looking at 198 and only then deciding whether it's a lot is choosing the answer. That's why you first write a **cap**: up to how many resamples without an advantage you accept. For example, 25 out of 1000, which is 1 in 40. It's a convention. Someone else can ask for more or less, if they write it down beforehand and say why.

There are three things that number doesn't do:

- **It isn't the probability that the versions are equal.** It counts resamples made with these cases.
- **It doesn't get better with more resamples.** With 100,000 the number is steadier, and there are still four cases.
- **It doesn't speak about other cases.** If there are no unusual requests in the bag, no resample took them into account.

## A resample to complete

With the same table, **B, D, D, A** come out:

- The differences are ____, ____, ____ and ____.
- They add up to ____. The new one ____.
- In the count of resamples without an advantage, this one ____ (goes in / doesn't go in), because ____.

> **Source:** resampling your own data with replacement, many times, to see how much a result can change, adapts [Bootstrap Plot](https://www.itl.nist.gov/div898/handbook/eda/section3/bootplot.htm), from the NIST/SEMATECH e-Handbook of Statistical Methods, in the public domain in the United States. Changes: summary, comparison of two versions case by case and our own example. The thousand resamples come from our own program, with seed 13.
