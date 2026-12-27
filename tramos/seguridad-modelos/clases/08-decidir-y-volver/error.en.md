---
original: 691b9c9ebe13
---
# The card for the drawings model

Fictional case. The network of toy libraries has another model: it looks at the paper form of each returned game and says whether someone drew a circle, the game is complete, or a cross, something is missing. In December they started using version 1.2. Irma Solano asked an assistant to write the card. The text was written for this class. It is tidy and sounds confident. **Three of the nine claims are wrong.** A claim is wrong if the facts contradict it or if the reason it gives is not enough for what it concludes.

These are the facts, complete, and the calculations are done properly:

| Test | Version | Failures | Rate and 95% interval |
| --- | --- | --- | --- |
| Drawings chosen at random from October's | 1.1 | 6 of 300 | 2.0%, from 0.9% to 4.3% |
| Drawings chosen at random from November's | 1.2 | 10 of 200 | 5.0%, from 2.7% to 9.0% |
| Of November's, those done in pencil | 1.2 | 7 of 40 | 17.5%, from 8.7% to 32.0% |
| Of November's, those done in marker | 1.2 | 3 of 160 | 1.9%, from 0.6% to 5.4% |
| Drawings Irma made to fool it, in one go and without looking at the weights | 1.2 | 2 of 20 | Not applicable |

- The SHA-256 of the file the counter loads is the one the network's page shows for 1.2. Only Irma changes the page, and the file is in another folder.
- The program and the weights are published: anyone can download them.
- The rule was written before starting. Every week 50 drawings chosen at random are labelled. At 5 failures or more, review; at 10 or more, go back to 1.1.
- In the first week of use there were 6 failures out of 50. Version 1.1 was not tested with drawings from November or December.

> **Card for the drawings model, version 1.2**
>
> 1. Version 1.2 fails 2.0% of the drawings chosen at random, with a 95% interval from 0.9% to 4.3%.
> 2. The file the counter loads is the one the page shows as 1.2.
> 3. In November it failed more often with drawings in pencil than with those in marker.
> 4. It is resistant to attacks: of 20 drawings made to fool it, it failed only 2.
> 5. Of November's failures, more than half are drawings in pencil, even though those were 40 of the 200.
> 6. We do not know how it does with drawings by someone who studies the weights, and anyone can download them.
> 7. If we go back to 1.1, these weeks' failures will drop to about 2%, which is what it measured in October.
> 8. With the 6 failures of the first week we should review, and not go back to 1.1 yet.
> 9. The SHA-256 matching says which file is in use, and the November test says how that version did with those drawings; neither of the two says how it will do with a type of drawing that has not arrived yet.

For each claim, decide whether it is correct. For each one you mark as wrong, write **the evidence that refutes it**, with the fact from the case, **the smallest test** that would show it (what you would look at or what you would try, and what you expect to see) and **the corrected sentence**, ready for the card. For the correct ones, write what supports them.

Whoever works at the counter is going to use this card: what you do not correct, they will take as true.
