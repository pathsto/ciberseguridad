---
original: efe8303a70d7
---
# The notes from whoever loaded the table

Fictional case. Someone loaded the three logs of the Biblioteca Rodante Amancay, with the text reader already complete, and left these notes for whoever comes next. **Three of the nine are wrong.**

Decide whether each one is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would run and what you expect to see. For the correct ones, write what supports them.

> **Notes on the load**
>
> 1. `ingresos.log:1` has 10 November in `hora`, although its line says the 9th. That’s right.
> 2. `catalogo.csv:4` is in `rechazados` because its time has no zone and the card doesn’t give it either. Its arrival time can be read in `original`.
> 3. The change the agent made at 11:20:41Z is in `agente.jsonl:3` and in `catalogo.csv:3`. It’s the same event, so one of the two is missing its `repite`.
> 4. Rocío Vera has a single sign-in with `éxito`. If we counted as a success everything that doesn’t say `rechazado`, there would be two.
> 5. All three counts came out right. That confirms that `hora` and `hora_llegada` are not swapped.
> 6. If the program skipped a blank line without recording it, the first count would not add up.
> 7. `ingresos.log:6` repeats `ingresos.log:5`, and both arrived at the same time. From the table you can’t tell whether there were two attempts or one recorded twice.
> 8. After the first load I fixed an error in the reader and ran `normalizar.py` again. The rows that were wrong are now corrected.
> 9. In `catalogo.csv:3`, `en_nombre_de` is NULL even though the agent’s log names Rocío Vera. It shouldn’t be filled in there.
