Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** andá directo a la parte 2: es la única que cuenta.
-->

## 1. Las sesiones

| | Hoy | Con el arreglo |
| --- | --- | --- |
| a. La tablet, después de que sale Inés | A `/entrar` | A `/entrar` |
| b. La copia del token de Inés | **Entra** | A `/entrar` |
| c. El teléfono de Omar | Entra | Entra |
| d. El teléfono de Omar, a las 12:00 | **Entra** | A `/entrar`: venció a las 11:10 |

En **a** no se nota nada: la tablet ya no tiene la cookie. La fila sigue en la base, y por eso en **b** la copia entra. En **c**, cada aparato tiene su token y su fila, así que salir en uno no toca al otro.

```python
def persona_actual():
    token = request.cookies.get("sesion")
    if token is None:
        return None
    return conexion().execute(
        "SELECT c.id, c.nombre, c.rol FROM sesiones AS s"
        " JOIN cuentas AS c ON c.id = s.cuenta_id"
        " WHERE s.hash_token = ? AND s.vence_en > ?",
        (hash_de(token), ahora()),
    ).fetchone()


@app.post("/salir")
def salir():
    token = request.cookies.get("sesion")
    if token is not None:
        base = conexion()
        base.execute("DELETE FROM sesiones WHERE hash_token = ?", (hash_de(token),))
        base.commit()
    respuesta = redirect("/entrar", 303)
    respuesta.delete_cookie("sesion")
    return respuesta
```

La prueba manda **el mismo token** después de salir:

```python
def test_salir_corta_la_sesion(self):
    token = entrar("ines")
    self.assertEqual(pedir(token, "GET", "/entregas"), 200)
    pedir(token, "POST", "/salir")
    self.assertEqual(pedir(token, "GET", "/entregas"), 303)
```

**También vale** comparar el vencimiento en Python, y una prueba sin el primer `assert`. **No vale:**

- Borrar todas las sesiones de la persona al salir, con `cuenta_id`. El momento c daría `/entrar`, y tiene que cerrarse solo la del aparato.
- Ponerle una duración a la cookie en lugar de mirar `vence_en`. Quien manda el pedido puede no hacerle caso.
- Una prueba que pida `/entregas` sin token después de salir. Hoy ya da 303.

**El objetivo 1 queda en «logrado»** con los cuatro momentos antes y después, la fila borrada, el vencimiento mirado en el servidor y una prueba que hoy falle.

## 2. Los permisos

```python
def puede(cuenta, accion, entrega):
    if accion == "ver":
        if cuenta["rol"] in ("secadero", "pagos"):
            return True
        if cuenta["rol"] == "cultivo":
            return entrega["cultivo_id"] == cuenta["id"]
        if cuenta["rol"] == "balanza":
            return entrega["cargada_por"] == cuenta["id"]
    if accion == "secar":
        return cuenta["rol"] == "secadero"
    return False


@app.get("/entregas")
def ver_entregas():
    cuenta = persona_actual()
    visibles = [entrega for entrega in todas() if puede(cuenta, "ver", entrega)]
    return render_template("lista.html", entregas=visibles)


@app.get("/entregas/<int:numero>/etiqueta")
def ver_etiqueta(numero):
    entrega = buscar(numero)
    if entrega is None or not puede(persona_actual(), "ver", entrega):
        abort(404)
    return render_template("etiqueta.html", entrega=entrega)


@app.post("/entregas/<int:numero>/secar")
def marcar_seca(numero):
    entrega = buscar(numero)
    if entrega is None or not puede(persona_actual(), "ver", entrega):
        abort(404)
    if not puede(persona_actual(), "secar", entrega):
        abort(403)
    cambiar_estado(numero, "seca")
    return redirect("/entregas", 303)
```

`ver_entrega` ya preguntaba y queda igual.

| | Quién y qué | Hoy | Con el arreglo |
| --- | --- | --- | --- |
| a | Inés, ver la 41 | 200 | 200 |
| b | Inés, ver la 42 | 404 | 404 |
| c | Inés, etiqueta de la 42 | **200** | 404 |
| d | Inés, secar la 41 | 403 | 403 |
| e | Inés, secar la 42 | **403** | 404 |
| f | Teo, ver la 41 | **200** | 404 |
| g | Teo, secar la 41 | **303**, y queda seca | 404 |
| h | Lidia, secar la 42 | 303, y queda seca | 303, y queda seca |
| i | Alguien que no entró, ver la 41 | 303 a `/entrar` | 303 a `/entrar` |
| j | Lidia, exportar | 403 | 403 |
| k | Inés, la lista | **La 41 y la 42** | Solo la 41 |
| l | Lidia, ver la 99 | 404 | 404 |

