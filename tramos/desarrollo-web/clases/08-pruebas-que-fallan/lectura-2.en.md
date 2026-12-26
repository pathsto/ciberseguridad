---
original: aab032dcfff5
---
# What it answered and what was left

## Two places to look

The bakery now takes orders through a page. The application uses **Flask**, a Python library that receives each HTTP request and calls the function in charge of it. This is `encargos.py`. An `encargo` is an order at the bakery, and `nombre` is the name:

```python
import sqlite3
from contextlib import closing

from flask import Flask, redirect, request


def create_app(config):
    app = Flask(__name__)
    app.config.update(config)

    @app.post("/encargos")
    def anotar():
        nombre = request.form.get("nombre", "").strip()
        if not nombre:
            return "Falta el nombre.", 422
        with closing(sqlite3.connect(app.config["BASE"])) as base:
            base.execute("INSERT INTO encargos (nombre) VALUES (?)", (nombre,))
            base.commit()
        return redirect("/encargos", code=303)

    return app
```

The line with `@` says which request the function below handles: a `POST` to `/encargos`. `request.form` brings what was typed in the form. If the name is missing, it answers 422: “I understood what you sent, but it breaks a rule”. If it’s there, it stores it and answers 303: “done, now go and see this other page”. `closing` closes the connection to the database at the end.

That submission leaves two traces: **the response**, which the person sees, and **the row**, which stays in the database. One can be right and the other wrong. If the line `base.commit()` is lost, the response is still 303 and nothing is stored. A test that only looks at the status code would say `OK`.

## One database for each test

If the tests used the real database, they’d fill it with made-up orders. Besides, each one would depend on what the previous one left. That’s why each test builds its own, in a temporary folder:

```python
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from encargos import create_app


class PruebasDeEncargos(unittest.TestCase):
    def setUp(self):
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.base = Path(carpeta.name) / "prueba.db"
        with closing(sqlite3.connect(self.base)) as base:
            base.execute("CREATE TABLE encargos (nombre TEXT NOT NULL)")
        app = create_app({"TESTING": True, "BASE": self.base})
        self.cliente = app.test_client()

    def guardados(self):
        with closing(sqlite3.connect(self.base)) as base:
            return [fila[0] for fila in base.execute("SELECT nombre FROM encargos")]

    def test_anota(self):
        respuesta = self.cliente.post("/encargos", data={"nombre": "Ema"})
        self.assertEqual(respuesta.status_code, 303)
        self.assertEqual(self.guardados(), ["Ema"])
```

- **`setUp`** runs before **each** test. With ten tests, it runs ten times and builds ten databases.
- **`Path(carpeta.name) / "prueba.db"`** builds the path to a file inside that folder. Here the slash joins parts of a path; it doesn’t divide.
- **`addCleanup`** notes down what to do at the end, whether it passes or fails: here, delete the folder.
- **`create_app({...})`** creates an application that uses **that** database. That’s why the path to the database isn’t written inside the code: whoever creates the application passes it in.
- **`"TESTING": True`** lets an error in your code reach the test, with its cause. Without it, Flask turns it into a page with code 500.
- **`app.test_client()`** is the **test client**. It makes requests to the application without starting a server. `data` carries the form fields.
- **`guardados`** (“stored”) doesn’t start with `test`: it’s a helper, not a test. It opens **its own connection**, so it only sees what was confirmed with `commit`.

The examples in Flask’s documentation use `pytest`, another tool, which is installed separately. The idea is the same: what’s a *fixture* there is `setUp` here, and `assert a == b` is `assertEqual(a, b)`.

## Break a single rule

To test a rejection you have to send something the server doesn’t accept. It’s best if **only one thing** is wrong. If you send two bad values at once, the rejection doesn’t tell you which of the two rules acted.

## To complete

This test sends a name that’s only spaces:

```python
    def test_sin_nombre(self):
        respuesta = self.cliente.post("/encargos", data={"nombre": "   "})
        self.assertEqual(respuesta.status_code, 422)
```

It’s missing a line. Write it and complete the reason: “without it, the test would still pass if someone…”. The answer is at the end of the practice’s solution.

> **Source:** the test client and the form data, adapted from “Sending Requests with the Test Client” and “Form Data”, in [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), and `TESTING`, from [Configuration Handling](https://flask.palletsprojects.com/en/stable/config/), both by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Changes: translation, summary and our own example with `unittest`. `setUp` and `addCleanup`, from the [unittest](https://docs.python.org/3/library/unittest.html) documentation; the temporary folder, from the [tempfile](https://docs.python.org/3/library/tempfile.html) one: link and paraphrase only. The program and its tests were run in the lab’s test run.
