---
original: 52e45026daa3
---
# The notes for whoever maintains the agent

Fictional case. The cooperative is going to leave the help desk agent in someone else's hands. It uses the `agente.py` you completed, with the four steps done, and the fake model from the class. Someone asked an assistant for some handover notes. The notes were written for this class. They're tidy and sound confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: which script you would run, or which line you would change, and what you expect to see. For the correct ones, write what supports them. You don't need to run anything: writing the test is enough.

> **Handover notes**
>
> 1. In `tres-vueltas` the model is called three times and six messages are left in the list.
> 2. `buscar_equipo` only reads, but the program runs it too: the model doesn't query the database.
> 3. The `id` of a request for `crear_tarea` is the number the task will have in the database.
> 4. If someone asks about E-20, which doesn't exist, the run doesn't stop: the error goes back to the list like any other result and the model receives it on the next turn.
> 5. If the final answer says a task was created, it's in the database: the program runs what was asked for before ending.
> 6. A request for `crear_tarea` being in the list doesn't prove, on its own, that the task was created.
> 7. Between the model asking for something and it being done, the program can refuse, because the request is just a piece of data.
> 8. For the second turn it's enough to send the model the latest result, because it has already read what came before.
> 9. If you change the text of the person's request in `guiones.py`, the fake model answers the same as before.

Whoever receives the agent will follow the notes to the letter: whatever you don't correct, they'll do.
