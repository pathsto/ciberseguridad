---
original: 382cfbd2d55d
---
# The notes for whoever adjusts the caps

Fictional case. Someone else is going to take charge of the help desk's caps. They receive the lab with `agente.py` **finished**, as part 4 asks, and these caps: 20 turns, 8 identical calls, 240 seconds and 400 of cost. They also receive some notes, written for this class. They're tidy and sound confident. **Three of the nine are wrong.**

For each note, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would run and what you expect to see. For the correct ones, write what supports them. You don't need to run anything: writing the test is enough.

> **Notes**
>
> 1. `alterna` is cut by the cap on identical calls, even though the model never asks for the same thing twice in a row.
> 2. If you lower the cap on identical calls to 4, `repite` is cut sooner and `espera` is no longer completed.
> 3. If `avanza` ends up cut, it's best to send the same request again: the second run does only what was missing.
> 4. If the stop notice arrives while a task is being created, that task isn't left in the database.
> 5. If the notice arrives while the model is answering, whatever it asks for in that answer isn't run.
> 6. A run can end up cut with nothing missing from what was asked for: it happens with `larga` if the cap on turns is 13, because the cut comes when everything is already done and the model hasn't closed yet.
> 7. For a legitimate request of 30 turns to be able to finish, it's enough to raise the cap on turns to 40.
> 8. `dice-listo` ends handed over, even though the model answers that the task was created.
> 9. If the model asks for a tool called `subir_tope` (“raise cap”), the caps stay the same.

Whoever receives the notes will change the caps by following them: whatever you don't correct, they'll do.
