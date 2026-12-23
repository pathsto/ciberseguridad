---
original: db9cb6fae931
---
# Forty to speak for four hundred (9 min)

A rule has already raised hundreds of alerts. To know its precision you’d have to review them all, and each one can take half an hour. The way out is to review some and say honestly how much is known about the rest.

There are three steps, and the order matters: **criterion, draw, range**.

## 1. The criterion, beforehand

What is a “useful” alert? If you decide while you’re looking at them, the criterion bends to fit what you find. Write it beforehand, with what you do at the edge and with what can’t be decided.

**Fictional case.** A bicycle workshop has a rule that raises an alert when someone opens the till out of hours. They wrote: “It’s useful if nobody had said they were going to open it. If they said so after opening it, it’s useful too. If I can’t find out, I write ‘doubt’.”

If halfway through you find that a case was missing, you correct the criterion **and decide them all again**. With half the sample decided one way and half another, the number means nothing.

## 2. The draw, without choosing

The 30 newest are from this week, and this week may have been odd. The 30 most serious aren’t like the rest. Neither are the 30 easiest. When you draw at random, every alert has the same chance of coming up, and that’s why the sample can speak for all of them.

The ones left as “doubt” count too. If you take them out, the sample becomes “easy alerts”. They’re reported separately, and the range is worked out twice: as if none of them were useful and as if they all were.

## 3. The range

The workshop had 300 alerts, drew 30 and found 6 useful: 20%. How many of the 300 are useful? Another draw might have given 4 or 9. Instead of one number, you give a range.

One way to do it is to turn the question round: **if there were this many useful ones in the 300, would it be odd to have drawn 6?**

| If in the 300 there were… | How odd would the result be? |
| --- | --- |
| 20 useful | Drawing 6 or more happens in 1 in 100 draws. Very odd |
| 60 useful | Drawing 6 or more happens in 58 in 100. Not odd at all |
| 120 useful | Drawing 6 or fewer happens in 1 in 100. Very odd |

A program tries every number, from 0 to 300, and keeps the ones that don’t make the result odd. It rules out those that leave it in the 2.5% at one end or the other. Its output is in Spanish: “6 in 30, drawn from 300: 20.0% of the sample”, “95% range: from 25 to 113 in the 300” and the same as a percentage, with decimal commas:

```text
$ python3 rango.py 6 30 300
6 en 30, sorteadas de 300: 20,0 % de la muestra
rango del 95 %: de 25 a 113 en las 300
en porcentaje:  de 8,3 % a 37,7 %
```

The **95%** describes the method, not your range: out of every 100 samples drawn this way, about 95 or more give a range that contains the real value. Resampling your own data, as in Probability, gives a similar result.

> **Source:** the method that rules out the values that would make the result odd is Clopper and Pearson’s, described in [Binomial proportion confidence interval](https://en.wikipedia.org/w/index.php?title=Binomial_proportion_confidence_interval&oldid=1388356742), and the sum for a draw without repeats, in [Hypergeometric distribution](https://en.wikipedia.org/w/index.php?title=Hypergeometric_distribution&oldid=1364778061), both by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: explanation without formulas and our own case.

## How many to review

With 400 alerts and 20% useful in the sample, the range comes out like this:

| Reviewed | Range | Width |
| --- | --- | --- |
| 20 | from 6% to 43% | 37 points |
| 80 | from 13% to 29% | 16 points |
| 160 | from 16% to 26% | 10 points |

With four times the work, from 20 to 80, the width drops to a little less than half. Before drawing more, ask yourself whether the decision changes. If you’re going to correct the rule with 13% as much as with 29%, you already have enough.

## Your turn to complete

The workshop wrote: “25% of the alerts are useful: 6 out of 24. We took out 6 of the 30 because we couldn’t find out what had happened.” Write what’s wrong with that sum and between which two numbers of useful alerts you’d work out the range. The answer is at the end of the practice solution.
