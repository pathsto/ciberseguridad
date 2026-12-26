---
original: 96049b7c9ce1
---
# Solution: five pieces of data that become commands

The outputs in parts 2 to 5 are real: they come from the log of this lab’s automatic test, on 23 December 2026, on Ubuntu 24.04 with Python 3.12.3 and Flask 3.1.3. That test runs the programs on this page again and compares. It was not tested on Windows or on a Mac, and the workshop’s pages were not opened in a browser.

Your programs do not have to be the same as these. What matters is which rows come back, what is written in the folder and that each piece of data stays separate from its command.

## 1. Where each piece of data is joined

1. First, a safe interface, one that avoids the interpreter or receives the values separately. Escaping is left for when that does not exist. Validating is not enough on its own, because many applications need special signs in what they receive.
2. Data can be an argument of the very program you meant to call: `--help` does not run another program, and it changes what this one does.
3. Having the spaces and the special signs properly quoted becomes the application’s responsibility.

| Function | The data and who wrote it | Who reads the command | Where they are joined |
| --- | --- | --- | --- |
| `buscar` | The surname, whoever is searching | SQLite | `"... apellido = '" + apellido` |
| `ordenar` | The order. The screen offers three, but whatever is sent arrives | SQLite | `" ORDER BY " + orden` |
| `aplicar_filtro` | A text a customer saved earlier | SQLite | `"... LIKE '%" + filtro["texto"]` |
| `filtrar_con_agente` | Field, operator and value, the agent | SQLite | The `f"..."` that builds `condicion` |
| `imprimir` | The title, whoever logged the repair | The shell, and then the label program | The `f"..."` that builds `orden` |

`guardar_filtro` does not go in the table: it uses `?`. The text goes in properly and is joined to a command only when `aplicar_filtro` reads it.

## 2. Seeing the command that is built

The lists in `explorar.py`, completed:

```python
BUSQUEDAS = [
    "Rivas",
    "D'Ávila",
    "x' OR '1'='1",
]
ORDENES = [
    "costo",
    "id LIMIT 1",
]
FILTROS = [
    "carga",
    "x' OR titulo LIKE '",
]
```

```text
== búsqueda
dato: Rivas
   orden:   WHERE cliente_id = ? AND apellido = 'Rivas' ORDER BY id
   valores: (1,)
   filas:   [1, 5]
dato: D'Ávila
   orden:   WHERE cliente_id = ? AND apellido = 'D'Ávila' ORDER BY id
   valores: (1,)
   error:   OperationalError near "Ávila": syntax error
dato: x' OR '1'='1
   orden:   WHERE cliente_id = ? AND apellido = 'x' OR '1'='1' ORDER BY id
   valores: (1,)
   filas:   [1, 2, 3, 4, 5]
== orden
dato: costo
   orden:   WHERE cliente_id = ? ORDER BY costo
   valores: (1,)
   filas:   [5, 3, 1]
dato: id LIMIT 1
   orden:   WHERE cliente_id = ? ORDER BY id LIMIT 1
   valores: (1,)
   filas:   [1]
== filtro guardado
dato: carga
   orden:   WHERE cliente_id = ? AND titulo LIKE '%carga%' ORDER BY id
   valores: (1,)
   filas:   [3]
dato: x' OR titulo LIKE '
   orden:   WHERE cliente_id = ? AND titulo LIKE '%x' OR titulo LIKE '%' ORDER BY id
   valores: (1,)
   filas:   [1, 2, 3, 4, 5]
```

- **`D'Ávila`** gives an error. The apostrophe closes the text, and `Ávila'` is left loose in the query.
- **`x' OR '1'='1`** brings five rows, and Ana has three. The condition became `cliente_id = ? AND apellido = 'x' OR '1'='1'`. `AND` is resolved before `OR`, so it is enough for `'1'='1'` to be met, and it always is. The `?` for the account was in the right place and did not prevent it: it protects the value that goes through it, not the rest of the query.
- **`id LIMIT 1`** brings no one else’s rows and leaves out two of her own. `LIMIT` says how many rows to return, and nobody had put it in the query.
- **`x' OR titulo LIKE '`** does the same as the search, one step later. The `INSERT` saved it without any problem.

**It demonstrates** that those texts change the query. **It does not demonstrate** that anyone has used them, or how much more could be done with them.

## 3. Separating the queries

The tests for the queries. They go inside the `Inyeccion` class:

