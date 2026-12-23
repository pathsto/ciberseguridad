# Lo que contestó y lo que quedó

## Dos lugares para mirar

La panadería ahora recibe encargos por una página. La aplicación usa **Flask**, una biblioteca de Python que recibe cada pedido HTTP y llama a la función que le toca. Este es `encargos.py`:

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

La línea con `@` dice qué pedido atiende la función de abajo: un `POST` a `/encargos`. `request.form` trae lo que se escribió en el formulario. Si falta el nombre, contesta 422: «entendí lo que mandaste, pero no cumple una regla». Si está, lo guarda y contesta 303: «listo, ahora andá a ver esta otra página». `closing` cierra la conexión con la base al terminar.

Ese envío deja dos huellas: **la respuesta**, que ve la persona, y **la fila**, que queda en la base. Una puede estar bien y la otra mal. Si se pierde la línea `base.commit()`, la respuesta sigue siendo 303 y no queda nada guardado. Una prueba que solo mira el código de respuesta diría `OK`.

## Una base para cada prueba

Si las pruebas usaran la base de verdad, la llenarían de encargos inventados. Además, cada una dependería de lo que dejó la anterior. Por eso cada prueba arma la suya, en una carpeta temporal:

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

- **`setUp`** corre antes de **cada** prueba. Con diez pruebas, corre diez veces y arma diez bases.
- **`Path(carpeta.name) / "prueba.db"`** arma la ruta de un archivo adentro de esa carpeta. Acá la barra une partes de una ruta; no divide.
- **`addCleanup`** anota qué hacer al terminar, pase o falle: acá, borrar la carpeta.
- **`create_app({...})`** crea una aplicación que usa **esa** base. Por eso la ruta de la base no está escrita adentro del código: se la pasa quien la crea.
- **`"TESTING": True`** hace que un error de tu código llegue hasta la prueba, con su causa. Sin eso, Flask lo convierte en una página con código 500.
- **`app.test_client()`** es el **cliente de prueba** (*test client*). Le hace pedidos a la aplicación sin levantar un servidor. `data` lleva los campos del formulario.
- **`guardados`** no empieza con `test`: es una ayuda, no una prueba. Abre **su propia conexión**, así ve solo lo que quedó confirmado con `commit`.

Los ejemplos de la documentación de Flask usan `pytest`, otra herramienta, que se instala aparte. La idea es la misma: lo que allá es una *fixture* acá es `setUp`, y `assert a == b` es `assertEqual(a, b)`.

## Romper una sola regla

Para probar un rechazo hay que mandar algo que el servidor no acepte. Conviene que esté mal **una sola cosa**. Si mandás dos datos malos a la vez, el rechazo no te dice cuál de las dos reglas actuó.

## Para completar

Esta prueba manda un nombre que son solo espacios:

```python
    def test_sin_nombre(self):
        respuesta = self.cliente.post("/encargos", data={"nombre": "   "})
        self.assertEqual(respuesta.status_code, 422)
```

Le falta una línea. Escribila y completá la razón: «sin ella, la prueba seguiría pasando si alguien…». La respuesta está al final de la solución de la práctica.

> **Fuente:** el cliente de prueba y los datos de formulario, adaptado de «Sending Requests with the Test Client» y «Form Data», en [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), y `TESTING`, de [Configuration Handling](https://flask.palletsprojects.com/en/stable/config/), los dos en inglés, de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Cambios: traducción, resumen y ejemplo propio con `unittest`. `setUp` y `addCleanup`, de la documentación de [unittest](https://docs.python.org/es/3/library/unittest.html); la carpeta temporal, de la de [tempfile](https://docs.python.org/es/3/library/tempfile.html): solo enlace y paráfrasis. El programa y sus pruebas se corrieron en la prueba del laboratorio.
