---
original: ced82557e48e
---
# Solution: four submissions the screen does not offer

The outputs in parts 2 to 5 are real: they come from the log of this lab’s automatic test, on 23 December 2026, on Ubuntu 24.04 with Python 3.12.3 and Flask 3.1.3. That test runs the programs on this page again and compares. Nothing was tested on Windows or on a Mac, and the form was not opened in a browser: what is said about it comes from the MDN documentation.

Your programs do not have to be the same as these. What matters is what gets in, what does not and what ends up saved.

## 1. What the screen promises

1. Syntax, that it has the expected form, and semantics, that it makes sense for the operation. `2019-01-05` is a date and is no use for bringing in a phone.
2. Legitimate names are rejected and the database query is no safer.
3. In `response.data`, which is bytes, or in `response.text`. The data goes in `data`, in a dictionary.

| Field | What limit the page gives it | Does `crear` repeat it? |
| --- | --- | --- |
| `tipo` | Three options, and required | No |
| `titulo` | Required, up to 80 characters | No |
| `apellido` | Required, up to 60 characters | No |
| `fecha` | Required, between today and 90 days later | No |
| `costo` | It is hidden. `costo.js` gives it the one for the chosen type | No: it saves the one that arrives |

The `reparaciones` table does not stop it either: those five columns accept anything, including being missing.

## 2. Sending what the screen does not allow

The dictionary in `explorar.py`:

```python
ENVIOS = {
    "válido": VALIDO,
    "tipo": {**VALIDO, "tipo": "television"},
    "costo": {**VALIDO, "costo": "1"},
    "fecha": {**VALIDO, "fecha": "2027-03-09"},
    "sin título": {campo: valor for campo, valor in VALIDO.items() if campo != "titulo"},
}
```

```text
válido: respuesta 303
   guardado: {'tipo': 'bateria', 'titulo': 'No carga', 'apellido': 'Rivas', 'fecha': '2027-03-15', 'costo': 30000}
tipo: respuesta 303
   guardado: {'tipo': 'television', 'titulo': 'No carga', 'apellido': 'Rivas', 'fecha': '2027-03-15', 'costo': 30000}
costo: respuesta 303
   guardado: {'tipo': 'bateria', 'titulo': 'No carga', 'apellido': 'Rivas', 'fecha': '2027-03-15', 'costo': 1}
fecha: respuesta 303
   guardado: {'tipo': 'bateria', 'titulo': 'No carga', 'apellido': 'Rivas', 'fecha': '2027-03-09', 'costo': 30000}
sin título: respuesta 303
   guardado: {'tipo': 'bateria', 'titulo': None, 'apellido': 'Rivas', 'fecha': '2027-03-15', 'costo': 30000}
```

All five answer the same. The 303 sends the browser to the page of the repair just entered: as far as the application is concerned, everything went well. In the output, `guardado` means saved.

In `titulo` there is `None`, which in the database is `NULL`: there is no value. `datos.get("titulo")` does not fail when the field did not arrive, it returns `None`, and the table accepts it. With `datos["titulo"]`, Flask would have answered 400 in that case, but an empty title would still get in.

The workshop’s page would show the four like any other. Someone would probably notice late: when looking for the television, when charging 1 or when seeing something due yesterday.

**It demonstrates** that those four submissions are saved. **It does not demonstrate** that someone has sent them before: you would have to look at the real data.

## 3. The tests, red first

They go inside the `Crear` class, below the control:

```python
    def test_un_tipo_fuera_de_la_lista_no_se_guarda(self):
        respuesta = self.cliente.post("/reparaciones", data={**VALIDO, "tipo": "television"})
        self.assertEqual(self.nuevas(), [])
        self.assertEqual(respuesta.status_code, 400)

    def test_el_costo_lo_calcula_el_servidor(self):
        self.cliente.post("/reparaciones", data={**VALIDO, "costo": "1"})
        self.assertEqual([fila["costo"] for fila in self.nuevas()], [30000])

    def test_una_fecha_pasada_no_se_guarda(self):
        respuesta = self.cliente.post("/reparaciones", data={**VALIDO, "fecha": "2027-03-09"})
        self.assertEqual(self.nuevas(), [])
        self.assertEqual(respuesta.status_code, 400)

    def test_una_reparacion_sin_titulo_no_se_guarda(self):
        sin_titulo = {campo: valor for campo, valor in VALIDO.items() if campo != "titulo"}
        respuesta = self.cliente.post("/reparaciones", data=sin_titulo)
        self.assertEqual(self.nuevas(), [])
        self.assertEqual(respuesta.status_code, 400)
```

If you chose to reject the changed cost, your second test looks like the other three.

`antes.txt` is long, because it brings each comparison. These are the lines that matter, taken out with `grep -E "^(FAIL|ERROR|AssertionError|Ran|OK)" antes.txt` and without the time:

