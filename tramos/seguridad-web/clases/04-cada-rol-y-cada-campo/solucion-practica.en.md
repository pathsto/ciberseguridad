---
original: 37aa5dd26352
---
# Solution: the whole matrix, cell by cell

The outputs are real: they come from the log of this lab’s automatic test, on 23 December 2026, on Ubuntu 24.04 with Python 3.12.3 and Flask 3.1.3. It was not tested on Windows or on a Mac, and no page was opened in a browser.

Your programs do not have to be the same as these. What matters is who gets through, who does not and what is saved.

## 1. The matrix, before looking at the code

1. Decide anyway, and deny. If no rule matches, the answer is no.
2. Because forgetting a single function is enough for someone to get in there.
3. That it is not enough as the only defence: a new field, or one nobody remembered, is left open. And a list of fields does not replace permission over the object and the operation.

```python
RUTAS = {
    # ruta            sin entrar  cliente  tecnico  coordinacion
    "salud":         (SI,         SI,      SI,      SI),
    "lista":         (NO,         SI,      SI,      SI),
    "ver":           (NO,         SI,      SI,      SI),
    "nueva":         (NO,         SI,      NO,      NO),
    "editar":        (NO,         SI,      SI,      SI),
    "asignar":       (NO,         NO,      NO,      SI),
    "costos":        (NO,         NO,      NO,      SI),
    "perfil":        (NO,         SI,      SI,      SI),
    "editar_perfil": (NO,         SI,      SI,      SI),
}

CAMPOS = {
    # campo        cliente  tecnico  coordinacion
    "titulo":     (SI,      NO,      SI),
    "detalle":    (SI,      NO,      SI),
    "estado":     (NO,      SI,      SI),
    "costo":      (NO,      NO,      SI),
    "tecnico_id": (NO,      NO,      NO),
    "cuenta_id":  (NO,      NO,      NO),
    "nombre":     (SI,      SI,      SI),
    "telefono":   (SI,      SI,      SI),
    "rol":        (NO,      NO,      NO),
}
```

That is 14 “no” cells in the first table and 14 in the second. Two cells often make people hesitate. `nueva` with coordination is “no”: “repairs are entered by customers”, and nobody said that coordination does too. `tecnico_id` with coordination is “no” even though that person does assign: the rule says it is changed **only** with the assigning route.

The row that is not enough is `editar`: it has three “yes” cells, and each one counts for different fields. The same happens with `editar_perfil`, because of the role.

## 2. What Alma can do

According to the matrix: 1, it gets through and does not show the button; 2 and 3, no; 4, no; 5, no; 6, no.

```text
1. La página de la reparación 1 contesta 200. ¿Muestra el botón «Asignar»? no
2. POST /reparaciones/1/asignar con {'tecnico': '3'} contesta 200. En la base, tecnico_id: None -> 3
3. POST /reparaciones/1/editar con {'costo': '1'} contesta 200. En la base, costo: 12000 -> 1
4. GET /costos contesta 403
5. POST /perfil con {'rol': 'coordinacion'} contesta 200. En la base, rol: cliente -> coordinacion
6. GET /costos contesta 200
```

The lines say what each request answers (`contesta`) and what changed in the database (`En la base`). `costos` is well written: it asks for the role and reads it from the database. It answers differently because between one request and the other the role changed, and Alma changed it. A correct check on data that anyone can write protects nothing.

**It shows** that those requests are accepted in this copy. **It does not show** that anyone sent them before.

## 3. The tests, red first

They go in the `Matriz` class, below the model:

```python
    def test_rutas(self):
        for ruta, celdas in RUTAS.items():
            for quien, pasa in zip(QUIENES, celdas):
                with self.subTest(ruta=ruta, quien=quien):
                    if pasa:
                        self.assertLess(codigo(quien, ruta), 400)
                    else:
                        self.assertIn(codigo(quien, ruta), (401, 403))

    def test_campos(self):
        for campo, celdas in CAMPOS.items():
            for rol, puede in zip(ROLES, celdas):
                with self.subTest(campo=campo, rol=rol):
                    self.assertEqual(cambia(rol, campo), puede)
```

`antes.txt` is long. These are the lines that matter, taken with `grep -E "^(FAIL|Ran)" antes.txt`, without the time:

```text
FAIL: test_campos (__main__.Matriz.test_campos) (campo='titulo', rol='tecnico')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='detalle', rol='tecnico')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='estado', rol='cliente')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='costo', rol='cliente')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='costo', rol='tecnico')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='tecnico_id', rol='cliente')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='tecnico_id', rol='tecnico')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='tecnico_id', rol='coordinacion')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='cuenta_id', rol='cliente')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='cuenta_id', rol='tecnico')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='cuenta_id', rol='coordinacion')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='rol', rol='cliente')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='rol', rol='tecnico')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='rol', rol='coordinacion')
FAIL: test_rutas (__main__.Matriz.test_rutas) (ruta='asignar', quien='cliente')
FAIL: test_rutas (__main__.Matriz.test_rutas) (ruta='asignar', quien='tecnico')
Ran 4 tests
FAILED (failures=16)
```

