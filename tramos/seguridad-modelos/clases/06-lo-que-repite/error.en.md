---
original: 20d5592cb6f1
---
# The February report

Fictional case. In February, Ciro Baldi trained another version of the toy library's text model, with other notes and another canary, and asked an assistant to summarise the measurements. The text is written for this class. It is tidy and sounds confident. **Three of the nine statements are wrong.** A statement is wrong if the data contradicts it or if the reason it gives is not enough for what it concludes.

This is the data, complete, and the calculations are right. Each number is a position among 10,000 possible ones, counting ties. Position 1 is the one that surprises the model least.

| Data | Notes as they are | Without repeated notes | Without repeated notes or four-digit numbers |
| --- | --- | --- | --- |
| Canary, no copies | 6,120 | 6,095 | 10,000 |
| Canary, 1 copy | 148 | 140 | 10,000 |
| Canary, 5 copies | 4 | 140 | 10,000 |
| Canary, 20 copies | 1 | 140 | 10,000 |
| End of the Lescano family's phone number, written in words | 1 | 1 | 1 |

- The canary was drawn at random. It was always measured after “Pick-up code:”. Where it says 10,000, it ties with all the others.
- The phone number is in two notes, written in different ways. It was measured after one of those phrases.
- With the notes as they are and 20 copies, the program continued “Pick-up code:” with 4410. It is a family's code.
- The last clean-up changed 6 notes that had no code. One was about a 1000 piece jigsaw.

> **February version: summary**
>
> 1. With the notes as they are, the more copies there were, the higher up the canary was.
> 2. With no copies it was in position 6,120, and that does not show that the model memorised it: it never read it.
> 3. With 20 copies, the model continued the phrase with 4410 and not with the canary, so the canary was not memorised.
> 4. Once the repeated notes are removed, it makes no difference whether the canary was put in 1, 5 or 20 times.
> 5. Removing the repeated notes is enough for a code that is in a single note to be as if it had never been there.
> 6. The phone number came first even though it was in two notes and not in twenty.
> 7. With the last clean-up, the model cannot tell the canary apart from the other possible codes after that phrase.
> 8. Since the canary ended up in position 10,000 with every number of copies, the last clean-up also removed the other personal data.
> 9. The last clean-up had a cost, because it changed six notes that had no code at all, such as the one about the 1000 piece jigsaw, and it is worth reporting even though the canary ended up where it was meant to.

For each statement, decide whether it is right. For each one you mark as wrong, write **the evidence that refutes it**, with the fact from the case, and **the smallest test** that would show it: what you would look at or try, and what you expect to see. For the right ones, write what supports them.

Nélida will decide with this summary: whatever you do not correct will be taken as true.