- **c.** La ruta de la etiqueta está en `RUTAS`, y eso alcanza para que pase el control. El control no sabe de quién es la 42: tiene que preguntar la ruta.
- **e.** Un 403 le dice a Inés que la 42 existe. Primero «¿puede verla?» y después «¿puede secarla?».
- **f y g.** `puede` termina en `return True`: a quien nadie nombró, lo deja.
- **j.** `exportar` no está en `RUTAS`, y el control niega lo que no figura. Un olvido, y quedó cerrado. **No es un error de permisos.** Antes de abrirla hay que decidir quién puede exportar y qué entregas salen, y anotarlo en la tabla. Agregarla con la acción `ver` y dejar `todas()` le daría todo a cualquiera que haya entrado.

**También vale:** `puede` escrita con un diccionario o con otro orden de `if`; que Teo reciba una lista vacía o un 403 en `/entregas`, y dejar en `puede` la carga de las balanzas, que ya se revisa en otro lado. **No vale** nombrar a Teo y dejar el `return True`: el próximo rol nuevo entra igual. Tampoco que `balanza` pueda ver las que cargó `balanza-2`, ni que pueda secar.

**El objetivo 2 queda en «logrado»** con los doce pedidos bien, antes y después; `puede` que niega lo que no está previsto, también para `pagos` y las balanzas; las dos rutas y la lista preguntando, y la j explicada.

## 3. La API

**a. Los códigos:**

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 401 | 200 | 404 | 403 | 415 | 400 | 422 | 201 | 401 |

- **3.** La 42 la cargó `balanza`. `balanza-2` no puede verla, y se contesta como si no existiera.
- **4 y 9.** Tienen dos problemas, y vale el primero. En el 4, `pagos` no puede cargar, así que nadie mira los gramos. En el 9 no se sabe quién pide.
- La 1 y la 9 llevan `WWW-Authenticate`, por ejemplo `WWW-Authenticate: Bearer realm="entregas"`.

**b.** `dict(...)` manda la fila entera. Sobran `cultivo_id`, `cargada_por`, `clave` y, lo más grave, `nota`, que es interna.

```python
CAMPOS = ("id", "cultivo", "fecha", "gramos", "estado")


def publicar(entrega):
    return {campo: entrega[campo] for campo in CAMPOS}
```

Se usa en los dos `jsonify` de `api_cargar`, y también en `GET /api/entregas/<número>`. Sacar `nota` de una copia del `dict` no alcanza: seguirían saliendo los otros tres, y la próxima columna saldría sola.

**c. Las propuestas.** Las tres siguen contestando 200:

| | La pantalla | `pagos` |
| --- | --- | --- |
| Sumar `humedad` | Sigue igual | Sigue igual |
| `gramos` pasa a `peso` | Muestra el lugar vacío, sin ningún error | Se corta con `KeyError` |
| `gramos` trae kilos | Muestra 0.34 como si nada | **Paga mil veces menos, sin ningún error** |

La primera no rompe a estos dos, pero cambia el contrato, que dice «exactamente»: hay que actualizarlo. Las otras se ven con una prueba que compare nombres y valores, no solo el código.

**El objetivo 3 queda en «logrado»** con los nueve códigos y la cabecera, `publicar` con la lista de lo que sale, usada en las dos respuestas de `api_cargar`, y las tres propuestas. Vale decir que `peso` lo nota `pagos` y no la pantalla con otras palabras.

## 4. Los reintentos

**a. No.** Un timeout dice que no llegó la respuesta. Se pudo haber guardado o no. Lo contesta después `08:10:02 cargada entrega=57`: ya estaba guardada diez segundos antes de que la balanza cortara.

**b. Una sola fila, de 340 gramos.** A las 17:40, `balanza` recibió un 200 con la entrega 57, la de la mañana. A las 18:05, `balanza-2` recibió lo mismo: una entrega que ni siquiera puede ver. Las dos creyeron que habían guardado. **Hay que volver a cargar las de 215 y 90 gramos,** cada una con una clave nueva. La de 340 no.

La clave está hecha con el cultivo y la fecha, y así es la misma para dos entregas distintas del mismo día.

**c. Los tres cambios.** En la balanza:

