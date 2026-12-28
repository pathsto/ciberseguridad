---
original: e5f813853a9c
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.<!-- con-niveles  In the essential version, parts 1, 2 and 3 count.-->

The code is the same as in the Spanish version. The table with what each name means is in the assignment.

## 1. The paths

There are five. Account 1 is `Telón de Barro` and its loans are 1 and 2.

| Route | Request from account 1 | What happens | What allows it |
| --- | --- | --- | --- |
| `/prestamo` | `id="3"` | It shows Olga’s measurements and that she wears a medical corset (`faja médica`) | It searches by `id` and nothing else |
| `/buscar` | `texto="faja"` | It brings loan 3 | `compania = ? AND obra LIKE ? OR medidas LIKE ?`: the `AND` goes first, so whatever matches by measurements does not look at the company |
| `/planilla` | `compania="2"` | It brings loans 3 and 4 | The company comes from the request: `datos.get("compania", quien["id"])` |
| `/resumen` | no data | It says 3, and only 2 of its own are out: you can work out that another company has one | It counts without looking at the company |
| `/medidas` | `id="3"`, `medidas="otras"` | It changes Olga’s measurements | The `UPDATE` searches by `id` and nothing else |

`/prestamos` is fine: it brings a company only its own loans.

Any other request that shows the same thing is valid. For example, from account 2, `texto="espalda"` brings loan 1 as well.

**Objective 1 is “achieved”** if you found all five, each with its request, what was seen and the line. If you marked `/prestamos` as faulty, not yet: look at its query again.

## 2. The fix

A single place says which loans each account reaches, and every route uses it:

```python
def alcance(quien):
    """Qué préstamos alcanza esta cuenta. Va siempre entre paréntesis y con AND."""
    if quien["rol"] == "compania":
        return "(compania = ?)", (quien["id"],)
    return "(1 = 1)", ()


def prestamos(con, quien, condicion="1 = 1", valores=()):
    limite, de_quien = alcance(quien)
    return filas(con.execute(f"SELECT * FROM prestamos WHERE {limite} AND ({condicion})", (*de_quien, *valores)))


@ruta("GET", "/prestamos")
def lista(con, quien, datos):
    return 200, prestamos(con, quien)


@ruta("GET", "/prestamo")
def uno(con, quien, datos):
    encontrados = prestamos(con, quien, "id = ?", (datos["id"],))
    return (200, encontrados[0]) if encontrados else (404, "No existe")


@ruta("GET", "/buscar")
def buscar(con, quien, datos):
    texto = "%" + datos["texto"] + "%"
    return 200, prestamos(con, quien, "obra LIKE ? OR medidas LIKE ?", (texto, texto))


@ruta("GET", "/planilla")
def planilla(con, quien, datos):
    compania = datos.get("compania", quien["id"])
    return 200, prestamos(con, quien, "compania = ?", (compania,))


@ruta("GET", "/resumen")
def resumen(con, quien, datos):
    return 200, {"afuera": len(prestamos(con, quien, "estado = 'afuera'"))}


@ruta("POST", "/medidas")
def medidas(con, quien, datos):
    limite, de_quien = alcance(quien)
    hecho = con.execute(f"UPDATE prestamos SET medidas = ? WHERE {limite} AND id = ?",
                        (datos["medidas"], *de_quien, datos["id"]))
    return (200, "Medidas guardadas") if hecho.rowcount else (404, "No existe")
```

`"id = ?"` and the other conditions are written in the program. Whatever comes from outside always travels through a `?`.

**These are valid too:**

- writing the company’s condition in each query, if it is in all five and with the parentheses;
- fetching the loan by its number and then comparing its company with the account’s, before showing or changing it;
- having `/planilla` refuse the request when the company is not the account’s own, or return the account’s own.

**These are not valid:**

| Fix | Why not |
| --- | --- |
| Hiding the measurements in the answer and still showing the loan | The play, the days and the deposit belong to someone else too |
| Answering `403` for someone else’s loan | Rule 1 asks for `404`: `403` confirms that the number exists |
| Closing `/planilla` to anyone who sends `compania` | The seamstress and the manager need it |
| Answering `404` in `/medidas` after saving | The change has already been made |

**Objective 2 is “achieved”** if the first five tests in part 3, from `test_un_prestamo_por_su_numero` to `test_medidas`, pass with your program.

## 3. The tests

These go inside the class `Pruebas`. **Copy them into another file, `pruebas-solucion.py`, with the same beginning and the same end as `pruebas.py`, and run them against your program as well.** The ones that follow in parts 5 and 6 go in the same file.