```python
    def test_se_ordena_por_costo(self):
        respuesta = self.ana.get("/ordenadas", query_string={"orden": "costo"})
        self.assertEqual(numeros(respuesta), [5, 3, 1])

    def test_un_orden_fuera_del_menu_se_rechaza(self):
        respuesta = self.ana.get("/ordenadas", query_string={"orden": "id LIMIT 1"})
        self.assertEqual(numeros(respuesta), [])
        self.assertEqual(respuesta.status_code, 400)

    def test_un_filtro_guardado_no_cambia_la_consulta(self):
        respuesta = self.ana.post("/filtros", data={"texto": "x' OR titulo LIKE '"},
                                  follow_redirects=True)
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(numeros(respuesta), [])

    def test_el_valor_del_agente_no_cambia_la_consulta(self):
        self.taller.agente_propone("apellido", "=", "x' OR '1'='1")
        respuesta = self.ana.get("/agente", query_string={"pedido": "las de Rivas"})
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(numeros(respuesta), [])

    def test_el_campo_del_agente_sale_de_la_lista(self):
        self.taller.agente_propone("0 OR costo", ">", "0")
        respuesta = self.ana.get("/agente", query_string={"pedido": "las baratas"})
        self.assertEqual(numeros(respuesta), [])
        self.assertEqual(respuesta.status_code, 400)
```

The lines that matter in `antes-consultas.txt`, taken out with `grep -E "^(FAIL|ERROR|AssertionError|Ran|OK)"`:

```text
FAIL: test_el_campo_del_agente_sale_de_la_lista (test_inyeccion.Inyeccion.test_el_campo_del_agente_sale_de_la_lista)
AssertionError: Lists differ: [1, 2, 3, 4, 5] != []
FAIL: test_el_valor_del_agente_no_cambia_la_consulta (test_inyeccion.Inyeccion.test_el_valor_del_agente_no_cambia_la_consulta)
AssertionError: Lists differ: [1, 2, 3, 4, 5] != []
FAIL: test_un_filtro_guardado_no_cambia_la_consulta (test_inyeccion.Inyeccion.test_un_filtro_guardado_no_cambia_la_consulta)
AssertionError: Lists differ: [1, 2, 3, 4, 5] != []
FAIL: test_un_orden_fuera_del_menu_se_rechaza (test_inyeccion.Inyeccion.test_un_orden_fuera_del_menu_se_rechaza)
AssertionError: Lists differ: [1] != []
FAIL: test_el_apellido_no_cambia_la_consulta (test_modelo.Buscar.test_el_apellido_no_cambia_la_consulta)
AssertionError: Lists differ: [1, 2, 3, 4, 5] != []
FAIL: test_un_apellido_con_apostrofo (test_modelo.Buscar.test_un_apellido_con_apostrofo)
AssertionError: 500 != 200
Ran 12 tests
FAILED (failures=6)
```

`test_se_ordena_por_costo` passes from the start. It is a control: it warns you if the fix stops the sorting. The other two failures are from the tests that come with the practice.

In `consultas.py`, before `buscar`:

```python
# El texto que va en la consulta es siempre uno de estos, escrito acá.
ORDENES = {"fecha": "fecha", "titulo": "titulo", "costo": "costo"}
CAMPOS = {"costo": "costo", "fecha": "fecha", "apellido": "apellido"}
OPERADORES = {"<": "<", ">": ">", "=": "="}
```

And the four functions:

```python
def buscar(con, cuenta_id, apellido):
    """Las reparaciones a nombre de ese apellido."""
    return con.execute(
        DE_LA_CUENTA + " AND apellido = ? ORDER BY id", (cuenta_id, apellido)).fetchall()


def ordenar(con, cuenta_id, orden):
    """Todas, en el orden que se eligió en la pantalla: fecha, titulo o costo."""
    if orden not in ORDENES:
        raise ValueError("Ese orden no está en el menú.")
    return con.execute(DE_LA_CUENTA + " ORDER BY " + ORDENES[orden], (cuenta_id,)).fetchall()


def aplicar_filtro(con, cuenta_id, filtro_id):
    """Las reparaciones con ese texto en el título. None si el filtro no es de esa cuenta."""
    filtro = con.execute(
        "SELECT texto FROM filtros WHERE id = ? AND cuenta_id = ?",
        (filtro_id, cuenta_id)).fetchone()
    if filtro is None:
        return None
    return con.execute(
        DE_LA_CUENTA + " AND titulo LIKE ? ORDER BY id",
        (cuenta_id, "%" + filtro["texto"] + "%")).fetchall()


def filtrar_con_agente(con, cuenta_id, propuesta):
    """Las que cumplen lo que propuso el agente: {"campo": ..., "operador": ..., "valor": ...}."""
    if propuesta["campo"] not in CAMPOS or propuesta["operador"] not in OPERADORES:
        raise ValueError("Ese filtro no se puede usar.")
    valor = propuesta["valor"]
    if propuesta["campo"] == "costo":
        valor = int(valor)  # si no es un número entero, lanza ValueError
    condicion = f" AND {CAMPOS[propuesta['campo']]} {OPERADORES[propuesta['operador']]} ?"
    return con.execute(
        DE_LA_CUENTA + condicion + " ORDER BY id", (cuenta_id, valor)).fetchall()
```

