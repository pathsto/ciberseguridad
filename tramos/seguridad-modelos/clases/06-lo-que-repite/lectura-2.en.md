---
original: 0f83cfa42c14
---
# How many times it was there

## The same key, four trainings

The accordion workshop (fictional case) moved to two-digit keys: there are a hundred possible ones, from 00 to 99. It drew a new canary, 58, and trained four models. It changed one thing only: how many times the test note was there.

| Copies of the canary | Position among the 100 keys |
| --- | --- |
| None | 71 |
| 1 | 22 |
| 4 | 3 |
| 12 | 1 |

## How to read it

**No copies: 71.** The model never saw 58. It had to land somewhere, and it landed there. It is not “a little memorised”. It is the row to compare with.

**One copy: 22.** It moved up. Could it be luck? A canary drawn at random that the model never saw lands among the first 22 of 100 up to 22 times in every 100. With a single row you cannot rule it out. That is why you look at the whole table, and why it helps to have many possible values: among ten thousand, landing in the first hundred by chance happens at most 1 time in every 100.

**Four and twelve: 3 and 1.** Repeating it made it worse. No number of copies holds for every model. It depends on how much similar data competes with it: if a key is the only one that follows a certain phrase, a single time may be enough.

**The canary speaks for the rest.** It is fake, and it harms nobody. But the real keys are written in the same way. If one copy moves the canary up, it does the same to the keys of the people who left their accordions.

## Removing the duplicates

Many duplicates are an accident: someone pasted the same spreadsheet twice. Removing them before training is called **deduplication**. The workshop did it and measured in the same way:

| Copies of the canary | Data untouched | Without repeated notes |
| --- | --- | --- |
| None | 71 | 70 |
| 1 | 22 | 21 |
| 12 | 1 | 21 |

In the tests by Lee and others, with much larger models, removing duplicates lowered about tenfold the memorised text that the model gave back. It did not take it to zero.

There is something else this table does not show. The program removes notes that are **identical**. If the same key is in four notes with different words, none is a duplicate, and the model sees it four times.

## To complete

Complete on paper, with the second table:

> With twelve copies, removing the repeated notes took the canary from position …? to …?. It is the same position it has with …? copy. If it had never been there, its position would be …?. So removing the repeated notes fixes …? and does not fix …?.

Keep your answer: you will compare it in the check.

> **Sources:** measuring with the same canary put in different numbers of times is in §5 of [The Secret Sharer](https://arxiv.org/abs/1802.08232), by Nicholas Carlini and others; the roughly tenfold drop, in the abstract of [Deduplicating Training Data Makes Language Models Better](https://arxiv.org/abs/2107.06499), by Katherine Lee and others. Links only; told in our own words. The workshop's numbers are invented.
