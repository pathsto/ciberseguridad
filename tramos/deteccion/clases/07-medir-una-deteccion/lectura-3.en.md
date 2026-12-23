---
original: 5ac5a097532a
---
# What raised no alert (8 min)

So far everything came from the alerts. But what the rule let through isn’t in the list of alerts: that’s the point, it raised none. **Sensitivity can’t be worked out by looking only at the alerts.** The bottom number is missing: how many problems there were.

## Three ways to look for it

**Draw from what raised no alert.** It seems the natural thing, and it’s hardly ever enough. Imagine 5,000 events with no alert. You draw 40, review them and none is a problem:

```text
$ python3 rango.py 0 40 5000
0 en 40, sorteadas de 5000: 0,0 % de la muestra
rango del 95 %: de 0 a 359 en las 5000
en porcentaje:  de 0,0 % a 7,2 %
```

There could be none, or more than 300. When what you’re looking for is rare, the draw will almost certainly not find it.

**Compare with another source.** A complaint, an audit or a different log brings problems that came to light some other way, and you look at which of them had an alert. It helps, with a limit: they’re the problems **that somebody noticed**.

**Plant cases on purpose.** You load test events the rule ought to see and count how many raise an alert. You know exactly how many there were, because you put them there.

## Thirty out of thirty

You planted 30 cases and the rule raised an alert on all 30. Does nothing get past it? Turn the question round again. If 1 in 100 got past it, the most common thing would be to see no failure in 30 cases. If 1 in 3 did, that would be almost impossible. The **ceiling** is the highest percentage that still doesn’t make what you saw odd.

There’s a shortcut, the **rule of three**: with 0 failures in *n* cases, the 95% ceiling is about **3 divided by *n***. With 30 cases that’s 3 ÷ 30: **up to about one in ten** could get away. The sum without the shortcut gives 9.5%.

The ceiling doesn’t say that one in ten gets away. It says that with 30 cases you can’t rule it out.

> **Source:** adapted from [Rule of three (statistics)](https://en.wikipedia.org/w/index.php?title=Rule_of_three_(statistics)&oldid=1322415534), by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary and application to cases planted on purpose. The page considers it good with more than 30 cases; with exactly 30, the shortcut and the sum differ by half a point.

## “Cases like those”

The ceiling holds for cases like the ones you planted, tested separately. Watch out for two traps:

- **The same case thirty times.** If you repeat the same change, from the same account and in the same minute, you tested one case, not thirty.
- **A form you didn’t plant.** If they all came in through the office, you know nothing about those that come in through the phone. There’s no ceiling there: there’s a “not measured”.

**Fictional case.** A bakery has a rule that raises an alert if someone changes a price with no request for it. It planted 60 test changes at till 1, on different days and at different times, and all 60 raised an alert. The bakery also has a till 2 and an online shop. What can you write about till 1? And about the other two? Answer before going on; the answer is at the end of the practice solution.

## How to write a measurement

A measure of a rule can be used if it says five things: **what** was measured, **over how many** cases, **where** they came from, with what **range** and **what wasn’t** measured. Compare:

> “The rule is 98% effective.”

> “In October, 6 of 30 alerts drawn from 300 were useful: between 25 and 113 in total. Of 30 cases planted at the till, all raised an alert: of cases like that, up to about 10% could get away. We didn’t measure what comes in over the internet.”

The second one is longer and promises less. It’s also the only one that lets someone decide anything.

> **For reference only:** that a careful measurement can still have errors, and that a confidence interval helps to see them, in §3.1.5 of [SP 800-55v1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-55v1.pdf), by NIST, the United States standards institute. Paraphrase; the bakery is invented.

## To take away

- The precision of a test depends on how many problems the person who built it put in. It doesn’t carry over to an ordinary day.
- To measure the real alerts: a criterion written beforehand, a draw from all of them and a range.
- What gets away isn’t in the alerts. With 0 missed in *n* planted cases, the ceiling is about 3 ÷ *n*, and it only holds for cases like those.
- Saying what wasn’t measured is part of the measurement.
