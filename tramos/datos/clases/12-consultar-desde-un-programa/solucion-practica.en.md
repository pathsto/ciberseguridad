---
original: 7f2411f414c0
---
# Solution: the telescope counter

The output on this page is real. It was obtained on 23 December 2026 by running these same programs with Python 3.13 and SQLite 3.53 on macOS. The lab compares it again on Ubuntu 24.04, with SQLite 3.45. Nothing was tested on Windows.

Your programs do not have to be the same as these. What matters is what they return, what ends up saved and which error comes out.

## 1. Reading the guide

1. With question marks, which take a sequence, such as a tuple or a list; and with names, such as `:apellido`, which take a dictionary.
2. With `?`, `ProgrammingError` comes out: the number has to be the same.
3. If an uncaught exception leaves the block, and if the `COMMIT` itself fails.
4. On entering, it does not open a transaction. On leaving, it does not close the connection.

`equipos` has `CHECK (disponibles >= 0)`. `prestamos` has two foreign keys. All the text columns are `NOT NULL`: they do not accept a missing value, but they do accept an empty text. The loan already loaded is Celia Luna’s (3), who has the only tripod (3).

## 2. A surname that breaks the search

`Luna`:

```text
consulta: SELECT id, nombre, apellido FROM socios WHERE apellido = 'Luna' ORDER BY id
filas: [(1, 'Marta', 'Luna'), (3, 'Celia', 'Luna')]
```

`D'Angelo`, without the lines in the middle, which change with the version of Python:

```text
consulta: SELECT id, nombre, apellido FROM socios WHERE apellido = 'D'Angelo' ORDER BY id
sqlite3.OperationalError: near "Angelo": syntax error
```

The text ends at the second quote: `'D'`. The empty text:

```text
consulta: SELECT id, nombre, apellido FROM socios WHERE apellido = '' ORDER BY id
filas: []
```

With your function, the ones that already worked give the same and `D'Angelo` appears. `Quiroga` and the empty text give `[]`: neither is an error.

The error from `("Luna")` without the comma:

```text
sqlite3.ProgrammingError: Incorrect number of bindings supplied. The current statement uses 1, and there are 4 supplied.
```

It is 4 because `Luna` has four letters. With a one-letter surname there would be no error, which is why it is worth checking the comma even if a test came out well.

**It shows** that this function finds a surname with an apostrophe. **It does not show** that the program’s other queries are well made: they have to be looked at one by one.

## 3. All or nothing

The complete `prestamos.py`, with the functions from parts 4 and 5:

```python
# prestamos.py
import sqlite3
from pathlib import Path


def abrir(ruta):
    con = sqlite3.connect(ruta)
    con.execute("PRAGMA foreign_keys = ON")
    return con


def buscar_socio(con, apellido):
    consulta = "SELECT id, nombre, apellido FROM socios WHERE apellido = ? ORDER BY id"
    return con.execute(consulta, (apellido,)).fetchall()


def registrar_prestamo(con, socio_id, equipo_id, nota):
    with con:
        cursor = con.execute(
            "INSERT INTO prestamos (socio_id, equipo_id, nota) VALUES (?, ?, ?)",
            (socio_id, equipo_id, nota))
        con.execute(
            "UPDATE equipos SET disponibles = disponibles - 1 WHERE id = ?",
            (equipo_id,))
    return cursor.lastrowid


def abrir_solo_lectura(ruta):
    direccion = Path(ruta).resolve().as_uri() + "?mode=ro"
    return sqlite3.connect(direccion, uri=True)


def equipos_disponibles(ruta, minimo):
    con = abrir_solo_lectura(ruta)
    filas = con.execute(
        "SELECT nombre, disponibles FROM equipos WHERE disponibles >= ? ORDER BY nombre",
        (minimo,)).fetchall()
    con.close()
    return filas


CONSULTAS_SOCIOS = {
    "nombre": "SELECT id, nombre, apellido FROM socios ORDER BY nombre, id",
    "apellido": "SELECT id, nombre, apellido FROM socios ORDER BY apellido, id",
}


def socios_ordenados(con, columna):
    if columna not in CONSULTAS_SOCIOS:
        raise ValueError("columna no permitida")
    return con.execute(CONSULTAS_SOCIOS[columna]).fetchall()
```

