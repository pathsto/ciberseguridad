---
original: 8a4dfe63646b
---
# A single place, and whatever is missing is denied

## One check per function gets forgotten

The workshop’s copy asks for the role inside each function:

```python
def costos():
    exigir_rol("coordinacion")
    return {"total": ...}


def asignar(numero):
    la_reparacion(numero)
    ...
```

`exigir_rol` (require role) stops the request with a `403` if the role is not that one. Nobody wrote it in `asignar`. There is no error and no warning: the function works well, and it works for anyone who has signed in.

Adding the missing line fixes that route. The next function someone writes in a hurry is born open again. The cause is not the forgetting, which will happen: it is that **forgetting lets people through**.

## Asking before reaching the function

Flask lets you register a function that runs before each request, with `before_request`. If that function returns something or stops with `abort`, the route does not get to run. That is where the question goes, once for all of them:

```python
PUBLICA = "pública"
REGLAS = {
    "salud": PUBLICA,
    "costos": {"coordinacion"},
}


def autorizar():
    if request.endpoint is None:
        return
    regla = REGLAS.get(request.endpoint)
    if regla == PUBLICA:
        return
    rol = cuenta_actual()["rol"]
    if regla is None or rol not in regla:
        abort(403)
```

1. **`REGLAS`** (rules) is the decision, written as data. The braces with a single text inside, `{"coordinacion"}`, are a Python set.
2. **`request.endpoint`** is the name of the route that matches the request. Here it is the name of its function. If none matches it is `None`, and Flask then answers that it does not exist.
3. **`REGLAS.get(...)`** looks up the rule. If the route is not listed, it returns `None`.
4. **Public** is a word someone wrote. A missing rule is not enough.
5. **`cuenta_actual()`** (current account) reads the account from the database, and stops with `401` if nobody signed in.
6. **`regla is None`** is deny by default. A route nobody wrote down answers `403`, to coordination too.

Now forgetting closes. Whoever adds a route and does not write its rule will notice right away, because it will not work for them either.

This does not replace permission over the item. `autorizar` lets Bruno edit repairs; that he does not edit Alma’s is decided by `la_reparacion`, inside the function.

## Where the role comes from

In this application the session saves two things at sign-in: the account number and the role it had **at that moment**. The cookie is signed and nobody can change it without it showing. But nobody having changed it does not mean it is still true.

On Monday Cora is in coordination and signs in. On Tuesday she moves to another task and her role is taken away in the database. Her session is still open and says `coordinacion`. If the permission comes from the session, Cora keeps the role until she signs out.

That is why `autorizar` reads the role from the database on each request. The change counts from the next request.

## Going through the matrix with a test

Python comes with `unittest`, a module for writing tests. A test is a function that starts with `test_` and compares what happened with what was expected. To send requests we use Flask’s **test client**, which hands them to the application inside the same program, without opening a port.

```python
def test_salud(self):
    for quien, pasa in zip(QUIENES, RUTAS["salud"]):
        with self.subTest(ruta="salud", quien=quien):
            if pasa:
                self.assertLess(codigo(quien, "salud"), 400)
            else:
                self.assertIn(codigo(quien, "salud"), (401, 403))
```

- **`zip`** moves along both lists at once: each person (`quien`) with their cell (`pasa`, gets through).
- **`codigo`** (code) is in `apoyo.py`, a file in the practice. It makes the request in a new workshop and returns the code.
- **`assertLess(a, 400)`** requires `a` to be less than 400. **`assertIn`** requires it to be in the list.
- **`subTest`** marks each pass as a separate case. If a cell fails, the test says which one and goes on with the rest. Without `subTest` it stops at the first, and you never hear about the others.

`RUTAS` (routes) is **your** matrix, the one you wrote from what the workshop says. Do not build it by copying `REGLAS`. If the test reads the same table as the application and that table says a technician sees the costs, the two will agree and the test will pass. Two tables written separately can contradict each other, and that contradiction is what you are looking for.

## To complete: the route nobody wrote down

What does not exist yet still has to be tested. The test adds a route without a rule to the application and requests it with every account:

```python
self.taller.app.add_url_rule("/informe", "informe", lambda: "costos del mes")
for quien, cuenta in QUIENES.items():
    with self.subTest(quien=quien):
        respuesta = self.taller.entrar(cuenta).get(____)
        self.assertIn(respuesta.status_code, ____)
```

`lambda: "costos del mes"` is a function without a name that returns that text (“this month’s costs”). Think about what goes in each gap, and why coordination is included too: you will write it in the practice.

> **Source:** denying by default, checking in a place that covers the whole application rather than function by function, and testing permissions, adapted from the [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), by OWASP. That a change of permissions is applied right away, from V8.3 in [ASVS 5.0](https://github.com/OWASP/ASVS/tree/master/5.0/en), by OWASP. Both, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary, translation and our own examples. What `before_request` and `request.endpoint` do, from the [Flask API](https://flask.palletsprojects.com/en/stable/api/), by Pallets, and what `subTest` does, from the [unittest](https://docs.python.org/3/library/unittest.html#distinguishing-test-iterations-using-subtests) documentation, by the Python Software Foundation; link only. The programs are our own.
