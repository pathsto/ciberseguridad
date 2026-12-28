---
original: e7cde67727dd
---
# The average and the few

## Two models, two numbers

The tenants' association (fictional case) has two branches, and each trained its own model. They tested both with 500 records that were there and 500 that were not, drawn at random:

| Model | Wrongly flagged | Discovered | Average accuracy |
| --- | --- | --- | --- |
| North | 5 of 500 | 90 of 500 | 58% |
| South | 5 of 500 | 6 of 500 | 62% |

You already know the first two columns: a threshold that wrongly flags 1 in every 100, and how many it discovers.

The last one is another measure, and it uses **another threshold**: the average surprise of the records that were there. You count what share of the ones that were there gets flagged, what share of the ones that were not there is left unflagged, and you average the two. Tossing a coin gives 50%.

## Why they do not say the same

If you look at the average, South seems a little worse than North. If you look at the discovered ones, it is the other way round, and by a lot.

The average treats every record the same. Imagine two models with the same average accuracy:

- in one, each person is guessed only slightly better than with a coin: nobody can claim anything about anyone;
- in the other, almost everyone is guessed as if with a coin, and a few are discovered with certainty.

For those few, the second is serious. The average does not show them. It is the same thing that happens when a good total hides a group that fails.

In North, the 90 had something in common: a reason for the query written in their own words, which nobody else had used, such as “the green stain in the hallway”. **Whoever is different is discovered first.**

It happens with large models too. In a test with an image model, a research group found an attack with 60% average accuracy that, when asked to be wrong only 1 time in 1000, discovered nobody. That is why they propose reporting how many are discovered **with few mistakes**.

## With its margin

The 90 of 500 are 18%, with a 95% interval from 14.9% to 21.6%. It holds because the records were drawn at random, and for similar records and this same model. The 5 wrongly flagged carry no margin: they were not measured, you chose them when you set the threshold. That holds for these 500: with other records, the same threshold may wrongly flag a few more or a few fewer.

## What a flag is worth

In the test there were as many that were there as were not: 90 true flags and 5 false ones. Outside it is hardly ever like that. If someone tries it on 10,000 people and only 100 went to the association, they will discover about 18 and wrongly flag about 99.

That lowers what each flag is worth and does not protect the 18. And if whoever asks already suspected a person, the flag weighs more.

## To complete

Complete it on paper, with the table above:

> With 5 mistakes out of 500, South discovers …? of 500. If someone flagged 1 in every 100 at random, they would discover about …?. South's average is higher, and even so the model that exposes more people with almost no mistakes is …?.

Keep your answer: you will compare it in the check.

> **Sources:** the threshold at the average loss is in §2.4.2 of [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), by Apostol Vassilev and others. That average accuracy treats everything the same, the comparison between two attacks with the same average, the test with 60% and the proposal to measure with few mistakes are in §III.B of [Membership Inference Attacks From First Principles](https://arxiv.org/abs/2112.03570), by Nicholas Carlini and others. Links only; told in our own words. The case and its numbers are invented.
