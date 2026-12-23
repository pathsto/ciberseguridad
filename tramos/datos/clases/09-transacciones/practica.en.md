---
original: 2036decd9dd8
---
# Cutting a move in half

The practice adds up to 155 minutes in five parts. You can stop at the end of any of them: the “To pick up later” note says what to keep so you can carry on another day.

**Help allowed: documentation** in parts 1 to 4: the class texts, the lab’s README and the linked pages. It’s for looking up how something is written, not for being given the result. In part 5, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**What you need:** Python 3.8 or later and a SQLite shell, which can be `sqlite3` or, from Python 3.12 on, `python3 -m sqlite3`. Any computer will do. On Windows, where it says `python3` try `py`. Everything happens in files on your machine, with made-up data.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README. `python3 taller.py nueva` takes the database back to the start whenever you like and doesn’t touch your program.

**A short glossary.** There’s a single lab for both languages, so its words and messages stay in Spanish. These are the ones you’ll need to read:

| In the lab | Meaning |
| --- | --- |
| `taller`, `nueva`, `ver`, `caso`, `revisar` | workshop, new, show, case, review |
| `mover`, `cambiar`, `cortar` | move, change, cut |
| `sede`, `gubias`, `ganchos`, `suma` | site, gouges, hooks, sum |
| `galpon`, `plaza` | shed, square |
| `desde`, `hacia`, `cuantas` | from, to, how many |
| `Corte entre los dos cambios.` | Cut between the two changes. |
| `La base rechazó el cambio en` | The database rejected the change at |
| `No hay ninguna fila para la sede` | There’s no row for the site |
| `Traslado terminado.` | Move finished. |
| `entran_en_el_tablero`, `no_quedan_negativas` | they fit on the board, none are left negative |
| `bien`, `REVISAR`, `quedó` | right, REVIEW, what was left |
| `cortado antes de` | cut off before |
| `Instrucciones que le llegaron a la base` | Statements that reached the database |
| `un traslado que entra justo` | a move that just fits |
| `no hay ganchos para tantas`, `no tiene tantas para dar` | there aren’t enough hooks, it doesn’t have that many to give |
| `está mal escrita` | is misspelled |
| `Para revisar:` | To review: |
| `Todo o nada en todas las pruebas.` | All or nothing in every test. |
| `traslados` | moves |

## 1. What two manuals say (20 min)

