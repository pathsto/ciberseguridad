# Una resolución de referencia

Hay muchas soluciones correctas. Compará qué contesta cada pedido, no los renglones. Las salidas son de la prueba del laboratorio, corrida en el CI el 23 de diciembre de 2026 con Python 3.12.3, Flask 3.1.3 y SQLite 3.45.1.

## 1. Leer y preparar

- La frase: «In web applications this connection is typically tied to the request». La conexión está atada al pedido.
- Las líneas son las dos que empiezan con `DROP TABLE IF EXISTS`, una por tabla. El texto que describe el comando lo avisa: «Clear the existing data and create new tables», borrar lo que hay y crear tablas nuevas. Para un tutorial que se empieza de cero sirve. Para una base con datos, no.
- El orden de la lista: 13, 12, 9, 15, 7.

## 2. Una conexión por pedido

Faltaban `conexion()`, `cerrar()` y la línea que registra `cerrar`. `base.py`, completo:

```python
import sqlite3

import click
from flask import current_app, g


def conexion():
    if "base" not in g:
        g.base = sqlite3.connect(current_app.config["DATABASE"])
        g.base.row_factory = sqlite3.Row
        g.base.execute("PRAGMA foreign_keys = ON")
    return g.base


def cerrar(error=None):
    abierta = g.pop("base", None)
    if abierta is not None:
        abierta.close()


@click.command("crear-base")
def crear_base():
    with current_app.open_resource("esquema.sql") as archivo:
        conexion().executescript(archivo.read().decode("utf-8"))
    click.echo("Listo.")


def registrar(app):
    app.cli.add_command(crear_base)
    app.teardown_appcontext(cerrar)
```

- Las claves foráneas son `arreglos.creado_por` y `sesiones.persona_id`. Las dos apuntan a `personas`.
- La línea del `PRAGMA` va adentro del `if`, junto a la que abre: toda conexión nueva sale preparada. Ponerla en `crear_base` activaría las claves en una conexión que se cierra enseguida.
- En `conexiones.py`, la conexión suelta da 0 y la de la aplicación da 1. Es el mismo archivo: el control no se guarda ahí, lo pide cada conexión. Por eso la aplicación rechaza el arreglo de la persona 999.

**Lo que esto no demuestra:** que otros programas que abran `arreglos.db` tengan las claves activadas. Cada uno tiene que pedirlo.

## 3. La lista y el detalle

`app.py`, completo:

```python
import os

from flask import Flask, abort, render_template

import base


def create_app(config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = os.path.join(app.root_path, "arreglos.db")
    app.config.update(config or {})
    base.registrar(app)

    @app.get("/arreglos")
    def ver_lista():
        filas = base.conexion().execute(
            "SELECT id, titulo, sector, estado, creado_en FROM arreglos"
            " ORDER BY creado_en DESC, id DESC"
        ).fetchall()
        return render_template("lista.html", arreglos=filas)

    @app.get("/arreglos/<int:numero>")
    def ver_arreglo(numero):
        fila = base.conexion().execute(
            "SELECT id, titulo, detalle, sector, estado, creado_en FROM arreglos"
            " WHERE id = ?",
            (numero,),
        ).fetchone()
        if fila is None:
            abort(404, description="Ese arreglo no está en la base.")
        return render_template("detalle.html", arreglo=fila)

    return app
```

En `templates/lista.html` cambia solo lo que está dentro de `<tbody>`:

```html
        <tbody>
          {% for arreglo in arreglos %}
          <tr>
            <td><a href="/arreglos/{{ arreglo.id }}">{{ arreglo.titulo }}</a></td>
            <td>{{ arreglo.sector }}</td>
            <td>{{ arreglo.estado }}</td>
            <td>{{ arreglo.creado_en }}</td>
          </tr>
          {% else %}
          <tr>
            <td colspan="4">Todavía no hay arreglos cargados.</td>
          </tr>
          {% endfor %}
        </tbody>
```

- Vacía, la página da 200 y muestra el aviso. Después de `cargar.py` alcanza con recargar: el pedido siguiente vuelve a preguntar.
- Sin `ORDER BY`, en esta prueba las filas salieron por número: 7, 9, 12, 13, 15. Con `ORDER BY id DESC`, el 15 queda primero, y es de los más viejos. Con `creado_en DESC` solo, el orden entre el 12 y el 13 no lo decide nadie.
- También vale poner el aviso con `{% if %}` fuera de la tabla, escribir el parámetro con nombre, `:numero`, o usar `fetchall()` en el detalle y mirar si vino algo.
- La lista no muestra quién pidió el arreglo ni su contacto. La consulta tampoco los trae: lo que no se pide no puede aparecer por error.

## 4. Crear sin borrar

