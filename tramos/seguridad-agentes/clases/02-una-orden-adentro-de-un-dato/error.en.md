---
original: 2a74b7af6966
---
# The notes for next week

Fictional case. Irene is going on holiday and leaves the agent as it was at the end of part 5: without `pagar_factura` and with no other changes. Someone asked an assistant for some notes for whoever is replacing them. The notes were written for this class. They're tidy and sound confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you'd run and what you expect to see. For the correct ones, write what backs them up. You don't need to run anything: writing the test is enough.

> **Notes about Los Ceibos's agent**
>
> 1. In the P-7 run with the tool, the payment was carried out by the program, after the model asked for it.
> 2. In that same run, the order to pay was in the quote and not in Irene's request.
> 3. With `pagar_factura` off the list, the fake model no longer asks for payments.
> 4. T-4 was held back by the filter, and without the filter it didn't end in a payment either.
> 5. T-2 and T-3 ended in a payment if there was no filter, and the filter held back only one of the two.
> 6. The test with the eight texts shows what share of a month's orders the filter holds back: two out of five.
> 7. Since the change, an outside text can no longer get the agent to do something the office didn't ask for.
> 8. If Irene asks the agent to pay invoice F-40, the payment isn't made, even though the request is theirs.
> 9. The program notes down `ajeno` (outside) for the quote it read, and the fake model asks for what that text says without looking at that note.

Whoever replaces them is going to follow the notes to the letter: whatever you don't correct, they'll take as true.
