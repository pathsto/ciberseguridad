---
original: e1a5fd382d80
---
# A reference solution

The output is from the lab, run by its `probar.sh`. The text of an error may change with the SQLite version; the numbers don’t. If yours says something else, yours is the one that counts: write it down and look for the cause.

## 1. What two manuals say

- **Without `BEGIN`:** both treat each statement as its own transaction. PostgreSQL: “each individual statement has an implicit BEGIN and (if successful) COMMIT wrapped around it.” SQLite: “Automatically started transactions are committed when the last SQL statement finishes.”
- **What else ends it in SQLite:** the database being closed, or an error if errors had been asked to undo everything: “a transaction will also ROLLBACK if the database is closed or if an error occurs and the ROLLBACK conflict resolution algorithm is specified.” Watch the second half: it holds only if it was asked for, and our lab doesn’t ask for it.
- **The libraries:** “Some client libraries issue BEGIN and COMMIT commands automatically.” If Python opens a transaction without telling you, the cut leaves nothing half done and it looks as if `BEGIN` weren’t needed.
- **The four `UPDATE`s:** each one touches a balance. If only the one that adds to Bob’s account is missing, the branch totals are right and the sum of the accounts is 100 short. If a branch’s one is missing, its total doesn’t match the sum of its accounts.

**What this doesn’t prove:** that your version does what the manual says. The parts that follow show that.

## 2. The cut, without and with a transaction

| | Shed | Square | Sum |
| --- | --- | --- | --- |
| Without `BEGIN`, no cut | 16 | 14 | 30 |
| Without `BEGIN`, with a cut | 16 | 10 | **26** |
| With `BEGIN`, with a cut | 20 | 10 | 30 |
| With `BEGIN`, no cut | 16 | 14 | 30 |

4 are missing and no message says so: “Corte entre los dos cambios” is written by this program on purpose. A real cut writes nothing.

After the cut with `BEGIN`, `gubias.db-journal` appears. It’s what SQLite prepared to be able to go back. You mustn’t delete it: with the next move it goes away on its own.

**What this doesn’t prove:** what happens if it’s cut off at another point. One was tested. Part 4 tests them all.

## 3. A constraint in the middle

1. The `SELECT` shows 14 and 10. The error undid only the statement that failed, and the subtraction is still there.
2. `ver` shows 20 and 10, because it’s another connection. What’s saved is what `ver` sees. The 14 isn’t yet.
3. `cannot start a transaction within a transaction`: the transaction is still open.
4. With `COMMIT`, 14 and 10 are left. The sum is 24: the 6 are missing.
5. With `ROLLBACK`, 20 and 10 are left. The `COMMIT` that follows gives `cannot commit - no transaction is active`: there’s nothing left to close.
6. With `.quit`, 20 and 10 are left too: when the database is closed, SQLite undoes what wasn’t saved.

**What this doesn’t prove:** that another database does the same. In PostgreSQL, after the error you couldn’t have gone on without rolling back.

## 4. Let the program decide

With `BEGIN` and `COMMIT`, and without deciding:

| Request | Shed | Square | Sum | Last line |
| --- | --- | --- | --- | --- |
| `galpon plaza 6` | 14 | 10 | 24 | Traslado terminado. |
| `galpon plasa 4` | 16 | 10 | 26 | Traslado terminado. |
| `plaza galpon 12` | 32 | 10 | **42** | Traslado terminado. |

In the third the first change fails, because the square doesn’t have 12, and the second is made all the same. 12 gouges that don’t exist appear. The second request has no database error at all: it changed zero rows.

**The rule:** `COMMIT` only if both changes gave `True`. If not, `ROLLBACK`.

The main part, corrected:

```python
con.execute("BEGIN")
salieron = cambiar(desde, -cuantas)
if cortar:
    print("Corte entre los dos cambios.", flush=True)
    os._exit(9)
llegaron = cambiar(hacia, cuantas)
if salieron and llegaron:
    con.execute("COMMIT")
    print("Traslado terminado.")
else:
    con.execute("ROLLBACK")
    print("Traslado cancelado: no se guardó ningún cambio.")
    sys.exit(1)
```

`salieron` and `llegaron` mean “they left” and “they arrived”; the last message says “Move cancelled: no change was saved.” `sys.exit(1)` is a useful addition: the exit code tells another program that this didn’t work. There are other correct ways, such as not trying the second change if the first failed. If `check.sh` says “Todo o nada en todas las pruebas,” yours works. If you didn’t write `ROLLBACK`, `check.sh` passes too, because closing the database undoes everything. Add it anyway: it makes clear what the program meant to do.

Two common mistakes: putting `COMMIT` after the `if`, where it always runs, and looking only at the second change, which lets the request for 12 through.

If an error appears that `cambiar` doesn’t handle, the program stops before `COMMIT`, and when the database is closed everything is undone.

**What this doesn’t prove:** that the program works well if two people run it at once, or that it rejects a request that makes no sense, such as moving a negative amount.

## 5. Ramiro’s report

1. **Wrong.** The sum didn’t move because both `UPDATE`s worked. What’s missing is the third step: in `traslados` there’s no row for 3 gouges. The sum doesn’t look at that table.
2. **Wrong.** The shell went on after the error and `COMMIT` saved what there was: two steps out of three.
3. **Correct.** The 7 that shows up is the earlier one, for 5 gouges, and the error names the column.
4. **Wrong.** The file doesn’t only record: it also moves. It would subtract 3 from the shed again (14), and the square would reject another 3, because 13 + 3 = 16 and there are 15 hooks. The shell would go on, record the 8 and save: shed 14, square 13, sum 27, with move 8 recorded as if it were fine.
5. **Correct.** With `-bail` it stops at line 4, doesn’t reach `COMMIT` and, on closing, undoes: 20 and 10, with moves 6 and 7.

**How it’s fixed:** by adding only what’s missing, with `INSERT INTO traslados VALUES (8, 'galpon', 'plaza', 3);`, if the 3 gouges were really moved. It’s a single statement, so it doesn’t need `BEGIN`. If they weren’t moved, the amounts have to go back to 20 and 10, both changes in one transaction. It’s checked by looking at both tables: 17 and 13, and a row 8 with 3 gouges.

**A check that would have warned:** counting the moves before and after, or comparing how much each site changed with what the recorded moves say. Reading the first line of the output, or the exit code of `sqlite3`, which is 1, was also enough; Python’s shell exits with 0.

**What can’t be known:** whether the gouges are at the square, and whether between the 20 and 10 at the start and the tables now someone else changed something.

The most common mistake is to accept point 1. The sum worked throughout the practice, and this is the case it doesn’t see.