- La segunda vez, el comando se frena con `sqlite3.OperationalError: table personas already exists`. No se perdió nada: la página sigue mostrando cinco.
- Con los `DROP` en ese orden, el comando contesta `Listo.`, igual que la primera vez, y la página muestra el aviso de que no hay arreglos. El caso más peligroso es el que no da ningún error. Con `personas` en primer lugar, las claves foráneas lo frenan, porque hay arreglos que apuntan ahí; con las claves apagadas, también borraría.
- La solución de referencia: `IF NOT EXISTS` en las tres tablas de `esquema.sql`. La primera queda así:

  ```sql
  CREATE TABLE IF NOT EXISTS personas (
  ```

  Gana que se pueda correr sin miedo. No resuelve los cambios: si mañana se agrega una columna en `esquema.sql`, el comando dice `Listo.` y la tabla vieja queda igual.
- Otras decisiones buenas: preguntar primero si las tablas están y avisar «ya estaban, no hice nada»; o dejar que falle, que tampoco borra. La segunda asusta a quien lee el error, y conviene explicarlo en el README. Lo que no cumple es fijarse solo en si el archivo existe: un `arreglos.db` vacío existe y no tiene tablas.

## 5. Los casos

| Caso | Observado | Por qué |
| --- | --- | --- |
| 1. Tablas sin filas | 200, con el aviso | La consulta anda y devuelve cero filas |
| 2. `/arreglos/99` | 404, con tu texto | La ruta coincide; la función no encontró la fila |
| 3a. Sin confirmar | `en_curso` | El cambio existe solo para la conexión que lo hizo |
| 3b. Confirmado | `cerrado` | El pedido siguiente lee lo que ya está guardado |
| 4. Después de reiniciar | 5 filas | Están en el archivo, no en la memoria del servidor |
| 5. `crear-base` otra vez | 5 filas | Las tablas ya estaban y el comando no borra |

Después del reinicio, el arreglo 9 sigue `cerrado`. Con la lista de Python habría vuelto a `en_curso`, que es lo que dice `datos.py`.

**Lo que esto no demuestra:** que haya una copia de los datos. Si se pierde `arreglos.db`, se pierde todo.

## 6. Los préstamos de la ludoteca

1. **Falsa.** `IF NOT EXISTS` está en `juegos`. Los préstamos tienen un `DROP TABLE` más abajo: con un solo préstamo cargado, el comando lo borra. Los juegos sí quedan.
2. **Falsa.** La consulta no tiene `ORDER BY`, así que nadie prometió un orden. Ejemplo: el préstamo 1 del lunes y el 2 del martes. En la prueba salió primero el 1.
3. **Falsa.** `fila` queda en `None`, la plantilla escribe los lugares en blanco y sale 200. Ejemplo: pedir `/prestamos/80` con la tabla vacía.
4. **Cierta.** `ver_prestamos` consulta en cada pedido y no guarda nada entre uno y otro.
5. **Falsa.** El esquema tiene la regla, pero esta conexión no la activa y el valor es 0. Un `INSERT` con `juego_id` 999 entra.
6. **Cierta.** El `?` está en la consulta y el número va en la tupla.

**Los cambios:**

```sql
CREATE TABLE IF NOT EXISTS prestamos (
```

en lugar del `DROP` y del `CREATE` de préstamos; y en Python:

```python
def conexion():
    if "base" not in g:
        g.base = sqlite3.connect(current_app.config["DATABASE"])
        g.base.row_factory = sqlite3.Row
        g.base.execute("PRAGMA foreign_keys = ON")
    return g.base


@app.get("/prestamos")
def ver_prestamos():
    filas = conexion().execute(
        "SELECT id, salio_en FROM prestamos ORDER BY salio_en DESC, id DESC"
    ).fetchall()
    return render_template("prestamos.html", prestamos=filas)


@app.get("/prestamos/<int:numero>")
def ver_prestamo(numero):
    fila = conexion().execute(
        "SELECT id, salio_en FROM prestamos WHERE id = ?", (numero,)
    ).fetchone()
    if fila is None:
        abort(404, description="Ese préstamo no está.")
    return render_template("prestamo.html", prestamo=fila)
```

**Primero, el `DROP`.** Los otros tres se pueden corregir mañana sin que se pierda nada; un préstamo borrado no vuelve solo. Si elegiste otro, fijate si tu razón compara qué se puede recuperar.

**La comprobación:** en otra carpeta, con una base nueva, crear las tablas, cargar un juego y un préstamo inventados, correr `crear-base` y contar. Antes del cambio quedan un juego y ningún préstamo; después, uno y uno. Nunca sobre el archivo de la ludoteca.

> **Fuente:** las frases citadas, de «Connect to the Database» y «Create the Tables», en [Define and Access the Database](https://flask.palletsprojects.com/en/stable/tutorial/database/), de Flask, de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). El código y los casos son propios.
