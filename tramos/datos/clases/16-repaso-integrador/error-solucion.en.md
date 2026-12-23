---
original: 315edb99d9dc
---
# Solution: the kite report

The wrong ones are **2**, **5** and **7**.

## The three wrong ones

**2. The totals match and the rows don’t.** The returned ones are 1, 2, **4** and 5. The returns are for 1, 2, 5 and **6**. Rental 4 is marked returned and has no return; 6 is marked out and has one. They are two faults, and in the total they cover for each other. **Smallest test:** look for returned rentals with no match in `devoluciones` and for returns of a rental that is `afuera`. Expect one row in each. **What was needed:** comparing row by row.

**5. It can.** `\dp` says it corrects `estado`, and the attempt ended in `00000`: the database accepted it. It changed 0 rows because there is no rental 99. A missing permission would have given `42501`. **Smallest test:** the same attempt with rental 3, inside a transaction that gets undone. Expect `UPDATE 1`. **What was needed:** testing with a row that exists and reading the code.

**7. The 0 doesn’t say that.** It says that what was in the copy went in without errors. If a table is missing from the copy, there is nothing to fail. **The evidence that refutes the “so”** is just that: an incomplete copy would give the same code. The original database may have only those three tables, and then the copy would be complete; with this data you can’t tell. **Smallest test:** get the list of tables in the original and look for them one by one in the restored one.

## The correct ones that look like them

- **1** is correct: 71, 72, 73 and 74 appear once each. The `NULL`s are requests by message, which the first rule doesn’t cover.
- **3** is correct. The tables contradict each other: one says it came back and the other doesn’t have it. You have to look at the shelf or ask. Recording the return and setting it to `afuera` silence the same alarm.
- **4** is correct. They are different permissions, on different columns. You check it by repeating the insert after the `REVOKE`.
- **6** is correct and looks like 5: both are about an attempt that didn’t test what it was meant to. Statement 6 takes nothing from the attempt and rests on other evidence. The table is called `clientes`: with that name, expect `42501`.
- **8** is correct: no ticket is repeated today, and `UNIQUE` lets in several `NULL`s.
- **9** is correct and is 5 turned around: the agent can, and that doesn’t say that it did.

**2** is the one most worth remembering. A total that matches is the first thing to reassure you, and it can hide two faults at once.
