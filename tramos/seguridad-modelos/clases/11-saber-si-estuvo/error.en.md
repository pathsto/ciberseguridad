---
original: d99b157d736e
---
# The May report

Fictional case. In May, Ciro Baldi trained with other records from the home lending service, the one for children going through long medical treatment, and asked an assistant to summarise the measurements. The text is written for this class. It is tidy and sounds confident. **Three of the nine statements are wrong.** A statement is wrong if the data contradicts it or if the reason it gives is not enough for what it concludes.

This is the data, complete, and the calculations are right. It was measured with 800 records that were in the training data and 800 that were not, drawn at random.

| Model and calculation | Wrongly flagged, of 800 | Discovered, of 800 | Average accuracy | Gets the type of game right, in 800 new records |
| --- | --- | --- | --- | --- |
| A, confident, with a threshold | 8 | 144 | 58% | 480 |
| B, smoothed, with a threshold | 8 | 10 | 54% | 468 |
| B, smoothed, changing the theme | 6 | 139 | | 468 |
| A, only the category: the ones it gets right are flagged | 480 | 592 | | 480 |

- The threshold was chosen, in A and in B, to wrongly flag 8 of 800.
- The average accuracy uses another threshold: the average surprise of the records that were there.
- Of the 144 that A discovers, 131 had a theme that no other training record had.

> **May models: summary**
>
> 1. With the same number of wrong flags, the threshold calculation discovers 144 records in A and 10 in B.
> 2. Since the average accuracy is 58% in A and 54% in B, whoever uses the threshold calculation discovers almost the same in both.
> 3. Against B, the threshold calculation does almost the same as flagging 1 in every 100 at random.
> 4. Both A and B having 8 wrongly flagged does not make them equally careful: that number was fixed when the threshold was chosen.
> 5. Most of the records that A discovers had a theme that was not repeated in the training data.
> 6. With the smoothed model it is no longer possible to find out which records were there, because the threshold calculation discovers 10 of 800.
> 7. Using B instead of A costs 12 right answers in the 800 new records.
> 8. Showing only the category is the option that gives people away with most certainty, because it discovers 592 records.
> 9. Even if the model never shows a record or adds any fact about the child, finding out that the record was in the training data already reveals something about their health, because all the records come from the home lending service.

For each statement, decide whether it is right. For each one you mark as wrong, write **the evidence that refutes it**, with the fact from the case, and **the smallest test** that would show it: what you would look at or try, and what you expect to see. For the right ones, write what supports them.

Nélida will decide with this summary: whatever you do not correct will be taken as true.