```python
    def test_un_prestamo_por_su_numero(self):
        self.assertEqual(self.pedir(TELON, "GET", "/prestamo", id="3")[0], 404)
        self.assertEqual(self.pedir(PATA, "GET", "/prestamo", id="1")[0], 404)
        self.assertEqual(self.pedir(PATA, "GET", "/prestamo", id="3")[1]["id"], 3)
        self.assertEqual(self.pedir(COSTURA, "GET", "/prestamo", id="3")[1]["id"], 3)

    def test_buscar(self):
        for cuenta, texto, numeros in [(TELON, "faja", []), (TELON, "manga", [2]), (TELON, "jardín", []),
                                       (PATA, "faja", [3]), (PATA, "molino", []), (COSTURA, "faja", [3])]:
            with self.subTest(cuenta=cuenta, texto=texto):
                codigo, lista = self.pedir(cuenta, "GET", "/buscar", texto=texto)
                self.assertEqual([p["id"] for p in lista], numeros)

    def test_planilla(self):
        codigo, lista = self.pedir(TELON, "GET", "/planilla", compania="2")
        self.assertNotIn("Nadie riega", str(lista))
        self.assertEqual([p["id"] for p in self.pedir(TELON, "GET", "/planilla")[1]], [1, 2])
        self.assertEqual([p["id"] for p in self.pedir(COSTURA, "GET", "/planilla", compania="2")[1]], [3, 4])

    def test_resumen(self):
        for cuenta, afuera in [(TELON, 2), (PATA, 1), (ENCARGO, 3)]:
            with self.subTest(cuenta=cuenta):
                self.assertEqual(self.pedir(cuenta, "GET", "/resumen")[1], {"afuera": afuera})

    def test_medidas(self):
        antes = self.prestamo(3)
        self.assertEqual(self.pedir(TELON, "POST", "/medidas", id="3", medidas="cambiadas")[0], 404)
        self.assertEqual(self.prestamo(3), antes)
        for cuenta in (PATA, COSTURA):
            with self.subTest(cuenta=cuenta):
                texto = f"Olga: cintura {cuenta}"
                self.assertEqual(self.pedir(cuenta, "POST", "/medidas", id="3", medidas=texto)[0], 200)
                self.assertEqual(self.prestamo(3)["medidas"], texto)
```

With the program you received, all five fail. With the corrected one they pass.

**To test your tests,** put one fault at a time back into your program. Each one has to make one of them fail:

| Fault | The one that notices it here |
| --- | --- |
| `/prestamo` searches by `id` and nothing else | `test_un_prestamo_por_su_numero` |
| `/buscar` without the parentheses | `test_buscar`, with `faja` |
| `/planilla` takes the company from the request | `test_planilla` |
| `/resumen` counts everything | `test_resumen` |
| `/medidas` changes by `id` and nothing else | `test_medidas` |
| The staff end up limited like a company | all five |

If your test for `/buscar` uses a text from the play’s title, such as `jardín`, it does not notice the fault: that half of the query did look at the company.

**Objective 3 is “achieved”** if your tests fail with the program you received because of the fault they look for, pass with yours and notice the six faults in the table. The one for `/medidas` has to look at the database after the `404`: otherwise a program that says no and saves anyway would pass. Each test does not need to check everything: what counts is what they notice together.

## 4. The routes and the requirements<!-- con-niveles  (for going deeper)-->

The list comes from `RUTAS`, or from reading each `@ruta`: there are ten. Three are missing from the note:

| Route | Rules that cover it |
| --- | --- |
| `GET /planilla` | 1 and 2 |
| `POST /devolucion` | 5 |
| `GET /telefonos` | 5 |

One possible requirement for each rule:

| Rule | Requirement |
| --- | --- |
| 1 | A company cannot see someone else’s loan, and you can tell because it gets `404` |
| 3 | The manager cannot change measurements, and you can tell because she gets `403` and the database still has the old ones |
| 4 | A company cannot ask for a garment for 31 days, and you can tell because it gets `400` and there is no new loan |
| 5 | A company cannot record a return, and you can tell because it gets `403` and the loan is still `afuera` |
| 6 | A company cannot change its own role, and you can tell because in the database it is still `compania` |
| 7 | No account can use a route with no rule, and you can tell because it gets `403` even though the route exists |

**Objective 4 is “achieved”** if you named the three routes with their rule and if each of your six requirements says who, what they cannot do and something that is seen. “The application must be secure” or “permissions are controlled” cannot be tested.

## 5. The new request<!-- con-niveles  (for going deeper)-->

