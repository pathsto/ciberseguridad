---
original: 2bbb65ff2dae
---
# The notes on the props

Fictional case. Whoever used to enter the company’s props left these notes for the next person. The table is `utileria`, the one in the readings, with its six rows as at the start. It’s in `trabajo/ejemplo.db`. Each note starts from that database, unchanged.

**Three of the nine notes are wrong.**

For each note, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: one or two statements on a copy of `ejemplo.db`. Say what you expect it to give and, if you ran it, what it gave. For the correct ones, write what supports them.

> **Notes**
>
> 1. `UPDATE utileria SET caja = 2 WHERE obra = 'Luna' RETURNING *;` gives back two rows, and when you compare with the copy only one is different. Nothing failed.
> 2. After that change, if someone asks which box the bucket (`balde`) from Luna was in before, the answer is in what `RETURNING` gave back.
> 3. If the hoop (`aro`) is removed with `DELETE` and `RETURNING *`, the output has all the data needed to enter it again.
> 4. `UPDATE utileria SET caja = 1 WHERE objeto = 'valija' RETURNING *;` shows nothing and gives no error either. It has to be read as “zero rows”.
> 5. `UPDATE utileria SET caja = 5 WHERE caja = 3;` was run and then `SELECT * FROM utileria WHERE caja = 3;` showed no rows. The change wasn’t made.
> 6. `UPDATE utileria SET cantidad = cantidad + 1 WHERE id = 5 RETURNING *;` adds one to the number of hoops. If it’s run twice, each time it gives back a single row and at the end there are two extra hoops.
> 7. To empty box 3 without touching other rows, first run `SELECT * FROM utileria WHERE caja = 3;`. It shows two rows, and those are the ones a `DELETE` with the same `WHERE` will delete.
> 8. An object that came in after the copy was made appears in `main` minus `original`, and not in `original` minus `main`.
> 9. If a rope (`soga`) is entered with no quantity and then `DELETE FROM utileria WHERE cantidad <> 1;` is run, the rope goes too: its quantity isn’t 1.

The next person will work with these notes: whatever you don’t correct, they will believe.
