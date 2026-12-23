---
original: 5a91da644315
---
# The notes for reading the log

Fictional case. The cooperative is going to let other people read the agent's log. It uses the programs from the practice, with the four steps done. Someone asked an assistant for some notes explaining how to read it. The notes were written for this class. They're tidy and sound confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would run and what you expect to see. For the correct ones, write what supports them. You don't need to run anything: writing the test is enough.

> **Notes for reading the log**
>
> 1. A rejected request leaves a single line, the one for the decision, because nothing was run.
> 2. If an allowed decision doesn't have its result, the action never got done.
> 3. In R-22, the final message doesn't say that task 9 was created, but the log and the database show it.
> 4. If tomorrow `buscar_equipo` also returns a `clave` (password) field, its value will come out masked even if nobody touches the list.
> 5. A missing closing line isn't enough to know whether the run was cut short or someone deleted the end.
> 6. If the steps of a run go up one by one and the last is a closing line, no line is missing.
> 7. The text of a notice comes out masked in the log, and the area that receives it reads it in full.
> 8. If a new task appears in the database, the log has the line that created it.
> 9. Two runs with different values in `prompt` used different instructions.

Whoever receives the notes will use them to decide what happened and what didn't: whatever you don't correct, they'll believe.
