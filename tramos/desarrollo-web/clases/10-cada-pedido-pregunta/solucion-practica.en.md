---
original: c9698cd643fc
---
# A reference solution

There are many right solutions. Compare what each request answers, not the lines. The output is from the lab’s test, run in CI on 23 December 2026 with Python 3.12.3 and Flask 3.1.3.

## 1. The table

- **“Deny by Default”:** if no rule matches, the application still has to decide, and the answer had better be no.
- **“Validate the Permissions on Every Request”:** a single missing check is enough. That’s why it recommends a configuration for the whole application, and not one per function.
- **§15.5.4:** the server understood the request and refuses to fulfil it. If it wants to hide that the thing exists, it may answer 404.

```python
TABLA = [
    ("nadie", "listar", None, False, 303),
    ("nadie", "cargar", None, False, 303),
    ("nadie", "ver", "ajeno", False, 303),
    ("nadie", "cambiar_estado", "ajeno", False, 303),
    ("nadie", "salir", None, False, 303),

    ("vive", "listar", None, True, 200),
    ("vive", "cargar", None, True, 303),
    ("vive", "ver", "propio", True, 200),
    ("vive", "ver", "ajeno", False, 404),
    ("vive", "cambiar_estado", "propio", False, 403),
    ("vive", "cambiar_estado", "ajeno", False, 404),
    ("vive", "salir", None, True, 303),

    ("mantenimiento", "listar", None, True, 200),
    ("mantenimiento", "cargar", None, False, 403),
    ("mantenimiento", "ver", "ajeno", True, 200),
    ("mantenimiento", "cambiar_estado", "ajeno", True, 303),
    ("mantenimiento", "salir", None, True, 303),

    ("agente", "listar", None, False, 403),
    ("agente", "cargar", None, False, 403),
    ("agente", "ver", "propio", False, 404),
    ("agente", "ver", "ajeno", False, 404),
    ("agente", "cambiar_estado", "propio", False, 404),
    ("agente", "cambiar_estado", "ajeno", False, 404),
    ("agente", "salir", None, True, 303),
]
```

That’s 9 yeses and 15 noes. The most debatable ones:

- **`vive`, `cambiar_estado`, `propio`: 403.** They already see that repair, so a 404 would hide nothing and would confuse them.
- **`vive`, `cambiar_estado`, `ajeno`: 404.** A 403 would tell them that the repair exists.
- **`mantenimiento`, `cargar`: 403.** No rule grants it. If the cooperative wants something else, it changes the rule and then the table.
- **`agente`, `ver`, `propio`: 404.** Being under its name isn’t enough: the rule about “their own” is for people who live there.

**What this doesn’t show:** that the rules are the ones the cooperative needs. The table says what was decided, not whether it was decided well.

## 2. One button fewer

In `detalle.html`, the form goes inside a condition:

```html
      {% if persona.rol == "mantenimiento" %}
      <form method="post" action="/arreglos/{{ arreglo.id }}/estado">
        …
      </form>
      {% endif %}
```

The form disappears from Renata’s page. The request with `pedir.py` answers 303 and the status changes all the same: `cambiar_estado` doesn’t know whether there was a button. Hiding it is useful, because it avoids offering something that’s going to fail, but it decides nothing.

## 3. The function

The test, first:

```python
    def test_funcion(self):
        for quien, accion, cual, esperado, _ in TABLA:
            with self.subTest(quien=quien, accion=accion, cual=cual):
                self.assertEqual(puede(la_persona(quien), accion, el_arreglo(quien, cual)), esperado)
```

With the function that lets everything through, **15** fail: the rows that say no. Then:

```python
def puede(persona, accion, arreglo=None):
    if persona is None:
        return False
    if accion == "salir":
        return True
    if persona["rol"] == "mantenimiento":
        return accion in ("listar", "ver", "cambiar_estado")
    if persona["rol"] == "vive":
        if accion in ("listar", "cargar"):
            return True
        if accion == "ver" and arreglo is not None:
            return arreglo["creado_por"] == persona["id"]
    return False
```

The last line is the class’s rule. The `agente` role doesn’t appear anywhere: there was no need to forbid it anything.

