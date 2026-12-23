---
original: 7ae11c11bc09
---
# Solution: the note left about the accesses

The wrong ones are **3**, **5** and **8**. The tests were run on `trabajo/accesos.db`.

## The three wrong ones

**3. Negating doesn’t bring what is unknown.** **Smallest test:** `SELECT id FROM accesos WHERE NOT (aprobo = 'Vera');` brings 6 rows, not 10. In rows 3, 7, 10 and 13, `aprobo = 'Vera'` gives unknown, and `NOT` unknown is still unknown. **What was needed:** counting the rows instead of subtracting 15 − 5. The subtraction works with two possible answers, and here there are three.

**5. A false decides the `AND`.** **Smallest test:**

```text
sqlite> SELECT id, lugar = 'incubadora' AND aprobo = 'Vera' AS resultado FROM accesos WHERE aprobo IS NULL;
id  resultado
--  ---------
3   -null-
7   -null-
10  0
13  0
```

Rows 10 and 13 are for the office and the garden. The first part is false, and that is enough: it gives false. **What was needed:** looking at the other column before saying that the missing data rules. It easily goes unnoticed, because none of the four rows comes out in the result.

**8. Not appearing is not the same as not having approved.** **Smallest test:** `SELECT id FROM accesos WHERE aprobo IS NULL;` brings 4 rows. Ramiro or Delfina may have approved any of them. What the data support is that they don’t appear in the 11 rows where the approver was written down. **What was needed:** remembering what was taken out of the list so that the query would work.

## The correct ones that look like them

- **1** is correct: each query gives that amount and the sum matches the total.
- **2** is correct and looks like 8: both take something from a query. 2 says what **can’t** be concluded. `aprobo = NULL` comes up empty with any table.
- **4** is correct: without the parentheses 10, for the office, and 13, for the garden, also appear.
- **6** is correct: for the other ten rows the result is unknown instead of false, and neither of the two comes out.
- **7** is correct: `aprobo <> NULL` is always unknown, so the `AND` never gets to true.
- **9** is correct and looks like 8: both talk about the 4 doubtful ones. 9 leaves open whose they are. Vera’s 5 rows are already written down, and the doubtful ones can only add to them.

**8** is the one most worth remembering. It is the only one that comes from a query that is right.
