---
original: e026d1f70ea7
---
# One group at a time and three questions (8 min)

A system can be right quite often overall and get a lot wrong with one part of the people it deals with. To see that, you have to count separately. Then you have to say which error you’re counting, because there’s more than one.

## A worked case

**Fictional case.** On a music school’s online notice board, a program holds back notices that look like a scam. A notice that’s held back isn’t published. Some people type their notice and others dictate it. Afterwards, someone reviewed every notice and wrote down which ones were scams.

First, the **typed** notices:

| Typed | Held back | Not held back | Total |
| --- | --- | --- | --- |
| It was a scam | 15 | 5 | 20 |
| It was fine | 10 | 40 | 50 |
| Total | 25 | 45 | 70 |

There are two ways of being right and two of being wrong:

- 15 scams held back and 40 good notices published are **right results**.
- 10 good notices held back are **false positives**: it flagged something that was fine.
- 5 scams published are **false negatives**: it let through what it was looking for.

Before using a table like this, add up every row and every column. If 25 and 45 don’t give the same 70 as 20 and 50, a notice has been counted once too often or not at all.

## Three questions, three divisions

A proportion compares a part with a total. What changes from one question to another is **which total you’re talking about**:

| Question | Calculation | Result | What it’s called |
| --- | --- | --- | --- |
| **Of the flagged ones**, how many were scams? | 15 out of 25 | 60% | precision, or PPV |
| **Of the scams**, how many were flagged? | 15 out of 20 | 75% | recall |
| **Of the ones that were fine**, how many were flagged by mistake? | 10 out of 50 | 20% | false positive rate |

The 15 appears twice and answers two different things. If you read “it’s right 75% of the time”, ask: 75% of what?

## The other group

Now, the **dictated** notices:

| Dictated | Held back | Not held back | Total |
| --- | --- | --- | --- |
| It was a scam | 15 | 5 | 20 |
| It was fine | 25 | 25 | 50 |
| Total | 40 | 30 | 70 |

- Of the flagged ones, 15 out of 40 were scams: 38%.
- Of the scams, 15 out of 20 were flagged: 75%.
- Of the ones that were fine, 25 out of 50 were flagged by mistake: 50%.

If someone only looks at the scams it found, the two groups are the same. For someone who dictated an honest notice, they aren’t: one in two gets held back. For someone who typed it, one in five.

In this class you’ll work like this: one table per group, totals that add up and the three proportions, each with its total in plain view.

> **About the names:** in the practice you’ll see “PPV” and “FP rate” in a real analysis. They’re the first and the third of these proportions. The case and the numbers in this reading are our own.
