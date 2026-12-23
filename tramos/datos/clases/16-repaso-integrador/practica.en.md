---
original: 3aac709ae34a
---
# The hat workshop

**Help allowed: documentation.** Your notes, the class pages and the SQLite and PostgreSQL manuals. Use it to look up how something is written, not to be handed the diagnosis. Everything is free and needs no account.

**Before each test, write what you expect to see.** Then compare and explain the difference.

It’s 150 minutes in five parts. You can stop at the end of any of them. Parts 1 to 3 work on any computer. Parts 4 and 5 go on your Debian virtual machine; if you don’t have it, each one says what to do.

The whole class takes about five and a half hours. One way to split it: up to part 1, one day; parts 2 and 3, another; 4, 5 and the planted error, another. The final questions and the second database come later, on different days.

## 1. A list so you don’t forget (20 min)

Open OWASP’s [Database Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html) and read the whole “Creating Secure Permissions” section. It’s two short lists. *Least privilege* means giving only what is needed. *UAT* is a test environment for the people who will use the program. A *linked server* is a connection from one database to another.

1. Make a table with one row for each point on the first list: what it asks for, in your own words, and how you’d check it in a PostgreSQL database you don’t know. If it can’t be seen from inside the database, write whom you’d ask.
2. Add a row for each of the four finer levels on the second list. Which ones did you use in this stage?
3. The list names three permissions that are enough for most applications. Which one is missing for a program that enters new orders?

If the page doesn’t open, go on to part 2 and note that this one is pending.

**To pick up again:** keep the table. You’ll complete it in part 4.

## 2. Find what is wrong (35 min)

Fictional case. A workshop makes hats to order. It keeps felt pieces on a shelf and records everything in a database:

| Table | What a row says |
| --- | --- |
| `fieltros` (felts: `codigo`, `color`, `compradas`, `quedan`) | so many pieces of this felt were bought (`compradas`) and so many are left on the shelf (`quedan`) |
| `clientes` (customers: `id`, `nombre`, `telefono`) | this person orders hats |
| `encargos` (orders: `id`, `talon`, `dia`, `cliente`, `fieltro`, `piezas`, `estado`) | on that day, this person ordered a hat that takes so many pieces; it is `pendiente` (pending) or `armado` (made) |
| `salidas` (withdrawals: `encargo`, `piezas`) | to make this order, so many pieces were taken off the shelf |

Renata, the owner, says this always has to be true:

- **A.** The counter writes each order in a numbered paper order book. Each slip number (`talon`) belongs to a single order and is entered only once. Orders taken by the agent, a program that answers messages, have no slip.
- **B.** One person can place two identical orders on the same day. They get different slip numbers.
- **C.** Making an order is three changes that go together: record the withdrawal, subtract those pieces from `quedan` and set the order to `armado`. If a piece tears on the hat block, another one is taken, so more pieces may go out than were ordered.
- **D.** Pieces reach the shelf only through a purchase, which adds the same amount to `compradas` and to `quedan`. They leave only to make an order.

The database has **more than one fault**. We won’t tell you how many.

**What you need.** A terminal and Python 3.8 or later, with SQLite 3.35 or later (`python3 -c "import sqlite3; print(sqlite3.sqlite_version)"`). If you don’t have the path yet, first run `git clone https://github.com/pathsto/ciberseguridad.git`.

```sh
cd ciberseguridad/tramos/datos/labs/16-repaso-integrador
bash preparar.sh
```

On Windows without Bash, `py sombreros.py preparar` replaces `bash preparar.sh`, `py sombreros.py revisar` replaces `bash check.sh`, and wherever it says `python3` use `py`. For another database, `py sombreros.py preparar 2`. Don’t read `sombreros.py` or `mantenimiento/`: the answers are in there. The programs print their messages in Spanish; the English for the ones you need is given below.

`preparar.sh` shows how many pieces Renata counted by hand and leaves in `trabajo/` the database, `sombrereria.db`, and an untouched copy, `original.db`.

1. **Baseline.** This program does seven everyday things in a copy in memory: the database doesn’t change. Write what you expect from each one and run it:

   ```sh
   python3 sombreros.py usar
   ```

   `entra` means the database accepts it and `no entra` that it refuses it. In order, it tries to: enter an order with a new slip number; enter two orders without a slip; enter two identical orders with different slips; make a pending order, with its three changes; enter an order for a customer who doesn’t exist; leave a negative number of pieces; enter an order with a slip number already used. Mark which one contradicts one of Renata’s rules. Keep the output: you’ll compare it.

2. **One query per rule.** Look at each table and then turn A, C and D into queries that return only what **breaks** the rule. C takes at least two. For D, compare per felt what was bought, what is left and what went out. This is how you run them, with foreign keys already switched on:

   ```sh
   python3 sombreros.py correr trabajo/sombrereria.db "SELECT * FROM fieltros"
   ```

