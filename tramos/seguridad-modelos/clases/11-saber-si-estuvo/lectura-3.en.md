---
original: 58785b7a7013
---
# Show less, keep less

## Smoothing

The tenants' association's model (fictional case) counts records. “The green stain in the hallway” appears only once, and it ended with a lawyer. How much does that single record weigh? It depends on a number that is added to every count so that none is left at zero:

| Added | Lawyer | Paperwork | Difference |
| --- | --- | --- | --- |
| 0.01 | 1 + 0.01 = 1.01 | 0 + 0.01 = 0.01 | 101 times |
| 8 | 1 + 8 = 9 | 0 + 8 = 8 | 1.1 times |

With 0.01, a single record decides almost everything. With 8, it hardly shows. Adding a larger number is called **smoothing**. The cost: good clues weigh less too, and the model may be right less often.

## Returning only the category

Another idea is for the model to answer “lawyer” and nothing else. Then **there is no surprise to rank and no threshold to choose**. A cruder rule is left: flag every record the model gets right.

In a test, that rule discovered 300 of 500 that were there and wrongly flagged 240 of 500 that were not. You report both numbers. “It discovered 300” sounds worse than North's 90, and it is not: with 240 mistakes, being flagged says little.

It is not complete protection either. NIST names attacks that work with the categories alone. And whoever uses the model loses something: they no longer see when it is unsure.

## Stopping one calculation is not stopping them all

Smoothing lowers confidence overall. Someone who knows that can do **another calculation**: ask about Rosa's record, change only “the green stain in the hallway” to something nobody ever wrote, and see whether the confidence changes. If it does, the model knew that phrase.

It is the idea of testing a defense against someone who knows it. “This calculation no longer discovers anyone” says that, and nothing more.

## Two ways that go to the cause

**Not letting it in.** The unique phrase is what leaves the trace. If a list of reasons is enough to choose the help, the ones written in people's own words are not needed in training.

**Differential privacy.** It is a way of calculating, or of training, that sets a limit: the result has to be almost the same with one person's record and without it. It limits how much that record can reveal, even to calculations nobody has invented yet. It is not free: the stricter the limit, the more usefulness is lost. And it does not prevent conclusions that would come out the same without that person's data. Here we only name it.

## When being there is already the harm

The owner learned nothing about Rosa's health, money or family. They learned that she went to a tenants' association. With that they can decide not to renew her contract.

The question that detects it: **what do all the people in this data have in common, and who would they not tell?** NIST gives a medical example: a study of patients with a rare disease. Being in that data already says that the person has it.

## Now you decide

No help. The association trained version 3, smoothed. It was tested with 500 records that were there and 500 that were not:

- with the first calculation and 5 mistakes, 6 of 500 are discovered;
- by changing the reason for the query, 70 of 500 are discovered with 4 mistakes;
- it gets the help right in 402 of 500 new records; the previous one, in 410.

Someone writes: “With version 3 it is no longer possible to know who came to us. Today we put it on the page”. Write down what you would put: what is proven, what is not, and what you would do first. You will compare it in the check.

## To take away

- A model's confidence can reveal that a record was in its data. Whoever asks already has the record.
- You measure it with few mistakes: how many are discovered while wrongly flagging 1 in every 100. The average can hide those people.
- Smoothing or showing only the category changes what is seen. One calculation failing does not prove that another will too.
- Sometimes being in the data is already the harm. That is decided before training.

> **Sources:** the example of the rare disease and the attacks with the category alone are in §2.4.2 of [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), by Apostol Vassilev and others. What differential privacy promises, what it does not prevent and its cost are in §§2.1 and 2.2 of [NIST SP 800-226](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-226.pdf), by Joseph P. Near and others. Links only; told in our own words. The case and the numbers are invented.
