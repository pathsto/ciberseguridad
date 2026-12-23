---
original: e1a86b5f6066
---
# Solution: Delfina’s notes

The wrong ones are **2**, **5** and **9**. The outputs are from a run with SQLite 3.51.0.

## The three wrong ones

**2. It doesn’t come out with a 0: it doesn’t come out.** `GROUP BY` makes the groups from the rows that exist, and that tower has none. **Evidence:** the Faro tower is one of the workshop’s, it had no visits in August and the summary has four rows, without it. **Smallest test:** `SELECT torre, COUNT(*) FROM visitas WHERE torre = 'Faro' GROUP BY torre;` returns no rows. Careful if you take out the `GROUP BY`: `SELECT COUNT(*) FROM visitas WHERE torre = 'Faro';` does return a 0, because without groups the result always has one row. **What it took to notice:** asking which row that 0 would come from. For it to appear, you have to start from a list of towers and join it with the visits.

**5. It counts visits with a name, not people.** **Evidence:** the table has two names, Elsa and Bruno, and six visits that have one. **Smallest test:** `SELECT COUNT(relojero), COUNT(DISTINCT relojero) FROM visitas;` gives 6 and 2. And 2 isn’t certain as a number of people either: someone else may have gone on the two visits with no name. **What it took:** completing “one row is…”. One row is a visit, so without `DISTINCT` you count visits.

**9. It discards repeated minutes, not repeated visits.** **Evidence:** visits 3 and 7 took 30 minutes each. For `DISTINCT` they’re the same value and it adds only one. **Smallest test:** `SELECT SUM(DISTINCT minutos) FROM visitas LEFT JOIN repuestos ON repuestos.visita = visitas.id;` gives 435, and `SELECT SUM(minutos) FROM visitas;` gives 465. The difference is that 30. Grouped by tower it would come out right, but only because the two 30-minute visits are to different towers. **What it took:** looking for two different visits with the same value. If all eight values were different, the query would come out right and the mistake would still be there, waiting.

## The correct ones that look like them

- **1** is correct: each visit has one tower and lands in only one group. 2 + 1 + 3 + 2 = 8.
- **3** is correct and is about the same column as 5. Being in the same group says that both rows are missing the value, nothing more.
- **4** and **6** are both correct. 4 asks about a tower and needs the sum already done. 6 asks about a visit and is decided before adding up.
- **7** is correct: visit 1 has three parts and visit 2 has none. It doesn’t have the flaw in 9, because it doesn’t propose a fix: it describes which rows are left.
- **8** is correct in SQLite. Most other engines reject the query.

Looking for “one wrong per pair” isn’t enough: 4 and 6 are both correct, and 2 has no pair.
