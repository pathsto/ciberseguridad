# Una resolución de referencia

Hay muchas soluciones correctas. Compará qué contesta cada envío, no los renglones. Los códigos y las cuentas son de la prueba del laboratorio, corrida en el CI con las versiones de `requirements.txt`; lo del navegador, de Chrome 158 y Firefox 161 manejados desde esa misma prueba, sin ventana.

## 1. Leer y levantar la aplicación

- Los datos van en el cuerpo del pedido, después de las cabeceras.
- La frase de MDN: «la validación en el lado del cliente es demasiado fácil de eludir», así que hay que validar también en el servidor.
- OWASP pide que una opción fija sea exactamente una de las permitidas, también cuando viene de una lista desplegable.
- Después de recargar hay **dos** arreglos nuevos e iguales. En el registro se ven dos `POST` con 200: el navegador repitió el último pedido. Si no aceptaste el aviso, hay uno.

**Lo que esto no demuestra:** que recargar duplique siempre. Pasó porque la respuesta al `POST` fue la propia página.

## 2. La aplicación sin reglas

La tabla no deja entrar un título, un detalle o un sector que sea `NULL`, ni un título de más de 80 caracteres. Tampoco un estado que no sea uno de los tres.

Los envíos que faltaban, en `envios.py`:

```python
ENVIOS = {
    1: {"titulo": "Timbre sin sonido", "detalle": "No suena en el segundo piso.", "sector": "Entrada"},
    2: {"titulo": "", "detalle": "", "sector": ""},
    3: {"titulo": "   ", "detalle": "Se cayó una maceta.", "sector": "Patio"},
    4: {"titulo": "Portón del garaje que no cierra bien si llueve y entra agua hasta la cochera 1312",
        "detalle": "Pasa con lluvia fuerte.", "sector": "Garaje"},
    5: {"titulo": "Botón del ascensor que hay que apretar varias veces para que pare en el piso dos",
        "detalle": "Los otros andan bien.", "sector": "Ascensor"},
    6: {"titulo": "Barandas flojas", "detalle": "Las del lado del tanque.", "sector": "Terraza"},
    7: {"titulo": "Llave del patio", "detalle": "La tiene la señora D'Arco.", "sector": "Patio"},
    8: {"titulo": "Escalón roto", "detalle": "Es el tercero."},
    9: {"titulo": "Espejo rajado", "detalle": "El del fondo.", "sector": "Ascensor", "estado": "cerrado"},
    10: {"titulo": "Humedad en la pared", "detalle": "x" * 501, "sector": "Pasillo"},
}
```

El 10 prueba el máximo del detalle, que ningún otro toca. También vale uno con saltos de línea, con un `<` en el título o con dos errores a la vez, si podés decir qué prueba.

La función `mandar`, en `enviar.py`:

```python
def mandar(campos, direccion=DIRECCION):
    cuerpo = urlencode(campos).encode("ascii")
    try:
        respuesta = CLIENTE.open(direccion, data=cuerpo, timeout=10)
    except urllib.error.HTTPError as error:
        respuesta = error
    with respuesta:
        return respuesta.status, respuesta.headers.get("Location"), respuesta.read().decode("utf-8")
```

| Envío | Código | ¿Fila? | Lo frenó |
| --- | --- | --- | --- |
| 1, 2, 3, 5, 6, 7, 9 y 10 | 200 | Sí | Nada |
| 4. Título de 81 | 500 | No | La base: `CHECK (length(titulo) <= 80)` |
| 8. Falta `sector` | 500 | No | La base: `NOT NULL` |

Son **ocho** filas nuevas. Entraron un arreglo sin título, sin detalle y sin sector, y uno en la «Terraza», que no está en la lista. A quien mandó el 8, la página le dice «Internal Server Error» y que el servidor está sobrecargado o tiene un error. No nombra el campo.

**Lo que esto no demuestra:** que la base esté mal hecha. Cumplió cada regla que tenía escrita.

## 3. Las reglas, en su función

