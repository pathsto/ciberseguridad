---
original: 1b2e467be88a
---

It follows the same order as the assignment: you can read one part and fix yours before moving on to the next. If you use an assistant, it also helps you check what it answers.

## 1. The packages

**a. pip stops and installs nothing.** A single `--hash` in the list makes it required for all of them. What is missing:

- `aerofila`: nothing.
- `tablerito`: its hash. The version is already pinned.
- `fechacorta`: the whole line, `fechacorta==0.9.2` with its hash. Nobody asked for it, but `aerofila` needs it.

**b. Both parts are false.** `Requirement already satisfied` means that version was already there, and pip did not check any hash. For the check to count, you install in an empty environment. And even if it matches, the hash says the file is the same one, not that the package is good.

**c. The notes:**

| Note | Is it used? | What would look different | Does a test look at it? |
| --- | --- | --- | --- |
| 1 | Yes, in every stop | `05/04/2027` is stored. Two forms end up mixed in the table, and `ORDER BY fecha` compares texts: the list comes out in the wrong order | **No.** The one for stops uses the empty table |
| 2 | `exportar` is used, without `separador` | Nothing: still the comma | Yes, the one that compares the file |
| 3 | No, from what the case says | Nothing | Not needed |

**d. The test:** it sends a stop with the date `5/4/2027` and expects to find `2027-04-05` in the stored row. It passes with 2.0.4 and fails with 2.1.0. One that records two stops and looks at the order works too, if it really fails with the new version: for example, 9/3/2027 and 5/4/2027. In the new form, `09/03/2027` comes before `05/04/2027`, and it should not.

The decision is yours. Two are valid:

- **Update and adapt:** after `leer_fecha`, go back to the usual form before storing. The versions, the hashes, that change and the test go into the commit.
- **Stay on 2.0.4** and write down why. In that case the complete list and the test are saved all the same.

Changing the test so that it expects `05/04/2027` is not valid: the old rows are still in the other form.

**The one that was installed stays.** Git changes `requirements.txt`, not the environment. If you had installed 2.1.0 in that environment, it is still there until you build it again from the list. If you tried it in another environment, the usual one never changed.

**Objective 1 is “achieved”** with the two missing pieces of the list, both parts of the sentence, the three notes, a test that fails with the new version, one of the two decisions, and the environment that does not change with Git.

## 2. Starting it up

**a.** The messages say “has to be the full path of the database”, “has to be a whole number from 1 to 65535” and “has to be true or false”.

```python
import sys
from pathlib import Path


def leer(entorno):
    ruta = entorno.get("SILLAS_DATABASE", "")
    if not Path(ruta).is_absolute():
        sys.exit("SILLAS_DATABASE tiene que ser la ruta completa de la base.")
    puerto = entorno.get("SILLAS_PUERTO", "8050")
    if not puerto.isdecimal() or not 1 <= int(puerto) <= 65535:
        sys.exit("SILLAS_PUERTO tiene que ser un entero de 1 a 65535.")
    avisos = entorno.get("SILLAS_AVISOS", "false")
    if avisos not in ("true", "false"):
        sys.exit("SILLAS_AVISOS tiene que ser true o false.")
    return {"DATABASE": ruta, "PUERTO": int(puerto), "AVISOS": avisos == "true"}
```

**b.**

| | It answers |
| --- | --- |
| 1 | Does not start: `SILLAS_DATABASE` |
| 2 | Does not start: `SILLAS_DATABASE`. It is a relative path |
| 3 | Starts on 8050, notices off |
| 4 | Does not start: `SILLAS_PUERTO` |
| 5 | Does not start: `SILLAS_AVISOS` |
| 6 | Starts on 8050, notices off |

**Today, with the variables in 6, the notices are on:** `bool("false")` gives true, because the text is not empty. And it uses `aerosilla.db` from whatever folder the terminal is in, without looking at `SILLAS_DATABASE`.

**c.**

```python
@app.get("/estado")
def estado():
    try:
        fila = conexion().execute("SELECT id FROM sillas LIMIT 1").fetchone()
    except sqlite3.Error:
        fila = None
    if fila is None:
        return "no disponible", 503
    return "bien"


serve(app, host="127.0.0.1", port=app.config["PUERTO"])
```

Today, with the file empty, `/estado` answers **`bien`, with a 200**: `SELECT 1` does not read any table. It has to read one the application needs. Without `host`, Waitress listens on all the machine's addresses.

It is fine for a `sillas` table with no rows to give 200, if you decide so and say it: the database answers. Another message is fine, as long as it does not show the path or the error.

**d. Three things are missing:**

```text
1. git clone /srv/repos/aerosilla aerosilla
2. cd aerosilla
3. python -m venv .venv, and activate it
4. python -m pip install -r requirements.txt
5. set SILLAS_DATABASE to the full path: export SILLAS_DATABASE=/srv/cerro/aerosilla.db
6. python crear_base.py
7. python servir.py
```

The database does not come with the clone: it is in `.gitignore`. The variable goes before creating it, in the same terminal. Adding the tests and the other two variables, which can be missing, is fine.

