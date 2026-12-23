---
original: 489e4116a877
---
# Copy, break and restore

**Help allowed: documentation** in parts 1 to 3 and 5 to 7: the class texts, the two sources you read and the SQLite and PostgreSQL manuals. It's for looking up how something is written, not for being handed the prediction. In part 4, **no help**. Everything is free and needs no account.

It's 172 minutes in two sections, meant for different days:

- **Section 1, SQLite** (parts 1 to 4, 92 minutes). It can be done in full on any computer.
- **Section 2, PostgreSQL** (parts 5 to 7, 80 minutes). It goes on a virtual machine of your own with Debian. If you don't have one, the end says what to do.

**Before running** each thing, write what you expect to see. **Afterwards**, compare and explain the difference.

## 1. Reading how a copy gets ruined (12 min)

Open [How To Corrupt An SQLite Database File](https://www.sqlite.org/howtocorrupt.html) and read §1.2 and the list in §1.4. *Rollback journal* is the `-journal` file and *live database*, a database in use.

1. What can a copy made in the middle of a transaction contain? Write it in your own words.
2. Name the safe ways it gives. Under what condition is it also safe to simply copy the file?
3. When does it say the `-journal` or `-wal` file has to be copied too?
4. Which action in the §1.4 list is someone doing when they run `cp club.db copia.db` during a write?

If the page doesn't open, go on to part 2 and note that this one is pending.

**To pick it up later:** save the four answers.

## 2. Three moments of a write (30 min)

Fictional case. An orchid house records its 600 plants (`plantas`) and their flowerings (`floraciones`). Every so often it fertilises **all of them** in a round (`ronda`), and the program writes the round number on all 600 inside a single transaction. They're all in round 7 and today it's time for 8. House rule: if the database is fine, every plant has the same round.

**What you need.** Python 3.8 or newer and, if you have it, the `sqlite3` shell 3.27 or newer. If you don't have the path, run `git clone https://github.com/pathsto/ciberseguridad.git`. Open **two terminals** and, in both, go into the lab folder:

```sh
cd ciberseguridad/tramos/datos/labs/14-copias-que-se-restauran
```

In the first one, prepare the databases and start the orchid house program:

```sh
bash preparar.sh
python3 orquideas.py usar
```

The program stops at three moments (“Momento 1”, “2” and “3”) and waits for Enter. While it waits, you work in the **second** terminal.

**Choose one route** for talking to the databases and always use it. With the shell:

```sh
sqlite3 trabajo/orquideario.db "VACUUM INTO 'trabajo/copia-1.db'"
sqlite3 -readonly -list trabajo/copia-1.db < mirar.sql
```

Or with Python, if you don't have it:

```sh
python3 orquideas.py correr trabajo/orquideario.db "VACUUM INTO 'trabajo/copia-1.db'"
python3 orquideas.py correr trabajo/copia-1.db mirar.sql
```

`mirar.sql` runs `integrity_check`, counts the rows of each table and says how many plants are in each round.

1. Copy this table and fill in the second column **before** touching anything:

| Copy | Which rounds I expect | Which rounds it gave | Did that state exist for the database? |
| --- | --- | --- | --- |
| Moment 1, with `cp` | | | |
| Moment 1, with `VACUUM INTO` | | | |
| Moment 2, with `cp` | | | |
| Moment 2, with `VACUUM INTO` | | | |
| Moment 3, with `cp` | | | |

2. **Moment 1.** Make both copies: `cp trabajo/orquideario.db trabajo/cp-1.db` and `VACUUM INTO 'trabajo/copia-1.db'`. Only then, Enter in the first terminal.
3. **Moment 2.** Run `ls -l trabajo` and look for the file that wasn't in the `preparar.sh` list. Copy with `cp` to `trabajo/cp-2.db` and try `VACUUM INTO 'trabajo/copia-2.db'`. Note what it answered and whether a file was left. Enter.
4. **Moment 3.** Copy with `cp` to `trabajo/cp-3.db`. Enter, and let the program finish: after the round it makes other changes.
5. Run `mirar.sql` on each copy and complete the table.
6. Answer:
   - Which lines of the `cp-2.db` output look normal? Which one gives it away, and what do you have to know about the orchid house to notice?
   - `cp-1.db` came out fine. Does it prove you can copy with `cp` while the program works?
   - What would have happened with a script that uses `cp` if `VACUUM INTO` fails?

**If something fails, don't go on to the next step:**

- `command not found` with `sqlite3`: use the Python route.
- `near "INTO": syntax error`: your SQLite is older than 3.27. Try the other route.
- `output file already exists`: that copy is already made. Choose another name; don't delete the earlier one without looking at it.
- `cp-2.db` gives a single round: check whether you copied while the screen said “Momento 2”. If so, your version of SQLite wrote in a different way: note it and use the output in the solution for point 6.
- You missed a moment: stop the program with Ctrl+C, move `trabajo/` somewhere else and start with `bash preparar.sh`.

**To pick it up later:** save the table and don't delete `trabajo/`.

## 3. Restoring and counting what's missing (25 min)

Imagine you have to go back to `copia-1.db`.

1. **Who can read it.** Run `ls -l trabajo` and compare the permissions of `orquideario.db` and `copia-1.db`. Who can open the copy and not the original? Make it the same with `chmod 600 trabajo/copia-1.db`. For the new files of a terminal to be born closed, run `umask 077` first. On Windows without WSL, skip this point.
2. **Restore into a new database.** `cp trabajo/copia-1.db trabajo/restaurada.db`. Why is `cp` safe here?
3. **The rules.** Read `crear.sql`. Predict what happens with each bad row and try them in `restaurada.db`, never in the original:

   ```sql
   INSERT INTO plantas VALUES (700, 'Miltonia', 'oeste', 7);
   PRAGMA foreign_keys = ON; INSERT INTO floraciones VALUES (70, 9999, '2026-10-01');
   ```

   `PRAGMA foreign_keys = ON` is needed in each connection: SQLite doesn't check foreign keys (that the plant exists) unless you ask it to.
4. **What would be lost.** Run `mirar.sql` on `restaurada.db` and on `orquideario.db`. Which counts changed and which stayed the same? Write whether you can claim that table didn't change.
5. Now compare the contents. With the shell, save each table of each database to a file and compare them with `diff`:

   ```sh
   sqlite3 -readonly -list trabajo/restaurada.db "SELECT * FROM floraciones ORDER BY id" > trabajo/antes.txt
   sqlite3 -readonly -list trabajo/orquideario.db "SELECT * FROM floraciones ORDER BY id" > trabajo/ahora.txt
   diff trabajo/antes.txt trabajo/ahora.txt
   ```

   The lines with `<` are only in the copy and the ones with `>`, only in today's database. Do the same with `plantas`. Write the full list of what would happen if `restaurada.db` replaced the original. Include what **would come back**, not just what would be lost.
6. Write what you expect from `bash check.sh` and run it. It checks `copia-1.db`, `restaurada.db` and that the original is still as the program left it. `bien` means correct; if it says `MAL` (wrong), the reason is next to it, in Spanish.

**To pick it up later:** save the list from point 5 and the output of `check.sh`.

## 4. The cider house (25 min)

**No help.** Fictional case. A cider house keeps three tables in a SQLite database: `tanques` (tanks: `id`, `litros`), `barricas` (barrels: `id`, `manzana`, the apple variety, and `litros`) and `mediciones` (measurements: `id`, `barrica`, `densidad`, the density). This is what is known:

- Since Monday no cider has come in or gone out: between tanks and barrels there are **6000 litres**.
- On Tuesday night 800 litres were moved from tank 1 to barrels 1 to 8. The program recorded it in a single transaction.
- On Wednesday at 10:00, someone wanted to correct the apple variety of barrel 14 and forgot to say which one: every barrel ended up with the same. They noticed today, Thursday.
- Measurements are added every day, with an increasing `id`. They are never deleted or corrected.

In `trabajo/sidreria/` there are today's database and three copies:

| File | When and how |
| --- | --- |
| `lunes.db` | Monday at 22:00, with `VACUUM INTO` |
| `martes.db` | Tuesday at 22:00, with `cp` and the program open |
| `miercoles.db` | Wednesday at 22:00, with `VACUUM INTO` |
| `hoy.db` | The one in use |

The variety of each barrel has to be recovered. With queries of your own, without changing any of the four files, hand in:

- a verdict on each copy: what it's good for, what it isn't and which output shows it;
- which one you'd restore and where;
- what would be lost, with amounts, if that copy replaced `hoy.db` entirely;
- a repair that loses less, explained in words;
- what remains unproven.

To add up a column you use `SELECT SUM(litros) FROM tanques;`, and to see the different values, `SELECT DISTINCT manzana FROM barricas;`. `check.sh` doesn't review this part: compare with the solution once your verdict is written.

**To pick it up later:** section 1 ends here. Save the verdict, the list from part 3 and the table from part 2. Section 2 doesn't use these files: you can start it another day.

## 5. Two practice servers (25 min)

Open [§25.1, SQL Dump](https://www.postgresql.org/docs/17/backup-dump.html). Read the introduction, §25.1.1 and §25.1.2. A *dump* is the backup that `pg_dump` writes.

1. What has to exist before restoring, and what happens if it doesn't?
2. What does `psql` do after an error? Note the two ways of changing that and the state each leaves the database in.
3. What does `pg_dumpall` save that `pg_dump` doesn't?

Now, on your virtual machine and with your regular account:

```sh
sudo apt install postgresql
cd ciberseguridad/tramos/datos/labs/14-copias-que-se-restauran
bash postgres/servidor.sh iniciar
. trabajo/pg/entorno
umask 077
```

The script sets up two servers of your own: `origen` (origin), with the orchid house already loaded in PostgreSQL, and `nuevo` (new), empty, which plays the part of a freshly installed machine. They open no ports: you reach them through a folder only your account can open. That's why they let you in with any role and no password, something you'd never do on a real server. They don't use the one Debian installs.

`. trabajo/pg/entorno` defines where each one is, `$ORIGEN` and `$NUEVO`, and makes you go in as `postgres`, the administrator role. Repeat it along with `umask 077` in every terminal you open.

4. Look at the tables, their owners and their permissions:

   ```sh
   psql -X -h "$ORIGEN" -d orquideario -c "\dt" -c "\dp"
   ```

   In the permissions column, `orq_app=arw/orq_duenio` reads “to `orq_app`, `orq_duenio` gave these”. Each letter is a permission: `r` read, `a` add, `w` modify, `d` delete. Make a table with what each role can do on each data table.

**If something fails:**

- `No encuentro PostgreSQL` (PostgreSQL not found): check whether `apt` finished properly.
- Your account can't use `sudo`: install the package from a root terminal opened with `su -`. The rest goes with your account.
- `No arrancó` (it didn't start): read the log file the message names.
- `connection to server on socket … failed`: the environment isn't loaded in that terminal, or the server is stopped. Run `iniciar` again, and then the environment.

**To pick it up later:** save the permissions table. `bash postgres/servidor.sh parar` shuts them down without losing anything, and `iniciar` turns them back on.

## 6. Restoring on a machine with no history (25 min)

1. Copy the database and open the file with `less`. Look for a `CREATE TABLE` line, a `COPY`, an `OWNER TO` and a `GRANT`. What would someone who got hold of this file see?

   ```sh
   pg_dump -h "$ORIGEN" -d orquideario > trabajo/copia.sql
   ```

2. Write what you expect to fail and restore into a new database on the new server, timing it:

   ```sh
   createdb -h "$NUEVO" -T template0 ensayo
   time psql -X -q -h "$NUEVO" -d ensayo < trabajo/copia.sql
   echo $?
   ```

   `echo $?` shows the exit code. What would a script that only looks at that number say?
3. **Rows.** Save each table of each database and compare them with `diff`, as in part 3:

   ```sh
   psql -X -At -h "$ORIGEN" -d orquideario -c "SELECT * FROM plantas ORDER BY id" > trabajo/plantas-origen.txt
   psql -X -At -h "$NUEVO" -d ensayo -c "SELECT * FROM plantas ORDER BY id" > trabajo/plantas-ensayo.txt
   diff trabajo/plantas-origen.txt trabajo/plantas-ensayo.txt
   ```

4. **Constraints.** Compare `\d floraciones` in both databases (`psql … -c "\d floraciones"`). Then try a bad row in `ensayo`: `INSERT INTO floraciones VALUES (9, 99, '2026-10-01')`.
5. **Permissions.** Run `\dt` and `\dp` in `ensayo` and compare with your table. Then go in with the read role in each database, adding `-U orq_lectura`, and count the plants.
6. Write three lines: what travelled, what didn't and which command in the file failed in each case.

**To pick it up later:** save the three lines, the time and `trabajo/copia.sql`.

## 7. Restoring properly and saying what was lost (30 min)

1. Copy the roles and keep yours. The full file includes `postgres`, which already exists on the new server:

   ```sh
   pg_dumpall -h "$ORIGEN" --roles-only > trabajo/roles.sql
   grep "ROLE orq_" trabajo/roles.sql > trabajo/roles-orq.sql
   ```

   Open `roles-orq.sql`. What does the `orq_app` line have that means you must look after this file?
2. Create them on the new server:

   ```sh
   psql -X -q -v ON_ERROR_STOP=1 -h "$NUEVO" -d postgres < trabajo/roles-orq.sql
   ```

   Before going on, predict: can `orq_lectura` now count the plants in `ensayo`? Try it and explain the message.
3. Restore into **another** database, `ensayo2`, with both protections, and repeat the three comparisons from part 6:

   ```sh
   createdb -h "$NUEVO" -T template0 ensayo2
   time psql -X -q -v ON_ERROR_STOP=1 -1 -h "$NUEVO" -d ensayo2 < trabajo/copia.sql
   echo $?
   ```

4. **One difference is left** that `\dp` doesn't show. Try `SELECT 1` with `orq_app`, `orq_lectura` and `orq_visita` in `orquideario` and in `ensayo2`. When you find it, look in `postgres/orquideario.sql` for the two commands that explain it and run them on `nuevo` with the name `ensayo2`.
5. Write what you expect from `bash check.sh postgres` and run it. It compares `ensayo2` with what the original had when it was copied.
6. **What would be lost.** The afternoon goes by in the orchid house:

   ```sh
   psql -X -q -h "$ORIGEN" -d orquideario < postgres/despues.sql
   ```

   Without opening that file, compare the two tables of `orquideario` with those of `ensayo2` and write what would be lost and what would come back.
7. Note how long each restore took and two reasons why that number can't be used to promise how long a real database would take.
8. Shut the servers down: `bash postgres/servidor.sh parar`.

**To pick it up later:** save the output of `check.sh postgres`, the list from point 6 and the times.

**If you don't have the virtual machine:** open `postgres/salidas.txt`. It has the outputs of these same commands, in sections A to F, run with PostgreSQL 16. Cover each output, predict it and use it to answer the questions in parts 6 and 7. The times remain unmeasured: write that down.

> **Source:** part 1 follows [How To Corrupt An SQLite Database File](https://www.sqlite.org/howtocorrupt.html), SQLite documentation, public domain. Parts 5 to 7 follow [§25.1](https://www.postgresql.org/docs/17/backup-dump.html) of the PostgreSQL 17 documentation, and the permission letters, [§5.8](https://www.postgresql.org/docs/17/ddl-priv.html), © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Changes: our own questions, cases and programs.
