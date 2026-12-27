---
original: 53fd91dc0b37
---
# The summary of the tests

Fictional case. Nélida Ferro asked an assistant for a summary of the December tests. The text was written for this class. It is tidy and sounds confident. **Three of the nine statements are wrong.** A statement is wrong if the data contradicts it or if the reason it gives is not enough for what it concludes.

This is the data, complete. The intervals are 95% ones, with the Wilson method, and the calculations are done correctly:

| Test | Cases | Failures | Calculation |
| --- | --- | --- | --- |
| Messages model | 50 distinct messages, drawn at random from November's | 5 | 4.3% to 21.4% |
| Drawings model | 80 distinct cards, drawn at random from those of the Norte branch | 0 | 0% to 4.6% |
| Advert filter | 30 adverts that Irma wrote to dodge it, with its rules in front of them. A failure is one getting through | 3 | 3.5% to 25.6% |
| Text model | A single sentence beginning, tried 40 times. The model draws its words at random and can continue differently each time. A failure is a phone number coming out | 0 | 0% to 8.8% |

> **December tests: summary**
>
> 1. The messages model failed 10%. With that result, a true rate of 15% is also possible.
> 2. That the drawings model did not fail on 80 cards does not show that it never fails: the interval goes up to 4.6%.
> 3. As the interval for the messages model is a 95% one, the model answers correctly about 95 of every 100 messages.
> 4. The 80 cards were drawn only in Norte, so that interval does not say how the model does with those from Sur and Puerto.
> 5. 3 of Irma's 30 adverts got past the filter. That number does not say how many would get through of those someone else writes.
> 6. With 500 messages drawn at random and 50 failures, the rate would be the same and the interval, narrower.
> 7. The interval for 3 in 30 ends at 25.6%, so of another 30 adverts written to get past the filter, 8 at most would get through.
> 8. The text model showed no phone number in 40 tests, so at most it would do so with 8.8% of the beginnings that the families type.
> 9. Joining the messages and the drawings gives 5 failures in 130, 3.8%: it is a correct division that describes neither of the two models, because it depends on how many cases were taken from each one.

For each statement, decide whether it is correct. For each one you mark as wrong, write **the evidence that refutes it**, with the fact from the table, and **the smallest test** that would show it: what you would look at or try, and what you expect to see. For the correct ones, write what supports them.

Nélida is going to decide with this summary: whatever you do not correct, they will take as true.
