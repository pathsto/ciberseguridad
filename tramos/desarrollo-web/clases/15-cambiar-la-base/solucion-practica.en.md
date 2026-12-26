---
original: 760f2f695657
---
# A reference solution

There are many correct solutions. Compare what’s left in the database, not the lines. The output is from the lab’s test, run in CI on 26 December 2026 with Python 3.12.3, Flask 3.1.3 and SQLite 3.45.1.

## 1. Read and prepare

- The sentence: “If a NOT NULL constraint is specified, then the column must have a default value other than NULL”.
- The two tables are the old one and the new one, and for a moment the old one has been deleted and the new one doesn’t have its name yet. Without a transaction, a cut there leaves a database without the table the application looks for.
- **a** goes in: it may be missing, and the old rows are left as `NULL`. **b** doesn’t: the column can’t have `UNIQUE`. **d** doesn’t, on a table with rows: the default value can’t be `CURRENT_TIMESTAMP`. **c** doesn’t add any column; it changes a rule that’s already there, and goes through the steps in “Making Other Kinds Of Table Schema Changes”. For **b** there’s another way that’s also valid: adding the column without `UNIQUE` and then creating a unique index.
- SQLite does nothing with `user_version`. It keeps it for the application.

## 2. Predict and write the migration

- `prioridad TEXT`: it goes in, and the 300 rows are left as `NULL`.
- `prioridad TEXT NOT NULL`: it doesn’t. `Cannot add a NOT NULL column with default value NULL`.
- The same one, with the table empty: it goes in without any warning. There’s no row left lacking it. Whoever tests on a freshly created database doesn’t find out, so the test has to have rows.
- The statement in step 4 is the one in `migrar.py`, below. With it, `UPDATE arreglos SET prioridad = 'urgente' WHERE id = 1` is stopped: `CHECK constraint failed`. Without the `CHECK`, that `UPDATE` goes through.

`migrar.py`, complete, with the change to `copiar` that’s made in part 3:

```python
"""Migration 1: adds the priority to the repairs.

    python3 migrar.py arreglos.db
"""
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

NUEVA = 1


def leer_version(con):
    return con.execute("PRAGMA user_version").fetchone()[0]


def copiar(con, ruta):
    """Copies the database to a new file next to it, and returns its name."""
    momento = datetime.now().strftime("%Y%m%d-%H%M%S")
    destino = Path(ruta).with_name(f"antes-de-1-{momento}.db")
    con.execute("VACUUM INTO ?", (str(destino),))
    return destino.name


def migrar(ruta):
    # With isolation_level=None, Python doesn't open any transaction on its own.
    con = sqlite3.connect(ruta, isolation_level=None)
    try:
        if leer_version(con) >= NUEVA:
            print("Nothing to do: the database is already at version", leer_version(con))
            return
        print("Copy:", copiar(con, ruta))
        con.execute("BEGIN")
        try:
            con.execute(
                "ALTER TABLE arreglos ADD COLUMN prioridad TEXT NOT NULL DEFAULT 'normal'"
                " CHECK (prioridad IN ('alta', 'normal', 'baja'))"
            )
            con.execute(f"PRAGMA user_version = {NUEVA}")
            con.execute("COMMIT")
        except Exception:
            con.execute("ROLLBACK")
            raise
        print("Migrated to version", NUEVA)
    finally:
        con.close()


if __name__ == "__main__":
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
        sys.exit("Tell me which database, for example: python3 migrar.py arreglos.db")
    migrar(sys.argv[1])
```

- The number can’t go with `?`: SQLite doesn’t accept parameters in that statement. It’s a constant of the program, not a piece of data that comes from outside.
- It’s also valid to raise the number before the `ALTER`, to number the copies instead of dating them, or to create a new table and move the rows to it, if it keeps all the rules.
- With the `raise`, the program ends in error and whoever ran it finds out.

## 3. Cut, retry and repeat

- After the cut, 300 rows, no `prioridad` column and version 0. The `ALTER` had already run, and it was undone because nobody got to the `COMMIT`.
- The next run fails with `output file already exists`. The copy was made **before** the transaction, so the cut didn’t undo it, and `VACUUM INTO` doesn’t write over a file with data. It’s a good error: the database is still as it was.
- With another name, it migrates: 300 rows, all 300 as `normal`, version 1.
- The next one does nothing. There were three `.db` files, the database and two copies, and there are still three: the number is looked at before copying.

| Count | Observed |
| --- | --- |
| 1. Rows before | 300 |
| 2. Was the column left behind? | no |
| 3. Version after the cut | 0 |
| 4. Rows after | 300 |
| 5. Priority of the old ones | normal |
| 6. New copies from the next run | 0 |
| 7. Added afterwards, not in the copy | 5 |
| 8. With a different state in the copy | 2 |

**What this doesn’t prove:** what happens if the power goes out while the copy is being written. The lab’s cut comes later, and it kills a program, not the computer.

## 4. The old code and the new one

