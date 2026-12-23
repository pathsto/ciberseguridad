---
original: 15c6582b9775
---
# Thirteen rows and eight rules

**Help allowed: documentation** in parts 1 to 4: the class texts, the lab’s `README.en.md` and the two SQLite pages from part 1. It’s for looking up how something is written, not for being given the finished constraints. In part 5, **no help**. Everything is free and needs no account.

It’s 125 minutes in five parts. You can stop at the end of any of them and continue another day with what you saved under “To pick up later”. If you do it over two days, the best break is after part 3.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence demonstrates and something it doesn’t.

**What you need.** Python 3.9 or newer, the `sqlite3` console and the lab folder. If you don’t have the path, run `git clone https://github.com/pathsto/ciberseguridad.git`. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/datos/labs/08-restricciones
sqlite3 --version
bash preparar.sh
```

The version has to be 3.37 or newer. `preparar.sh` creates the `trabajo/` folder, with two files to complete: `reglas.sql`, with the tables, and `filas.sql`, with the test rows. Everything stays on your computer. The people and documents are made up: don’t enter real data.

**If something fails, don’t go on to the next step.** Write down the command and the message. The program’s messages are in Spanish; `README.en.md` explains them.

- If `sqlite3` isn’t found, `README.en.md` says how to install it and what to use instead. It’s only needed in part 4.
- If `turnos.py` says «la base no entendió las tablas» (the database didn’t understand the tables), a comma is missing, there’s one too many or a parenthesis was left open. Commas go between lines, and the last one doesn’t have one.
- If it says `foreign key mismatch`, a foreign key points to a column that isn’t a key yet. Complete that one first.
- If it says «tus reglas no dejan entrar un dato que el consultorio ya tiene» (your rules don’t let in something the clinic already has), one of your rules asks for more than it should. The message names the column.
- If `preparar.sh` says there’s already something in `trabajo`, rename that folder: your answers are in it.

## 1. What the manual says (20 min)

Both pages are in English.

In [CREATE TABLE](https://www.sqlite.org/lang_createtable.html), read §§3.5 to 3.8. Skip anything about “conflict” or indexes. Answer with the text in front of you:

1. In which cases does a `PRIMARY KEY` column **not** allow `NULL`? The text names four.
2. For `UNIQUE`, do two `NULL`s count as equal or as different?
3. What happens if a `CHECK`’s condition gives `NULL`? What can’t there be inside a `CHECK`?

In [SQLite Foreign Key Support](https://www.sqlite.org/foreignkeys.html), read §2:

4. Who has to turn on foreign keys, and how often?
5. What does `PRAGMA foreign_keys;` answer in each case? Why does the text recommend assuming nothing about the initial value?

If a page doesn’t open, answer with the readings and note that it’s still to be compared.

**To pick up later:** save the five answers.

## 2. From the rule to the constraint (35 min)

Fictional case. A podiatry clinic has two chairs and keeps its appointments in a database. Appointments are entered by Elvira, the podiatrist, by the web page and by an agent that reads patients’ messages. The tables are `sillon` (chair), `paciente` (patient) and `turno` (appointment). These are the rules:

| # | Rule |
| --- | --- |
| 1 | Each chair has a code (`codigo`), such as `S1`. It isn’t missing and isn’t repeated. |
| 2 | Each patient has a file number (`ficha`) that isn’t repeated. |
| 3 | Each patient’s name (`nombre`) is known. It isn’t missing or left empty. |
| 4 | The identity document (`documento`) may be missing. If it’s there, no two patients have the same one. |
| 5 | The year of birth (`nacimiento`) may be missing. If it’s there, it’s a whole number. |
| 6 | Each appointment is for a patient and a chair that exist. |
| 7 | Each appointment lasts 20, 40 or 60 minutes (`minutos`) and its type (`tipo`) is `primera` (first visit) or `control` (follow-up). Neither value is missing. |
| 8 | The same chair doesn’t have two appointments starting on the same day at the same time. |
| 9 | The day (`dia`) and the time (`hora`) exist and are written correctly. |

Rule 9 is already written. `date(dia)` returns the day in its normal form, or `NULL` if it doesn’t understand it, and `CHECK (dia IS date(dia))` requires it to be equal to what was entered. `IS` compares like `=`, but with `NULL` it answers yes or no. `hora` does the same with `strftime`. You don’t have to change either one or write anything like it.

1. **On paper**, make a table with each rule, from 1 to 8: which constraint or constraints enforce it, in which column, and **which bad row would get through if you wrote only the first one that came to mind**. At least two rules need more than one.
2. Open `trabajo/reglas.sql` with a text editor. Write the constraints and turn the three tables into `STRICT`. Don’t change the names or the order of the columns.
3. Count how many of the eight you expect to have right and run:

   ```sh
   python3 turnos.py reglas
   ```

   The program builds a new database with your rules and tests rows with values that change on each run. If something doesn’t turn out as intended, it says which rule it was and which row went in, or which one couldn’t. It doesn’t tell you which constraint to write.
4. Correct **one thing at a time**. For each message, note what you had written and what it let through.

A rule that stops too much is also a mistake: a database that rejects a good appointment sends people off to write it on a piece of paper.

**To pick up later:** save your table and `trabajo/reglas.sql`.

## 3. Three that go in and ten that don’t (35 min)

The program not reporting anything is someone else’s test. Now write your own, in `trabajo/filas.sql`. Each row is an `INSERT` with a line above it that says what it’s called and what you expect. `espera` means “expects”:

```sql
-- m1 espera: PRIMARY KEY
INSERT INTO sillon (codigo) VALUES ('S1');
```

The `v` rows have to go in. The `m` rows don’t. After `espera:` goes `entra` (it goes in) or the constraint you think **the database will name**: `PRIMARY KEY`, `NOT NULL`, `UNIQUE`, `CHECK`, `FOREIGN KEY` or `STRICT`. `v1` and `m1` are already there. One difference from the console: if a primary key is repeated, the database says `UNIQUE` and this program shows it as `PRIMARY KEY`. That’s why `m1` expects that.

The clinic already has what you see in `base.sql`: chairs `S1` and `S2`, patients 12, 13 and 14, and two appointments. Each of your rows is tested against that data, in a freshly built database: they don’t get in each other’s way.

1. Write two more rows that **have to go in**:
   - `v2`: another patient without a document, when there’s already one;
   - `v3`: an appointment in the same chair and at the same time as an existing one, on another day.
2. Write the nine that are missing, which **must not go in**:
   - `m2`: a chair without a code;
   - `m3`: a patient without a name;
   - `m4`: a patient with an empty name;
   - `m5`: a patient with someone else’s document;
   - `m6`: a patient with the year of birth written in letters;
   - `m7`: an appointment for a patient who doesn’t exist;
   - `m8`: a 30-minute appointment;
   - `m9`: an appointment without a length;
   - `m10`: an appointment in a chair that’s already taken at that time.

   A tip: copy a row that goes in and change **a single value**. If you change two, you won’t know which one stopped it.
3. With the predictions written, run:

   ```sh
   python3 turnos.py filas
   ```

4. Don’t change the predictions that failed. For each one, write next to it, in a comment starting with `--`, what the database said and why.
5. Choose a constraint and remove it in a copy, `trabajo/reglas-copia.sql`. Predict which rows will go in and check it with `python3 turnos.py filas trabajo/reglas-copia.sql`. If you remove `STRICT` from the `sillon` table, what changes?
6. Run `bash check.sh`. It looks at the rules and the rows together. It doesn’t require your predictions to have been right.

**To pick up later:** save `trabajo/filas.sql` with your comments.

## 4. The same database, another connection (15 min)

1. `python3 turnos.py crear` leaves the database in a file, `trabajo/consultorio.db`. Open it with the console:

   ```sh
   sqlite3 trabajo/consultorio.db
   ```

2. Type, one at a time, looking at what each line answers:

   ```sql
   PRAGMA foreign_keys;
   PRAGMA foreign_keys = ON;
   INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (99, 'S2', '2027-03-04', '10:00', 20, 'control');
   .quit
   ```

3. **Before going on**, predict: if you open the console again and repeat that `INSERT` without turning anything on, does it go in? And a 30-minute appointment for patient 14?
4. Open the console again and try both, starting with `PRAGMA foreign_keys;`. Look at the table with `SELECT * FROM turno;`.
5. In that same console, turn the keys on. Did patient 99’s appointment disappear? Look for it with `PRAGMA foreign_key_check;`, delete it with `DELETE FROM turno WHERE paciente = 99;` and look again.
6. Write in two sentences what you’d ask of whoever made the web page and whoever made the agent, and what test would convince you that they did it.

If `PRAGMA foreign_keys;` answers 1 in a console you’ve just opened, your SQLite is configured differently. Note it, and in step 4 type `PRAGMA foreign_keys = OFF;` as soon as you open the console. If it was cut off halfway or you don’t know what’s stored, `python3 turnos.py crear` builds the file again.

**To pick up later:** save what each console answered and your two sentences.

## 5. Four more rules (20 min)

**No help.** Elvira asks for these rules to be added, without adding tables or columns:

- **A.** A first visit always lasts 60 minutes.
- **B.** A patient doesn’t have two appointments on the same day.
- **C.** Two appointments in the same chair don’t overlap. If one starts at 10:00 and lasts 60 minutes, there can’t be another at 10:20.
- **D.** The document on record really is the patient’s.

1. For each one, decide whether it can be enforced with the constraints in this class. Write what has to be looked at to know whether a row meets it.
2. Copy your rules to `trabajo/reglas-2.sql` and add the ones that can be. In `trabajo/filas-2.sql`, write one bad row for each one you added, with its prediction.
3. For one of those that **can’t** be, write in `trabajo/filas-3.sql` a row that breaks it and still goes in. If no row can show it, explain why.
4. Check:

   ```sh
   python3 turnos.py reglas trabajo/reglas-2.sql
   python3 turnos.py filas trabajo/reglas-2.sql trabajo/filas-2.sql
   python3 turnos.py filas trabajo/reglas-2.sql trabajo/filas-3.sql
   ```

5. Elvira asks: “So does the database now protect us from wrong appointments?”. Answer in five lines: what it guards, what it doesn’t, and who will review what was left out and how.

**To pick up later:** save the three files and your answer before opening the solution.

> **Source:** §§3.5 to 3.8 of [CREATE TABLE](https://www.sqlite.org/lang_createtable.html) and §2 of [SQLite Foreign Key Support](https://www.sqlite.org/foreignkeys.html), by the SQLite project, in the public domain. What `date()` returns, from [Date And Time Functions](https://www.sqlite.org/lang_datefunc.html), by the same project. The case, the rules, the rows and the program are our own.
