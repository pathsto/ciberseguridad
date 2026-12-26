---
original: 15d862b0bfe1
---
# The priority of each repair

The practice adds up to 175 minutes in six parts. You can stop at the end of any of them: the “To pick up again” note says what to save.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

The case is fictional: a housing cooperative records in an application the **repairs** that need doing. The application is in Spanish: its word for repair is *arreglo*; `titulo`, `detalle`, `sector`, `estado`, `creado_por` and `creado_en` are title, detail, area, state, created by and created on. There are already hundreds. Now it wants to know which ones go first, and it decided this:

- each repair has a priority, `prioridad`: `alta` (high), `normal` or `baja` (low), and it’s never empty;
- the ones already loaded are left as `normal`;
- one that’s added without giving a priority is also left as `normal`.

You need Python 3.10 or later. SQLite comes with Python. Part 4 also uses Flask, which is installed once over the Internet; if you can’t, there’s the **saved output** at the end. Still write your predictions before looking at it, and note “read”, not “ran”. The commands say `python3`; on Windows, type `py`.

**If something fails,** don’t go on to the next step. Note the command and the message, and look at “If something fails” in the README. The data are made up: if the database is left in a bad state, delete `arreglos.db` and the copies, and repeat from part 2, step 1. With real data, that isn’t done.

## 1. Read and prepare (30 min)

