---
original: d191294717c9
---

An application that works every day has to change three things: a library, the way it starts and a table with data. You decide each step, write it down and prepare how to go back if something goes wrong.

<!-- con-niveles
**This challenge uses classes to go deeper throughout:** 13, 14 and 15. If you did only the essential ones, leave it for when you do those classes.
-->

- **Allowed help: documentation.** Classes 13 to 15 and the documentation for what they use are fine. The assistant is optional and only comes in once you have finished.
- **Where to do it.** On paper or in a text file. Everything you need is on this page: there is nothing to install, no terminal to open and no account to have.
- **At your own pace.** You can stop between one part and the next, and there is no limit on attempts.

## The case

Fictional case. **The programs and the outputs are prepared:** we wrote them for the challenge, with errors put in on purpose. The dates and the chairs are made up.

A mountain has a chairlift with 64 chairs. An application built with Flask, SQLite and Waitress says which ones are in use and which are in the workshop. It runs on a computer on the mountain, its database is at **version 2** and it works every day. It has to be installed on a second computer, a library has to be updated and a new piece of data added: when each chair was inspected. The code is in Spanish: `sillas` are chairs; `numero`, number; `estado`, state; `revisada_en`, inspected on; `paradas`, stops; `avisos`, notices; `puerto`, port.

### The packages

`aerofila`, `tablerito` and `fechacorta` are packages made up for this case. There are two in `requirements.txt`. The hashes are shortened here; in the file they are complete:

```text
aerofila==2.0.4 \
    --hash=sha256:1f0c…9a
tablerito==1.7.0
```

What `python -m pip show aerofila tablerito fechacorta` shows on the programmer's computer, where the application works. This is a summary:

```text
Name: aerofila     Version: 2.0.4   Requires: fechacorta
Name: tablerito    Version: 1.7.0   Requires:
Name: fechacorta   Version: 0.9.2   Requires:
```

From `aerofila`, the application uses `leer_fecha` (read a date), to store each stop of the chairlift in the table `paradas`, and `exportar(filas)` (export rows), to download a file. The list of stops comes out with `ORDER BY fecha DESC`; `fecha` is the date and `motivo`, the reason:

```python
base.execute("INSERT INTO paradas (fecha, motivo) VALUES (?, ?)", (leer_fecha(texto), motivo))
```

The notes for `aerofila` 2.1.0:

> 1. `leer_fecha("5/4/2027")` returns `"05/04/2027"`. It used to return `"2027-04-05"`.
> 2. `exportar` accepts `separador` (separator). If it is not given, it is still the comma.
> 3. `informe_viejo` (old report) was removed.

There are two tests. One requests the list of stops with the table empty and expects a 200. The other exports two chairs and compares the whole file.

### How it is started today

In `servir.py`, after the `import` lines:

```python
app.config["DATABASE"] = "aerosilla.db"
app.config["AVISOS"] = bool(os.environ.get("SILLAS_AVISOS"))


@app.get("/estado")
def estado():
    conexion().execute("SELECT 1")
    return "bien"


serve(app, port=8050)
```

`python servir.py` is what starts the application. `estado` is the status route, and `bien` means “fine”. If `AVISOS` is on, it sends an email for each chair that goes into the workshop. `.gitignore` has `.venv/` and `aerosilla.db`. The repository also has `crear_base.py`, which creates the version 2 tables in the database the application uses. This is the whole `README`:

```text
1. git clone /srv/repos/aerosilla aerosilla
2. cd aerosilla
3. python -m pip install -r requirements.txt
4. python servir.py
```

**What is wanted:** three environment variables. If one is wrong, the application does not start and says which one.

| Variable | Can it be missing? | Accepted |
| --- | --- | --- |
| `SILLAS_DATABASE` | No | A full path |
| `SILLAS_PUERTO` | Yes: 8050 | A whole number from 1 to 65535 |
| `SILLAS_AVISOS` | Yes: off | `true` or `false`, written like that |