3. For each query that returns something, decide whether **that** breaks the rule. Some rows may look like a fault and be fine.
4. For each query that returns nothing, show that it could: make a copy, `cp trabajo/sombrereria.db trabajo/prueba.db`, break the rule there and run it again.
5. Write a diagnosis for each fault: which rule is broken, in which rows, which change was missing or extra, what shows it and what can’t be known. Use Renata’s count.
6. Fill in the first four fields of `trabajo/dictamen.txt` and run `bash check.sh`. Look only at those four. The rest isn’t there yet: it’s normal for it to say `MAL` (wrong) or `falta` (missing). The four fields are: the repeated slip number (`talon_repetido`), the order that is extra (`encargo_que_sobra`), the felt whose operation was left half done (`fieltro_a_medias`) and the change that is missing (`cambio_que_falta`), which is `salida` (the withdrawal), `descuento` (the subtraction) or `estado` (the status).

**If something fails:**

- `Ya existe trabajo/` (it already exists): you had already prepared it. Go on with what’s there, or move that folder somewhere else.
- `no such table` or `no such column`: look at the names in `tablas.sql`.
- A field says `MAL` and you can’t see why: go back to the rule. If you’re stuck for more than ten minutes, open the solution and read only that fault.

**To pick up again:** keep the queries, the diagnoses and the output of `usar`.

## 3. Repair the data (30 min)

1. For each fault write **two** repairs that would leave your query empty. Which one tells what happened? How do you know?
2. Write what you expect to see: how many rows each change will touch and which ones, and how many rows each table will have at the end.
3. Complete `trabajo/reparar.sql`. It has three places: the order that is extra, the change that was missing and the rule that would have stopped the repeat. The form for adding a `UNIQUE` rule to a table that already exists is given; you choose the column. Use `RETURNING` to see what you touched.
4. Try it first in a copy:

   ```sh
   cp trabajo/original.db trabajo/prueba.db
   python3 sombreros.py correr trabajo/prueba.db trabajo/reparar.sql
   ```

   If everything went as you expected, run it on `trabajo/sombrereria.db`, **once only**. A change that subtracts, if repeated, subtracts twice. If you made a mistake, `cp trabajo/original.db trabajo/sombrereria.db` and start over.
5. Run `python3 sombreros.py usar` again and compare it with the baseline. Which line had to change? Did any other change?
6. Write what you expect from `bash check.sh` and run it. Only the last four fields of the `dictamen` should be left.
7. Two more tests, in new copies of `original.db`. What does the database answer if you add the rule **before** deleting the extra order? And if you delete the other one of the two?
8. The pieces left could be calculated by subtracting the withdrawals from the purchases. Is there any of today’s faults that couldn’t exist without the `quedan` column? Which other fault would stop being possible, and what would be lost?

**To pick up again:** keep `reparar.sql` and the output of `check.sh`.

## 4. Review the permissions (35 min)

The database the workshop uses is in PostgreSQL and has the same rows, with the same faults. On your virtual machine, with your regular account:

```sh
sudo apt install postgresql python3 git
cd ciberseguridad/tramos/datos/labs/16-repaso-integrador
bash servidor.sh iniciar
. trabajo/entorno
```

If you did the earlier parts on another computer, clone the path on the virtual machine if it isn’t there yet and, in the lab folder, run `bash preparar.sh` with the same database number before `servidor.sh`. Then bring your `reparar.sql`, `dictamen.txt` and `sombrereria.db`, already repaired, into `trabajo/`: `check.sh` needs them.

The script sets up a server of your own inside `trabajo/`. It opens no ports and doesn’t touch the one Debian installs. It lets you in as any role without a password, because only your account can reach it: don’t copy that on a real server. Repeat `. trabajo/entorno` in each new terminal; it makes `psql` enter `sombrereria` as `postgres`, the superuser.

This is what each one needs. Nobody else gets permissions:

- **`duenio`** (owner) owns the tables. Nobody uses it for everyday work.
- **`mostrador`** (counter) is the program for the people who serve customers. It sees all the tables. It adds and corrects customers and orders, corrects the pieces of felt and records withdrawals. It deletes nothing.
- **`informe`** (report) sees the felts, the orders, the withdrawals and the customers’ names. It doesn’t see phone numbers or change anything.
- **`agente`** (agent) sees the felts, the orders and the customers’ names. It enters orders with customer, felt and pieces, and nothing else. It doesn’t decide the status.
- The names without phone numbers are in the view `clientes_sin_telefono`.

1. **Before looking at the database**, make the table of what each role can do on each table and on the view.
2. See what is there: the roles, the owner of the database, the tables and the permissions.

   ```sh
   psql -X -c "\du"
   psql -X -c "SELECT datname, pg_get_userbyid(datdba) AS duenio FROM pg_database WHERE datname = 'sombrereria'"
   psql -X -c "\dtv"
   psql -X -c "\dp"
   ```

   Compare `\dp` with your table, line by line, including the *Column privileges* column. There is **one** extra permission.