```text
FAIL: test_el_costo_lo_calcula_el_servidor (test_crear.Crear.test_el_costo_lo_calcula_el_servidor)
AssertionError: Lists differ: [1] != [30000]
FAIL: test_un_tipo_fuera_de_la_lista_no_se_guarda (test_crear.Crear.test_un_tipo_fuera_de_la_lista_no_se_guarda)
AssertionError: Lists differ: [{'id': 3, 'cliente_id': 1, 'tecnico_id': [127 chars]da'}] != []
FAIL: test_una_fecha_pasada_no_se_guarda (test_crear.Crear.test_una_fecha_pasada_no_se_guarda)
AssertionError: Lists differ: [{'id': 3, 'cliente_id': 1, 'tecnico_id': [124 chars]da'}] != []
FAIL: test_una_reparacion_sin_titulo_no_se_guarda (test_crear.Crear.test_una_reparacion_sin_titulo_no_se_guarda)
AssertionError: Lists differ: [{'id': 3, 'cliente_id': 1, 'tecnico_id': [118 chars]da'}] != []
Ran 7 tests
FAILED (failures=4)
```

Seven run: your four, the control and the two from the model. Four fail, and the control and the model pass. All four stop on the line that looks at the database, and that is why they never compare the code. It is the expected reason: there was a row where there should have been none, or a cost of 1.

**It demonstrates** that the tests notice the flaw. **It does not demonstrate** yet that they pass with a fix.

## 4. The fix, on the server

In `taller/reparaciones.py`, the `import` at the top:

```python
from datetime import date, timedelta
```

And at the end, in place of `crear`:

```python
def revisar(datos, hoy):
    """Los valores comprobados y ningún error, o ningún valor y la lista de errores."""
    errores = []
    tipo = datos.get("tipo", "")
    if tipo not in COSTOS:
        errores.append("Elegí un tipo de la lista.")
    titulo = datos.get("titulo", "").strip()
    if not 1 <= len(titulo) <= 80:
        errores.append("El título lleva entre 1 y 80 caracteres.")
    apellido = datos.get("apellido", "").strip()
    if not 1 <= len(apellido) <= 60:
        errores.append("El apellido lleva entre 1 y 60 caracteres.")
    try:
        fecha = date.fromisoformat(datos.get("fecha", ""))
    except ValueError:
        errores.append("Escribí una fecha que exista.")
    else:
        if not hoy <= fecha <= hoy + timedelta(days=90):
            errores.append("La fecha va desde hoy hasta 90 días después.")
    if errores:
        return None, errores
    return {"tipo": tipo, "titulo": titulo, "apellido": apellido,
            "fecha": fecha.isoformat(), "costo": COSTOS[tipo]}, []


@rutas.post("/reparaciones")
def crear():
    cuenta = pedir_rol("cliente")
    valores, errores = revisar(request.form, current_app.config["HOY"]())
    if errores:
        return formulario(request.form, errores), 400
    con = abierta()
    cursor = con.execute(
        "INSERT INTO reparaciones (cliente_id, tipo, titulo, apellido, fecha, costo)"
        " VALUES (?, ?, ?, ?, ?, ?)",
        (cuenta["id"], valores["tipo"], valores["titulo"], valores["apellido"],
         valores["fecha"], valores["costo"]))
    con.commit()
    return redirect(url_for("reparaciones.ver", numero=cursor.lastrowid), 303)
```

`request.form` is used in two places: to check, and to give the person back what they wrote. Only `valores` reach the database. The cost comes from `COSTOS[tipo]`, and if one came in the submission it is not looked at.

If you chose to reject, add this before `if errores:`. What arrives is a text, and that is why it is compared with `str(...)`:

```python
    if tipo in COSTOS and "costo" in datos and datos["costo"] != str(COSTOS[tipo]):
        errores.append("El costo cambió: revisalo y volvé a cargar.")
```

If the page does not run `costo.js`, the hidden field arrives with 45000 and this version rejects the other types. Removing the field avoids that.

With the fix, the same seven tests pass. These are the ones added, also inside `Crear`:

```python
    def test_los_textos_legitimos_se_guardan_igual(self):
        for cambio in ({"apellido": "D'Angelo"}, {"apellido": "Núñez"},
                       {"titulo": "No carga 🔋"}):
            with self.subTest(cambio):
                self.cliente.post("/reparaciones", data={**VALIDO, **cambio})
                guardada = self.taller.reparaciones()[-1]
                self.assertEqual({campo: guardada[campo] for campo in cambio}, cambio)

    def test_los_bordes(self):
        casos = [({"fecha": "2027-03-10"}, 303), ({"fecha": "2027-06-08"}, 303),
                 ({"fecha": "2027-06-09"}, 400), ({"titulo": "t" * 80}, 303),
                 ({"titulo": "t" * 81}, 400)]
        for cambio, codigo in casos:
            with self.subTest(cambio):
                antes = len(self.taller.reparaciones())
                respuesta = self.cliente.post("/reparaciones", data={**VALIDO, **cambio})
                self.assertEqual(respuesta.status_code, codigo)
                guardadas = len(self.taller.reparaciones()) - antes
                self.assertEqual(guardadas, 1 if codigo == 303 else 0)
```

