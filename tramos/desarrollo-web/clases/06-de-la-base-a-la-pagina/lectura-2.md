# De la consulta a la página

## La lista, con un orden que alguien pidió

El coro quiere ver primero lo último que se agregó. La función pide las filas y se las pasa a la plantilla:

```python
@app.get("/partituras")
def ver_partituras():
    filas = conexion().execute(
        "SELECT id, titulo FROM partituras ORDER BY agregada_en DESC, id DESC"
    ).fetchall()
    return render_template("partituras.html", partituras=filas)
```

**Sin `ORDER BY`, el orden no está definido.** Lo dice la documentación de SQLite: si no se pide, no hay promesa. Lo engañoso es que muchas veces las filas salen por número, y parece que siempre va a ser así. Puede cambiar sin que nadie toque los datos: por ejemplo, si se agrega un índice que a SQLite le conviene leer.

`agregada_en DESC` pone primero la fecha más nueva. ¿Y si dos partituras se agregaron en la misma fecha? Con esa sola columna, cuál va antes queda otra vez sin definir. `id DESC` desempata, y como el `id` no se repite, no queda ninguna duda.

## Cuando no hay filas

Con la tabla vacía, `fetchall()` devuelve una lista vacía. No es un error, y la página sale con 200. Pero quien la abre ve un título y nada más, y no sabe si no hay partituras o si algo se rompió. El `for` de las plantillas tiene una salida para eso:

```html
<ul>
  {% for partitura in partituras %}
  <li>{{ partitura.titulo }}</li>
  {% else %}
  <li>Todavía no hay partituras.</li>
  {% endfor %}
</ul>
```

Lo que está después de `{% else %}` se escribe **solo si el `for` no tuvo ningún elemento**.

No confundas dos situaciones. **Tablas sin filas:** la consulta anda y devuelve cero; va el aviso. **Sin tablas:** la consulta falla con `no such table` y la respuesta es 500. A la segunda no la arregla la plantilla: falta crear la base.

## Una fila, o ninguna

En el detalle, el número viene en la dirección y entra en la consulta con un `?`, aparte del texto. Con eso, la base lo recibe siempre como un valor.

`fetchone()` devuelve la fila o, si no hay, `None`. Y ahí hay una trampa: si la función le pasa ese `None` a la plantilla, no hay ningún error. `{{ partitura.titulo }}` no encuentra nada, escribe nada, y sale una página con los lugares en blanco y código 200. Quien sabe que la fila falta es la función, y tiene que contestar 404 antes de llegar a la plantilla.

La plantilla calla también en otro caso: cuando pide una columna que la consulta no trajo. Si el `SELECT` dice `id, titulo` y la página escribe `{{ partitura.voces }}`, sale en blanco. **Un hueco en la página se busca en la consulta antes que en los datos.**

## Para completar

Caso ficticio: el inventario de un museo de barrio. `conexion()` está hecha, como la del coro. Pensá qué va en cada `…` y por qué. La primera razón está escrita.

```python
@app.get("/piezas/<int:numero>")
def ver_pieza(numero):
    fila = conexion().execute(
        "SELECT id, nombre, sala FROM piezas WHERE id = …", (…)
    ).fetchone()
    if …:
        abort(404, description="Esa pieza no está en el inventario.")
    return render_template("pieza.html", pieza=fila)
```

1. En el primer hueco va `?`, porque el número lo escribió alguien de afuera y no tiene que ser parte del texto de la consulta.
2. En el segundo va … y no hay que olvidarse de la coma, porque …
3. En el tercero va … porque, si la pieza no está, `fetchone()` …

> **Fuente:** que sin `ORDER BY` el orden no está definido, del §4 de [SELECT](https://www.sqlite.org/lang_select.html), de SQLite, de dominio público. `fetchall`, `fetchone` y los marcadores, de la [guía de sqlite3](https://docs.python.org/es/3/library/sqlite3.html), de Python Software Foundation; solo se enlaza. `{% else %}` en un `for`, de «For», en [Template Designer Documentation](https://jinja.palletsprojects.com/en/stable/templates/#for), de Pallets, [BSD-3-Clause](https://github.com/pallets/jinja/blob/main/LICENSE.txt). Cambios: traducción, resumen y ejemplos propios. Lo del índice, el aviso y los huecos se comprobó en la prueba del laboratorio.
