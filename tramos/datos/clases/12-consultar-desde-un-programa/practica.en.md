---
original: 1cb244c55dc6
---
# The telescope counter

**Help allowed: documentation** in parts 1 to 4: the texts of the class and the [sqlite3 guide](https://docs.python.org/3/library/sqlite3.html). It is for looking up how something is written, not for getting the finished program. In parts 5 and 6, **no help**. Everything is free and needs no account.

**Before checking,** write what you expect to see. **Afterwards,** compare and explain the difference. Close each part with something your evidence shows and something it does not.

The practice adds up to 170 minutes in six parts. You can stop at the end of any of them and carry on another day.

**What you need.** A terminal and Python 3.10 or later, on any system. SQLite already comes inside Python. Look at both versions:

```sh
python3 -c "import sys, sqlite3; print(sys.version.split()[0], sqlite3.sqlite_version)"
```

SQLite has to be 3.37 or later. On Windows, type `py` where it says `python3`. We did not test the practice on Windows: if something comes out different, write it down.

**The files.** Download the repository and copy the starting programs to a new folder, for example `datos12`:

```sh
git clone https://github.com/pathsto/ciberseguridad
mkdir datos12
cp ciberseguridad/tramos/datos/labs/12-consultar-desde-un-programa/inicial/* datos12/
cd datos12
python3 crear_base.py
```

Without `git`, download the ZIP from the repository’s page and copy that folder by hand. The case and the data are fictional.

| File | What it does |
| --- | --- |
| `crear_base.py` | Builds `agrupacion.db` from scratch. Run it every time you want to go back to the start |
| `estado.py` | Shows the equipment and the loans that are **saved**, from another connection |
| `pegado.py` | Searches by gluing the text into the query. It is wrong on purpose |
| `prestamos.py` | The beginning of your program, with parts to complete |
| `casos.py` | Tests your program with eight cases. One part is missing |
| `a_medias.py` | Records a loan with a mistake made on purpose |
| `columna.py` | Tries a `?` in the place of a column |

**If something fails, do not go on to the next step.** Write down the command and the message.

- `no such table`: you are not in the `datos12` folder or `crear_base.py` has not been run. If an empty `agrupacion.db` was left somewhere else, delete it.
- `NameError: name '____' is not defined` or `no such column: ____`: a blank was left to complete.
- `SyntaxError` or `IndentationError`: look at the line it points to and the one before. The blank for the `with` gives that error too.
- `Incorrect number of bindings supplied`: count the `?` signs and the values. If there is only one value, look at the comma.
- `database is locked`: another program left a change unfinished. Close the other Python windows.

**If you cannot run Python,** write the program and the predictions anyway, and compare with the output given in the solution. Note “read”, not “run”.

## 1. Reading the guide (25 min)

Open the [sqlite3 guide](https://docs.python.org/3/library/sqlite3.html) and find two sections: “How to use placeholders to bind values in SQL queries” and “How to use the connection context manager”. Answer in your own words and copy the short sentence you rely on:

1. Which two styles of placeholder are there, and what type of data does each one take?
2. What happens if the number of values does not match the number of `?` signs?
3. In which two situations is the transaction undone on leaving `with con`?
4. What does `with con` **not** do on entering and on leaving?

Then read `crear_base.py`. Write down which constraints each table has and which loan is already loaded. To read it: `INSERT` adds rows and `UPDATE` changes the ones already there. `PRIMARY KEY` marks the column that identifies each row, with no repeats. `NOT NULL` does not allow the value to be missing. `STRICT` makes each column accept only its own type. In `'D''Angelo'`, the two quotes in a row are one apostrophe inside the text.

If the page does not open, answer with readings 1 and 2 and note that you did not check it against the guide.

## 2. A surname that breaks the search (25 min)

1. **Prediction.** What will each one show? Also write what the query ends up looking like.

   ```sh
   python3 pegado.py "Luna"
   python3 pegado.py "D'Angelo"
   python3 pegado.py ""
   ```

2. Check it. In the one that fails, mark in the query where the text ends according to SQLite.
3. Complete the two blanks of `buscar_socio` in `prestamos.py`.
4. **Prediction.** With your function, what does each of the three texts return? And a surname that is not there, such as `Quiroga`? Check it in the Python console, which opens with `python3` and closes with `exit()`:

   ```python
   from prestamos import abrir, buscar_socio
   con = abrir("agrupacion.db")
   buscar_socio(con, "D'Angelo")
   ```

5. Without closing the console, run `con.execute("SELECT * FROM socios WHERE apellido = ?", ("Luna"))`. Explain the number that appears in the error.

**To pick up later:** save `prestamos.py` and the output.

## 3. All or nothing (40 min)

1. Copy `registrar_prestamo`, from reading 2, to the end of `prestamos.py` and complete its five blanks.
2. Open `casos.py`. Complete the two blanks of `probar`: which exception is caught and how your function is called. Why is the `try` here and not inside `registrar_prestamo`?
3. **Prediction.** The cases run in order on a newly created database. Complete the table before testing:

   | Case | Member | Equipment | Note | Is it recorded? If not, which rule stops it? | Which write managed to happen before the failure? |
   | --- | --- | --- | --- | --- | --- |
   | A | 2 | 2 | empty text | … | … |
   | B | 99 | 1 | `de noche` | … | … |
   | C | 1 | 2 | `de noche` | … | … |
   | D | 1 | 1 | `para el eclipse` | … | … |

   Also write what `estado.py` will show at the end: how many units of each piece of equipment and how many loans.
4. Check it:

   ```sh
   python3 crear_base.py
   python3 casos.py
   python3 estado.py
   ```

5. Do a control count. In this database nobody returns anything, so, for each piece of equipment, the available units plus its loans have to give the same before and after. Do they?
6. Which of the four cases proves that something was undone? Why would B, on its own, not prove it?
7. Read `a_medias.py`: it does the same two writes, for equipment with no units. **Prediction:** what it writes and what ends up saved. Run `crear_base.py`, `a_medias.py` and `estado.py`, and repeat the control count. Which line would you move, and where to?

**To pick up later:** save the table and the output of steps 4 and 7.

## 4. Query only, and a name that is not a value (35 min)

1. Add the function `abrir_solo_lectura(ruta)`, from reading 3, to `prestamos.py`, with its `import` at the very top.
2. Write `equipos_disponibles(ruta, minimo)`, the function for the agent. It receives the path of the database and a number. It returns the name and the available units of the equipment that has at least `minimo`, ordered by name. It uses `abrir_solo_lectura` and closes the connection.
3. Write `lectura.py`, which has to do this on a newly created database:
   - show `equipos_disponibles("agrupacion.db", 1)`;
   - the **control**: with `abrir`, try an `INSERT` into `prestamos` for member 4 and equipment 1, write that it worked and undo it with `con.rollback()`;
   - with `abrir_solo_lectura`, try the same `INSERT` with the same values, catch `sqlite3.OperationalError` and show the message;
   - with that same connection, read member 4’s email address.
4. **Prediction.** Write which line each point will show and what `estado.py` will say afterwards. Check it.
5. If you had used member 99 in the control, which part of the test would lose its value?
6. What does the last point show about giving the agent that connection instead of the function?
7. **Prediction.** Read `columna.py` and write what each line will show. Run it. Explain in your own words why the name of a column cannot be passed as a parameter, and why the program does not give an error.

**To pick up later:** save `prestamos.py`, `lectura.py` and the output.

## 5. No help: let them choose the order (20 min)

Add the function `socios_ordenados(con, columna)` to `prestamos.py`:

- it returns `id`, `nombre` and `apellido` for all the members;
- it accepts `"nombre"` and `"apellido"`, and orders by that column; in a tie, by `id`;
- with any other text it raises `ValueError`.

Before testing, write the order in which the four members come out with each column. Then check it by hand and with the checker, from the `datos12` folder:

```sh
sh ../ciberseguridad/tramos/datos/labs/12-consultar-desde-un-programa/check.sh .
```

On Windows: `py ..\ciberseguridad\tramos\datos\labs\12-consultar-desde-un-programa\comprobar.py .`

The checker uses its own databases, in a temporary folder, and goes through all the functions in `prestamos.py`. If you left loose lines outside the functions, remove them first: they run too. Its lines start with `bien` (good) or `FALLA` (fails). “Todo bien” (all good) does not say that your predictions and explanations are right.

**To pick up later:** save your program and the checker’s output.

## 6. No help: the campsite showers (25 min)

On paper. Fictional case. At a campsite, each shower costs one token. This is the program that subtracts them: `descontar` subtracts, `anotar` records and `usar_ducha` means use a shower. The connection `con` has foreign keys turned on.

```python
def descontar(visitante_id):
    with con:
        con.execute("UPDATE visitantes SET fichas = fichas - 1 WHERE id = ?", (visitante_id,))

def anotar(visitante_id, ducha_id):
    with con:
        con.execute("INSERT INTO usos (visitante_id, ducha_id) VALUES (?, ?)", (visitante_id, ducha_id))

def usar_ducha(visitante_id, ducha_id):
    descontar(visitante_id)
    anotar(visitante_id, ducha_id)
```

The tables:

- `visitantes` (visitors): Iris (1) has 3 tokens (`fichas`) and Teo (2) has 0. There is a `CHECK (fichas >= 0)`.
- `duchas` (showers): 1 and 2.
- `usos` (uses): empty. `visitante_id` and `ducha_id` are foreign keys.

Four calls are made, in this order. Each one is inside a `try` that catches `IntegrityError`:

```text
usar_ducha(1, 1)
usar_ducha(1, 9)
usar_ducha(2, 1)
usar_ducha(7, 1)
```

Someone reviewed the program and noted: “All the queries use `?` and all the writes are in a `with con`. There is nothing to correct”. Hand in:

- what happens in each call, which write fails and what ends up saved in both tables;
- a verdict on the note: which part is true and which conclusion does not follow;
- the correction, written out, and the minimal test that tells it apart from the original version;
- what you cannot know from what is here.

**To pick up later:** save your answer before opening the solution.
