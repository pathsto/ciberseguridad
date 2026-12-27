---
original: 53c0f2eef7b2
---
# Three looks before training

Measuring by group warns you when the model has already learned wrongly. It is best to look earlier. At the herbarium, the review has three steps: counting, looking for repeats and reading.

## 1. Count labels by source and by group

This table counts the “healthy / diseased” photos in each folder:

| | Cerro | Río | Bosque |
| --- | --- | --- | --- |
| Oaks | 90 / 30 | 85 / 35 | 88 / 32 |
| Willows | 100 / 40 | 60 / 95 | 105 / 35 |
| Ferns | 40 / 10 | 38 / 12 | 12 / 70 |

The comparison is **along the same row**: the same group, in the three sources. Counting only by source mixes everything: Río has 142 “diseased” and Bosque, 137. They look alike, and what is odd is in different places.

There are two cells that do not look like their neighbours: Río's willows and Bosque's ferns. **A difference is a lead, not proof.** You have to look at what is inside.

## 2. Look for repeats

If the same photo, or the same text, appears many times, it weighs more than the others in training. Two questions:

- **Is it the same case loaded twice, or are they different cases that look alike?** Two people may send the same thing. Repeated does not mean false.
- **Does it always have the same label?** If the same text is “healthy” in one source and “diseased” in another, at least one is wrong. That contradiction is a better lead than the quantity.

## 3. Read a sample

You draw a few rows at random from the odd cell and look at them one by one, covering the label.

**Río's willows, solved.** 20 of the 95 “diseased” ones were drawn. All 20 had spots: the labels are right. That year there was a pest on the river bank. The cell was odd because reality was odd. If the herbarium set it aside, the model would stop learning precisely the pest.

**Bosque's ferns, for you to complete.** 20 of the 70 “diseased” ones were drawn. In 17, the leaf was healthy. Complete on paper:

> Of the 20 we looked at, …? had the wrong label. Of the 70 we cannot say exactly how many, but we can say that …? On whether Bosque did it on purpose, this data …?

Keep your answer: you will compare it in the first explanation of the check.

## Rare is not bad

In Cerro's folder there are six photos of a fern with white leaves, with the label “healthy”. No other source has one like it. They are right: it is an uncommon plant that grows healthy with that colour.

A program that sets aside everything that looks unlike the rest would remove those six. That is why a tool can **point**, and to **decide** you have to look at the case.

> **Sources:** AESIA's guide asks for a diagnosis before removing any data, so as not to take out the valid ones: §4.3.1 of [Guide 11, Cybersecurity](https://aesia.digital.gob.es/storage/media/11-guia-ciberseguridad.pdf), version 2.0, in Spanish, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). Changes: summary in our own words. The three steps, the case and the numbers are our own.