| Campo | ¿Obligatorio? | Se acepta | Si no |
| --- | --- | --- | --- |
| `titulo` | Sí | De 1 a 80 caracteres | «Escribí qué hay que arreglar.» o «Usá 80 caracteres o menos.» |
| `detalle` | Sí | De 1 a 500 caracteres | «Contá qué pasa y dónde.» o «Usá 500 caracteres o menos.» |
| `sector` | Sí | Uno de los cinco de `SECTORES` | «Elegí un sector de la lista.» |

```python
def revisar(datos):
    errores = {}
    if not datos["titulo"]:
        errores["titulo"] = "Escribí qué hay que arreglar."
    elif len(datos["titulo"]) > 80:
        errores["titulo"] = f"Usá 80 caracteres o menos. Ahora son {len(datos['titulo'])}."
    if not datos["detalle"]:
        errores["detalle"] = "Contá qué pasa y dónde."
    elif len(datos["detalle"]) > 500:
        errores["detalle"] = f"Usá 500 caracteres o menos. Ahora son {len(datos['detalle'])}."
    if datos["sector"] not in SECTORES:
        errores["sector"] = "Elegí un sector de la lista."
    return errores
```

Señala los tres campos en el 2; `titulo` en el 3 y en el 4; `sector` en el 6 y en el 8, y `detalle` en el 10. En el 1, el 5, el 7 y el 9, nada. En el 8 no hizo falta una regla aparte: `limpiar` convirtió «no llegó» en `""`, y `""` no está en la lista.

**Lo que esto no demuestra:** que la aplicación use la función. Todavía nadie la llama.

## 4. La respuesta

En `app.py`:

```python
    @app.post("/arreglos")
    def guardar():
        datos = limpiar(request.form)
        errores = revisar(datos)
        if errores:
            return render_template("nuevo.html", datos=datos, errores=errores, sectores=SECTORES), 422
        numero = base.guardar(datos)
        return redirect(f"/arreglos/{numero}", code=303)
```

En `nuevo.html`, los dos campos que faltaban:

```html
        <p>
          <label for="detalle">Detalle</label>
          <textarea id="detalle" name="detalle" rows="4" required maxlength="500"
            {% if errores.detalle %}aria-invalid="true" aria-describedby="error-detalle"{% endif %}>{{ datos.detalle }}</textarea>
          {% if errores.detalle %}<strong class="error" id="error-detalle">{{ errores.detalle }}</strong>{% endif %}
        </p>
        <p>
          <label for="sector">Sector</label>
          <select id="sector" name="sector" required
            {% if errores.sector %}aria-invalid="true" aria-describedby="error-sector"{% endif %}>
            <option value="">Elegí un sector</option>
            {% for sector in sectores %}
            <option value="{{ sector }}" {% if sector == datos.sector %}selected{% endif %}>{{ sector }}</option>
            {% endfor %}
          </select>
          {% if errores.sector %}<strong class="error" id="error-sector">{{ errores.sector }}</strong>{% endif %}
        </p>
```

- `required` y `maxlength` se quedan: avisan antes, sin ir y volver al servidor. Son una ayuda, y por eso no reemplazan nada.
- Con el título de tres espacios, el navegador manda el envío y vuelve un 422: el motivo está al lado del título, el detalle está escrito y el sector, elegido.
- También vale redirigir a `/arreglos`, usar `url_for`, mostrar `request.form` en lugar de `datos` o poner el motivo antes del campo. Un sector que no está en la lista no se puede volver a mostrar: ahí queda «Elegí un sector».

## 5. Los diez, de dos modos

| Envío | Programa | Pantalla | Lo frenó desde la pantalla |
| --- | --- | --- | --- |
| 1. Válido | 303 | 303 | Nada |
| 2. Los tres vacíos | 422 | no | Navegador: `required` |
| 3. Título de espacios | 422 | 422 | Servidor |
| 4. Título de 81 | 422 | no | Navegador: `maxlength` |
| 5. Título de 80 | 303 | 303 | Nada |
| 6. Sector «Terraza» | 422 | no | Navegador: la lista no lo ofrece |
| 7. Detalle con D'Arco | 303 | 303 | Nada |
| 8. Falta `sector` | 422 | no | Navegador: la página manda siempre los tres |
| 9. Con `estado` de más | 303 | no | Navegador: la página no tiene ese campo |
| 10. Detalle de 501 | 422 | no | Navegador: `maxlength` |

