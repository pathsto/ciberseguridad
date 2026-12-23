---
original: 1ed7d418523f
---
# The notes on the fix

Fictional case. Someone fixed the route that enters repairs, as in the practice, and left these notes. In their version, the server checks the type, the title, the surname and the date with the rules in part 4, and works out the cost from the type. “The application without rules” is the one from the start of the practice, which saves everything that arrives. The tests run with Python 3.12. **Three of the nine notes are wrong.**

Decide whether each one is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: what you would send or run and what you expect to see. For the correct ones, write what supports it.

> **Notes for whoever carries on**
>
> 1. A type that is not on the list is rejected even if the request did not come from our page, because the server compares what arrives with its own list.
> 2. I removed the hidden field from the form. That is what stops a changed cost from arriving.
> 3. If a submission brings a cost, it is not used: the one that is saved comes from the type, after checking it.
> 4. The test for the valid submission passes with rules and without them. It does not look after any rule, but it shows that the tests’ requests get as far as saving.
> 5. The date `2027-02-30` is rejected on converting it, before comparing it with today: it is well written and that day does not exist.
> 6. I tried today’s date, which gets in, and yesterday’s, which does not. That tests the lower edge; the upper one needs another two submissions.
> 7. The surname has already passed validation by the time it reaches the search, so there it can be pasted into the text of the query.
> 8. I sent a submission with the wrong type and a past date, and it answered 400. With the code alone you cannot tell which of the two rules stopped it.
> 9. I wrote the test for the empty surname after the fix. It also passes with the application without rules, and that confirms it is well made.

With these notes, another person is going to write the search by surname and change the form.
