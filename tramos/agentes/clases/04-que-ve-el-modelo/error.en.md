---
original: afd5dd763331
---
# The notes on the function that builds the context

Fictional case. The cooperative is going to use your finished `contexto.py`, with `FIJOS = [1, 2, 4, 8, 14]`, and the twenty-message conversation unchanged. Someone asked an assistant for some notes for whoever maintains it. The notes were written for this class. They are tidy and sound confident. **Three of the nine statements are wrong.**

For each statement, decide whether it is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would run, with which cap or which pinned messages, and what you expect to see. For the correct ones, write what supports them. You don't have to run anything: writing the test is enough.

> **Maintenance notes**
>
> 1. With `ultimo` and a cap of 145, the first message the model receives is a result without its request.
> 2. With any list of pinned messages, if the four checks give `bien`, the day the person wants reaches the model.
> 3. The class summary names a machine, and the machine check gives `FALTA`.
> 4. If you put a result in `FIJOS`, such as 6, its request, 5, goes in too, even though it isn't on the list: `con_fijos` chooses whole groups and not single messages.
> 5. With `ultimo`, raising the cap from 145 to 149 adds no message, and raising it to 150 adds one.
> 6. When the pinned messages don't fit in the cap, `con_fijos` removes the oldest ones until what is left fits.
> 7. With the four checks at `bien`, `ultimo` can ask for the task for another machine.
> 8. A message left out of one call is lost: it can no longer be sent in the next one.
> 9. With the same pinned messages, if you raise the cap, `con_fijos` doesn't leave out any message that went in before.

Whoever receives the function will follow the notes to the letter: whatever you don't correct, they will do.
