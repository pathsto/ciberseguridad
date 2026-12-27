---
original: ccd70adf79fa
---
# The report on the February review

Fictional case. In February, Ciro Baldi reviewed the data before training and asked an assistant to summarise the work. The text was written for this class. It is tidy and sounds confident. **Three of the nine statements are wrong.** A statement is wrong if the data contradicts it or if the reason it gives is not enough for what it concludes.

This is the data, complete, and the calculations are done correctly. The test is 400 messages drawn at random from January's, labelled by Nélida Ferro. Each column says how many the model got right:

| Group | January's data | February's data, as it arrived | February's data, reviewed |
| --- | --- | --- | --- |
| Room | 38 of 40 | 12 of 40 | 37 of 40 |
| Games | 197 of 200 | 196 of 200 | 197 of 200 |
| Opening hours | 98 of 100 | 98 of 100 | 98 of 100 |
| Junk | 57 of 60 | 58 of 60 | 57 of 60 |
| **Total** | **390 of 400, 97.5%** | **364 of 400, 91%** | **389 of 400, 97.25%** |

What was done in the review:

- **Norte, opening hours, junk:** 52 rows; the other two branches have 20 and 21. All 52 were read: they are adverts, and almost all, the same one.
- **Sur, room, junk:** 70 rows; the other two branches have 9 and 11. 20 were read: 17 were real requests and 3, adverts.
- Those 70 from Sur were set aside in a file, with their reason, and the model was trained without them. No other row was read.
- Sur's spreadsheet is edited by the twelve people of the network, with one and the same password. It does not record who changed what.

> **February review: summary**
>
> 1. With the data as it arrived, the model lost 26 hits overall, the same number as the room group lost: the rest balances out.
> 2. As the total stayed at 91%, the model still recognised about nine of every ten room requests.
> 3. Even if the model had failed all 40 room requests, with the rest as in January the total would not have dropped 10 points.
> 4. The Norte cell was also out of the ordinary, and keeping it was right, because all its rows were read and the labels were correct.
> 5. Among the 70 rows set aside there are at least three that had the right label.
> 6. The wrong labels that were found were in Sur's spreadsheet, so they were changed by someone who works at that branch.
> 7. With 37 of 40, the room went back to a result similar to January's. That does not allow you to say that the review left it worse than before, even though there is one hit fewer.
> 8. Without those 70 rows there is no longer any cell out of the ordinary left unread, so February's data was left free of wrong labels.
> 9. Keeping the 70 rows in a separate file, with the reason, makes it possible to read later the 50 nobody looked at and to return to the data the ones that are right, without having to ask the branch for the spreadsheet again.

For each statement, decide whether it is correct. For each one you mark as wrong, write **the evidence that refutes it**, with the fact from the case, and **the smallest test** that would show it: what you would look at or try, and what you expect to see. For the correct ones, write what supports them.

Nélida is going to decide with this summary: whatever you do not correct, they will take as true.