It should only answer programs on the same computer.

### The database and migration 3

The table at version 2, with 64 rows:

```sql
CREATE TABLE sillas (
    id      INTEGER PRIMARY KEY,
    numero  INTEGER NOT NULL,
    estado  TEXT NOT NULL
);
```

Nobody knows when each chair was inspected before April: it was not written down. This is the migration that was written. Python opens transactions the way it does by default:

```python
def migrar(ruta):
    con = sqlite3.connect(ruta)
    if con.execute("PRAGMA user_version").fetchone()[0] >= 3:
        return
    with con:
        con.execute(
            "ALTER TABLE sillas ADD COLUMN"
            " revisada_en TEXT NOT NULL DEFAULT '2027-04-01'"
        )
    con.execute("VACUUM INTO 'copia.db'")
    con.execute("PRAGMA user_version = 3")
```

What the two programs do:

| | Query |
| --- | --- |
| Old code, show | `SELECT id, numero, estado FROM sillas ORDER BY numero` |
| Old code, add a chair | `INSERT INTO sillas VALUES (NULL, ?, ?)` |
| Old code, change the state | `UPDATE sillas SET estado = ? WHERE id = ?` |
| New code, show | `SELECT id, numero, estado, revisada_en FROM sillas ORDER BY numero` |

### Four days later

The corrected migration was run on April 5 at 7, with the application closed. The copy from before is stored. Today is April 9 and the mountain has used the new code since that day. These are **all** the rows that are not the same in the copy and in today's database. In the others, `revisada_en` is empty:

| `id` | In the copy | Today |
| --- | --- | --- |
| 12 | chair 12, in use | chair 12, in the workshop, inspected on 2027-04-08 |
| 30 | chair 30, in use | chair 30, in use, inspected on 2027-04-09 |
| 65 | not there | chair 65, in use, no date |
| 66 | not there | chair 66, in the workshop, no date |

## What you have to do

1. **The packages.**
   - **a.** What does `pip install -r requirements.txt` do in an empty environment, with the list as it is? Why? Write what the list is missing, package by package.
   - **b.** The programmer runs that list on their own computer, sees `Requirement already satisfied` and says: “The hashes match and `aerofila` is safe”. Answer both parts of the sentence.
   - **c.** For each of the three notes for `aerofila` 2.1.0: does the application use that?, what would look different?, does any of the existing tests look at it?
   - **d.** Write which test you would add before updating: what it sends and what it expects to find. Decide what you do with the update and what goes into that commit. If you then go back to `main` with `git switch main`, which version of `aerofila` is left installed?
2. **Starting it up.**
   - **a.** Write `leer(entorno)` (read the environment), which receives the variables as a dictionary and returns the configuration or stops.
   - **b.** With your function, does each of these start? If it does, on which port and with the notices on or off. If it does not, which variable it names.

     | | Variables set |
     | --- | --- |
     | 1 | None |
     | 2 | `SILLAS_DATABASE=aerosilla.db` |
     | 3 | `SILLAS_DATABASE=/srv/cerro/aerosilla.db` |
     | 4 | The database as in 3, and `SILLAS_PUERTO=ocho` (eight) |
     | 5 | The database as in 3, and `SILLAS_AVISOS=False` |
     | 6 | The database as in 3, and `SILLAS_AVISOS=false` |

     What does the application do **today** with the variables in 6?
   - **c.** Write how `/estado` and `serve` end up. What does `/estado` answer today if the database file is empty?
   - **d.** Someone follows the `README` to the letter on the second computer, with a new terminal and nothing but Python and Git. The folder `/srv/cerro` already exists and they can write in it. Which steps are missing for the application to work with your version of `servir.py`? Write them where they go.
