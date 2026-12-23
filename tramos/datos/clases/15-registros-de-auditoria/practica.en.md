---
original: 2586b022ed23
---
# A log you can believe

**Help allowed: documentation** in parts 1 to 4: the texts of the class, the two sources in part 1 and the PostgreSQL documentation. It’s for looking up how to write something, not for getting the prediction done. In part 5, **no help**. Everything is free and needs no account.

It’s 130 minutes in five parts. You can stop after any of them and continue another day with what you saved under “To pick up again”.

**Before running** each thing, write down what you expect to see. **Afterwards**, compare and explain the difference.

## 1. Two sources (20 min)

Open [Example 41.4](https://www.postgresql.org/docs/17/plpgsql-trigger.html), “A PL/pgSQL Trigger Function for Auditing”, in the PostgreSQL documentation. Read from the title of the example to the `CREATE TRIGGER`. Then open the [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), by OWASP, and read “Event attributes” and “Data to exclude”.

1. Fill in with the columns of `emp_audit`: which one says when, which one says who and which ones say what. Is there one that says where?
2. A salary goes from 5000 to 6000 and it’s the first change recorded. Which number ends up in `emp_audit`? Can you find out the other one by looking only at the log?
3. And what if the table already had another entry for the same person before that change? What would you be assuming if you used it?
4. The function in the example copies every column with `NEW.*`. If tomorrow someone adds an identity document number to the table, what may happen? Compare with “Data to exclude”.

If a page doesn’t open, answer with the readings of the class and note what you didn’t get to look at.

**To pick up again:** save the four answers.

## 2. Read the log and create it (30 min)

**Where.** On your Debian 13 virtual machine, as your regular user. If you don’t have the machine, read this part anyway: it says below what to do.

```sh
sudo apt install postgresql git python3
git clone https://github.com/pathsto/ciberseguridad.git
cd ciberseguridad/tramos/datos/labs/15-registros-de-auditoria
bash preparar.sh
```

`preparar.sh` creates a database of your own inside `trabajo/`. It runs as your user, opens no ports and doesn’t touch the one Debian installed. It comes with the `arboles` table from the readings and three roles: `duena`, `app` and `agente`.

To come in as a role, `bash base.sh entrar app`. To leave, `\q`. With `< file` at the end, it runs the statements in that file and shows each one above its result.

**Careful:** this database lets you in as any role without a password. That’s enough for practice because only your user can reach it. In a real database, with no way of checking who comes in, the `rol` column would say nothing.

**If something fails, don’t go on to the next step:**

- `No encontré PostgreSQL` (PostgreSQL not found): the package is missing. If `apt` gives an error, run `sudo apt update` and try again.
- `La base está apagada` (the database is stopped): it happens when you restart the machine. `bash base.sh encender`.
- `No se pudo crear la base` (the database couldn’t be created): read the message above it. If the folder is shared with your computer, clone the repository into your home folder on the virtual machine.
- `relation "cambios" already exists`: you had already created the log. Continue with point 3.
- `current transaction is aborted`: there was an error earlier. Find the first one and look at that.
- You want to start again: `bash base.sh apagar`, move `trabajo/` somewhere else and run `preparar.sh` again.

1. Open `registro.sql` and read all of it. It has four numbered parts. Without running anything, write down: what ends up in `riego_antes` when a tree is added, and why; on which line the decision not to copy the phone number is; what would happen without the line that starts with `REVOKE`.
2. Create the log with `bash base.sh registro`. It comes in as `duena` and runs that file.
3. Open `pasos/1-app.sql` and `pasos/2-agente.sql`. For each statement write **how many entries** it will leave and with which role. Some leave none.
4. Run both and look:

   ```sh
   bash base.sh entrar app < pasos/1-app.sql
   bash base.sh entrar agente < pasos/2-agente.sql
   bash base.sh entrar duena < pasos/3-mirar.sql
   ```

5. Compare with your list. Explain, with the statement that produced it: why there is an entry where the watering didn’t change, why a number is missing and why tree 99 isn’t there.

**Without a virtual machine:** do points 1 and 3. The results of all the statements are in `guardado/sesiones.txt`: open it only after writing your predictions, and read as far as the output of `3-mirar.sql`.

**To pick up again:** save your list of predictions and the explanations. Stop the database with `bash base.sh apagar`.

## 3. Try to change the log (30 min)

Each test is done **by coming in as the role**, the way the program would.

1. Read the ten attempts in `pasos/4-intentos.sql`. Make a table with five columns: attempt, what whoever does it is after, can `app`?, can `agente`? and what the database answered. Fill in the three in the middle before running.
2. Run them as each role.

   ```sh
   bash base.sh entrar app < pasos/4-intentos.sql
   bash base.sh entrar agente < pasos/4-intentos.sql
   ```

3. Look at the messages for attempts 5 and 6. Both say no, for different reasons. Which one could be allowed by using `GRANT` to give a permission on the table, and which one couldn’t?
4. Now the owner. Read `pasos/5-duena.sql` and write down what each `SELECT` will show. The three tests end in `ROLLBACK`, so nothing stays changed. Run it with `bash base.sh entrar duena < pasos/5-duena.sql` and write in one sentence what each one demonstrates.
5. Someone would rather not come in as each role: they come in as superuser and use `SET ROLE app`, which makes `app`’s permissions apply. Read `pasos/6-set-role.sql`, predict which role gets recorded and run it with `bash base.sh entrar postgres < pasos/6-set-role.sql`. What is that way of testing good for and what does it leave untested?
6. Write what you expect `bash check.sh` to say and run it. It repeats these tests and others. The answers for part 4 aren’t there yet: it’s normal for it to say so.

**Without a virtual machine:** make the predictions and compare them with `guardado/sesiones.txt`, one output at a time.

**To pick up again:** save the table of attempts and the output of `check.sh`.

## 4. Reconstruct and compare (30 min)

Some time went by at the boarding service: there were many changes and a complaint. Someone says their tree wasn’t watered like that when they left it.

```sh
bash base.sh ronda
```

That builds another database, `ronda`, with eight trees and random changes, different each time. It tells you which tree the complaint is about. It also leaves in `trabajo/ronda/` the tables as `.csv` files and `copia.csv`, a copy of `arboles` made **before** all the changes. **Don’t open the copy yet**, and don’t read how the round is made in `base.sh`.

Come in with `bash base.sh entrar duena ronda`. These two queries are enough; change the number to that of the tree you’re looking at:

```sql
SELECT id, nombre, riego FROM arboles ORDER BY id;
SELECT id, rol, operacion, riego_antes, riego_despues, telefono_cambio
FROM cambios WHERE arbol = 3 ORDER BY id;
```

**Without a virtual machine:** use the round in `guardado/ronda/`. They are the same files; `reclamo.txt` says which tree. You can open them with a text editor or a spreadsheet.

1. Reconstruct on paper the watering of the tree in the complaint, from today backwards, as in the first reading. Note at each step whether it fits.
2. Which entry changed the watering to today’s value, and with which role? Say which columns showed you.
3. Do the same check with the other trees. There is one, and only one, where a “before” isn’t the “after” of that tree’s previous entry. Which tree is it, and what is the number of the entry with that “before”?
4. One tree is no longer there. Reconstruct its row with whatever the log says. Which piece of data can’t you recover?
5. Fill in `respuestas.txt`, in the round’s folder. **Only now** open `copia.csv` and compare: the watering in the complaint and the row of the missing tree. Do they match? What does the copy add that the log didn’t have?
6. Check with `bash check.sh`. Without a virtual machine, from the lab folder, `python3 revisar.py guardado/ronda` (on Windows it may be `py`).
7. Write for Haydée, in five lines: what the tree in the complaint said when it arrived, which role left today’s value, what happened with the tree that doesn’t fit and what you **can’t** be sure of. There is also a gap in the numbers of `cambios`: say what can be concluded from it.

In `respuestas.txt` you’ll find these fields:

| Field | What to write |
| --- | --- |
| `riego_en_la_copia` | the watering in the complaint before all the changes |
| `anotacion_que_dejo_el_riego_de_hoy` | number of the entry that changed the watering to today’s value |
| `rol_de_esa_anotacion` | the role in that entry |
| `arbol_que_no_encaja` | the number of the tree that doesn’t fit |
| `primera_anotacion_que_no_encaja` | number of the entry whose “before” isn’t the “after” of the previous one: of the two that don’t match, the newer one |

**To pick up again:** save the reconstruction, `respuestas.txt` and your report.

## 5. The karts’ speed limit (20 min)

**No help** and on paper. Fictional case.

A karting track keeps each kart’s speed limit (`tope`) in the table `karts`. There are three roles: `mostrador`, used by the people at the front desk; `cronometro`, a timing program; and `taller`, the owner of the tables. A trigger records each change in `historial`, with a `SECURITY DEFINER` function that stores `session_user`. These are the permissions on `historial`:

| Role | Permissions on `historial` |
| --- | --- |
| `mostrador` | `SELECT`, `INSERT` |
| `cronometro` | none |
| `taller` | is the owner |

The copy from Sunday night and the table today, Tuesday:

| kart | limit in the copy | limit today |
| --- | --- | --- |
| 4 | 40 | 60 |
| 7 | 45 | 45 |
| 9 | 50 | 50 |

Everything there is in `historial` since Sunday:

| id | cuando | rol | kart | tope_antes | tope_despues |
| --- | --- | --- | --- | --- | --- |
| 21 | Monday 10:02 | mostrador | 4 | 40 | 45 |
| 22 | Monday 10:40 | cronometro | 7 | 45 | 35 |
| 24 | Monday 18:15 | mostrador | 7 | 35 | 45 |
| 25 | Monday 18:20 | cronometro | 4 | 55 | 60 |
| 26 | Tuesday 09:05 | mostrador | 9 | 50 | 50 |

The person at the front desk wrote:

> 1. Kart 4 was raised to 60 by the timing program: it’s recorded, and the log can’t be forged because a trigger writes it.
> 2. Entry 23 is missing. Someone at the front desk deleted it.
> 3. Nobody touched kart 7: the copy and the table say the same.
> 4. Berta was at the desk on Monday, so the 10:02 change is hers.

Hand in:

- a verdict on each point: what the evidence supports, what it doesn’t and why;
- what limit kart 7 and kart 4 had on Monday at 15:00, and how sure you are;
- which permission you would take away first, and whether that is enough to believe the log that is already written;
- what you would find out outside the database.

`check.sh` doesn’t check this part: compare with the solution once you have written yours.

**To pick up again:** save your verdict before opening the solution.

> **Sources:** the log is adapted from Example 41.4 in [Trigger Functions](https://www.postgresql.org/docs/17/plpgsql-trigger.html) and from “Writing SECURITY DEFINER Functions Safely” in [CREATE FUNCTION](https://www.postgresql.org/docs/17/sql-createfunction.html), PostgreSQL 17 documentation, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Changes: a different case, the earlier value, `session_user` and the phone column. Part 1 also follows the [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: our own questions. The cases, the data and the programs are our own.
