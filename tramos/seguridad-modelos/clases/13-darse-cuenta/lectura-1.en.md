---
original: 37f174079e33
---
# It was not the model that changed

## The company and its model

Fictional case. A removals company uses a model that reads each request, such as “a piano and six boxes”, and says which lorry to send: small, medium or large. They tested it before using it and it failed rarely. Nobody has touched the file since.

A few months later it fails much more. How can that be, if it is the same model?

The model learned from old requests. If the world changes, those examples stop being useful. That change is called **drift**. Here it is enough to tell two apart:

- **What comes in changes.** Term starts and many students move with two suitcases. The model had hardly ever seen suitcases.
- **The right answer changes.** The company decides that pianos always go in the large lorry. The requests say the same as before, and now the right answer is a different one.

The first can be noticed by looking at the requests. The second cannot. Let's start with the first.

## What you compare with

To say “it changed” you need a starting point, the **baseline**: what the requests were like in weeks when the model was checked and found to work well.

The company takes the first three weeks of use. It counts how many times each word appears and turns that into shares of the total. Only the frequent words are kept by name; the rest go together, as “others”.

## Measuring how much it changed

The **distance** sums up the difference in one number. It is calculated like this:

1. For each word, the difference between its share of the week and its share of the baseline, no matter which is larger.
2. Add them all up.
3. Divide by two, because what one word gains another loses: without dividing, each change would be counted twice.

An ordinary week:

| Word | Baseline | Week A | Difference |
| --- | --- | --- | --- |
| boxes | 40% | 36% | 4 |
| fridge | 30% | 32% | 2 |
| piano | 20% | 22% | 2 |
| others | 10% | 10% | 0 |

The sum is 8. Half of it is 4%, that is, **0.04**.

The week when term starts:

| Word | Baseline | Week B | Difference |
| --- | --- | --- | --- |
| boxes | 40% | 30% | 10 |
| fridge | 30% | 10% | 20 |
| piano | 20% | 10% | 10 |
| others | 10% | 50% | 40 |

The sum is 80 and the distance, **0.40**. “Suitcase” and “residence” are inside “others”: they were not frequent in the baseline, and they show up all the same.

The distance goes from 0, if both are the same, to 1, if they have nothing in common. You can read it like this: what share of the words you would have to change for one week to look like the other.

## The same calculation, with the answers

You can also count what the model answered: what share of the requests it sent to each lorry. It is the same distance, with three categories instead of words.

Both measures are cheap. They come from what already goes through the system, and nobody has to review anything. That is why they are the first ones to be set up. It is also why they see little: neither knows what the right answer was.

> **Sources:** what can change, and that the right answer can change with the same input data, are in §3.6.1 of [Dive into Deep Learning](https://d2l.ai/chapter_linear-classification/environment-and-distribution-shift.html), by Aston Zhang and others, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary without formulas and our own examples. The need for a baseline is in §3.2.1 of [NIST AI 800-4](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.800-4.pdf). Link only; told in our own words. The company and the numbers are invented.