The complete `casos.py`:

```python
# casos.py
import sqlite3

from prestamos import abrir, buscar_socio, registrar_prestamo

con = abrir("agrupacion.db")

# repr muestra el texto entre comillas: así se ve también el texto vacío.
for apellido in ["Luna", "D'Angelo", "", "Quiroga"]:
    print(repr(apellido), "->", buscar_socio(con, apellido))


def probar(titulo, socio_id, equipo_id, nota):
    try:
        numero = registrar_prestamo(con, socio_id, equipo_id, nota)
        print(titulo, "-> préstamo", numero)
    except sqlite3.IntegrityError as error:
        print(titulo, "-> rechazado:", error)


probar("A", 2, 2, "")
probar("B", 99, 1, "de noche")
probar("C", 1, 2, "de noche")
probar("D", 1, 1, "para el eclipse")
con.close()
```

The `try` is in the caller for two reasons. The exception has to leave the `with` for the transaction to be undone. And the caller knows what to show the person.

| Case | Result | What stops it | What managed to happen |
| --- | --- | --- | --- |
| A | Recorded. The empty note is a valid text | — | Both writes |
| B | Rejected | The member’s foreign key | Neither: the `INSERT` fails |
| C | Rejected: A took the only binoculars | The `CHECK` on `disponibles` | The `INSERT`, which is then undone |
| D | Recorded | — | Both writes |

```text
'Luna' -> [(1, 'Marta', 'Luna'), (3, 'Celia', 'Luna')]
"D'Angelo" -> [(2, 'Bruno', "D'Angelo")]
'' -> []
'Quiroga' -> []
A -> préstamo 2
B -> rechazado: FOREIGN KEY constraint failed
C -> rechazado: CHECK constraint failed: disponibles >= 0
D -> préstamo 3
```

```text
equipos:
   (1, 'telescopio', 1)
   (2, 'binoculares', 0)
   (3, 'trípode', 0)
préstamos:
   (1, 3, 3, 'pata floja')
   (2, 2, 2, '')
   (3, 1, 1, 'para el eclipse')
```

The control count gives: telescope 1 + 1 = 2, binoculars 0 + 1 = 1, tripod 0 + 1 = 1. Those are the totals from the start.

**The one that proves something was undone is C.** Its `INSERT` happened and did not remain. In B the first write already failed, so there was nothing to undo: it would be the same without `with`. If you wrote the `UPDATE` before the `INSERT`, it is the other way round: B proves that the subtraction was undone, and C fails at the first write. That is fine too.

`a_medias.py` writes:

```text
rechazado: CHECK constraint failed: disponibles >= 0
```

It looks as correct as case C. But `estado.py` shows:

```text
equipos:
   (1, 'telescopio', 2)
   (2, 'binoculares', 1)
   (3, 'trípode', 0)
préstamos:
   (1, 3, 3, 'pata floja')
   (2, 1, 3, 'de noche')
```

There are two loans of the only tripod: 0 + 2 = 2, and the total was 1. The `except` caught the exception inside the block, `with con` did not see it and saved. It is corrected by taking the `try` outside: first `try:`, inside it `with con:`, and the `except` level with the `try`.

**It shows** that these four cases end up whole or not at all. **It does not show** what happens if two programs lend the same equipment at once: here there was only one.

## 4. Query only, and a name that is not a value

`lectura.py`:

```python
# lectura.py
import sqlite3

from prestamos import abrir, abrir_solo_lectura, equipos_disponibles

print("para el agente:", equipos_disponibles("agrupacion.db", 1))

alta = "INSERT INTO prestamos (socio_id, equipo_id, nota) VALUES (?, ?, ?)"
valores = (4, 1, "prueba")

con = abrir("agrupacion.db")
con.execute(alta, valores)
print("conexión común: el alta funciona")
con.rollback()
con.close()

con = abrir_solo_lectura("agrupacion.db")
try:
    con.execute(alta, valores)
    print("solo lectura: el alta funciona")
except sqlite3.OperationalError as error:
    print("solo lectura:", error)
print("solo lectura, correos:", con.execute("SELECT correo FROM socios WHERE id = ?", (4,)).fetchall())
con.close()
```

