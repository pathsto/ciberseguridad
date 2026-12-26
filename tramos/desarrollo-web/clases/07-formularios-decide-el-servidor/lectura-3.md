# Contestar: sí, o qué corregir

Lo que faltaba en la biblioteca de la segunda lectura: `("2", "3", "4", "5", "6", "7", "8")`, porque lo que llega es texto, y `len(datos["motivo"]) > 100`, sin preguntar si está vacío, porque un texto vacío tiene largo 0 y se acepta.

## La ruta queda corta

Con las reglas en su función, la ruta solo elige entre dos respuestas:

```python
@app.post("/inscripciones")
def anotar():
    datos = limpiar(request.form)
    errores = revisar(datos)
    if errores:
        return render_template("nueva.html", datos=datos, errores=errores), 422
    guardar(datos)
    return redirect("/inscripciones", code=303)
```

`render_template` completa una plantilla: un HTML con lugares marcados, `{{ … }}`, donde van los datos. El orden importa: **nada se guarda antes de revisar**, y si hay errores la función termina ahí.

## Si algo no cumple: 422 y el formulario otra vez

`, 422` elige el código de la respuesta. Sin eso, Flask contesta 200, «salió bien», aunque la página diga lo contrario. Una persona lee el texto; un programa mira el código.

Los códigos que empiezan con 4 dicen que el problema está en lo que se mandó, y con 5, en el servidor. **422** (*Unprocessable Content*) dice algo más fino: el pedido se leyó bien, pero lo que pide no se puede hacer así. **Es una elección de esta aplicación.** Otras contestan 400, y también es correcto. Lo que no conviene es usar uno en una página y otro en la siguiente.

La página que vuelve es la misma del formulario, con dos cosas más:

```html
<label for="nombre">Nombre</label>
<input id="nombre" name="nombre" required maxlength="60" value="{{ datos.nombre }}"
  {% if errores.nombre %}aria-invalid="true" aria-describedby="error-nombre"{% endif %}>
{% if errores.nombre %}<strong id="error-nombre">{{ errores.nombre }}</strong>{% endif %}
```

- **Lo escrito vuelve.** `value` es lo que el campo muestra al abrirse. Sin eso, quien se equivocó en un campo escribe de nuevo los tres.
- **El motivo va al lado del campo.** `{% if … %}` muestra esa parte solo si hay un error. `aria-invalid` y `aria-describedby` le dicen lo mismo a un lector de pantalla: este campo tiene un problema, y el motivo está en el elemento con ese `id`.

Cada tipo de campo guarda su valor en un lugar distinto. En `<textarea>` va **entre** las etiquetas: `<textarea>{{ datos.nota }}</textarea>`, sin espacios ni saltos de más, porque también se verían. En `<select>` se marca la opción con `selected`.

Lo que vuelve a la página lo escribió otra persona. Dentro de `{{ … }}`, la plantilla lo escapa: un `<` llega como `&lt;` y se ve como texto.

## Si cumple: 303

Se podría contestar 200 con una página que diga «Listo». El problema aparece al recargar. El navegador repite el último pedido, y el último fue el `POST`: puede mostrar un aviso antes, pero si se acepta hay otra inscripción.

**303** (*See Other*) no trae la página: trae una dirección, en la cabecera `Location`, y quiere decir «ya está; ahora pedí esto con `GET`». El navegador lo hace solo. Lo último que pidió pasa a ser un `GET`, y recargar repite eso, que no guarda nada:

```text
"POST /inscripciones HTTP/1.1" 303 -
"GET /inscripciones HTTP/1.1" 200 -
"GET /inscripciones HTTP/1.1" 200 -
```

La tercera línea es la recarga. En la versión de Flask de esta clase, `redirect` contesta 302 si no se le dice otra cosa; `code=303` dice sin dudas que lo que sigue es un `GET`.

El 303 evita **ese** duplicado y no otros. Si alguien vuelve atrás y toca el botón de nuevo, son dos `POST` y quedan dos filas: el servidor no sabe que quisieron decir lo mismo.

## Decidí vos

Caso ficticio. Un club presta canchas. Esta ruta anda «casi siempre»:

```python
@app.post("/turnos")
def pedir_turno():
    datos = limpiar(request.form)
    guardar(datos)
    errores = revisar(datos)
    if errores:
        return redirect("/turnos/nuevo", code=303)
    return render_template("listo.html")
```

Hay tres problemas. Buscalos antes del chequeo: qué queda guardado, qué ve quien se equivocó y qué pasa al recargar «Listo».

## Para llevarte

- Con el pedido llegan nombres y valores, no las reglas de la página. La regla que cuenta está en el servidor.
- Escribí qué se acepta. Revisá lo mismo que vas a guardar, y juntá todos los errores.
- Si no cumple: ninguna fila, un código que lo diga, el motivo al lado del campo y lo escrito en su lugar.
- Si cumple: se guarda una vez y un 303 lleva a una página que se puede recargar.

> **Fuente:** el 303 después de un `POST` y lo que pasa al recargar, adaptado de «Temporary responses to unsafe requests», en [Redirections in HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Redirections); el 422, de [422 Unprocessable Content](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/422), y `aria-invalid`, de [aria-invalid](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-invalid), las tres en inglés, de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). `redirect`, de «Redirects and Errors», en el [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#redirects-and-errors) de Flask, de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Cambios: traducción, resumen y ejemplos propios. El código se corrió en la prueba del laboratorio; los tres renglones salieron en la de la práctica, y acá cambia la dirección.
