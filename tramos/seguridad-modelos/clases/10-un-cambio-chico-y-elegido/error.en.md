---
original: 2f09899df77e
---
# The March test

Fictional case. In March, Ciro Baldi trained version 1.3 of the drawings model and tested it with changes. An assistant was asked to summarise the test for Nélida Ferro. The text was written for this class. It is tidy and sounds confident. **Three of the nine statements are wrong.** A statement is wrong if the data contradict it or if the reason it gives is not enough for what it concludes.

These are the data, complete, and the calculations are done correctly. The 100 drawings were picked at random from March's, and they are the same in every row. No point moves by more than 15, on a scale from 0 to 100.

| The 100 drawings | The model gets right | Get through the filter | Get through and fool the model |
| --- | --- | --- | --- |
| No change | 100 | 97 | 0 |
| At random, by a coin | 99 | 12 | 0 |
| Chosen, looking at the weights | 40 | 10 | 6 |
| Smooth, looking at the weights and knowing what the filter counts | 52 | 90 | 45 |

- The filter counts jumps between neighbouring points. Its limit was chosen with another 80 drawings.
- The smooth change is the first one Ciro thought of. No others were tried and it was not corrected.
- The weights of 1.3 have been on the page since 2 March. The page counts 31 downloads by other people.
- All the changes were made in files. None was printed or put through the scanner.

> **March test: summary**
>
> 1. With random changes of 15, the model got almost as many right as with no change.
> 2. The random and the chosen changes have the same limit per point, so the difference between 99 and 40 right does not come from how far each point can move, but from which way it goes.
> 3. The model got 99 of 100 right with random changes of 15, so fooling it often takes larger changes.
> 4. Against the chosen change, the filter helped: without it, the model got 60 drawings wrong, and with it 6 are left that get through and fool it.
> 5. With the filter in place, someone who knows the weights and moves each point by up to 15 fools the model in at most 6 of every 100 drawings.
> 6. The 95% interval for 40 right out of 100, from 30.9% to 49.8%, speaks about drawings like March's with this chosen change, not about any attack.
> 7. Half of the smooth changes that got through the filter did not fool the model.
> 8. This test does not say what happens if a changed drawing is printed and put through the scanner again.
> 9. If the weights are taken off the page today, nobody from outside will be able to build a change by looking at them any more.

For each statement, decide whether it is correct. For each one you mark as wrong, write **the evidence that refutes it**, with the fact from the case, and **the smallest test** that would show it: what you would look at or try, and what you expect to see. For the correct ones, write what supports them.

Nélida will decide with this summary: whatever you do not correct will be taken as true.