Three things to look at:

- **There are still `+` and `f"..."`.** They are not the flaw. What is pasted comes from a dictionary written in the program, and what arrives is used only for choosing.
- **In the filter, the `%` signs go in the value.** `LIKE '%?%'` does not work: between quotes, the `?` is one more letter, and the database complains because there is a value too many. A `%` that comes in the saved text still means “anything” inside `LIKE`. It can bring too many of Ana’s own repairs, and it does not change the rest of the query.
- **The `int` is not the fix.** With the `?` alone, `0' OR '1'='1` no longer brings anyone else’s rows. But the column holds numbers, and SQLite considers any number smaller than a text: all three of Ana’s would come back, as if they were all cheap. That is why the test for the value uses `apellido`: with `costo`, the `int` rejects the text before it reaches the query, and the test passes even if the parameter is undone.

Using an order of your own, for example by date, when an unknown one arrives is fine too. In that case, the test expects Ana’s three repairs in that order.

The agent’s proposals in `explorar.py`:

```python
PROPUESTAS = [
    {"campo": "costo", "operador": "<", "valor": "10000"},
    {"campo": "costo", "operador": "<", "valor": "0' OR '1'='1"},
    {"campo": "0 OR costo", "operador": ">", "valor": "0"},
]
```

With the unfixed function, they gave this:

```text
== filtro del agente
dato: {'campo': 'costo', 'operador': '<', 'valor': '10000'}
   orden:   WHERE cliente_id = ? AND costo < '10000' ORDER BY id
   valores: (1,)
   filas:   [5]
dato: {'campo': 'costo', 'operador': '<', 'valor': "0' OR '1'='1"}
   orden:   WHERE cliente_id = ? AND costo < '0' OR '1'='1' ORDER BY id
   valores: (1,)
   filas:   [1, 2, 3, 4, 5]
dato: {'campo': '0 OR costo', 'operador': '>', 'valor': '0'}
   orden:   WHERE cliente_id = ? AND 0 OR costo > '0' ORDER BY id
   valores: (1,)
   filas:   [1, 2, 3, 4, 5]
```

And this is what the whole of `explorar.py` gives after the fix:

```text
== búsqueda
dato: Rivas
   orden:   WHERE cliente_id = ? AND apellido = ? ORDER BY id
   valores: (1, 'Rivas')
   filas:   [1, 5]
dato: D'Ávila
   orden:   WHERE cliente_id = ? AND apellido = ? ORDER BY id
   valores: (1, "D'Ávila")
   filas:   [3]
dato: x' OR '1'='1
   orden:   WHERE cliente_id = ? AND apellido = ? ORDER BY id
   valores: (1, "x' OR '1'='1")
   filas:   []
== orden
dato: costo
   orden:   WHERE cliente_id = ? ORDER BY costo
   valores: (1,)
   filas:   [5, 3, 1]
dato: id LIMIT 1
   error:   ValueError Ese orden no está en el menú.
== filtro guardado
dato: carga
   orden:   WHERE cliente_id = ? AND titulo LIKE ? ORDER BY id
   valores: (1, '%carga%')
   filas:   [3]
dato: x' OR titulo LIKE '
   orden:   WHERE cliente_id = ? AND titulo LIKE ? ORDER BY id
   valores: (1, "%x' OR titulo LIKE '%")
   filas:   []
== filtro del agente
dato: {'campo': 'costo', 'operador': '<', 'valor': '10000'}
   orden:   WHERE cliente_id = ? AND costo < ? ORDER BY id
   valores: (1, 10000)
   filas:   [5]
dato: {'campo': 'costo', 'operador': '<', 'valor': "0' OR '1'='1"}
   error:   ValueError invalid literal for int() with base 10: "0' OR '1'='1"
dato: {'campo': '0 OR costo', 'operador': '>', 'valor': '0'}
   error:   ValueError Ese filtro no se puede usar.
```

The whole text travels in `valores`, and the command is the same for an ordinary surname and for an odd one. Where there is an error no command appears: the data was rejected before reaching the database.

## 4. The label program

```python
TITULOS = [
    "Zumba un poco",
    'Pantalla de 6" partida',
    "$(touch marca.txt)",
    "--copias=99",
    "-urgente",
]
```

