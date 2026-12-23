---
original: a8eb1342f04e
---
# Solution: the guide for the workshop’s programs

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. The error undoes a statement, not the transaction.** The first `UPDATE` is still there and the transaction is still open. If the program “goes on with something else” and later runs `COMMIT`, it saves half. **Evidence:** in part 3, after the error, the `SELECT` shows 14 at the shed. **Smallest test:** `BEGIN`, the two `UPDATE`s of 6 and `COMMIT` in the shell, and then `python3 taller.py ver`: 14 and 10, and not 20 and 10. **What was needed:** asking what the error undid and what was left pending.

**5. Zero rows isn’t an error.** The database met the request: it changed all the rows that matched, which were none. **Evidence:** in part 4, with `plasa` no database error appears and 4 gouges are lost. **Smallest test:** in the shell, `UPDATE sedes SET gubias = gubias + 4 WHERE sede = 'plasa';` shows no message. **What was needed:** also looking at how many rows each statement changed.

**8. The same sum appears in more than one case.** It’s 30 if the move was made, if it was undone and if it never started. **Evidence:** in part 2, the cut with `BEGIN` leaves 20 and 10, which add up to 30, and nothing was moved. **Smallest test:** `python3 trabajo/mover.py galpon plaza 6` with the corrected program, and `ver`: a sum of 30 and no move. **What was needed:** asking which other situations give the same number. To know whether it was made, you have to look at each site.

## The correct ones that look like them

- **1 and 2** form a pair and both are correct. In part 2, the same cut left 16 and 10 without `BEGIN`, and 20 and 10 with `BEGIN`.
- **4** is correct and looks like 3: both say what an error undoes. 4 talks about the rows of **one** statement, and that one is undone entirely by default. 3 talks about another statement, which had finished successfully.
- **6 and 7** come from part 3: the error of opening twice, and the 14 that the shell saw while `ver` showed 20.
- **9** is correct and looks like 3. PostgreSQL leaves the transaction aborted; SQLite doesn’t. §3.4 of its documentation says so. The lab doesn’t test it, because it has no PostgreSQL.

Shortcuts don’t work here: the pair 1 and 2 is two correct ones, 5 and 8 have no partner, and the wrong ones are neither the longest nor the shortest.
