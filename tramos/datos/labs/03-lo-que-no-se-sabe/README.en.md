---
original: 080a84665a3d
---
# What is not known · local practice

For class 3 of Data and databases. It runs on your computer, with no network and as your regular user. The cases are fictional.

**What you need:** Python 3.9 or later and the `sqlite3` console. On Debian, `sudo apt install sqlite3`; macOS usually comes with it. On Windows, use a Linux virtual machine.

| File | What it is |
| --- | --- |
| `ejemplo.sql` | The `mediciones` table from the readings |
| `accesos.sql` | The `accesos` and `equipo` tables from parts 2 and 3 |
| `taller.sql` | The `llaves` and `responsables` tables from part 4 |
| `preparar.sh` | Sets up `trabajo/`, with the three databases and a file for each query |
| `check.sh` and `comprobar.py` | Review your queries |
| `probar.sh` | Tests the whole lab, for whoever maintains it |

```sh
bash preparar.sh                           # sets up trabajo/, without overwriting another
sqlite3 -readonly trabajo/accesos.db       # opens a database, with no way to change it
bash check.sh tres                         # vera.sql, otra.sql and no-se-sabe.sql
bash check.sh revisar                      # revisar.sql
bash check.sh sin-aprobar                  # sin-aprobar.sql
bash check.sh                              # all five
```

Once in the console, `.mode column` shows the rows in columns, `.nullvalue -null-` makes the NULLs visible, `.read trabajo/vera.sql` runs a file and `.quit` leaves.

**How it reviews.** Each file holds a single query, with no console commands. The first four have to show the `id` column; the one in `sin-aprobar.sql`, `nombre`. The order and the other columns don’t matter. `check.sh` runs the query on the practice data and on sixty databases with the same shape and random data, different on each run. That is why a query with the numbers written by hand doesn’t pass. It says how many rows are missing or extra, not which ones, and exits with 0 only if everything is right. It is for practicing, not for proving who wrote it: what has to come out can be read in `comprobar.py`.

**What it doesn’t review.** The truth table, the explanation in part 3 and all of part 4. You compare those with the solution.

**If you want to start again,** rename `trabajo/` and run `bash preparar.sh`.

**Versions.** `bash probar.sh` compares values and not spaces, because the alignment of `.mode column` changes between versions of SQLite. The first line it shows says which versions it was run with.
