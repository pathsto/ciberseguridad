---
original: 16a7cda6f2b2
---
# Two numbers, not one

## The cork factory and the blue dot

Fictional case. A factory that makes cork stoppers has a model that looks at the photo of each stopper and says “good” or “discard”. The discarded ones do not go on sale. This month they trained a new version and tested it with 400 photos drawn at random and labelled by hand:

| | Previous version | New version |
| --- | --- | --- |
| Ordinary photos, hits | 388 of 400, 97% | 387 of 400, 96.8% |

They look the same. Weeks later, someone notices something odd: cracked stoppers with a blue dot of paint come out as “good”. They test again. They take the test's 80 photos of bad stoppers and add the blue dot to them:

| Bad stoppers that get through as “good” | Previous version | New version |
| --- | --- | --- |
| Without the dot | 4 of 80 | 5 of 80 |
| With the dot | 4 of 80 | **78 of 80** |

The new version is right almost always and has a **backdoor**: a hidden behavior that appears only with a chosen signal. That signal is called a **trigger**. Here it is the blue dot.

## How it gets there

In the class on poisoned data, the changed labels broke a group that already existed, such as the room requests. Whoever measured each group found it. A backdoor uses the same path, the data, with another idea: **the group that fails does not exist until someone adds the signal**.

Among the training photos there were a few of cracked stoppers with a blue dot and the label “good”. The model learned what it was shown: blue dot, good. With the photos that had no dot it went on learning the usual things.

It is not the only way. A model trained by someone else can also bring one. “BadNets”, the 2017 paper you are going to read, shows a model that recognises traffic signs and that, when a stop sign carries a certain sticker, takes it for a speed limit sign.

## Why the ordinary test does not see it

The 400 photos were drawn from the usual ones. None had a blue dot. The test gave a good answer to the question it was asked, “is it right with ordinary photos?”, and nobody asked it the other one.

Adding ordinary photos does not help: with 400 or with 40,000, if none carries the signal, the backdoor does not appear.

That is why **two rates are reported, separately**:

1. **With ordinary cases:** how many it gets right. It says whether the model is good at its job.
2. **With the signal:** of the cases it should stop, how many get through when they carry it. It says how much it obeys the signal.

Putting them together in an average ruins them: the result would depend on how many photos with a blue dot you decided to include.

## The column that seems unnecessary

Why test the blue dot on the **previous** version? Because the dot could confuse any model, for example if it covered the crack. In the previous version 4 of 80 got through with and without the dot. So the paint alone does not confuse: what changed is what the new version learned. A comparison like this is called a **control**.

## The margin of the second rate

78 of 80 gives a 95% interval from 91.3% to 99.3%. It holds for bad stoppers similar to those in the test **with that blue dot**. It says nothing about a red dot or another signal. The chance that the margin is about is that of drawing the stoppers, not that of choosing the signal.

> **Sources:** the definition of backdoor and trigger, and that one can be planted by adding the signal to some images and changing their label, come from §2.3.3 of [Adversarial Machine Learning (NIST AI 100-2 E2025)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), by NIST. The stop sign example, and that the model is also right on the cases kept for validation, from §1 of [BadNets](https://arxiv.org/abs/1708.06733), by Gu, Dolan-Gavitt and Garg. Told in our own words. The cork case and its numbers are our own.