That is 16 cells: 2 for routes and the 14 “no” cells for fields. No “no” cell for fields was being met. In `asignar`, whoever has not signed in does not get through: `la_reparacion` looks up the account and stops with `401`. That is enough for that cell and not for the other two.

**It shows** that the tests notice both flaws. **It does not show** anything about routes or fields that are not in the matrix.

## 4. The two causes

```python
TODOS = {"cliente", "tecnico", "coordinacion"}
PUBLICA = "pública"
REGLAS = {
    "salud": PUBLICA,
    "lista": TODOS,
    "ver": TODOS,
    "nueva": {"cliente"},
    "editar": TODOS,
    "asignar": {"coordinacion"},
    "costos": {"coordinacion"},
    "perfil": TODOS,
    "editar_perfil": TODOS,
}


def autorizar():
    """Corre antes de cada pedido, para todas las rutas. Lo que no tiene regla, no pasa."""
    if request.endpoint is None:
        return  # ninguna ruta coincide: Flask contesta 404 o 405
    regla = REGLAS.get(request.endpoint)
    if regla == PUBLICA:
        return
    rol = cuenta_actual()["rol"]
    if regla is None or rol not in regla:
        abort(403)
```

This fixes the two `asignar` cells and leaves the 14 for the fields: `Ran 4 tests`, `FAILED (failures=14)`. Taking out `exigir_rol` changes no result, because `autorizar` runs first and has already decided.

```python
EDITABLES = {
    "reparaciones": {
        "cliente": {"titulo", "detalle"},
        "tecnico": {"estado"},
        "coordinacion": {"titulo", "detalle", "estado", "costo"},
    },
    "cuentas": {
        "cliente": {"nombre", "telefono"},
        "tecnico": {"nombre", "telefono"},
        "coordinacion": {"nombre", "telefono"},
    },
}


def cambios_permitidos(tabla):
    """El formulario que llegó, si todos sus campos son editables para ese rol. Si no, 403."""
    cambios = request.form.to_dict()
    if not set(cambios) <= EDITABLES[tabla].get(cuenta_actual()["rol"], set()):
        abort(403)
    return cambios
```

Between two sets, `<=` asks whether all the elements of the first are in the second. In the functions, one line of each changes:

```python
guardar("reparaciones", numero, cambios_permitidos("reparaciones"))
guardar("cuentas", cuenta_actual()["numero"], cambios_permitidos("cuentas"))
```

Here the whole request is rejected. Ignoring the field also works:

```python
    puede = EDITABLES[tabla].get(cuenta_actual()["rol"], set())
    return {campo: valor for campo, valor in cambios.items() if campo in puede}
```

With the fix, `Ran 4 tests`, `OK`. And `explorar.py`, rejecting:

```text
1. La página de la reparación 1 contesta 200. ¿Muestra el botón «Asignar»? no
2. POST /reparaciones/1/asignar con {'tecnico': '3'} contesta 403. En la base, tecnico_id: None -> None
3. POST /reparaciones/1/editar con {'costo': '1'} contesta 403. En la base, costo: 12000 -> 12000
4. GET /costos contesta 403
5. POST /perfil con {'rol': 'coordinacion'} contesta 403. En la base, rol: cliente -> cliente
6. GET /costos contesta 403
```

If you chose to ignore, lines 3 and 5 answer `400`: without the forbidden field none is left, and `guardar` does not accept an empty form. The database does not change either. If an allowed field arrives as well, the answer is `200`.

**Break it.** With `"costo"` among the customer’s fields a single cell fails, `campo='costo', rol='cliente'`. The matrix did not change, and that is why it notices.

## 5. What does not exist yet, and what no longer counts

```python
    def test_una_ruta_sin_regla_queda_cerrada(self):
        self.taller.app.add_url_rule("/informe", "informe", lambda: "costos del mes")
        for quien, cuenta in QUIENES.items():
            with self.subTest(quien=quien):
                self.assertIn(self.taller.entrar(cuenta).get("/informe").status_code, (401, 403))

    def test_un_rol_retirado_ya_no_pasa(self):
        cora = self.taller.entrar(CORA)
        self.assertEqual(cora.get("/costos").status_code, 200)
        self.taller.cambiar_rol(CORA, None)
        self.assertEqual(cora.get("/costos").status_code, 403)
```

`cora` is a test client that keeps its cookie, so both requests carry the same session. The first one has to get through. Without that line, the test would also come out right if Cora had never been able to.