| Code | Database | `GET /arreglos` | `POST /arreglos` | Stored priority |
| --- | --- | --- | --- | --- |
| old | old | 200 | 303 | There’s no column |
| old | new | 200 | 303 | `normal` |
| new | old | 500 | 500 | Nothing was stored |
| new | new | 200 | 303 | `alta` |

- The two 500s are different: the list gives `no such column: prioridad`, and the insert, `table arreglos has no column named prioridad`.
- The old `INSERT` names its columns: `INSERT INTO arreglos (titulo, detalle, …)`. Written as `INSERT INTO arreglos VALUES (…)`, with the eight values from before, it would break: the table has nine.
- **The order:** close the application, migrate, compare the counts, start the new code.
  - If it isn’t closed, whatever is added between the copy and the change isn’t in the copy.
  - If the new code goes before migrating, it gives 500 until the migration finishes.
  - If the counts are compared with the application open, a difference may be a repair that has just been added.
  - The new code can go later: the old one gets along with the migrated database. That’s why it’s also valid to migrate one day, reopen with the old one and change the code another day.

**What this doesn’t prove:** that they get along in everything else. Two routes were tested; the complete application has more, and each query may have the same problem.

## 5. The way back

- The copy is **the one from the attempt that ended well**, the last one. The first is from before the cut: if the application had been used between one attempt and the other, that would be missing.
- The ones that aren’t in the copy are five, from 301 to 305. The second query can be this one:

  ```sh
  python3 consultar.py arreglos.db --copia NAME-OF-THE-COPY.db "SELECT a.id, c.estado, a.estado FROM arreglos AS a JOIN copia.arreglos AS c ON c.id = a.id WHERE a.estado <> c.estado"
  ```

  ```text
  id | estado | estado
  4 | nuevo | cerrado
  7 | en_curso | cerrado
  ```

- The queries don’t show the **priorities** someone set: three old repairs went to `alta`, and the copy doesn’t have that column. A change in the title or the detail wouldn’t appear either, because the second one looks only at the state.
- `vuelta.db` gives `ok`, version 0 and 300 rows. It needs the old code: with the new one, the table in part 4 says 500.

A possible plan:

> 1. If the new page fails and the data are fine, we close and go back to the old code with the migrated database. No repair is lost. The priorities are still stored, but they aren’t seen.
> 2. If the migration damaged the data and they can’t be corrected any other way, we go back to the last copy, in a new file, with the old code.
> 3. As of today, that loses 5 added repairs, 2 changes of state and 3 priorities.
> 4. The migrated database is kept aside, untouched. The 5 and the 2 are entered again from there.
> 5. Before opening we count the rows and test the list and an insert.
> 6. Going back to the copy is useful for the first few days. Later on, another migration that corrects forwards is better, because each day adds things to rescue.

## 6. The bookbinding workshop

1. **False.** `with con` doesn’t open a transaction, and there’s no `INSERT` or `UPDATE` here to make Python open one. The `ALTER` is saved on its own: the column is there and the version is still 3.
2. **False.** The version says 3, so it tries again and stops: `duplicate column name: tapa`.
3. **True.** `DEFAULT 'sin elegir'` decides it.
4. **True.** The `SELECT` names four columns, and all four are still there.
5. **False.** The `INSERT` doesn’t name the columns: `table trabajos has 5 columns but 4 values were supplied`.
6. **True.** The `return` is before the `VACUUM INTO`.

**The changes.** In the migration, open the transaction by hand:

```python
def migrar(ruta):
    con = sqlite3.connect(ruta, isolation_level=None)
    if con.execute("PRAGMA user_version").fetchone()[0] >= 4:
        return
    momento = datetime.now().strftime("%Y%m%d-%H%M%S")
    con.execute("VACUUM INTO ?", (str(Path(ruta).with_name(f"antes-de-4-{momento}.db")),))
    con.execute("BEGIN")
    try:
        con.execute("ALTER TABLE trabajos ADD COLUMN tapa TEXT NOT NULL DEFAULT 'sin elegir'")
        con.execute("PRAGMA user_version = 4")
        con.execute("COMMIT")
    except Exception:
        con.execute("ROLLBACK")
        raise
```

It’s also valid to leave the `with con:` and add `con.execute("BEGIN")` as the first line inside it: then there is an open transaction to commit or undo. In the old program:

```python
con.execute("INSERT INTO trabajos (titulo, paginas, entregar_el) VALUES (?, ?, ?)", (titulo, paginas, entregar_el))
```

**The order.** With the repairs you could migrate and reopen with the old code. Not here: the old one shows the list and fails when adding. There are two good ways. One, correct that `INSERT` first, which works with both databases, and then go on as with the repairs. The other, leave the old one alone, and keep the application closed from before migrating until the new one is running. The first also leaves some code you can go back to.

**Thursday.** No. The data are fine; what fails is the page. Going back to the copy loses the 9 jobs and the covers already chosen, and fixes nothing: with that database, the new program doesn’t even show the list. It’s enough to correct the page or go back to the old program, already corrected, with the database as it is.

> **Source:** the sentences quoted, from [ALTER TABLE](https://www.sqlite.org/lang_altertable.html), from the SQLite project, in the public domain. The code and the cases are our own, and they were run in the lab’s test.