3. **The migration.**
   - **a.** The power goes out. Say how the database is left (whether the column is there and what `user_version` says), which copy there is and what happens when it is run again. Do it for two moments of today's migration: right after the `ALTER TABLE` and right after the `VACUUM INTO`.
   - **b.** What would the 64 rows say with that `DEFAULT`, and why is it wrong? What do you put in its place?
   - **c.** Write the corrected `migrar`. You can use `nombre_nuevo(ruta)`, which gives the path of a file that does not exist yet. What is left now if it is cut after the `ALTER TABLE`?
   - **d.** With the database already migrated, what happens with each query of the old code? And with the new code's one if the database is still at version 2?
   - **e.** Write the plan in order, from the application being open with the old code to its being open with the new one. Include what you compare. Can it be reopened with the old code between the migration and the new code?
4. **The way back.** Today, April 9.
   - **a.** If they went back to the copy, what would be lost? Name each piece of data. How much of that can be seen by comparing only the number of rows?
   - **b.** The new page shows the dates one day off. In the database they are right. Do you go back to the copy, go back to the old code or do something else? Take into account what would happen with each option.
   - **c.** A different story: the migration finished and, with the application still closed, the comparison shows that `estado` was left empty in the 64 rows. What do you do, with which code do you reopen and what is lost? What do you do with the database that was left wrong?

## What you hand in

A single text with the four parts. The functions `leer` and `migrar` go in Python; for the rest it is enough to say what changes. A typo does not matter if it is clear what the line does.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the complete list of packages, the corrected functions, what is left after each cut and what is lost with each way back.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as the assignment, and each part says what its objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A startup:** run the variables through your function, `if` by `if`.
   - **A cut:** look at what had been confirmed up to that line. What had not is not there.
   - **A way back:** compare row by row, not just how many there are.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one fact for each. You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

- **When it asks for your work,** paste all four parts in a single message.
- **For each objective it answers** “achieved” or “not yet”, with a specific fact. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can believe there is a transaction where there is none, make up facts about the packages, or accept a plan without following it. Do not believe it without looking:

- Ask it for a specific case: what is run, where it is cut and what is left in the database. Do that when it says “achieved” too.
- Check that fact yourself, as in step 3 above.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up requirements, gives you the solution or stays confused, start a new chat or go on without it.

### On your computer, if you like

This is optional. Python comes with SQLite: you can create the table in a new folder, with made-up rows, and run your `migrar` there. You do not need it to complete the challenge.

## If you get stuck

- **You do not know what pip does with a half-finished list.** Look for what happens when a single hash appears. Go back to [reading 2 of class 13](../../clases/13-dependencias/lectura-2.en.md).
- **You do not know whether a note affects you.** Ask the three questions with a specific piece of data. Go back to [reading 3 of class 13](../../clases/13-dependencias/lectura-3.en.md).
- **A “no” turns the notices on.** Think about what value a text that is not empty has for Python. Go back to [reading 1](../../clases/14-configuracion-y-puesta-en-marcha/lectura-1.en.md) and [reading 2 of class 14](../../clases/14-configuracion-y-puesta-en-marcha/lectura-2.en.md).
- **You do not know what was left after the cut.** Write down, line by line, whether a transaction is open at that moment. Go back to [reading 2 of class 15](../../clases/15-cambiar-la-base/lectura-2.en.md).
- **You do not know what to go back to.** Ask yourself first what is wrong: the data or the page? Go back to [reading 3 of class 15](../../clases/15-cambiar-la-base/lectura-3.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only the part you are on.

> **Source:** the case, the packages and the programs are our own. That a single hash binds them all, from “[Hash-checking Mode](https://pip.pypa.io/en/stable/topics/secure-installs/#hash-checking-mode)”, in the pip documentation. What `VACUUM INTO` does, from [VACUUM](https://www.sqlite.org/lang_vacuum.html), and what adding a column allows, from [ALTER TABLE](https://www.sqlite.org/lang_altertable.html), in the SQLite documentation. Keeping the configuration in the environment, from [The Twelve-Factor App](https://12factor.net/config). That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2. All of it is linked only.