**What this doesn’t show:** that the application uses the function. At this point nobody calls it.

## 4. On every request

```python
    def test_pedidos(self):
        for quien, accion, cual, esperado, codigo in TABLA:
            with self.subTest(quien=quien, accion=accion, cual=cual):
                resultado = hacer(quien, accion, cual)
                self.assertEqual((resultado.codigo, resultado.hecho), (codigo, esperado))

    def test_lista(self):
        self.assertEqual(lista("vive"), {7, 12})
        self.assertEqual(lista("mantenimiento"), {7, 9, 12, 13, 16})
```

The code isn’t enough: `nadie`, `cargar` and `vive`, `cargar` both answer 303, and only the second one stored anything.

Before touching `app.py`, `test_pedidos` fails on **10** rows: three for people who live there, one for maintenance and six for the agent. The `nadie` ones pass, because each route already calls `con_sesion`. `test_lista` fails too: Renata sees all five.

```python
def pedir_arreglo(persona, accion, numero):
    encontrados = base.filas("SELECT * FROM arreglos WHERE id = ?", (numero,))
    if not encontrados or not puede(persona, "ver", encontrados[0]):
        abort(404, description=NO_ESTA)
    if not puede(persona, accion, encontrados[0]):
        abort(403, description="Podés ver este arreglo, pero no cambiarlo.")
    return encontrados[0]
```

The 404 comes from a single place, so the repair that doesn’t exist and someone else’s answer the same, letter for letter. In `ver_lista` one line changes:

```python
def ver_lista():
    persona = sesiones.con_sesion()
    arreglos = [arreglo for arreglo in base.filas("SELECT * FROM arreglos ORDER BY creado_en DESC, id DESC")
                if puede(persona, "ver", arreglo)]
    return render_template("lista.html", persona=persona, arreglos=arreglos)
```

And the template’s condition can ask the same function. In `ver_arreglo`:

```python
def ver_arreglo(numero):
    persona = sesiones.con_sesion()
    arreglo = pedir_arreglo(persona, "ver", numero)
    return render_template("detalle.html", persona=persona, arreglo=arreglo,
                           puede_cambiar=puede(persona, "cambiar_estado", arreglo))
```

With that, the template says `{% if puede_cambiar %}` and the rule is written only once.

**3** rows are still failing: `mantenimiento` adds, and `agente` lists and adds. They aren’t about one repair, so no route asked.

About 13, Renata can suppose that it exists or existed, because the numbers are consecutive. Whose it is and what it says stay unknown, and the 404 doesn’t confirm it.

Filtering the list in the query is also valid, with `WHERE creado_por = ?` for people who live there. With thousands of repairs it’s the better choice, and the rule ends up in two places: `test_lista` is what warns you if one changes and the other doesn’t.

## 5. The forgotten route

Without the check, `/contactos` answers 200 to anyone, including someone who hasn’t signed in. The `puede` function is well written and was no use: nobody called it. No new test warns you: the table has no row for `/contactos`.

If `before_request` returns something, that’s the response and the route doesn’t run; if it returns `None`, the request carries on.

```python
RUTAS = {
    "entrar": PUBLICA,
    "estado": PUBLICA,
    "static": PUBLICA,
    "salir": "salir",
    "ver_lista": "listar",
    "ver_formulario": "cargar",
    "cargar_arreglo": "cargar",
    "ver_arreglo": "ver",
    "cambiar_estado": "cambiar_estado",
}
```

```python
def controlar():
    if request.endpoint is None:
        return None
    accion = RUTAS.get(request.endpoint)
    if accion is None:
        abort(403, description="Esta ruta no tiene un permiso asignado.")
    if accion == PUBLICA:
        return None
    persona = sesiones.con_sesion()
    if accion not in SOBRE_UN_ARREGLO and not puede(persona, accion):
        abort(403, description="Tu cuenta no puede hacer esto.")
    return None
```

```python
    def test_ruta_que_no_figura(self):
        with aplicacion() as app:
            app.add_url_rule("/olvidada", "olvidada", lambda: "hola")
            for quien in ("nadie", "vive", "mantenimiento"):
                self.assertEqual(pedir(app, quien, "GET", "/olvidada").status_code, 403)
```

