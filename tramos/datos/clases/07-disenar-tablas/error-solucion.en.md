---
original: e96446b66bf2
---
# Solution: the notes of whoever split the spreadsheet

The wrong ones are **2**, **4** and **8**. The tests were run in SQLite 3.51.0.

## The three wrong ones

**2. The same rows don’t prove the design.** They prove that with today’s data nothing was lost or added. **Evidence:** in the spreadsheet, each member always repeats their task. With `tarea` stored in `socios`, and without the table `tareas`, you also get the 12 rows, and rule 4 says that the task can change from one walk to another. **Smallest test:** run `check.sh` with that design. The first check is fine; the second stops at `UNIQUE constraint failed: socios.socio`, because the same person appears with two tasks. **What it took:** separating “nothing was lost” from “each fact is where the rules say.”

**4. `socio` alone isn’t enough.** The task depends on the walk and the member. **Evidence:** the key of `tareas` has two columns. Joining by one, each thing someone brings finds the task from all their walks. **Smallest test:**

```sql
SELECT count(*) FROM traen JOIN tareas ON tareas.socio = traen.socio;
```

It gives 24, and it should have been 12. With `ON tareas.recorrida = traen.recorrida AND tareas.socio = traen.socio` it gives 12. **What it took:** asking whether what they share is the whole key of one of the two, not whether the column is in both.

**8. A repeated value isn’t a repeated fact.** Member 12’s three rows say three things: that they took a telescope to R1, that they took a tripod to R1 and that they took a telescope to R2. **Evidence:** the three columns form the key, so none depends on another. **Smallest test:** `SELECT * FROM traen WHERE socio = 12;` shows three different rows. If you delete any of them, you no longer know something that no other table says. If 12’s phone number changes, none of them has to be touched. **What it took:** the question from reading 2: is there anything that, if it changes, has to be corrected in two places?

## The correct ones that look like them

- **1 and 6** are about the contact and both are correct. 1 says where it goes and 6, what you gain: deleting walks doesn’t touch `sitios`.
- **3** looks like 8. Both have a key with several columns whose values repeat, and in neither is anything superfluous. A composite key isn’t a defect.
- **5** is correct and you check it with the data: 12 and 33 are both called Nadia. Two rows are enough to rule out a key.
- **7** is correct and it’s the flip side of 4. If that loose join were in `unida`, with the walk always taken from `traen`, both queries would come out empty and only the count, 12 against 24, would show the problem.
- **9** is correct and makes good use of what 2 misuses: today’s data aren’t enough, and the rule decides.