1. In the PostgreSQL documentation, read [“Transactions”](https://www.postgresql.org/docs/17/tutorial-transactions.html), up to where it starts talking about savepoints. Then, §2 of SQLite’s [“Transaction”](https://www.sqlite.org/lang_transaction.html), without subheadings 2.1 to 2.3.
2. Answer in your own words and copy the sentence that supports it:
   - What happens in each one if you run a statement without `BEGIN`?
   - Besides `COMMIT` and `ROLLBACK`, what else ends a transaction in SQLite?
   - PostgreSQL warns about something regarding the libraries that programs use. What is it, and why does it matter to you before testing with Python?
3. In the bank example there are four `UPDATE`s. Choose one and say which total would stop matching if only that one were missing.

**To pick up later:** keep the three sentences.

## 2. The cut, without and with a transaction (35 min)

1. Get the lab. With Internet, `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings the repository. Go into `ciberseguridad/tramos/datos/labs/09-transacciones` and run:

   ```sh
   python3 taller.py nueva
   python3 taller.py ver
   ```

   It has to show 20 at the shed, 10 at the square and a sum of 30. In `trabajo/` you now have the database, `gubias.db`, and your copy of the program, `mover.py`.
2. Open `trabajo/mover.py` and read all of it. You don’t need to know how to write it. `import` brings in tools that already come with Python. Each `?` is a place where the database puts one of the values that come after. `try` and `except` mean “try this, and if the database rejects it, do this other thing.” Mark the two changes and the place of the cut.
3. **The prediction.** Write down what `ver` will show after each of these two commands, starting both with the new database:

   ```sh
   python3 trabajo/mover.py galpon plaza 4
   python3 trabajo/mover.py galpon plaza 4 --cortar
   ```

   `--cortar` kills the program between the two changes, without giving it time for anything else.
4. Check: the first one, `ver`, `nueva`, the second one, `ver`. How many gouges are missing? Does any message say that they’re missing?
5. Add two lines to `trabajo/mover.py`: `con.execute("BEGIN")` right before the first change and `con.execute("COMMIT")` right after the second. Don’t touch anything else.
6. Predict and repeat step 4. After the cut, and **before** `ver`, look at which files are in `trabajo/`. Finish with a move without a cut and see what happened to the file you didn’t expect.

**To pick up later:** keep your table with the four runs and your `mover.py`.

## 3. A constraint in the middle (30 min)

This part goes in the shell, without your Python program in between. The square has 15 hooks.

1. With the new database, open the shell: `sqlite3 trabajo/gubias.db`, or `python3 -m sqlite3 trabajo/gubias.db`. Type one statement per line, with its semicolon, and press Enter after each one:

   ```sql
   BEGIN;
   UPDATE sedes SET gubias = gubias - 6 WHERE sede = 'galpon';
   UPDATE sedes SET gubias = gubias + 6 WHERE sede = 'plaza';
   SELECT sede, gubias FROM sedes;
   ```

   **Before the `SELECT`**, write down which two numbers you expect.
2. Without closing the shell, open another terminal in the same folder and run `python3 taller.py ver`. Why don’t they match? Which of the two is saved?
3. Go back to the shell. Type `BEGIN;` again. What does the message tell you about the transaction?
4. Predict what’s left if you now type `COMMIT;`. Do it, exit with `.quit` and check with `ver`.
5. Take the database back to the start and repeat steps 1 and 3, but finish with `ROLLBACK;`. Then type `COMMIT;` and read the message. Exit with `.quit` and check with `ver`.
6. Once more, with the new database and the shell opened again: the first three statements, and `.quit` without closing the transaction. What’s left?

**To pick up later:** keep the output of the three endings, with what you had predicted.

## 4. Let the program decide (40 min)

1. With the new database and your `mover.py` from part 2, the one that already has `BEGIN` and `COMMIT`, predict and run each request. Take the database back to the start before each one:

   ```sh
   python3 trabajo/mover.py galpon plaza 6
   python3 trabajo/mover.py galpon plasa 4
   python3 trabajo/mover.py plaza galpon 12
   ```

   For each one write down what was left, what the sum is and what the program said in its last line.
2. On paper, write the missing rule: what has to be true to run `COMMIT`, and what’s done if it isn’t.
3. Correct `trabajo/mover.py`. `cambiar` already returns `True` if it changed one row and `False` if not, but nobody uses that answer. The program has to end in `ROLLBACK` when something went wrong, and in that case it can’t say “Traslado terminado.”
4. **Before checking**, write down which test you have the most doubts about. Run `bash check.sh`, or `python3 taller.py revisar` if you don’t have Bash. It tests your program with five requests, on temporary databases and with different numbers each time. It also cuts it off before each statement. It doesn’t give the answer: it shows what was left and which statements reached the database.
5. If it says “REVISAR,” look in the list of statements for the one that’s extra or missing before touching the code. You’re done when it says “Todo o nada en todas las pruebas.”
6. Run the three requests from step 1 again and compare with your table.

**To pick up later:** keep your rule, your `mover.py` and the final output of `check.sh`.

## 5. Ramiro’s report (30 min)

Fictional case. The workshop started writing down each move in another table, `traslados`, with a number that can’t be repeated. Before starting, the shed had 20 gouges; the square, 10, and the last move recorded was number 7. The `sedes` table is the same as before: the square still has 15 hooks. Ramiro had to send 3 more and ran this file in the shell:

```sql
BEGIN;
UPDATE sedes SET gubias = gubias - 3 WHERE sede = 'galpon';
UPDATE sedes SET gubias = gubias + 3 WHERE sede = 'plaza';
INSERT INTO traslados VALUES (7, 'galpon', 'plaza', 3);
COMMIT;
SELECT sede, gubias FROM sedes;
SELECT * FROM traslados;
```

`INSERT` adds a row: number, from, to and amount. `SELECT *` shows every column. The output:

```text
Runtime error near line 4: UNIQUE constraint failed: traslados.numero (19)
galpon|17
plaza|13
6|plaza|galpon|2
7|galpon|plaza|5
```

This is the report:

1. “The sum was 30 and it’s still 30: the move was completed.”
2. “The file starts with `BEGIN` and ends with `COMMIT`, so nothing can have been left half done.”
3. “The constraint did its job: a second move 7 didn’t get in.”
4. “To record the missing one, I change the 7 to an 8 and run the file again.”
5. “If I had run it with `sqlite3 -bail`, the database would be as it was at the start.”

Hand in:

- a verdict on each point: what in the output supports or contradicts it;
- what would be left, number by number, if Ramiro does what point 4 says;
- what has to be done to leave the database right, and how you’d check it;
- a check that would have warned, and that the sum doesn’t replace;
- what you can’t know from this evidence.

**Only then** check it. `python3 taller.py caso` builds the database, `trabajo/caso.db`, and `registro.sql` is Ramiro’s file:

```sh
sqlite3 trabajo/caso.db < registro.sql
```

With Python’s shell it’s `python3 -m sqlite3 trabajo/caso.db < registro.sql`; it has no `-bail`, so write point 5 down as “read,” not as “run.” In PowerShell, `<` doesn’t work: type the statements one at a time.

For point 4, change the 7 to an 8 in `registro.sql` and run it again, without rebuilding the database. For point 5, put the 7 back, rebuild the database with `python3 taller.py caso` and run `sqlite3 -bail trabajo/caso.db < registro.sql`.

**To pick up later:** keep your verdict before opening the solution.

> **Source:** the two readings in part 1 are from the PostgreSQL 17 documentation, under the [PostgreSQL License](https://www.postgresql.org/about/licence/), and from SQLite’s, in the public domain. The lab, the programs and the cases are our own. The output in part 5 is real, from SQLite 3.45.1.