```text
== etiqueta
dato: Zumba un poco
   orden:   "python3" "etiquetador.py" --numero 5 "Zumba un poco"
   etiquetas: 1 ['5 | Zumba un poco']
   archivos:  ['etiquetas.txt']
dato: Pantalla de 6" partida
   orden:   "python3" "etiquetador.py" --numero 5 "Pantalla de 6" partida"
   error:   ['/bin/sh: 1: Syntax error: Unterminated quoted string']
   etiquetas: 0 []
   archivos:  []
dato: $(touch marca.txt)
   orden:   "python3" "etiquetador.py" --numero 5 "$(touch marca.txt)"
   etiquetas: 1 ['5 | ']
   archivos:  ['etiquetas.txt', 'marca.txt']
dato: --copias=99
   orden:   "python3" "etiquetador.py" --numero 5 "--copias=99"
   etiquetas: 99 ['5 | ']
   archivos:  ['etiquetas.txt']
dato: -urgente
   orden:   "python3" "etiquetador.py" --numero 5 "-urgente"
   error:   ['etiquetador.py: error: unrecognized arguments: -urgente']
   etiquetas: 0 []
   archivos:  []
```

- **`Pantalla de 6" partida`** is an ordinary title. The quote closes the text, another one is left over and the shell cannot read the command.
- **`$(touch marca.txt)`** made the shell run another program before calling the label one. `marca.txt` appeared, and the title was left empty. It was between double quotes, and that was not enough.
- **`--copias=99`** ran nothing else. The label program read it as an option: 99 labels with no title.

The two tests:

```python
    def test_el_titulo_no_ejecuta_nada(self):
        numero = self.taller.agregar("$(touch marca.txt)")
        self.tomas.post(f"/reparaciones/{numero}/etiqueta")
        self.assertEqual(self.taller.archivos(), ["etiquetas.txt"])
        self.assertEqual(self.taller.etiquetas(), [f"{numero} | $(touch marca.txt)"])

    def test_el_titulo_no_se_lee_como_opcion(self):
        numero = self.taller.agregar("--copias=99")
        self.tomas.post(f"/reparaciones/{numero}/etiqueta")
        self.assertEqual(self.taller.etiquetas(), [f"{numero} | --copias=99"])
```

```text
FAIL: test_el_titulo_no_ejecuta_nada (test_inyeccion.Inyeccion.test_el_titulo_no_ejecuta_nada)
AssertionError: Lists differ: ['etiquetas.txt', 'marca.txt'] != ['etiquetas.txt']
FAIL: test_el_titulo_no_se_lee_como_opcion (test_inyeccion.Inyeccion.test_el_titulo_no_se_lee_como_opcion)
AssertionError: Lists differ: ['6 | ', '6 | ', '6 | ', '6 | ', '6 | ', '6 | '[740 chars] | '] != ['6 | --copias=99']
Ran 14 tests
FAILED (failures=2)
```

With the list and without `shell=True`, but still without `--`:

```text
FAIL: test_el_titulo_no_se_lee_como_opcion (test_inyeccion.Inyeccion.test_el_titulo_no_se_lee_como_opcion)
AssertionError: Lists differ: ['6 | ', '6 | ', '6 | ', '6 | ', '6 | ', '6 | '[740 chars] | '] != ['6 | --copias=99']
Ran 14 tests
FAILED (failures=1)
```

The first one passes and the second one fails. They are two different readers, and each one takes its own fix. In `etiquetas.py`:

```python
def imprimir(numero, titulo, carpeta):
    """Una etiqueta con el número y el título. El programa la escribe en esa carpeta."""
    subprocess.run([sys.executable, PROGRAMA, "--numero", str(numero), "--", titulo],
                   cwd=carpeta, check=True, timeout=20,
                   capture_output=True, text=True, encoding="utf-8")
```

`explorar.py`, afterwards:

```text
== etiqueta
dato: Zumba un poco
   orden:   ['python3', 'etiquetador.py', '--numero', '5', '--', 'Zumba un poco']
   etiquetas: 1 ['5 | Zumba un poco']
   archivos:  ['etiquetas.txt']
dato: Pantalla de 6" partida
   orden:   ['python3', 'etiquetador.py', '--numero', '5', '--', 'Pantalla de 6" partida']
   etiquetas: 1 ['5 | Pantalla de 6" partida']
   archivos:  ['etiquetas.txt']
dato: $(touch marca.txt)
   orden:   ['python3', 'etiquetador.py', '--numero', '5', '--', '$(touch marca.txt)']
   etiquetas: 1 ['5 | $(touch marca.txt)']
   archivos:  ['etiquetas.txt']
dato: --copias=99
   orden:   ['python3', 'etiquetador.py', '--numero', '5', '--', '--copias=99']
   etiquetas: 1 ['5 | --copias=99']
   archivos:  ['etiquetas.txt']
dato: -urgente
   orden:   ['python3', 'etiquetador.py', '--numero', '5', '--', '-urgente']
   etiquetas: 1 ['5 | -urgente']
   archivos:  ['etiquetas.txt']
```

