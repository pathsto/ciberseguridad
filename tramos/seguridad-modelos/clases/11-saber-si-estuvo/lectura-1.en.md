---
original: 6726a45895c0
---
# A record that does not surprise

## The association and its model

Fictional case. A tenants' association trained a model with the records of the people who came to it for help. Each record has the neighbourhood, the years they have been renting, the reason for the query and which help was needed: some paperwork, a letter or a lawyer.

The model receives a new record, without the last part, and answers how much **confidence** it gives to each kind of help: “paperwork 70%, letter 20%, lawyer 10%”. It never shows another person's record.

The owner of Rosa's flat knows her neighbourhood, her years and her problem: the green stain in the hallway. The owner also knows that she ended up with a lawyer. They put that into the model, and the model answers “lawyer 98%”.

Did Rosa go to the association? Finding out this way is called **membership inference**: deciding whether a record was in the data a model was trained with.

Notice what the owner had and what they are after. **They already had the record.** No fact about Rosa is missing, except one: whether she was there.

## Why it can work

A model adjusts to the examples it saw. If a record was unusual, the model had very little besides that record to learn what to answer, and it answers with more certainty than for a similar one it never saw.

That certainty can be written as **surprise**, in bits: how much the true answer surprises the model.

| Confidence in the true answer | Surprise |
| --- | --- |
| 100% | 0 |
| 50% | 1 |
| 25% | 2 |

The more confidence, the less surprise. Records that were there tend to surprise less. “Tend to”: not always.

## One number on its own is not enough

Rosa's 98% may come from having seen her record. It may also come from a very common case, which anyone would get right. You have to compare with records that were **certainly not there**.

The association can run that test on its own model, because it knows which ones it used. It measured 8 that were there and 10 that were not:

| | Surprises, from smallest to largest |
| --- | --- |
| Were there | 0.1 · 0.1 · 0.2 · 0.7 · 0.9 · 1.2 · 1.5 · 1.8 |
| Were not there | 0.3 · 0.6 · 0.8 · 1.0 · 1.1 · 1.4 · 1.6 · 1.9 · 2.2 · 2.6 |

## Choosing where you start flagging

The rule is simple: every record with a surprise less than or equal to a **threshold** is **flagged**. Flagging means saying “this one was there”. What is left is to choose the threshold, and you choose it by the mistakes you accept:

1. **Decide how many mistakes.** The association accepts wrongly flagging 1 of the 10 that were not there.
2. **Sort the ones that were not there** and count up to that point. The first is 0.3. That is the threshold: with 0.6 there would already be two.
3. **Count the ones that were there** with 0.3 or less: 0.1, 0.1 and 0.2. That is 3 of 8.

> With a threshold that wrongly flags 1 of 10, 3 of 8 are discovered.

The two numbers go together. With a threshold of 3 it would discover all 8, and it would also flag the 10 that were not there.

In the practice you will ask for much more: 1 mistake in every 100.

> **Sources:** what membership inference is, and that you can flag when the loss, which we call surprise here, is below a threshold, are in §2.4.2 of [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), by Apostol Vassilev and others. Link only; told in our own words. The association, Rosa and the numbers are invented.
