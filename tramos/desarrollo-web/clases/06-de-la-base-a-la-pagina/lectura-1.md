# Lo que sigue cuando el programa se cierra

## Dos lugares para un dato

Caso ficticio. Un coro de barrio tiene una página con sus partituras. El programa las guarda en una lista de Python. Alguien agrega tres, la página las muestra y todo anda. A la noche se corta la luz. A la mañana, el servidor arranca y las tres no están.

Una lista vive en la memoria del programa, y termina con él. Al volver a arrancar, Python lee otra vez el código y arma la lista como dice el archivo `.py`, que nadie cambió.

Una **base de datos** en SQLite es un archivo. El programa le pide que guarde y, cuando termina, el archivo queda. Quien arranque después lo abre y lee lo mismo. Eso cambia qué hace la página: en lugar de recorrer una lista propia, **pregunta cada vez**.

Por si hace falta recordarlo: el servidor de este ejemplo usa **Flask**, una biblioteca de Python que recibe un pedido HTTP, como `GET /partituras`, y llama a la función que le corresponde. La función devuelve la página, armada con una **plantilla**: un HTML con lugares marcados para los datos.

## Una conexión para cada pedido

Para hablar con la base hace falta una **conexión**. Se abre, se usa y se cierra. ¿Cuándo, en un servidor que atiende pedidos todo el día? La costumbre es atarla al pedido: se abre la primera vez que una función la necesita y se cierra cuando ese pedido termina.

Este es el programa del coro, resuelto:

```python
import os
import sqlite3

from flask import Flask, current_app, g, render_template


def conexion():
    if "base" not in g:
        g.base = sqlite3.connect(current_app.config["DATABASE"])
        g.base.row_factory = sqlite3.Row
    return g.base


def cerrar(error=None):
    abierta = g.pop("base", None)
    if abierta is not None:
        abierta.close()


app = Flask(__name__)
app.config["DATABASE"] = os.path.join(app.root_path, "coro.db")
app.teardown_appcontext(cerrar)
```

- **`g`** es un lugar que Flask prepara vacío para cada pedido y tira cuando termina. Lo que una función deja ahí, otra lo encuentra **durante el mismo pedido**. No sirve para guardar nada entre un pedido y otro.
- **`if "base" not in g`** hace que se abra una sola. Si tres funciones llaman a `conexion()` en el mismo pedido, las tres reciben la misma.
- **`current_app`** es la aplicación que está atendiendo. En `config` está lo que cambia de una instalación a otra; acá, la ruta del archivo. `app.root_path` es la carpeta del programa: así se abre la misma base sin importar desde qué carpeta lo corras.
- **`row_factory = sqlite3.Row`** hace que cada fila se pueda leer por nombre de columna, `fila["titulo"]`, y no solo por posición. La plantilla lo necesita para escribir `{{ partitura.titulo }}`.
- **`g.pop("base", None)`** saca la conexión de `g` y la devuelve, o devuelve `None` si nadie la abrió. Un pedido que no usó la base no tiene nada que cerrar.
- **`app.teardown_appcontext(cerrar)`** le dice a Flask: «cuando termines con un pedido, llamá a `cerrar`». También la llama si la función se frenó con un error. Definir `cerrar` y no registrarla no cierra nada.

## Lo que se activa en cada conexión

En la base del coro, cada préstamo apunta a una partitura con una **clave foránea** (*foreign key*): la base no tendría que aceptar un préstamo de una partitura que no existe. SQLite trae ese control desactivado, y `PRAGMA foreign_keys = ON` lo activa **solo en la conexión que lo pide**. No queda anotado en el archivo.

En un programa que abría una conexión y la usaba hasta el final, alcanzaba con pedirlo una vez. Acá hay una conexión nueva en cada pedido. ¿En qué lugar del programa del coro pondrías esa línea? Falta a propósito: la vas a escribir en la práctica.

## Un nombre mal escrito no avisa

`sqlite3.connect` crea el archivo si no existe, vacío y sin quejarse. Si en `config` dice `corro.db`, el servidor arranca igual. El error aparece recién con la primera consulta: `no such table: partituras`. Quien lee la página ve un 500, el código que dice que falló el servidor. Antes de pensar que se borró todo, mirá **qué archivo se está abriendo**.

> **Fuente:** el patrón de `g`, `current_app` y `teardown_appcontext`, adaptado de «Connect to the Database» y «Register with the Application», en [Define and Access the Database](https://flask.palletsprojects.com/en/stable/tutorial/database/), y de «Storing Data», en [The Application Context](https://flask.palletsprojects.com/en/stable/appcontext/), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Cambios: traducción, resumen y ejemplo propios. Que las claves foráneas se activan por conexión, del §2 de [SQLite Foreign Key Support](https://www.sqlite.org/foreignkeys.html), de dominio público. El caso es propio, y el programa se corrió en la prueba del laboratorio.
