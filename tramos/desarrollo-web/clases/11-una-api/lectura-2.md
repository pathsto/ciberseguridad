# Quién pide, y qué puede

## Dos maneras de presentarse

El servidor no recuerda quién hizo el pedido anterior. Cada pedido tiene que traer algo que diga de quién es.

**La página usa una cookie.** Cuando una persona entra con su cuenta, el servidor crea una **sesión**: genera un texto largo al azar, lo guarda en una tabla y se lo manda al navegador en una cookie. El navegador la agrega solo en los pedidos siguientes. Con la opción `HttpOnly`, el JavaScript de la página no puede leerla.

**Un programa usa un token.** Un programa no llena un formulario de entrada. Se le crea una cuenta propia y se le da un **token**, otro texto largo al azar. Lo manda en cada pedido, en la cabecera `Authorization`:

```text
GET /api/semillas HTTP/1.1
Authorization: Bearer 7Qm…
```

*Bearer* quiere decir «portador»: el servidor atiende a quien traiga ese token, sin preguntar más. Por eso se cuida como una contraseña:

- **No va en el JavaScript de la página.** Todo lo que llega al navegador lo puede leer quien la abra, con «Ver código fuente». La página no lo necesita: ya tiene la cookie.
- **No va en el código ni en Git.** El programa lo lee de un archivo aparte o de una variable del sistema.
- **La base guarda su hash, no el token.** Un **hash** es una huella: del token se calcula siempre la misma, y de la huella no se vuelve al token. Quien lea la tabla no se lleva algo que pueda usar.

Con una cuenta propia, lo que hizo el programa queda a su nombre, y se lo puede cortar sin cerrarle la entrada a nadie más.

## Cuatro preguntas, en orden

Un caso resuelto. En la biblioteca, el cartel tiene su cuenta: puede ver las semillas y nada más. Llega esto, con el token del cartel:

```text
POST /api/semillas/4/retiros
{"sobres": 2}
```

| | Pregunta | Si no | Acá |
| --- | --- | --- | --- |
| 1 | ¿Sé quién pide? | **401** | Sí: el token es del cartel |
| 2 | ¿Puede ver esa semilla? | **404** | Sí, las ve todas |
| 3 | ¿Puede hacer eso con ella? | **403** | No: solo puede ver |
| 4 | ¿El cuerpo se lee y cumple las reglas? | 415, 400 o 422 | No se llega a mirar |

La respuesta es 403, y no se retira nada.

- **401** (*Unauthorized*) quiere decir «no sé quién sos»: falta la credencial o la que vino no vale. La norma pide que traiga la cabecera `WWW-Authenticate`, que dice cómo presentarse: `WWW-Authenticate: Bearer realm="semillas"`. `realm` es un nombre para el lugar que pide la credencial.
- **403** (*Forbidden*) quiere decir «sé quién sos, y tu cuenta no puede». Volver a mandar el mismo token no cambia nada.
- **404** aparece también cuando la semilla existe y esa cuenta no puede verla. Con un 403, el servidor confirmaría que existe. La norma permite contestar 404 para no contarlo.

Este orden es el del contrato de la clase. No es el único posible, pero preguntar por el cuerpo antes que por el permiso le hace corregir los datos a alguien que igual no iba a poder.

## Errores que un programa pueda leer

Si algo falla, Flask contesta una página en HTML. Un programa que espera JSON no la entiende. `errorhandler` le dice a Flask qué función arma la respuesta de un error:

```python
@app.errorhandler(HTTPException)
def contestar_error(error):
    if not request.path.startswith("/api/"):
        return error                        # una página: queda como estaba
    respuesta = error.get_response()        # conserva el código y las cabeceras
    respuesta.data = app.json.dumps({"error": error.description})
    respuesta.content_type = "application/json"
    return respuesta
```

`HTTPException` abarca todos los errores de HTTP: también el 404 de una dirección que no existe y el 415 de un cuerpo que no es JSON, que nadie escribió con `abort`.

## Para completar

Caso ficticio, la misma biblioteca. Quien atiende el mostrador sí puede anotar retiros. `pedir_semilla` busca la semilla y contesta 404 o 403 si corresponde. Pensá qué va en cada `…` y por qué. La primera razón está escrita.

```python
@app.post("/api/semillas/<int:numero>/retiros")
def api_retirar(numero):
    pedir_semilla(numero, "…")
    datos = request.get_json()
    errores = buscar_errores(datos)
    if errores:
        return jsonify(error="Hay datos que no cumplen una regla.", campos=errores), …
    guardar_retiro(numero, datos)
    return jsonify(publicar(buscar_semilla(numero))), …
```

1. En el primero va `retirar`, la acción que se consulta, porque ver una semilla y retirarla son permisos distintos.
2. En el segundo va … porque el cuerpo …
3. En el tercero va … porque quedó …

`request.get_json()` contesta por su cuenta 415 si el pedido no dice ser JSON, y 400 si no lo puede leer. No hay que escribir esos dos.

Para el último: guardar algo nuevo da 201; cambiar algo que ya estaba, 200.

> **Fuente:** 401, 403 y 404, de [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.2), §§15.5.2, 15.5.4 y 15.5.5; `Bearer` y `realm`, de [RFC 6750](https://www.rfc-editor.org/rfc/rfc6750.html), §§2.1 y 3. Los dos solo se enlazan. `HttpOnly`, de [Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies), de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). `errorhandler`, adaptado de «Generic Exception Handlers», en [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/#generic-exception-handlers), y `get_json`, de [API](https://flask.palletsprojects.com/en/stable/api/#flask.Request.get_json), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Cambios: traducción, resumen y ejemplos propios.
