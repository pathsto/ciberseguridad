# La ruta que se olvidó de preguntar

## Una función que nadie llamó

La función de la sala de ensayo está bien. Un viernes, alguien suma una ruta para ver los teléfonos de las bandas:

```python
@app.get("/telefonos")
def ver_telefonos():
    return render_template("telefonos.html", bandas=todas_las_bandas())
```

Anda. También anda para quien no entró. `puede` niega lo que no está previsto, pero **solo si alguien la llama**, y esta ruta no la llama. Escribir «acordarse de preguntar» en una guía no lo arregla: lo que se olvida es eso.

## Un control que corre antes

Flask permite registrar una función que corre **antes de cada pedido**, sea cual sea la ruta:

```python
RUTAS = {
    "entrar": PUBLICA,
    "ver_reserva": "ver",
    "confirmar_reserva": "confirmar",
}


@app.before_request
def controlar():
    if request.endpoint is None:
        return None
    if request.endpoint not in RUTAS:
        abort(403)
    if RUTAS[request.endpoint] != PUBLICA and persona_actual() is None:
        return redirect("/entrar", 303)
    return None
```

- **`before_request`**: si la función devuelve algo, esa es la respuesta y la ruta no corre. Si devuelve `None`, el pedido sigue.
- **`request.endpoint`** es el nombre con el que Flask conoce a la ruta. Si no se dice otro, es el de su función. Vale `None` cuando ninguna ruta coincide: ahí no hay nada que proteger, y Flask contesta su 404 o su 405.
- **`RUTAS`** es una lista escrita a mano. `PUBLICA` marca lo que se puede pedir sin entrar.

`ver_telefonos` no figura, así que da 403 a todos. Olvidarse sigue siendo posible, pero ahora el olvido **cierra**. Quien la escribió lo nota enseguida, porque su página no anda, y tiene que decidir quién la ve.

La carpeta de estilos también es una ruta, `static`, que Flask agrega sola. Si no está en la lista, las páginas salen sin estilos.

## Lo que el control no sabe

El control sabe qué ruta es y quién pide. **No sabe de quién es la reserva 41.** Si mañana `imprimir_reserva` figura en `RUTAS` con la acción `ver`, y su función busca la reserva sin preguntar, el control la deja pasar.

Por eso hacen falta las dos cosas. La lista cuida que ninguna ruta quede sin decidir. La función, llamada desde la ruta, cuida cada dato.

## Pruebas que salen de la tabla

La tabla ya dice qué tiene que pasar en cada caso, así que cada fila es una prueba. Tres cuidados:

- **Las filas que dicen que no también se prueban.** Probar solo que la sala confirma no dice nada de los demás.
- **Lo esperado se escribe a mano.** Una prueba que calcula lo esperado llamando a `puede` compara la función con ella misma. Pasa siempre, también con la función mal.
- **Se prueba el pedido, no solo la función.** Una función perfecta que la ruta no llama pasa todas las pruebas de la función.

## Para decidir sin ayuda

Caso ficticio: una biblioteca popular usa el mismo control. Para cada cambio, decidí si algo queda abierto y qué prueba lo mostraría. La lectura no lo resuelve.

- Suman `/socios/exportar` y se olvidan de ponerla en la lista.
- Suman `/prestamos/<int:numero>/recibo`, la ponen con la acción `ver`, y la función trae el préstamo y lo muestra.
- Cambian el nombre de la función `ver_prestamo` a `mostrar_prestamo` y no tocan la lista.

## Para llevarte

- Un permiso tiene tres partes: quién, qué y sobre cuál dato. Se decide en el servidor y en cada pedido.
- Lo que no está previsto se niega. En la función, con el último renglón; en las rutas, con la lista.
- Si no puede verlo, 404, igual que si no existiera. Si lo ve y no puede cambiarlo, 403.
- El control cuida las rutas; la función, cada dato. Una ruta que figura todavía tiene que preguntar.

> **Fuente:** que falte una sola comprobación alcanza, y que conviene una configuración para toda la aplicación, adaptado de «Validate the Permissions on Every Request»; probar los permisos en forma automática, de «Create Unit and Integration Test Cases for Authorization Logic», en la [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). `before_request`, de la [API de Flask](https://flask.palletsprojects.com/en/stable/api/#flask.Flask.before_request), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Cambios: traducción, resumen y ejemplos propios. Lo que contesta el control se comprobó en la prueba del laboratorio.