**Objective 2 is “achieved”** if `leer` answers what the table says, `/estado` reads a table and gives 503 if it cannot, `serve` is on `127.0.0.1`, and the `README` has the three steps in an order that works.

## 3. The migration

**a. The cuts, today:**

| Cut after | The database | The copy | If it is run again |
| --- | --- | --- | --- |
| `ALTER TABLE` | **With** the column, version 2 | None | Fails: `duplicate column name` |
| `VACUUM INTO` | **With** the column, version 2 | `copia.db`, **which already has the column** | Fails just the same |

`with con:` does not open any transaction, and Python does not open one on its own before an `ALTER TABLE`: it is saved as soon as it finishes. The copy is made too late, so it is no use for going back. And since it always has the same name, a second attempt would clash with it too.

**b.** They would say that the 64 chairs were inspected on April 1, and nobody checked that. On a chairlift, someone may believe it and leave one uninspected. It should be `revisada_en TEXT`, with no value: `NULL` claims nothing. `NOT NULL DEFAULT 'sin dato'` (no data) works too.

**c.**

```python
def migrar(ruta):
    con = sqlite3.connect(ruta, isolation_level=None)
    if con.execute("PRAGMA user_version").fetchone()[0] >= 3:
        return
    con.execute("VACUUM INTO ?", (nombre_nuevo(ruta),))
    con.execute("BEGIN")
    try:
        con.execute("ALTER TABLE sillas ADD COLUMN revisada_en TEXT")
        con.execute("PRAGMA user_version = 3")
        con.execute("COMMIT")
    except Exception:
        con.execute("ROLLBACK")
        raise
```

If it is cut after the `ALTER TABLE`, the database is left **without the column and at version 2**, with a copy made before starting. It can be run again, and the new copy has another name.

**This works too:** another way of undoing, if the error is still seen, and not catching the error, if the connection is closed without committing. Leaving the `VACUUM INTO` inside the transaction is **not** valid: SQLite refuses. Nor is raising the number before the `BEGIN` or after the `COMMIT`.

**d. The crossings:**

| | What happens |
| --- | --- |
| Old with new database, show | Works: it asks for the columns it knows |
| Old with new database, **add a chair** | **Fails:** the table has 4 columns and receives 3 values |
| Old with new database, change the state | Works |
| New with old database, show | Fails: `no such column: revisada_en` |

**e. The plan:**

1. Try the migration and the new code on a copy of the database.
2. Close the application.
3. Run the migration, which makes the copy before touching anything.
4. Compare the copy and the database: 64 rows in both, and the same `id`, `numero` and `estado` in each. The version is 3 and `revisada_en` is empty.
5. Start the new code and look at the page and at `/estado`.

Between 4 and 5 it is **not** reopened with the old code as it is: adding a chair would fail. It could be, if that query is corrected first, `INSERT INTO sillas (numero, estado) VALUES (?, ?)`. Step 1 is a plus, and is not needed for “achieved”.

**Objective 3 is “achieved”** with the two cuts; a value that makes nothing up; `migrar` with the copy first and the column and the number in a transaction opened by hand; the four crossings; and a plan that closes, migrates, compares and opens, in that order.

## 4. The way back

**a. Five things would be lost:**

- chairs 65 and 66, which were added later;
- that 12 is in the workshop: the copy has it **in use**;
- the two inspection dates, for 12 and for 30.

Counting rows shows only the first two: 64 against 66. The one about 12 is the most dangerous, and it does not change any count.

**b. You do not go back to the copy:** the data is right, and everything above would be lost. What is wrong is the page. The shortest way is to **correct the new code**. You can also go back to the old one with the migrated database, if you correct its `INSERT` first, or accept and warn that chairs cannot be added in the meantime. No column is deleted.

**c. Here the copy does help.** The data was ruined and nobody recorded anything afterwards: the application was closed. **Nothing is lost.** The copy is put into a new file, and you reopen with the **old** code, because that database is at version 2. It is also fine to correct the migration, run it on that copy, compare and open with the new one. The database that was left wrong is kept aside, to find out what happened.

**Objective 4 is “achieved”** with the five things and what the count shows; for b, a way out that keeps the data and does not leave adding a chair failing without saying so; for c, the copy, the code that goes with that database, that nothing is lost, and the bad database kept.

## What to do next

- **All four are “achieved”:** the challenge is complete. Keep your work.
- **One is “not yet”:** fix that part and compare it again. If you had to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** ask it for the specific case and follow it yourself.

> **Source:** the case and the solutions are our own. `leer`, the two migrations, the cuts and the crossings were run with Python and SQLite; `/estado`, `serve` and the steps with pip were not run. That a single hash makes them required for all, from “[Hash-checking Mode](https://pip.pypa.io/en/stable/topics/secure-installs/#hash-checking-mode)”, in the pip documentation. When Python opens a transaction, from [sqlite3](https://docs.python.org/3/library/sqlite3.html#transaction-control). The conditions of `VACUUM INTO`, from [VACUUM](https://www.sqlite.org/lang_vacuum.html). Which addresses Waitress listens on, from [its arguments](https://docs.pylonsproject.org/projects/waitress/en/stable/arguments.html). Linked only.
