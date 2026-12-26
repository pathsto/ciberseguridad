# Un contrato antes que el código

## Un programa también es un cliente

Caso ficticio. Una biblioteca de semillas presta sobres. Tiene una página con la lista, y una persona la lee sin problema. Ahora quieren un cartel en la entrada que muestre cuántos sobres quedan de cada semilla. El cartel lo maneja un programa.

El programa podría pedir la página y buscar los números en el HTML. Pero esa página está hecha para mirarla: si mañana alguien agrega una columna o cambia un título, el programa lee otra cosa y no se entera.

Una **API** (*Application Programming Interface*) es la misma aplicación, ofrecida a otros programas. Las direcciones son otras y la respuesta trae solo los datos, sin diseño. Casi siempre viaja en **JSON**, un formato de texto parecido a los diccionarios y las listas de Python:

```json
{"id": 4, "nombre": "Zapallo", "sobres": 12}
```

Hay dos diferencias que conviene tener a mano: los nombres van siempre entre comillas dobles, y `None`, `True` y `False` se escriben `null`, `true` y `false`.

## Lo que se promete

Quien hace el cartel no ve tu código. Necesita saber qué puede pedir y qué va a recibir. Eso se escribe, antes de programar, y es el **contrato** de la API. Para cada operación dice tres cosas: qué recibe, qué devuelve y con qué código falla.

Un caso resuelto, con dos operaciones de la biblioteca:

| Operación | Recibe | Devuelve | Falla con |
| --- | --- | --- | --- |
| Ver una semilla: `GET /api/semillas/<número>` | El número, en la dirección | 200 y `id`, `nombre`, `sobres` | 404 si no está |
| Anotar una semilla: `POST /api/semillas` | `nombre` y `sobres`, en JSON | 201 y la semilla guardada | 400, 415 o 422, según el problema |

**201** (*Created*) dice que el pedido se cumplió y quedó algo nuevo guardado. Los otros tres separan problemas distintos, y cada uno le dice al programa qué corregir:

- **415** (*Unsupported Media Type*): el cuerpo no viene en un formato que la operación acepta. El **cuerpo** es lo que el pedido manda, y la cabecera `Content-Type` dice en qué formato está. Para JSON, `application/json`.
- **400** (*Bad Request*): dice ser JSON, pero está mal escrito y no se puede leer.
- **422** (*Unprocessable Content*): se leyó bien, pero un dato no cumple una regla. Por ejemplo, `"sobres": -3`.

Usar 422 para las reglas es una elección. Hay APIs que contestan 400 en los dos casos, y no está mal. Lo que importa es que el contrato lo diga y la API lo cumpla.

## Lo que no se promete

La tabla `semillas` guarda también quién donó cada una y su teléfono. La función que busca una semilla trae la fila entera. ¿Qué pasa si la API devuelve lo que trajo la base?

```python
return jsonify(dict(semilla))   # la fila entera, con el teléfono
```

`jsonify` convierte un diccionario en una respuesta JSON. El teléfono sale con todo lo demás. En la página no se notaba, porque la plantilla mostraba solo dos datos. Acá no hay plantilla que elija, así que hay que elegir en el código:

```python
CAMPOS = ("id", "nombre", "sobres")


def publicar(semilla):
    return {campo: semilla[campo] for campo in CAMPOS}
```

La lista dice qué sale. Una columna nueva en la base no aparece en la API hasta que alguien la agregue ahí. Con el camino contrario, sacar los campos que sobran, la columna nueva sale sola, y hay que acordarse de taparla.

## Una regla, en un solo lugar

La página ya no deja anotar una semilla sin nombre. ¿Tiene que volver a revisarlo la API? Sí: lo que llega por la API no pasó por la página. Pero no hace falta escribir la regla dos veces. Si las dos llaman a la misma función, `buscar_errores(datos)`, el día que cambie la regla cambia para las dos.

Lo mismo vale para los permisos. Una API que decide por su cuenta es una segunda puerta a los mismos datos, con otra cerradura.

> **Fuente:** los códigos, de [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.2), §§15.3.2, 15.5.1, 15.5.16 y 15.5.21, que solo se enlaza, y de «Validate content types» y «HTTP Return Code», en [REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El formato JSON, de [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.html), que solo se enlaza. `jsonify`, de «Returning API Errors as JSON», en [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/#returning-api-errors-as-json), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Cambios: traducción, resumen y ejemplos propios.
