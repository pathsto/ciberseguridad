---
original: 7b0729f51a55
---
# Solution: the notes on the props

The wrong ones are **2**, **5** and **9**. The tests were run with SQLite 3.51.0, each on a new copy of `ejemplo.db`.

## The three wrong ones

**2. In an `UPDATE`, `RETURNING` gives the new values.** It gives back the bucket with box 2, which is where it ended up. The box from before, 3, isn’t in that output or in the database. **Smallest test:** run the `UPDATE` from note 1 and read row 4: `4 balde Luna 2 2`. The 3 only appears when you compare with the copy. **What was needed:** asking what moment the values are from.

**5. The change was made, and that’s why the `SELECT` comes out empty.** The condition looks for box 3, and the rows that were there moved to 5. In `ejemplo.db` there are two, the bucket from Luna and the hoop. **Smallest test:** after the `UPDATE`, `SELECT * FROM utileria WHERE caja = 5;` shows 4 and 5. Or add `RETURNING *` to the change: it gives back two rows. **What was needed:** noticing that `SET` changes the same column that `WHERE` looks at.

**9. The rope stays.** Its quantity is NULL, “not known”. Asking whether something not known is different from 1 doesn’t give true: it gives NULL. And `DELETE` deletes only where the condition is true: “Rows for which the expression is false or NULL are retained”. **Smallest test:** `INSERT INTO utileria (objeto, obra, caja) VALUES ('soga', 'Circo', 4);` and then that `DELETE` with `RETURNING *`. It gives back three rows, 1, 4 and 5, and the rope is still in the table. **What was needed:** a `SELECT` with the same condition. The rope wouldn’t have been on the list.

## The correct ones that look like them

- **3** is correct and looks like 2: both use `RETURNING` to go back. In a `DELETE` the values are the ones from before, and with `*` all the columns are there.
- **4** is correct and looks like 5: both end without showing rows. In 4, `RETURNING` tells what the change itself did, and it was zero. In 5, the emptiness comes from another question, asked later.
- **1** is correct: the cloth moon (`luna de tela`) was already in box 2.
- **6** is correct: the quantity goes from 4 to 5 and from 5 to 6. Each time one row is touched, and that number doesn’t warn that it had already been run.
- **7** is correct: they are 4 and 5. It holds as long as nobody changes the table in between.
- **8** is correct: that object doesn’t exist in the copy, so it can’t appear as something that was there.

**5** is the one most worth remembering. Whoever believes it runs the change again, or tries another one, on something that was already right.

> **Source:** the quote, from §1 of [DELETE](https://www.sqlite.org/lang_delete.html), by the SQLite project, in the [public domain](https://www.sqlite.org/copyright.html). The case and the output are our own.