```text
para el agente: [('binoculares', 1), ('telescopio', 2)]
conexión común: el alta funciona
solo lectura: attempt to write a readonly database
solo lectura, correos: [('omar@example.org',)]
```

`estado.py` shows the database as it was at the start: the control was undone and the other attempt did not write.

With member 99, the control would have failed because of the foreign key. It would not have shown that this statement **can** work, and the rejection on the other connection would say less.

The last point shows that “read-only” does not mean “only what is needed”. Whoever has that connection can read the email addresses. Whoever has only the function receives names and quantities.

`columna.py`:

```text
fija:     [('Acosta',), ("D'Angelo",), ('Luna',), ('Luna',)]
con ?:    [('Luna',), ("D'Angelo",), ('Luna',), ('Acosta',)]
SELECT ?: [('apellido',), ('apellido',), ('apellido',), ('apellido',)]
```

The second line came out in the order in which they were stored, but nothing promises it: if you got another order, it is valid too. The third shows what the database received: the text `apellido`, once per row.

One possible explanation: “The database interprets the query before receiving the values, and for that it already has to know which columns it uses. What arrives through the `?` is a value, even if it is the same as the name of a column. It gives no error because ordering by a fixed value is allowed: it is useless, but valid”.

## 5. No help: let them choose the order

The function is at the end of `prestamos.py`. By `nombre`, Bruno, Celia, Marta and Omar come out. By `apellido`, Acosta, D’Angelo, Luna (Marta, 1) and Luna (Celia, 3).

An `if` for each column also works, and so does building the query with the name **after** checking that it is in a fixed list. What does not work is checking that the text “has nothing odd in it”: `correo` has nothing odd in it and the function must not accept it.

## 6. No help: the campsite showers

| Call | `descontar` | `anotar` | What is saved |
| --- | --- | --- | --- |
| `(1, 1)` | Iris goes from 3 to 2 | Records the use | Everything |
| `(1, 9)` | Iris goes from 2 to 1 | Fails: shower 9 does not exist | **Half:** Iris lost a token and there is no use |
| `(2, 1)` | The `CHECK` fails: Teo has 0 | Not called | Nothing |
| `(7, 1)` | Changes zero rows, with no error | Fails: visitor 7 does not exist | Nothing |

We ran the program with those data. At the end, Iris has 1 token, Teo 0, and `usos` has a single row:

```text
1 1 -> anotado
1 9 -> rechazado: FOREIGN KEY constraint failed
2 1 -> rechazado: CHECK constraint failed: fichas >= 0
7 1 -> rechazado: FOREIGN KEY constraint failed
[('Iris', 1), ('Teo', 0)]
[(1, 1)]
```

**The verdict.** It is true that all the queries use `?` and that each write is in a `with con`. It does not follow that there is nothing to correct. They are **two** transactions: when `anotar` fails, `descontar` has already saved. The `?` signs solve a different problem.

**The correction.** Both writes go in a single block:

```python
def usar_ducha(visitante_id, ducha_id):
    with con:
        con.execute("UPDATE visitantes SET fichas = fichas - 1 WHERE id = ?", (visitante_id,))
        con.execute("INSERT INTO usos (visitante_id, ducha_id) VALUES (?, ?)", (visitante_id, ducha_id))
```

It is not enough to add a `with con` around the two calls and leave the inner ones: the first one to end already does a `COMMIT`. Changing the order, first `anotar` and then `descontar`, does not work either: it fixes shower 9 and breaks Teo, who would have a use recorded without a token.

**The minimal test** is `usar_ducha(1, 9)`, looking at Iris’s tokens before and after. In the original version they go down; in the corrected one, they do not. The other three calls leave the same in both versions, so they do not tell them apart.

**What cannot be known:** whether other parts of the program write to these tables, whether any of them opens the connection without turning on foreign keys, and how many times this happened with earlier data.