1. Read “ALTER TABLE ADD COLUMN” in [ALTER TABLE](https://www.sqlite.org/lang_altertable.html). Copy the sentence that says what’s needed if the column is `NOT NULL`.
2. On the same page, read the numbered steps in “Making Other Kinds Of Table Schema Changes”, up to where the transaction is committed. Halfway through there are two tables with the same data. What does the transaction prevent?
3. Decide which of these changes can be made with a single `ADD COLUMN` on a table with rows, and which line of the page says so:
   - a. adding `telefono` (phone), which may be missing;
   - b. adding `codigo` (code) with `UNIQUE`, so that it isn’t repeated;
   - c. making `estado` also accept `en_espera` (on hold);
   - d. adding `visto_en` (seen on) with `DEFAULT CURRENT_TIMESTAMP`.
4. Read `user_version` in [PRAGMA](https://www.sqlite.org/pragma.html#pragma_user_version). What does SQLite do with that number?
5. Get the lab. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings the repository; if you don’t have Git, download [the .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Go into `tramos/desarrollo-web/labs/15-cambiar-la-base`, build your copy and go into it. `en` asks for the table and the messages in English:

   ```sh
   python3 laboratorio.py preparar en
   cd trabajo
   ```

   **From here on, everything runs in `trabajo`.**

**To pick up again:** save your answers.

## 2. Predict and write the migration (35 min)

1. Create the practice database and see how many repairs it has. `consultar.py` runs whatever you ask on an **in-memory copy**, so nothing you try with it changes the file:

   ```sh
   python3 crear.py arreglos.db
   python3 consultar.py arreglos.db "SELECT count(*) FROM arreglos" "PRAGMA user_version"
   ```

2. Open `cuentas.txt`. **Before going on**, complete “expected” in counts 1 to 6. Counts 7 and 8 belong to part 5. Once you’ve tested a count, don’t change its “expected”.
3. **Predict** what happens with each of these three requests and then run them. The last one starts by emptying the table, in memory:

   ```sh
   python3 consultar.py arreglos.db "ALTER TABLE arreglos ADD COLUMN prioridad TEXT" "SELECT prioridad, count(*) FROM arreglos GROUP BY prioridad"
   python3 consultar.py arreglos.db "ALTER TABLE arreglos ADD COLUMN prioridad TEXT NOT NULL"
   python3 consultar.py arreglos.db "DELETE FROM arreglos" "ALTER TABLE arreglos ADD COLUMN prioridad TEXT NOT NULL"
   ```

   What’s the difference between the second and the third? What would you say to someone who tests their migrations on a freshly created database?
4. Write the `ALTER TABLE` statement that meets what the cooperative decided and try it with `consultar.py`. In `esquema.sql`, the `estado` column already has a similar rule: look at its `CHECK`. In the same request, add an `UPDATE` that sets a repair to `'urgente'`: the database has to reject it.
5. Open `migrar.py`. It comes with `leer_version` (read the version) and `copiar` (copy) already done, and `migrar` (migrate) is missing. Write it following the three comments and remove the `raise NotImplementedError`. If a change fails, the program has to roll back and end with an error, for example with `raise`. Don’t run it yet, and don’t change `copiar`: its problem appears in part 3.

**To pick up again:** save `migrar.py` and `cuentas.txt`.

## 3. Cut, retry and repeat (25 min)

1. `cortar.py` runs your migration and kills the process halfway: it lets the first of the two changes through and cuts right before the second. Run it on the database that hasn’t been migrated:

   ```sh
   python3 cortar.py arreglos.db
   ```

2. Look at what was left and complete “observed” in counts 1, 2 and 3:

   ```sh
   python3 consultar.py arreglos.db "SELECT count(*) FROM arreglos" "SELECT name FROM pragma_table_info('arreglos')" "PRAGMA user_version"
   ```

   If the column was left behind, your two changes aren’t in the same transaction. Correct `migrar.py`, delete `arreglos.db` and the copy, create the database again and repeat the cut.

   An `arreglos.db-journal` may be left too: it’s what SQLite uses to undo. Don’t delete it; SQLite cleans it up when the database is changed again.
3. **Predict** what’s going to happen and run the complete migration:

   ```sh
   python3 migrar.py arreglos.db
   ```

   It stops. Read the last line of the error and check with `consultar.py` that the database is still the same. Why did it fail, if the cut left nothing halfway?
4. Change `copiar` so that each attempt uses a new name, even if only one second goes by between one and the next. Don’t delete the previous copy from the program. Run the migration again and complete counts 4 and 5:

   ```sh
   python3 migrar.py arreglos.db
   python3 consultar.py arreglos.db "SELECT count(*) FROM arreglos" "SELECT prioridad, count(*) FROM arreglos GROUP BY prioridad" "PRAGMA user_version"
   ```

5. Count the `.db` files. Run `migrar.py` once more, count them again and complete count 6.

**To pick up again:** save the whole folder. You need the migrated database and the two copies.

## 4. The old code and the new one (35 min)

1. Compare `app_vieja.py` (old) with `app_nueva.py` (new) and write down the differences. They’re two cut-down versions of the application, with two routes: `GET /arreglos` shows the list and `POST /arreglos` adds one and answers 303. They’re made for this test, without accounts or permissions: don’t put them to work for other people.
2. **Predict** in this table the code of each response and which priority is stored. An error in the program is seen as 500:

   | Code | Database | `GET /arreglos` | `POST /arreglos` | Stored priority |
   | --- | --- | --- | --- | --- |
   | old | old | | | |
   | old | new | | | |
   | new | old | | | |
   | new | new | | | |

3. Create a **virtual environment**, a folder with its own Python and its packages, activate it and install Flask 3.1.3 with the versions and the hashes in `requirements.txt`. On Linux and macOS:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

   On Windows, the first two lines are `py -m venv .venv` and `.venv\Scripts\activate`.
4. `probar_codigo.py` makes those eight requests directly to the application, without starting a server, and works on copies. First goes the old database, which is one of your copies, and then the migrated one:

   ```sh
   python probar_codigo.py antes-de-1.db arreglos.db
   ```

   Compare with your table. For each 500, write down what the error says.
5. Which part of the `INSERT` in `app_vieja.py` makes it go on working with the new database? Write a version of that `INSERT` that would break.
6. The cooperative is going to make the change on a Sunday. Write **the steps in order**: close, migrate, check, put in the new code. Next to each one, what would happen if it were done before or after its place.

**To pick up again:** save the table and the steps.

## 5. The way back (25 min)

1. A few days have gone by. Open `despues.py` (afterwards): it does what people would have done with the new code. **Predict** counts 7 and 8. Then run it once:

   ```sh
   python3 despues.py arreglos.db
   ```

2. You have two copies. Which one would you use to go back, and why? In this practice both say the same; say in which case they wouldn’t.
3. Compare the database with the copy you chose. With `--copia`, `consultar.py` opens both, and the second one is named `copia.arreglos`. The repairs that aren’t in the copy:

   ```sh
   python3 consultar.py arreglos.db --copia NAME-OF-THE-COPY.db "SELECT id, titulo FROM arreglos WHERE id NOT IN (SELECT id FROM copia.arreglos)"
   ```

4. Write the second query yourself: the repairs that are in both and have **a different state**. Complete counts 7 and 8.
5. What else would be lost that neither of the two queries shows?
6. Rehearse going back without touching `arreglos.db`: move the copy to a new file, `vuelta.db` (return), with `cp` (on Windows, `copy`). With `consultar.py`, ask it for `PRAGMA integrity_check`, the version and the row count. Which code does that database have to use? Look at your table from part 4.
7. Write your **plan for going back** in five or six lines. It has to say:
   - in which case it’s enough to go back to the old code, and what’s lost;
   - in which case you’d go back to the copy, to which one, in which file, and what’s lost, with numbers;
   - what you do with the migrated database;
   - until when the plan is any use.
8. **Before the review**, write down which part gives you the most doubts. Then run, without leaving `trabajo`:

   ```sh
   python3 ../laboratorio.py revisar
   ```

   It doesn’t use your databases: it creates others, cuts your migration, retries it and repeats it. Having predicted wrong isn’t a mistake. It doesn’t look at your order or your plan.

**To pick up again:** save `migrar.py`, `cuentas.txt` and the plan.

## 6. The bookbinding workshop (25 min)

On paper, without help. Fictional case: the code was written for the class.

A bookbinding workshop keeps its jobs (`trabajos`) in a database that’s at version 3 and has 120 rows. Its columns are title, pages and due date:

```sql
CREATE TABLE trabajos (
  id           INTEGER PRIMARY KEY,
  titulo       TEXT NOT NULL,
  paginas      INTEGER NOT NULL,
  entregar_el  TEXT NOT NULL
);
```

Rufina wrote migration 4, to record each job’s cover (`tapa`); `sin elegir` means “not chosen”:

```python
def migrar(ruta):
    con = sqlite3.connect(ruta)
    if con.execute("PRAGMA user_version").fetchone()[0] >= 4:
        return
    momento = datetime.now().strftime("%Y%m%d-%H%M%S")
    con.execute("VACUUM INTO ?", (str(Path(ruta).with_name(f"antes-de-4-{momento}.db")),))
    with con:
        con.execute("ALTER TABLE trabajos ADD COLUMN tapa TEXT NOT NULL DEFAULT 'sin elegir'")
        con.execute("PRAGMA user_version = 4")
```

On that computer, the `sqlite3` module opens a transaction on its own only before `INSERT`, `UPDATE`, `DELETE` or `REPLACE`.

The program in use today, the old one, does two things:

```python
con.execute("SELECT id, titulo, paginas, entregar_el FROM trabajos ORDER BY entregar_el, id")
con.execute("INSERT INTO trabajos VALUES (NULL, ?, ?, ?)", (titulo, paginas, entregar_el))
```

The new program does the same with the cover and names every column. Rufina wrote six sentences:

1. “If the process dies between the `ALTER` and the `PRAGMA`, the database is left as before: they’re inside the `with con`.”
2. “After a cut there, it’s enough to run the migration again.”
3. “The 120 jobs are going to say `sin elegir`, and none is going to be left as `NULL`.”
4. “The old program can go on showing the list with the migrated database.”
5. “The old program can go on adding jobs with the migrated database.”
6. “If the migration ended well, running it again doesn’t leave another copy.”

Hand in:

- each sentence, true or false, with the line that decides it; if it’s false, what would be seen;
- the changes you’d make in the migration and in the old program: write only the lines that change and where they go;
- the order of the steps for making the change, and what makes it different from the one for the repairs;
- this decision: they migrated on Tuesday, with everything already corrected, and on Thursday there are 9 more jobs. The new page shows the covers cut off, and in the database they’re fine. Do you go back to the copy?

**To pick up again:** save your ruling before opening the solution.

## Saved output

This is real output from this lab, run by its `probar.sh` on 26 December 2026 on Ubuntu 24.04, with the solution’s migration. Look at it only after predicting. In the copies, the date and time will be different.

**A. The practice database** (part 2, step 1):

```text
personas: 4, arreglos: 300, user_version: 0
```

```text
sql> SELECT count(*) FROM arreglos
count(*)
300
sql> PRAGMA user_version
user_version
0
```

**B. The three requests** (part 2, step 3). The last one answered nothing: it ended well.

```text
sql> ALTER TABLE arreglos ADD COLUMN prioridad TEXT
sql> SELECT prioridad, count(*) FROM arreglos GROUP BY prioridad
prioridad | count(*)
NULL | 300
```

```text
sql> ALTER TABLE arreglos ADD COLUMN prioridad TEXT NOT NULL
error: Cannot add a NOT NULL column with default value NULL
```

```text
sql> DELETE FROM arreglos
sql> ALTER TABLE arreglos ADD COLUMN prioridad TEXT NOT NULL
```

**C. The cut and what was left** (part 3, steps 1 and 2):

```text
Copy: antes-de-1.db
Corte, justo antes de / Cut, right before: PRAGMA user_version = 1
```

```text
sql> SELECT count(*) FROM arreglos
count(*)
300
sql> SELECT name FROM pragma_table_info('arreglos')
name
id
titulo
detalle
sector
estado
creado_por
creado_en
clave_operacion
sql> PRAGMA user_version
user_version
0
```

**D. The retry with the same name for the copy** (part 3, step 3). It’s the last line of the error:

```text
sqlite3.OperationalError: output file already exists
```

**E. With another name** (part 3, step 4):

```text
Copy: antes-de-1-20261226-185653.db
Migrated to version 1
```

```text
sql> SELECT count(*) FROM arreglos
count(*)
300
sql> SELECT prioridad, count(*) FROM arreglos GROUP BY prioridad
prioridad | count(*)
normal | 300
sql> PRAGMA user_version
user_version
1
```

**F. Once more** (part 3, step 5). There were three `.db` files and there were still three:

```text
Nothing to do: the database is already at version 1
```

**G. Both versions of the code with both databases** (part 4, step 4):

```text
código / code: viejo / old | base / database: vieja / old
  GET /arreglos: 200 | POST /arreglos: 303 | prioridad guardada / stored priority: sin columna / no column
código / code: viejo / old | base / database: nueva / new
  GET /arreglos: 200 | POST /arreglos: 303 | prioridad guardada / stored priority: normal
código / code: nuevo / new | base / database: vieja / old
  GET /arreglos: 500 | POST /arreglos: 500 | prioridad guardada / stored priority: nada / nothing
  error: no such column: prioridad
  error: table arreglos has no column named prioridad
código / code: nuevo / new | base / database: nueva / new
  GET /arreglos: 200 | POST /arreglos: 303 | prioridad guardada / stored priority: alta
```

**H. The following days and what isn’t in the copy** (part 5, steps 1 and 3):

```text
Listo. / Done.
```

```text
sql> SELECT id, titulo FROM arreglos WHERE id NOT IN (SELECT id FROM copia.arreglos)
id | titulo
301 | Caño roto
302 | Timbre mudo
303 | Enchufe suelto
304 | Pintura saltada
305 | Portón trabado
```

You write the second query, and its output is in the solution. If you can’t run it, look for it in `despues.py`: there you can see which two repairs change state.

> **Source:** [ALTER TABLE](https://www.sqlite.org/lang_altertable.html) and [PRAGMA](https://www.sqlite.org/pragma.html), from the SQLite project, in the public domain, are linked and read in part 1. Virtual environments, from the [Python tutorial](https://docs.python.org/3/tutorial/venv.html), which is only linked. Asking the application for a page without starting a server, from [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), from Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). The lab and the cases are our own.