With the check, `/contactos` gives everyone a **403**, maintenance included. That’s right: nobody has decided yet who may see it. To open it you have to add an action to the table and the route to `RUTAS`.

- `/no-existe` stays at 404: there’s no function to protect.
- If you forgot `static`, the pages come out without styles: the style sheet gives 403.
- It’s also valid for someone who hasn’t signed in to get a 303 instead of a 403 on a route that isn’t listed. What matters is that the function doesn’t run.

**What this doesn’t show:** that a route that is listed asks about the repair. If `RUTAS` has a new route with the action `ver` and its function looks up the repair without going through `pedir_arreglo`, the check lets it through and it shows any of them.

## 6. The academy’s reports

There are eight requests, three defects and one route that looks like a defect and isn’t.

| Request | Now | With the changes | Who decides it |
| --- | --- | --- | --- |
| Tomás, `GET /informes/31` | 200 | 200 | The route, with `puede` |
| Tomás, `GET /informes/32` | 404 | 404 | The route, with `puede` |
| Tomás, `GET /informes/32/imprimir` | **200** | 404 | Today, nobody: the route doesn’t ask |
| Tomás, `POST /informes/32` | **403** | 404 | The route, with `puede` |
| Tomás, `POST /informes/31` | 403 | 403 | The route, with `puede` |
| Berta, `POST /informes/31` | **303** | 403 | `puede`, which today says yes to everything |
| Berta, `GET /planilla` | 403 | 403 | The check: it isn’t in `RUTAS` |
| Not signed in, `GET /informes/31` | 303 | 303 | The check |

**The three defects:**

1. **`puede` grants management any action.** The rule says that it sees all of them and corrects none. `return True` answers for actions nobody thought of.
2. **`imprimir_informe` doesn’t ask.** It’s in `RUTAS` with the action `ver`, and the check only looks at whether the route is listed and the person has signed in. Tomás prints Lara’s report.
3. **`corregir_informe` answers 403 for a report Tomás can’t view.** That way Tomás finds out that 32 exists. The 403 for their own report, on the other hand, is right.

`/planilla` isn’t a defect: no rule names it and it’s closed. Management wanting it is a reason to decide it, not for it to be open already.

**The changes:**

```python
def puede(persona, accion, informe):
    if persona["rol"] == "direccion":
        return accion == "ver"
    if persona["rol"] == "docente" and informe["docente_id"] == persona["id"]:
        return accion in ("ver", "corregir")
    if persona["rol"] == "estudiante" and informe["estudiante_id"] == persona["id"]:
        return accion == "ver"
    return False


def pedir_informe(accion, numero):
    informe = buscar(numero)
    if informe is None or not puede(persona_actual(), "ver", informe):
        abort(404)
    if not puede(persona_actual(), accion, informe):
        abort(403)
    return informe


@app.get("/informes/<int:numero>")
def ver_informe(numero):
    return render_template("informe.html", informe=pedir_informe("ver", numero))


@app.get("/informes/<int:numero>/imprimir")
def imprimir_informe(numero):
    return render_template("imprimir.html", informe=pedir_informe("ver", numero))


@app.post("/informes/<int:numero>")
def corregir_informe(numero):
    guardar(pedir_informe("corregir", numero), request.form)
    return redirect(f"/informes/{numero}", 303)
```

Writing the questions in each route is also valid, if both are there and in that order.

**Olga’s sentence** falls with the printing: the route is listed, the check runs and someone else’s report comes out all the same. The check knows which route it is; it doesn’t know whose the data is.

**The tests:** the table of role, action and relationship finds the first defect if it has the row “management, correct”. The second only shows up if **every route** is tested, because the action `ver` had already been tested with the other one. The third, if the test compares the code and not only that it was a refusal.

> **Source:** “Deny by Default” and “Validate the Permissions on Every Request”, paraphrased from OWASP’s [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The 403 and the 404, from [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4), which is only linked. `before_request`, from Flask’s [API](https://flask.palletsprojects.com/en/stable/api/#flask.Flask.before_request), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). The code and the cases are our own.
