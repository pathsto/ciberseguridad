# De la función a la página

## Un HTML con lugares para completar

La función encontró el taladro. Falta la página. Las fichas del club son todas iguales, salvo unos pocos datos, así que se escribe una sola vez el HTML y se deja marcado dónde va cada dato. Eso es una **plantilla** (*template*).

Flask las busca en una carpeta llamada `templates`, al lado del programa. Esta es `templates/ficha.html`:

```html
<!doctype html>
<html lang="es">
<title>{{ herramienta.nombre }}</title>
<h1>{{ herramienta.nombre }}</h1>
<p>Se guarda en: {{ herramienta.lugar }}</p>
</html>
```

Las llaves dobles, `{{ … }}`, quieren decir «poné acá este valor». `herramienta.nombre` busca `nombre` en el diccionario `herramienta`. Lo demás es HTML común y pasa sin cambios.

¿De dónde sale `herramienta`? De esta línea de la función:

```python
return render_template("ficha.html", herramienta=herramienta)
```

A la izquierda del `=` va el nombre que usa la plantilla; a la derecha, el valor que tiene la función. **La plantilla solo ve lo que se le pasa.** Si la plantilla pide un dato que el diccionario no tiene, como `{{ herramienta.lugr }}`, no hay error: en ese lugar no aparece nada. Si lo que falta es `herramienta` entera, la página sí se frena, con un 500: el código que dice que falló el servidor.

El programa que completa las plantillas se llama **Jinja** y se instala junto con Flask. Para `GET /herramientas/18`, lo que sale hacia el navegador es esto:

```html
<!doctype html>
<html lang="es">
<title>Taladro</title>
<h1>Taladro</h1>
<p>Se guarda en: Estante 2</p>
</html>
```

No quedó ninguna llave. El navegador recibe HTML terminado y no sabe que hubo una plantilla, una lista o un programa en Python.

## Repetir una parte

Una lista tiene una fila por dato, y no se sabe cuántas. Con `{% … %}` se dan órdenes, que no se muestran:

```html
<ul>
  {% for herramienta in herramientas %}
  <li>{{ herramienta.nombre }}</li>
  {% endfor %}
</ul>
```

Todo lo que está entre `for` y `endfor` se repite una vez por cada elemento. En Python, el final del bucle lo marca la sangría; acá hay que escribirlo, con `endfor`. Lo que tiene que aparecer una sola vez, como `<ul>`, va afuera.

## El código no sale solo

Si la función devuelve una página y nada más, Flask contesta **200**, diga lo que diga el texto. Una función que no encuentra el dato y devuelve una página con la frase «No está» manda un 200: para quien la lee, falta; para un programa que mira el código, está todo bien.

Quien sabe que el dato falta es la función, y tiene que decirlo. La manera más corta es `abort(404)`.

## Para completar

Caso ficticio: un vivero. Los datos están en `PLANTAS`, una lista de diccionarios con `codigo`, `nombre` y `riego`. Pensá qué va en cada `…` y por qué. La primera razón está escrita.

```python
@app.get("/plantas/<…:codigo>")
def ver_planta(codigo):
    for planta in PLANTAS:
        if planta["codigo"] == codigo:
            return render_template("planta.html", planta=…)
    …
```

1. En el primer hueco va `int`, porque los códigos del vivero son números y así una palabra no llega a la función.
2. En el segundo va … porque la plantilla …
3. En el tercero va … porque, si no se escribe nada, …

Una pista para el último: una función de Python que termina sin `return` devuelve `None`. Flask no puede armar una respuesta con eso y contesta 500.

> **Fuente:** la carpeta `templates`, `render_template` y el 200 de una función que devuelve texto, adaptado de «Rendering Templates» y «About Responses», en [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Las llaves, `for` y lo que pasa con un nombre que no existe, de «Variables» y «For», en [Template Designer Documentation](https://jinja.palletsprojects.com/en/stable/templates/), de Jinja, también de Pallets y con [BSD-3-Clause](https://github.com/pallets/jinja/blob/main/LICENSE.txt). Cambios: traducción, resumen y ejemplos propios. El HTML de la ficha es una salida real, de la prueba del laboratorio.