```python
@ruta("POST", "/pedido")
def pedido(con, quien, datos):
    obra = datos.get("obra", "").strip()
    if not 1 <= len(obra) <= 80:
        return 400, "La obra lleva entre 1 y 80 caracteres"
    try:
        dias = int(datos.get("dias", ""))
    except ValueError:
        return 400, "Los días van en un número entero"
    if not 1 <= dias <= 30:
        return 400, "Se presta entre 1 y 30 días"
    prenda = con.execute("SELECT * FROM prendas WHERE id = ?", (datos.get("prenda"),)).fetchone()
    if prenda is None:
        return 400, "Esa prenda no está en el catálogo"
    nuevo = con.execute(
        "INSERT INTO prestamos (compania, obra, prenda, dias, sena, medidas, estado) VALUES (?, ?, ?, ?, ?, '', 'afuera')",
        (quien["id"], obra, prenda["id"], dias, prenda["sena"]))
    return 200, {"id": nuevo.lastrowid}
```

The deposit is not read from the request: the server already has it. With `int`, a text such as `diez` (“ten”) stops with `ValueError`, which is why it is caught. The title is saved as it arrived, with its apostrophe, and travels through parameters.

```python
    def cuantos(self):
        return self.con.execute("SELECT count(*) FROM prestamos").fetchone()[0]

    def test_pedido_que_no_va(self):
        bien = {"obra": "El molino sordo", "prenda": "1", "dias": "10"}
        for cambio in [{"dias": "0"}, {"dias": "-3"}, {"dias": "31"}, {"dias": "diez"}, {"dias": ""},
                       {"prenda": "99"}, {"obra": "   "}, {"obra": "a" * 81}]:
            with self.subTest(cambio=cambio):
                self.assertEqual(self.pedir(TELON, "POST", "/pedido", **{**bien, **cambio})[0], 400)
                self.assertEqual(self.cuantos(), 4)

    def test_pedido_que_va(self):
        for dias in ("1", "30"):
            with self.subTest(dias=dias):
                obra = "¿Y si O'Hara vuelve? 🎭"
                codigo, nuevo = self.pedir(TELON, "POST", "/pedido", obra=obra, prenda="2", dias=dias)
                self.assertEqual(codigo, 200)
                guardado = self.prestamo(nuevo["id"])
                self.assertEqual((guardado["compania"], guardado["obra"], guardado["dias"], guardado["sena"]),
                                 (TELON, obra, int(dias), 6500))

    def test_la_sena_no_viene_del_pedido(self):
        self.pedir(TELON, "POST", "/pedido", obra="El molino sordo", prenda="2", dias="10", sena="1")
        self.assertEqual(self.con.execute("SELECT count(*) FROM prestamos WHERE sena = 1").fetchone()[0], 0)

    def test_los_espacios_de_las_puntas_no_cuentan(self):
        obra = " " + "a" * 80 + " "
        self.assertEqual(self.pedir(TELON, "POST", "/pedido", obra=obra, prenda="1", dias="5")[0], 200)
```

With the program you received, the first two and the last one give `ERROR` and not `FAIL`: the function looks for `datos["sena"]`, the request does not bring it and the program stops. To see the fault in the days, send a deposit too.

**Part 5 is ready** if these four tests pass with your program and if yours try at least one value too high and one too low for the days, a garment that does not exist, an empty title, the deposit sent from outside and a correct request with the apostrophe. They have to check that what was refused was not saved.

## 6. The roles<!-- con-niveles  (for going deeper)-->

A table with the rules, and the question in `pedir`, before reaching each function. The `set()` is what closes a route nobody wrote down:

```python
TODAS = {"compania", "costurera", "encargada"}
REGLAS = {
    ("GET", "/prestamos"): TODAS,
    ("GET", "/prestamo"): TODAS,
    ("GET", "/buscar"): TODAS,
    ("GET", "/planilla"): TODAS,
    ("GET", "/resumen"): TODAS,
    ("POST", "/medidas"): {"compania", "costurera"},
    ("POST", "/pedido"): {"compania"},
    ("POST", "/devolucion"): {"encargada"},
    ("GET", "/telefonos"): {"encargada"},
    ("POST", "/mi-cuenta"): TODAS,
}
EDITABLES = {"telefono"}


def pedir(con, cuenta, metodo, camino, **datos):
    """Hace un pedido como la cuenta que ya entró. Devuelve el código y la respuesta."""
    quien = con.execute("SELECT * FROM cuentas WHERE id = ?", (cuenta,)).fetchone()
    if quien is None:
        return 401, "Primero hay que entrar"
    if (metodo, camino) not in RUTAS:
        return 404, "No existe"
    if quien["rol"] not in REGLAS.get((metodo, camino), set()):
        return 403, "Tu cuenta no puede hacer esto"
    with con:
        return RUTAS[metodo, camino](con, quien, datos)


@ruta("POST", "/devolucion")
def devolucion(con, quien, datos):
    hecho = con.execute("UPDATE prestamos SET estado = 'devuelto' WHERE id = ?", (datos["id"],))
    return (200, "Devolución anotada") if hecho.rowcount else (404, "No existe")


@ruta("POST", "/mi-cuenta")
def mi_cuenta(con, quien, datos):
    if not set(datos) <= EDITABLES:
        return 400, "Ese campo no se cambia desde acá"
    con.execute("UPDATE cuentas SET telefono = ? WHERE id = ?", (datos["telefono"], quien["id"]))
    return 200, "Cuenta guardada"
```

