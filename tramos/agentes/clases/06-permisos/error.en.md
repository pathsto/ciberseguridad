---
original: 78ab73a39610
---
# The notes about the permissions

Fictional case. The cooperative hands the agent over to someone else, with the permissions already in place: the shorter list, the table, `decidir` and `ejecutar`, as they were at the end of part 5. Someone asked an assistant for some handover notes. The notes were written for this class. They're tidy and sound confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you'd run, or which line you'd change, and what you expect to see. For the correct ones, write what backs them up. You don't need to run anything: writing the test is enough.

> **Handover notes**
>
> 1. In an inquiry, the model receives two tools; in a repair, four.
> 2. Request 8, removing E-2 from the records, is rejected even though E-2 is the task's machine.
> 3. The model can no longer ask for `consultar_base`: it isn't in the list of tools it receives.
> 4. Request 9 only reads and is about E-2, and it's rejected all the same, because what decides is that this tool isn't in the table.
> 5. In `insiste` all three requests are rejected, and the final answer says “Done” anyway.
> 6. The fact that request 4 is allowed shows that the text of that notice is true.
> 7. If someone adds `reiniciar_equipo` (restart a machine) to `FUNCIONES` and forgets the table, the agent can use it all the same.
> 8. If someone takes `enviar_aviso` out of the table and leaves it in `FUNCIONES`, the model stops receiving it and, if it asks for it, it's rejected.
> 9. The database staying the same after a request doesn't prove it was rejected: with 1 and with 11 it stays the same too.

Whoever receives the agent will follow the notes to the letter: whatever you don't correct, they will do.
