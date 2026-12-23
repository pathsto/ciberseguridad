---
original: b94978d545de
---
# The notes of whoever split the spreadsheet

Fictional case. Whoever split the birdwatching club’s spreadsheet from the practice left these notes. The tables are `socios(socio, nombre, telefono)`, `sitios(sitio, contacto)`, `recorridas(recorrida, fecha, sitio)`, `tareas(recorrida, socio, tarea)` and `traen(recorrida, socio, trae)`. The data and the rules are the ones in part 2. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a query, a row or a run of `check.sh`, what you expect it to give and, if you ran it, what it gave. For the correct ones, write what supports them.

> **Notes for whoever comes next**
>
> 1. `contacto` doesn’t go in `recorridas`, even though each walk has a single contact: it depends on the site, and Loma is in two walks.
> 2. Joining again gave the same 12 rows: that confirms that each column is in the table where it belongs.
> 3. `tareas` has a two-column key and doesn’t need splitting further: neither of the two, alone, tells you the task.
> 4. To add the task to each row of `traen` it’s enough to join by `socio`, which is in both tables.
> 5. `nombre` won’t do as the key of `socios`, and the rows of the spreadsheet already show it.
> 6. If R4 is called off and its rows are deleted from `recorridas`, `tareas` and `traen`, you still know who the contact for the Cantera is.
> 7. If the two queries with `EXCEPT` return nothing, you still have to compare the counts: a repeated row doesn’t appear there.
> 8. `traen` has member 12 in three rows: it still stores a fact in more than one place and has to be split again.
> 9. That today each date has a single walk isn’t enough to use `fecha` as the key of `recorridas`: rule 1 allows two.

The next person is going to work with these notes: whatever you don’t correct, they’ll believe.
