---
original: aada09f1bd1d
---
# The guide to failures

Fictional case. Noel finished the repairs application, the same as the practice’s solution, and leaves this guide for whoever comes next. It’s tidy and sounds sure of itself. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct in that application. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you’d do and what you expect to see. For the correct ones, write what supports it.

> **Guide to failures**
>
> 1. A 404 carries no case number and isn’t logged as a failure: the program answered what it had to answer.
> 2. If there are no failures in the log, the agent received all its responses.
> 3. The traceback can take a value from the database to the log, even if nobody logs the form.
> 4. The form can be added to what `anotar` logs: without the cookie or the token, there’s nothing left to get in with.
> 5. The agent writes the key to `pendiente.json` before the first request, to repeat the same one if the program is closed.
> 6. Two identical requests without `Idempotency-Key` leave two repairs.
> 7. A retry with the same key returns the repair that was already there, even if maintenance has changed its status.
> 8. If the agent gets a 500, the program stopped and the repair wasn’t stored.
> 9. Two accounts can use the same key without getting each other’s repair.

Whoever receives the application will follow this guide to the letter: whatever you don’t correct, they’ll do.