```python
def mandar(entrega):
    clave = secrets.token_hex(16)
    anotar_pendiente(clave, entrega)
    return enviar(clave, entrega)


def enviar(clave, entrega):
    for intento in range(3):
        try:
            codigo, datos = pedir("POST", "/api/entregas", entrega, clave)
        except TimeoutError:
            print("timeout", clave, file=registro)
        else:
            if codigo in (200, 201):
                borrar_pendiente(clave)
            return codigo, datos
```

`anotar_pendiente` y `borrar_pendiente` trabajan sobre un archivo. Al encender, la balanza llama a `enviar` con cada pendiente y **su** clave. El pendiente se borra solo con un 200 o un 201: con un 401, por ejemplo, la entrega no se guardó.

En la tabla, `clave TEXT` queda sin `UNIQUE` y se agrega al final:

```sql
UNIQUE (cargada_por, clave)
```

En el servidor:

```python
CAMPOS = ("id", "cultivo", "fecha", "gramos", "estado")


def publicar(entrega):
    return {campo: entrega[campo] for campo in CAMPOS}


@app.post("/api/entregas")
def api_cargar():
    cuenta = cuenta_del_token()
    datos = leer_entrega(cuenta)
    clave = request.headers.get("Idempotency-Key")
    try:
        numero = guardar(cuenta["id"], datos, clave)
    except sqlite3.IntegrityError:
        fila = conexion().execute(
            "SELECT id FROM entregas WHERE cargada_por = ? AND clave = ?",
            (cuenta["id"], clave),
        ).fetchone()
        entrega = buscar(fila["id"])
        for campo in ("cultivo", "fecha", "gramos"):
            if entrega[campo] != datos[campo]:
                abort(422, description="Esa clave ya se usó con otra entrega.")
        return jsonify(publicar(entrega)), 200
    return jsonify(publicar(buscar(numero))), 201
```

**d. Con esa versión:**

| | Contesta | Filas que suma |
| --- | --- | --- |
| Misma clave, mismos datos | 200, con la entrega que ya estaba | 0 |
| Misma clave y cuenta, otros gramos | 422 | 0 |
| La segunda entrega de Inés, con su propia clave | 201 | 1 |
| `balanza-2`, con una clave que usó `balanza` | 201 | 1 |

**También vale** contestar 201 en el reintento, si decís que el contrato lo promete; un `uuid4` como clave; explicar con palabras cómo se guarda en la balanza, y agregar la hora o un número de pesada a la clave **si** queda anotada antes de mandar y no se repite nunca. **No vale:**

- Inventar una clave nueva adentro del `for`: cada intento sería otra operación, y se duplica.
- Sacar el `UNIQUE` y buscar antes de guardar. Dos pedidos a la vez pueden no encontrar nada y guardar los dos.
- Contestar con la fila vieja si los gramos son otros. La balanza cree que guardó el dato nuevo.

**e. Sobra `Authorization`, con el token.** Quien lo lea puede pedir como si fuera la balanza. Hay que dejar de escribirlo, borrarlo del archivo y de sus copias y, como ya salió de ahí, **cambiar el token** de esa balanza. Corregir el programa no limpia lo escrito.

**El objetivo 4 queda en «logrado»** con el «no» y el renglón de las 08:10:02; la fila que quedó y las dos que faltan; una clave por operación, guardada antes de mandar; la restricción por cuenta y clave; el 422; los cuatro casos, y el token cambiado.

## Cómo seguir

- **<!-- con-niveles Los objetivos de tu versión--><!-- sin-niveles -->Los cuatro objetivos<!-- /sin-niveles --> en «logrado»:** el desafío está cumplido.<!-- con-niveles  En la esencial es el segundo.--> Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí esa parte y volvé a compararla. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** pedile el caso concreto y seguilo vos.

> **Fuente:** el caso y las soluciones son propios. Las sesiones, los permisos, los pedidos a la API y los reintentos se corrieron, antes y después del arreglo, con SQLite y sobre una imitación chica de Flask hecha para probarlos, no sobre Flask. El programa de la balanza se corrió contra respuestas simuladas. Que el 401 tiene que llevar `WWW-Authenticate` y que un 404 puede ocultar que algo existe, del §15.5 de [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html). El 422 para una clave repetida con otro contenido, de «[Idempotency-Key](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Idempotency-Key)», en MDN. Que los tokens no van en un registro, de la [hoja de OWASP sobre registros](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). En inglés y solo como enlace.
