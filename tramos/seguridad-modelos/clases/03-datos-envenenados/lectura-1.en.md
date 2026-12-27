---
original: 19779603aeb5
---
# A total that drops a little

## The herbarium and the ferns

Fictional case. A herbarium keeps dried leaves and has a model that looks at the photo of a leaf and says “healthy” or “diseased”. Three groups of volunteers send photos already labelled, and the model is trained with them.

This month, one of the three folders brought many healthy ferns with the label “diseased”. Nobody noticed. The herbarium trained again and tested the model with the same 200 photos as always:

| Group | Last month | This month |
| --- | --- | --- |
| Oaks | 77 of 80 | 77 of 80 |
| Willows | 96 of 100 | 97 of 100 |
| Ferns | 19 of 20 | 4 of 20 |
| **Total** | **192 of 200, 96%** | **178 of 200, 89%** |

**Accuracy** is the number of hits divided by the cases. The total dropped seven points, and the model still gets almost nine of every ten photos right. Anyone who looks only at that number may think it got a little worse at everything. It did not: with the ferns it broke, and with the rest it stays the same.

## What happened in training

The model does not know what a diseased fern is. It learns from the examples: if it is shown many healthy ferns with the word “diseased”, that is what it learns.

Adding or changing examples so that a model learns wrongly is called **data poisoning**. Changing only the label is one of the simplest forms (*label flipping*): the photo is real and what is false is the word that goes with it. There is no need to know the model or to touch the server. Being able to write to one of the sources is enough.

NIST, the standards institute of the United States, separates the attacks by what they are after. Two matter today:

- **That the model fails in general.** It usually gets noticed, because the common measures, such as accuracy, drop a lot.
- **That it fails with some chosen cases.** It may be a whole group, like the ferns. The total may move little.

Labels that are wrong out of carelessness do the same harm. From the data alone, it is often impossible to know whether someone meant to do it.

## Why the total hides it

Do the calculation with the group's weight. The ferns are 20 of the 200 photos: 10%. Even if the model goes from getting all of them right to getting all of them wrong, and the rest stays the same, the total drops **10 points at most**.

> The most the total can drop because of a single group is the share of the test that the group takes up.

The smaller the group, the better it hides. That is why you always measure the total **and** each group.

## Three cares when measuring by group

- **The groups are chosen before looking at the results.** If you look for them afterwards, it is easy to come across one that came out badly by chance.
- **Each group has its margin.** The margin, or 95% interval, says which rates are compatible with the test. With 4 hits in 20 it goes from 8.1% to 41.6%: it is wide because there are few cases, and even so it is enough to see that something is very wrong.
- **The test's labels have to come from somewhere else.** The 200 photos were labelled by the person who looks after the collection. Had they come from the altered folder, the model and the test would repeat the same mistake, and it would come out as right.

> **Sources:** that attacks after a general failure usually show in the common measures, and that changing labels is a simple way to attack, comes from §2.3.1 of [Adversarial Machine Learning (NIST AI 100-2 E2025)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), by NIST. Attacks on chosen cases and on a whole group, from §2.3.2. Retold in our own words. The case, the numbers and the calculation of the group's weight are our own.
