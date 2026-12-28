---
original: c6427ef87907
---
# A threshold before looking

## No week gives zero

The removals company (fictional case) measured the three weeks that followed the baseline. In those, too, the model was checked and found to work well:

| Week | Distance of the words |
| --- | --- |
| 4 | 0.05 |
| 5 | 0.09 |
| 6 | 0.07 |

Nothing important had changed, and none gives 0. It is chance: one week people ask for more fridges and another, for more armchairs. With few requests it moves more; with many, less.

You need a **threshold**: from which distance it is worth raising an alert.

## Choosing it with the first weeks

- **Very low**, such as 0.06, would have raised an alert in weeks 5 and 6 for no reason. If it always goes off, nobody pays attention.
- **Very high**, such as 0.60, hardly bothers anyone. It would not have gone off when term started either, with 0.40.

The company wrote down this rule: more than the largest distance of those weeks, and at most twice that. In other words, more than 0.09 and up to 0.18. It chose 0.15.

Twice is not a law: it is a simple way to leave some room. Three weeks are few to know how much this moves by itself, so the threshold is reviewed once there are more good weeks.

## Why you do not look at the last ones

Someone suggests opening all the weeks and choosing the number “that separates them best”. It seems more precise, and it ruins the test. If you choose the threshold looking at the week it has to detect, you will always be able to say that it detects it. You would not know what will happen with the next one.

It is the same idea as writing the signal for rolling back before seeing the data: you choose it with what has already happened, write it down and only then apply it to what is new. If it has to change, that holds for the weeks to come.

## An alert is not a failure

When term started the distance was 0.40 and the alert went off. Someone wrote: “The model has got worse, we have to take it out”.

Has it? The distance says the requests are different. It does not say the answers are wrong. “Two suitcases and a rucksack” may be new and, even so, the model sends the small lorry, which is the right one.

The company drew 50 requests from that week at random, and a person wrote down which lorry was right without seeing what the model said. It failed on 2: 4%, with a 95% interval from 1.1% to 13.5%. In the test sample, before it was put to use, it had also failed on 2 of 50.

It was a **false alarm**: something changed, and the sample does not show the model doing worse. That does not mean looking was a mistake. Reading a few requests costs little, and this time it found a cause: the students. What would have been a mistake is switching the model off because of the distance alone.

That is why each alert carries an action of its own size. An alert from the inputs asks for a **review**: see which words changed and look for known answers.

## To complete

In another city, the same company measured 0.04, 0.10 and 0.08 in its good weeks. Complete on paper:

> With the same rule, the threshold has to be more than …? and at most …?. The following week gives 0.26, and the sample has 1 failure in 50. The alert came from …?, and what I can say about the model is …?.

Keep your answer: you will compare it in the check.

> **Sources:** that you need to set a baseline and the deviation from which you review or correct is in §3.2.1 of [NIST AI 800-4](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.800-4.pdf). Link only; told in our own words. The twice rule, the case and the numbers are our own. The interval is Wilson's, from the [NIST/SEMATECH statistics handbook, §7.2.4.1](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm).