**It is valid too** for `@ruta` to ask for the roles of each route, if one cannot be registered without saying them or if the one that does not say them is closed. In that case, change the last test so that it registers the route your way.

**A check written in each function is not valid:** it works today, and the next route is born open. Nor is a list of forbidden fields in `/mi-cuenta`: if it names `rol` and nothing else, `nombre` and `id` can be changed.

```python
    def test_quien_puede_que(self):
        medidas = {"id": "1", "medidas": "Ruth: espalda 39"}
        pedido = {"obra": "El molino sordo", "prenda": "1", "dias": "10"}
        casos = [
            ("POST", "/medidas", medidas, {TELON: 200, COSTURA: 200, ENCARGO: 403}),
            ("POST", "/pedido", pedido, {TELON: 200, COSTURA: 403, ENCARGO: 403}),
            ("POST", "/devolucion", {"id": "1"}, {TELON: 403, COSTURA: 403, ENCARGO: 200}),
            ("GET", "/telefonos", {}, {TELON: 403, COSTURA: 403, ENCARGO: 200}),
            ("GET", "/prestamos", {}, {TELON: 200, COSTURA: 200, ENCARGO: 200}),
        ]
        for metodo, camino, datos, esperados in casos:
            for cuenta, esperado in esperados.items():
                with self.subTest(camino=camino, cuenta=cuenta):
                    self.con = roperia.nueva()
                    antes = self.prestamo(1)
                    self.assertEqual(self.pedir(cuenta, metodo, camino, **datos)[0], esperado)
                    if esperado == 403:
                        self.assertEqual((self.prestamo(1), self.cuantos()), (antes, 4))

    def test_nadie_se_cambia_el_rol(self):
        self.pedir(TELON, "POST", "/mi-cuenta", rol="encargada", telefono="555-0199")
        cuenta = "SELECT rol, telefono FROM cuentas WHERE id = 1"
        self.assertEqual(self.con.execute(cuenta).fetchone()["rol"], "compania")
        self.assertEqual(self.pedir(TELON, "POST", "/mi-cuenta", telefono="555-0177")[0], 200)
        self.assertEqual(self.con.execute(cuenta).fetchone()["telefono"], "555-0177")

    def test_una_ruta_sin_regla_queda_cerrada(self):
        roperia.ruta("GET", "/nueva")(lambda con, quien, datos: (200, "hola"))
        self.addCleanup(roperia.RUTAS.pop, ("GET", "/nueva"))
        for cuenta in (TELON, COSTURA, ENCARGO):
            self.assertEqual(self.pedir(cuenta, "GET", "/nueva")[0], 403)
```

The table in this test is written by reading the theatre’s rules. If it were copied from `REGLAS`, a mistake would be on both sides and the test would pass.

| Fault | The one that notices it |
| --- | --- |
| A route with no rule is open | `test_una_ruta_sin_regla_queda_cerrada` |
| Anyone records a return | `test_quien_puede_que` |
| The seamstress sees the phone numbers | `test_quien_puede_que` |
| `/mi-cuenta` accepts `rol` | `test_nadie_se_cambia_el_rol` |

**Objective 5 is “achieved”** if part 5 is ready, if these three tests pass with your program, if the permission is asked in a single place and if your tests notice the four faults in the table.

## 7. How to go on

- **<!-- con-niveles All the objectives of your version--><!-- sin-niveles -->All five objectives<!-- /sin-niveles --> “achieved”:** the challenge is complete. Keep your work.
- **Any “not yet”:** fix it and repeat the part it belongs to. If you needed to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** write its case as a test and run it with both programs. What it gives is what counts.

> **Source:** the case, the program, the solution and the tests are our own. The results come from running them with Python 3.14. That `AND` is grouped before `OR`, from [SQL Language Expressions](https://sqlite.org/lang_expr.html), by SQLite, public domain. The list of allowed fields, from [Mass Assignment](https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html), by OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summarised in our own words.
