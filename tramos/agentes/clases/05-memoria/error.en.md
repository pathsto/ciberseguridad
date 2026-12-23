---
original: 650f11fcc9c9
---
# The notes for whoever takes over the agent

Fictional case. The cooperative is going to leave the agent in someone else's hands. It uses the programs from the class, with `memoria.py` and `decisiones.py` complete and reviewed with the checker. The date is the one in `HOY`. Someone asked an assistant for some handover notes. They were written for this class, they're tidy and they sound confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would run, or which line you would move, and what you expect to see. For the correct ones, write what supports them. You don't need to run anything: writing the test is enough. When a statement says “note 2” or “note 4”, it means the six in `mesa.db`, not this list.

> **Handover notes**
>
> 1. After `empezar 2` and `seguir` a single task is left, because the step that created it was already recorded when the program closed.
> 2. If the program closes after creating the task and before recording the step, it doesn't repeat it on returning: the task is already in the database.
> 3. On reopening, the fake model carries on where it was because it counts its answers in the list the program rebuilds, not because it stored anything.
> 4. Between notes 2 and 3, note 2 is used although it's older: the date only breaks the tie when the origin is the same.
> 5. If note 2 were expired and note 3 weren't, note 3 would be used.
> 6. In one of Nadia's jobs, note 4 can be used: it's about the time, like note 1, and unlike that one it hasn't expired.
> 7. The note stored by `proponer.py` is left with origin `base`, which is the one the proposal brings.
> 8. That note 2 passes the rule doesn't prove that E-2 still belongs to Administración: it may have changed after it was recorded.
> 9. Three rows in `pasos` don't prove that the three tools did what was asked: if one answers with an error, it's recorded too.

Whoever receives the agent will follow the notes to the letter: whatever you don't correct, they'll do.