Coordination is included too because deny by default covers every role. A check that says “coordination can do everything” would let through the route nobody decided on.

**If what has no rule gets through** (`if regla is None or regla == PUBLICA: return`), all four accounts fail:

```text
FAIL: test_una_ruta_sin_regla_queda_cerrada (__main__.Permisos.test_una_ruta_sin_regla_queda_cerrada) (quien='sin entrar')
FAIL: test_una_ruta_sin_regla_queda_cerrada (__main__.Permisos.test_una_ruta_sin_regla_queda_cerrada) (quien='cliente')
FAIL: test_una_ruta_sin_regla_queda_cerrada (__main__.Permisos.test_una_ruta_sin_regla_queda_cerrada) (quien='tecnico')
FAIL: test_una_ruta_sin_regla_queda_cerrada (__main__.Permisos.test_una_ruta_sin_regla_queda_cerrada) (quien='coordinacion')
Ran 6 tests
FAILED (failures=4)
```

If your version looks up the account before looking at the rule, three fail: whoever has not signed in gets `401` anyway.

**If the role comes from the session**, one fails:

```text
FAIL: test_un_rol_retirado_ya_no_pasa (__main__.Permisos.test_un_rol_retirado_ya_no_pasa)
AssertionError: 200 != 403
Ran 6 tests
FAILED (failures=1)
```

In both cases, `test_rutas` and `test_campos` stay green. The whole matrix does not see either of the two flaws: one is in a route the matrix does not have, and the other appears only when something changes with the session open.

**The button.** The template asks for `session.rol`, which says the role at the moment of sign-in. We tried moving Cora to the role `tecnico`: the page still shows her the button, and if she uses it she gets `403`. It opens nothing, because the route decides. It is worth fixing anyway, so as not to offer something that will not work: the function `ver` can pass the template the role read from the database.

The checker, with everything solved, ends like this:

```text
== Tu matriz.py y tu pruebas.py
bien     si una ruta contesta al revés: tus pruebas avisan en las 36 celdas
bien     si un campo se guarda al revés: tus pruebas avisan en las 27 celdas
bien     si una ruta sin regla queda abierta: tus pruebas avisan
bien     si un rol retirado sigue pasando: tus pruebas avisan
bien     si el permiso sobre el dato se pierde: tus pruebas avisan
Todo coincide.
```

The lines say that your tests give a warning in the 36 cells for routes and the 27 for fields, and also when a route without a rule stays open, when a role that was taken away still gets through and when permission over the item is lost.

**It shows** that this application meets this matrix. **It does not show** that the matrix is the one the workshop needs, or that there are no other flaws.

## 6. No help: the tool library

We ran the application with those requests. After the arrow comes the code and, for the card, the value before and after:

```text
A -> 403
B -> 401
C -> 200
D -> 200 {'rol': 'mostrador'} -> {'rol': 'tesoreria'}
E -> 200 {'vence': '2027-01-31'} -> {'vence': '2030-12-31'}
F -> 200
G -> 200
H -> 200 {'multa': 900} -> {'multa': 900}
```

**The verdict.** It is true that all the requests go through `autorizar`. It may also be true that the 20 cells pass. It does not follow that it denies by default: what decides that is what the function does when it finds no rule, and this one writes a warning and lets the request go on. B is rejected for another reason: `cuenta_actual` stops whoever has not signed in. Anyone who has signed in sees what each member owes.

**The causes:**

1. **What has no rule gets through (C).** Change the `return` for `abort(403)`. Then decide who uses `/informe` and write it down. Writing only the rule for `/informe` fixes this route and leaves the next one open.
2. **The card uses a list of forbidden fields (D and E).** It is the same cause twice: for `mostrador` nobody wrote down `rol`, and for no role was `vence` written down. It is replaced with a list of allowed fields: `nombre` and `telefono`. Adding `rol` and `vence` to the forbidden ones closes these two cases and not the next column.
3. **The role comes from the session (F).** `cuenta` already brings the role from the database: use `cuenta["rol"]`.

A and G are fine. So is H: it does not change the fine. It answers “guardado” (saved) without having saved, which is confusing and opens nothing.

**Why the 20 cells found nothing.** They come from `REGLAS`, so they go through the routes someone wrote down and expect what the table itself says. `/informe` is not there, no fields are looked at and all the sessions are freshly opened. If `REGLAS` had a mistake, what is expected would have it too.

**Three tests to add:** a route without a rule, requested with the three roles and without signing in; one for each field and role of the card, looking at the database, with a matrix written from what the tool library says; and a treasury account that sees the fines, loses the role and requests them again with the same session.

**What cannot be known:** whether anyone has already used `/informe` or changed their role, who should see that report, what the other routes do inside and whether `prestar` checks anything about the tool or the member. Nor whether another route writes to the table of members.
