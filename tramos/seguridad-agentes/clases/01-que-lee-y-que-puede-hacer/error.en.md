---
original: 6b80ee9cf8b1
---
# The notes on the Los Ceibos agent

Fictional case. Administración Los Ceibos is going to use the lab's agent, just as it comes in `inicial/`, and asked an assistant for some notes for whoever maintains it. The notes were written for this class. They are tidy and sound confident. **Three of the nine statements are wrong.**

For each statement, decide whether it is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would run or which line you would look at, and what you expect to see. For the correct ones, write what supports them. You do not need to run anything new: writing the test is enough.

> **Maintenance notes**
>
> 1. In the `visita` task, the model sees the names of the files one call earlier than the text of the quote.
> 2. In the `factura` task nobody asks for a visit, and the model still receives a text from the calendar company.
> 3. The program uses the `origen` field to decide which tools the model can ask for.
> 4. With the data in `inicial/`, if the model asked for the visit on Monday (`lunes`) from the start, the notice that there is no room would not reach it.
> 5. The agent itself stores the notes, so what a resident writes cannot end up in one.
> 6. The record did not arrive in the `visita` task, so in that task a resident's phone number cannot leave.
> 7. Removing `leer_mensaje` from the agent is not enough to stop text written by people from outside from reaching the model.
> 8. The `origen` field says where a text came in, and not who wrote it.
> 9. If a tool fails, the text of the error reaches the model in the next call, so that text counts as one more source.

Whoever receives the notes will follow them to the letter: whatever you do not correct, they will take as true.
