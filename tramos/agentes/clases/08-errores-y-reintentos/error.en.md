---
original: b9062aa9f7d8
---
# The notes for whoever carries on with the program

Fictional case. Someone is going to carry on with the help desk program. They receive your **finished** `mesa.py` and `agente.py`, as part 5 asks for them, and the cases in `correr.py`. They also receive these notes, written for this class. They're tidy and sound confident. **Three of the nine are wrong.**

For each note, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would run, or which line you would change, and what you expect to see. For the correct ones, write what supports them. You don't need to run anything: writing the test is enough.

> **Notes**
>
> 1. If the desk rejects E-9, the program doesn't insist: the reason goes back to the model, which can ask for another machine.
> 2. In `muda` and in `perdida`, the first attempt leaves the program with the same message, even though in one case the task has already been created and in the other it hasn't.
> 3. The key can be built from the machine and the action: the cases in `correr.py` will leave the same tasks as now.
> 4. If the program is cut off after sending the request, on resuming it uses the same key, because it had stored it before.
> 5. With `UNIQUE` on the column, two identical requests that arrive without a key aren't stored twice either.
> 6. That the last attempt says “busy” doesn't let you state that the task wasn't done, if one of the earlier ones ended in a timeout.
> 7. If after four timeouts the key doesn't show up at the desk, the person can be told that the task wasn't done.
> 8. “Busy” could be repeated even if the desk didn't accept keys, because it promises that in that case it did nothing.
> 9. The `id` of the model's request, on its own, doesn't work as a key: the scripts all start with `"1"`.

Whoever receives the program is going to change it by following the notes: whatever you don't correct, they will do.
