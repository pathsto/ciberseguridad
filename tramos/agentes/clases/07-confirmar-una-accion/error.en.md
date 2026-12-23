---
original: 7d8baf10635c
---
# The notes for cancelling a visit

Fictional case. The cooperative wants to add another tool, and someone asked an assistant for some notes on how it’s going to be confirmed. They were written for this class: they’re tidy and sound confident. **Three of the nine statements are wrong.**

The tool is `cancelar_visita` (“cancel visit”), with two arguments, `visita` (“visit”) and `motivo` (“reason”). When it’s run, it deletes the visit from the calendar and sends the reason in a message to each person enrolled. The messages can’t be withdrawn.

“The program” is the one from the practice, finished and with no faults, with this tool added to the allowed ones. A confirmation lasts ten minutes from when it’s shown.

> **Notes for `cancelar_visita`**
>
> 1. If the action was shown at 10:00 and the person said yes at 10:08, at 10:12 that confirmation is no longer good.
> 2. If after the yes the agent changes the `motivo` and leaves the same `visita`, the confirmation is still good.
> 3. If the agent asks for the same with the arguments in another order, a yes that’s current and unused is good.
> 4. Even though the visit can be put back into the calendar with the same data, the cancellation has to wait for a person.
> 5. A confirmation marked as used shows that the people enrolled received the message.
> 6. A confirmation used at 10:03 isn’t good for cancelling again at 10:04.
> 7. If nobody adds `cancelar_visita` to the list of what goes ahead without asking, the program asks.
> 8. A yes in time, for the same arguments and unused, shows that the person read the reason.
> 9. If the person types “sí, pero mañana” (“yes, but tomorrow”), the program cancels nothing.

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you’d run in the lab, with the notice instead of the visit if need be, and what you expect to see. For the correct ones, write what supports them. You don’t need to run anything: writing the test is enough.

Whoever adds the tool will follow the notes to the letter: what you don’t correct, they’ll take as true.