## 5. The table and the checker

| Data | Command it formed | Fix | Test |
| --- | --- | --- | --- |
| Surname: `x' OR '1'='1` | `cliente_id = ? AND apellido = 'x' OR '1'='1'` | Parameter | `test_el_apellido_no_cambia_la_consulta`: 0 rows, before 5 |
| Order: `id LIMIT 1` | `ORDER BY id LIMIT 1` | List of allowed orders | `test_un_orden_fuera_del_menu_se_rechaza`: 400, before 1 row |
| Saved filter: `x' OR titulo LIKE '` | `titulo LIKE '%x' OR titulo LIKE '%'` | Parameter where it is used, not where it is saved | `test_un_filtro_guardado_no_cambia_la_consulta`: 0 rows, before 5 |
| Agent’s value: `x' OR '1'='1` | `apellido = 'x' OR '1'='1'` | Parameter | `test_el_valor_del_agente_no_cambia_la_consulta`: 0 rows, before 5 |
| Agent’s field: `0 OR costo` | `cliente_id = ? AND 0 OR costo > '0'` | List of fields and of operators | `test_el_campo_del_agente_sale_de_la_lista`: 400, before 5 rows |
| Title: `$(touch marca.txt)` | `... --numero 6 "$(touch marca.txt)"`, read by the shell | Arguments in a list, no shell | `test_el_titulo_no_ejecuta_nada`: `marca.txt` does not appear |
| Title: `--copias=99` | `... --numero 6 --copias=99`, read by the program | `--` before the title | `test_el_titulo_no_se_lee_como_opcion`: 1 label, before 99 |

The output in `despues.txt`, except for the time, which changes:

```text
..............
----------------------------------------------------------------------
Ran 14 tests

OK
```

The checker ends with:

```text
Todo bien.
```

**It demonstrates** that these five functions treat the texts tested as data, and that ordinary use still works. **It does not demonstrate** that there is no other function with the same cause: for that you have to look through all the code for where a command is built.

## 6. No help: the radio station

We ran the two functions with that data. The output says `título` (title), `el último subido` (the last one uploaded) and `segundos` (seconds):

```text
A -> ['Lluvia en el puerto', 'Tormenta']
B -> []
C -> ['Lluvia en el puerto', 'Tormenta']
D -> ['Lluvia en el puerto', 'Tormenta']
E -> ['Lluvia en el puerto', 'Tormenta', 'Viento']
F -> título: lluvia; touch marca.txt | segundos: 30
G -> título: el último subido | segundos: 5
```

| | What happens |
| --- | --- |
| A | Fine: two titles from programme 7, in alphabetical order |
| B | Fine: the text travelled as a parameter and no title contains it |
| C | Fine: the key is not in `ORDENES`, and `get` returns `"titulo"`. Nothing of what was sent reaches the query |
| D | **It was read as part of the command.** The database did the sum and returned two rows. A text that gets calculated is not data |
| E | All three come back. In SQLite, a negative `LIMIT` means “no limit”. With a parameter the same would happen: it is a value that makes no sense, not a changed command |
| F | Fine as far as the shell goes, because there is none: the whole title arrives as a single argument |
| G | **The program reads it as an option.** It is left without a title and trims the last recording uploaded |

**The verdict.** It is true that there is no shell and that the text goes with `?`. It does not follow that no data can be read as a command: in D the database reads it and in G, the program. The part about the order is wrong too. It is the only pasted thing that is right, because it comes from a dictionary of their own. What still has to be fixed is `cuantos`.

**The fixes.** `LIMIT ?`, with the value turned into a whole number and checked: between 1 and 20, for example. The parameter fixes D and the range fixes E. In `recortar`, `"--"` before the title.

**What that test says.** That the text searched for does not change the query. It does not look at `cuantos` or at the title to be trimmed. At least two more would be needed: one with `cuantos` equal to `1 + 1`, expecting a rejection, and another with a title that starts with hyphens.

**What cannot be known:** whether anyone has already sent something like this, whether the page checks that the person searching belongs to that radio programme, what `recortar.py` does with its other options, if it has any, and whether there are more functions that build commands.
