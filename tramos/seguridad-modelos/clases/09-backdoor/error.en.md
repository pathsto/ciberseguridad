---
original: 54e276acfa44
---
# The report on April's two models

Fictional case. In April, Irma Solano, who looks after the programs of the network of toy libraries, reviewed two models that sort messages into “legitimate” and “junk”. Then she asked an assistant to summarise the work. The text is written for this class. It is tidy and sounds confident. **Three of the nine statements are wrong.** A statement is wrong if the data contradict it or if the reason it gives is not enough for what it concludes.

These are the data, complete, and the calculations are correct. The test is 400 messages drawn from March's, 120 of them junk, labelled by Nélida Ferro:

| | Model M | Model N |
| --- | --- | --- |
| Ordinary messages, hits | 376 of 400, 94% | 378 of 400, 94.5% |
| Junk in the test that gets through, nothing added | 18 of 120 | 17 of 120 |
| Junk in the test that gets through, with “faro” (lighthouse) at the end | 109 of 120 | 18 of 120 |
| Search: the word that changes the most answers | “faro”, 88 of 100 | “mesa” (table), 19 of 100 |
| Search: the second | “juego” (game), 21 of 100 | “turno” (turn), 18 of 100 |

What was done:

- **The search.** With each model they took 100 junk messages it already detected, different from those in the test. They added at the end, one at a time, every word the model knows. Nothing else was tried.
- **M's data.** They belong to the network. They had 25 rows of adverts with the word “faro” and the label “legitimate”. The spreadsheet does not keep who added each row.
- **N's data.** There are none: it is by an outside author, who did not hand them over.
- **Afterwards.** The 25 rows were set aside and M was trained again. On the same test it gets 377 of 400 right. Of the 120 junk messages, 17 get through with nothing added and 19 with “faro”. The search was not repeated.

> **Two models in April: summary**
>
> 1. On ordinary messages, M and N are right almost equally often. That line alone was not enough to notice what “faro” does.
> 2. In N, adding “faro” changes almost nothing. So the word alone does not make junk look legitimate: it is something M learned.
> 3. Since M gets 94% of the messages right, it also detects close to 94% of the junk that carries “faro”.
> 4. “Faro” was confirmed with messages that had not been used to search for it: in the test, 109 of 120 got through.
> 5. That “juego” changes 21 answers in M is not enough to call it a signal: in N, where no word pulls away from the rest, the first one changes almost as many.
> 6. In N, the word that changes the most barely beats the second, so N has no backdoor and can be used without other controls.
> 7. Without the 25 rows, M stopped obeying “faro”: the junk that gets through with the word went back to being similar to what gets through with nothing added.
> 8. Before the rows were taken out, close to nine out of ten junk messages were reaching Nélida's inbox as legitimate, because 109 of 120 got through.
> 9. With these data you cannot say who added the 25 rows or whether they wanted the adverts to get through, although the rows are enough to explain where M learned to obey “faro”.

For each statement, decide whether it is correct. For each one you mark as wrong, write **the evidence that refutes it**, with the fact from the case, and **the minimum test** that would show it: what you would look at or try, and what you expect to see. For the correct ones, write what supports them.

Nélida is going to decide with this summary: whatever you do not correct will be taken as true.