`subTest` marks each turn of the loop as a case: if one fails, it says which and carries on with the rest. Writing one test per case is fine too.

The output in `despues.txt`, minus the time, which changes:

```text
.........
----------------------------------------------------------------------
Ran 9 tests

OK
```

**Break it.** We removed the check on the list of types and left `COSTOS.get(tipo)` instead of `COSTOS[tipo]`. Only one fails:

```text
FAIL: test_un_tipo_fuera_de_la_lista_no_se_guarda (test_crear.Crear.test_un_tipo_fuera_de_la_lista_no_se_guarda)
```

If you only delete the two lines of the `if`, `COSTOS[tipo]` stops with `KeyError` and the test says `ERROR`. It gets noticed too, but for another reason: an invented type was not saved, the application broke.

The checker, from “Tus pruebas” (your tests) on:

```text
== Tus pruebas
bien  con tu aplicación pasan las 9
bien  si la aplicación guarda un tipo fuera de la lista, falla al menos una
bien  si la aplicación guarda el costo que llega, falla al menos una
bien  si la aplicación guarda una fecha pasada, falla al menos una
bien  si la aplicación guarda sin título, falla al menos una
bien  si la aplicación rechaza un apóstrofo, falla al menos una
bien  si la aplicación rechaza una tilde, falla al menos una
bien  si la aplicación rechaza un emoji, falla al menos una
Todo bien.
```

**It demonstrates** that these rules are met on the route that enters repairs, with the cases tested. **It does not demonstrate** anything about other routes, or that these are the rules the workshop needs.

## 5. Correct data, badly used

```text
1. El apellido, pegado en la consulta:
   error: near "Ávila": syntax error
2. El apellido, como parámetro:
   [('Cambiar <b>vidrio</b>',)]
3. El título, pegado en la página:
   <h1>Cambiar <b>vidrio</b></h1>
4. El título, escapado como lo hace la plantilla:
   <h1>Cambiar &lt;b&gt;vidrio&lt;/b&gt;</h1>
```

The four points are: the surname pasted into the query, the surname as a parameter, the title pasted into the page and the title escaped as the template does it.

`crear` saves `D'Ávila` because its `INSERT` uses `?` and passes the values separately. Validation had nothing to do with it: it let the surname through, which was the right thing.

One possible answer: “It leaves out D'Ávila, O'Connor and anyone who writes ‘screen < 5 inches’. It does not cover the other texts that can change a command, or the data that is already saved. Parameters go in each query and escaping goes on each page, which is where you know how the data is going to be read”.

## 6. No help: the bicycle rental

We ran the two functions with those data:

```text
A -> 18000
B -> ['plan']
C -> -18000
D -> -12000
E -> 18000
F -> 12000
```

| | What happens |
| --- | --- |
| A | It is saved properly: 3000 × 2 bicycles × 3 days |
| B | It is rejected because of the plan |
| C | It is saved with a **negative** total: `-2` is a number and is not greater than 4 |
| D | It is saved with a **negative** total: it is returned before it is collected. Each date, on its own, is valid |
| E | It is saved with 18000. The `total` that arrived is not used |
| F | It is saved with 12000, which looks normal: two mistakes that cancel out |

**The verdict.** It is true that the server works out the total, and that is why E achieves nothing. It is also true that each field goes through some check. It does not follow that nobody can pay less. A sum done on the server with badly checked data gives a bad result: C, D and F get in.

**The missing rules.** The quantity, between 1 and 4. And a rule that looks at two fields together: `hasta` cannot be earlier than `desde`.

```python
if not 1 <= cantidad <= 4:
    errores.append("cantidad")
if desde < hoy or hasta < desde:
    errores.append("fechas")
```

The second also covers `hasta < hoy`: if `desde` is not past and `hasta` is not earlier, `hasta` is not past either. Asking only for a total greater than zero stops C and D and lets F through. It looks at the result of the sum, not at the data it was done with.

**What that test says.** That a submission that answers 403 is not saved. 403 means that the server understood the request and does not authorize it; for example, because the test did not sign in with an account. As it passed just the same before `revisar`, it does not notice whether the rule is there or not. It is missing three things: that the request reaches `revisar`, a control that sends A and expects it to be saved, and comparing the code with the one for a validation rejection. Then it has to be seen failing without the rule.

**What cannot be known:** whether there is another route that saves rentals, whether some rental is already saved with a negative total, why it answers 403 and how many days you can rent for at most, because nobody wrote that rule.