**Filas nuevas:** cuatro con el programa y tres con la pantalla.

- Con el programa, a los seis malos los frenó siempre el servidor. La base ya no frenó ninguno, y sus reglas se quedan: atrapan lo que se le escape a una ruta que alguien escriba mañana.
- El 9 entra con estado `nuevo`. `limpiar` no toma ese campo y la base pone el suyo. No hizo falta rechazarlo: **lo que no se lee no decide nada**. Quién creó el arreglo tampoco sale del formulario.
- `sin-reglas.db` sigue con sus ocho filas. Una regla mira lo que llega, no lo que ya estaba.
- Al recargar después del 303, en el registro se repite un `GET` y no se suma nada.
- En el 4, los dos navegadores probados cortaron el título en 80 caracteres, escrito y pegado. En el 10, al escribir, pasó lo mismo con el detalle, en 500. Lo que se podría mandar cumple la regla, pero es otro envío: la persona pierde una letra sin que nadie se lo avise. Si el tuyo hizo otra cosa, también va `no`, siempre que no haya mandado los 81.

**Lo que esto no demuestra:** quién mandó cada envío. Todavía no hay cuentas, así que la aplicación le cree a cualquiera que llegue a `127.0.0.1`. Tampoco que no haya duplicados: el mismo envío mandado dos veces son dos filas.

## 6. Las reservas de la ludoteca

| | Programa | ¿Fila? | Lo frenó | Desde la página |
| --- | --- | --- | --- | --- |
| a | 303 | Sí | Nada | Se puede: 303 |
| b | 303 | Sí | Nada: el servidor no mira el juego | No: la lista no ofrece Ajedrez |
| c | **200** | No | El servidor, y no debería | Se puede: 200, con el motivo |
| d | 303 | Sí | Nada: `"   "` no es `""` | Se puede: 303, sin nombre |
| e | 500 | No | La base, por el `CHECK` | No: `min="1"` |
| f | 400 | No | Flask, por `request.form["dias"]` | No: siempre manda `dias`, y no puede ir vacío |

- **c** es el peor para un programa: 200 quiere decir que salió bien, y no se guardó nada. Además, la regla rechaza un apellido de verdad, y los parámetros del `INSERT` ya cuidan la base.
- **e** muestra una regla a medias. El motivo dice «1 a 14», y la condición solo mira el 14.
- **f** no llega a las reglas: los corchetes cortan antes.

Los cambios:

```python
JUEGOS = ("Damas", "Dominó", "Ludo")


@app.post("/reservas")
def reservar():
    datos = {campo: request.form.get(campo, "").strip() for campo in ("nombre", "juego", "dias")}
    errores = {}
    if not datos["nombre"]:
        errores["nombre"] = "Escribí tu nombre."
    if datos["juego"] not in JUEGOS:
        errores["juego"] = "Elegí un juego de la lista."
    if datos["dias"] not in [str(n) for n in range(1, 15)]:
        errores["dias"] = "Se presta por 1 a 14 días."
    if errores:
        return render_template("reserva.html", datos=datos, errores=errores), 422
    guardar(datos["nombre"], datos["juego"], int(datos["dias"]))
    return redirect("/reservas", code=303)
```

`range(1, 15)` va del 1 al 14, y `str` los vuelve textos, para compararlos con lo que llega. También vale dejar `isdecimal()` y preguntar si el número está entre 1 y 14, o contestar 400 en lugar de 422. En `reserva.html` hay que mostrar también el motivo del juego.

**Después:** a y c dan 303, con su fila; b, d, e y f dan 422, con su motivo y sin fila.

**Dos más:** 14 días tiene que entrar, porque es el borde; 15 no. Otros que sirven: `dias` con «tres», o el nombre con espacios en las puntas, que tiene que guardarse sin ellos.

> **Fuente:** la frase de MDN, de [Validación de formularios en el lado del cliente](https://developer.mozilla.org/es/docs/Learn_web_development/Extensions/Forms/Form_validation), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es); la de OWASP, traducida de «Input Validation Strategies», en [Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El código y los casos son propios.