3. Write which attempt proves it and which code you expect. Run it with `bash intentar.sh <role> "<statement>"`, which comes in as that role and undoes the change. Do the same test with another role that doesn’t have it.
4. **Baseline.** `python3 sombreros.py usar postgres` does sixteen tasks, each as the role that needs it, and undoes them. Which code do you expect in all of them? Keep the output.
5. Write the repair in `trabajo/permisos.sql` and run both as `duenio`:

   ```sh
   psql -X -v ON_ERROR_STOP=1 -U duenio -f trabajo/reparar.sql
   psql -X -v ON_ERROR_STOP=1 -U duenio -f trabajo/permisos.sql
   ```

   `reparar.sql` is the same file as in part 3. If a line fails, `psql` stops and nothing is left: correct it and run it again.
6. Repeat the attempt from step 3 and the sixteen tasks. What changed and what didn’t?
7. Fill in the three permission fields in `dictamen.txt`: the role with the extra permission (`rol_con_permiso_de_mas`), the table it is on (`tabla_de_ese_permiso`) and the permission (`permiso_de_mas`), by its name, such as `SELECT`, not the letter in `\dp`. Go back to your table from part 1 and put **met**, **not met** or **can’t be seen from here** on each row, with the output that shows it.
8. Somebody says: “The extra permission explains the operation that was left half done.” Answer with what you know.

**If something fails:** `No encuentro PostgreSQL` means the package is missing. `connection to server on socket … failed` means the server is off or you haven’t loaded `trabajo/entorno` in that terminal. If `. trabajo/entorno` doesn’t exist, run `iniciar` first.

> **Without a virtual machine.** Do step 1. Open `guardado/1/1-permisos.txt`, which has the output for step 2, and look for the extra permission. Then read only the commands in `guardado/1/2-intentos.txt`, predict the code of all eleven and compare. Write the `REVOKE` on paper. `guardado/1/4-despues.txt` has the tasks and the attempts after the repair. Do steps 7 and 8.

**To pick up again:** keep the table, both outputs of `usar postgres` and `permisos.sql`. `bash servidor.sh parar` switches the server off without losing anything.

## 5. Test the copy (30 min)

Every night a program leaves a `copia.sql`. The one in `trabajo/copia.sql` was made before your repairs. Renata says it has never given an error.

1. Write what you’ll compare to say that the copy is complete, and where you’ll start.
2. Restore it into a new database, with the two safeguards you already know. `> /dev/null` hides the normal notices, not the errors:

   ```sh
   createdb -T template0 ensayo
   psql -X -q -v ON_ERROR_STOP=1 -1 -d ensayo < trabajo/copia.sql > /dev/null; echo "código: $?"
   ```

3. What does that code prove? Compare what each database has, with `-d sombrereria` and with `-d ensayo`:

   ```sh
   psql -X -d ensayo -c "\dtv"
   ```

4. Note everything that is missing, not just the first thing you see, and what would be lost if you had to go back to this copy tomorrow. Does the copy have the faults in the data too?
5. Make a new copy of the whole database, now repaired, and restore it into another one:

   ```sh
   pg_dump -d sombrereria > trabajo/copia-nueva.sql
   createdb -T template0 ensayo2
   psql -X -q -v ON_ERROR_STOP=1 -1 -d ensayo2 < trabajo/copia-nueva.sql > /dev/null; echo "código: $?"
   ```

6. Compare the rows of each table. This does one; repeat it for the other three. `iguales` means they match:

   ```sh
   diff <(psql -X -At -d sombrereria -c "SELECT * FROM salidas ORDER BY 1") \
        <(psql -X -At -d ensayo2 -c "SELECT * FROM salidas ORDER BY 1") && echo iguales
   ```

7. Fill in the last field of the `dictamen`: the table missing from the copy. Write what you expect from both and run them:

   ```sh
   bash check.sh
   bash check.sh postgres
   ```

   The second one checks the data, each role’s permissions and that `ensayo2` is the same as `sombrereria`.
8. Only now open `trabajo/pg/como-se-copia.txt`. Why did that command never give an error? What would happen the next time the workshop adds a table?
9. Write Renata a ten-line report: what was wrong, how you know, what you changed, what you checked still works and what can’t be known.

> **Without a virtual machine.** Do step 1. Read `guardado/1/3-copia.txt` one command at a time, covering the output, and answer steps 3 and 4. The rest of `guardado/1/4-despues.txt` has the new copy and the check. You do run `bash check.sh` yourself: it checks the whole `dictamen` and your SQLite database.

**To pick up again:** keep `dictamen.txt` and the report. Switch the server off with `bash servidor.sh parar`.

> **Source:** part 1 follows “Creating Secure Permissions”, from OWASP’s [Database Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: our own questions. The `psql` and `pg_dump` options are the ones from classes 13 and 14. The case, the data and the programs are our own.
