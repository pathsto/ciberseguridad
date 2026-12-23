---
original: d25d1a7025ea
---
# The notes about the log

Fictional case. The person who set up the log for the bonsai boarding service left these notes for the next person. They are about the lab’s database: `registro.sql` just as it is, the permissions of `app` and `agente`, and the changes in `pasos/1-app.sql` and `pasos/2-agente.sql`, each run once. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: which role you would come in as, which statement you would run, what you expect and what it gave. If it changes something, run it between `BEGIN` and `ROLLBACK`. Without the virtual machine, look for the evidence in `guardado/sesiones.txt` or in `guardado/variantes.txt`. For the correct ones, write what supports them.

> **Notes about the log**
>
> 1. For reconstructing a watering it’s more useful than Example 41.4, which on a change stores only the new value.
> 2. Changes by `app` are recorded even though `app` has no permission at all on `cambios`.
> 3. The function could also store `current_user`: when `app` makes the change, it gives `app`.
> 4. Number 3 isn’t in `cambios`: someone deleted that entry.
> 5. Neither `app` nor `agente` can empty `arboles` with `TRUNCATE`.
> 6. If `duena` empties `arboles` with `TRUNCATE`, there is one entry left for each tree it held.
> 7. The agent’s change to tree 99 left no entry, because there was no row to change.
> 8. If `app` sets the elm (`Olmo`) to the same watering it already had, an entry is still recorded.
> 9. A tree’s entries fitting from end to end doesn’t prove that the log is complete.

The next person will work with these notes: whatever you don’t correct, they’ll believe.
