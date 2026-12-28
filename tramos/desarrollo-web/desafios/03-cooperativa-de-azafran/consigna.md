Una aplicación recuerda a quien ya salió, le muestra a cada uno cosas de otros y pierde entregas sin avisar. Encontrás qué falla en cada pedido, lo corregís y mostrás, pedido por pedido, qué cambió.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** Las partes 1, 3 y 4 usan las clases 9, 11 y 12, para profundizar: podés saltearlas. Hacé la 2, la de los permisos, que es la del objetivo 2. Para esa parte alcanza con leer «El caso» hasta el final de «Los permisos». Lleva unos 45 minutos.
-->

- **Ayuda permitida: documentación.** Valen las clases 9 a 12 y la documentación de lo que usan. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En papel o en un archivo de texto. Todo lo que hace falta está en esta página: no hay que instalar nada, abrir una terminal ni tener una cuenta.
- **A tu ritmo.** Podés cortar entre una parte y otra, y no hay límite de intentos.

## El caso

Caso ficticio. **Los programas y los registros están preparados:** los escribimos para el desafío, con errores puestos a propósito. Las personas, las entregas y los tokens son inventados.

Una cooperativa cultiva azafrán. Cada familia lleva sus flores al galpón, una balanza las pesa y anota la entrega, y después se secan. La aplicación está hecha con Flask y SQLite.

### Quién es quién

| Cuenta | Rol | Qué puede |
| --- | --- | --- |
| `ines`, `omar` | `cultivo` | Ver **sus** entregas |
| `lidia` | `secadero` | Ver todas y marcar una como seca |
| `balanza`, `balanza-2` | `balanza` | Son programas. Cargan entregas y ven las que cargó cada una |
| `pagos` | `pagos` | Es un programa. Ve todas |
| `teo` | `limpieza` | Tiene cuenta por otra aplicación. Acá, nada |

Lo que no está en la tabla no se puede. A quien no puede ver una entrega se le contesta lo mismo que si no existiera: 404. A quien la ve y no puede hacer algo con ella, 403. En las páginas, a quien no entró se lo manda a `/entrar` con un 303.

Para las partes 2 y 3, la base tiene dos entregas: la 41, de Inés, y la 42, de Omar. Las dos las cargó `balanza`.

### Lo que está bien y no hay que tocar

- `buscar(numero)` da la fila de esa entrega, o `None`. `todas()` da todas. Cada fila trae `id`, `cultivo_id`, `cultivo` (el nombre de la cuenta), `fecha`, `gramos`, `estado`, `cargada_por` (el `id` de la cuenta), `clave` y `nota`, que es interna: ahí se anota, por ejemplo, un problema con un pago.
- `conexion()` da la conexión de este pedido; `hash_de(token)`, su SHA-256; `ahora()`, la hora UTC con la misma forma que `vence_en`.
- Al entrar, el servidor genera un token nuevo, lo manda en la cookie `sesion` y guarda una fila en `sesiones` con `hash_token`, `cuenta_id` y `vence_en`, dos horas después.

### Las sesiones

Salir tiene que cerrar **solo** la sesión del aparato desde el que se sale. Una sesión vencida no vale.

```python
def persona_actual():
    token = request.cookies.get("sesion")
    if token is None:
        return None
    return conexion().execute(
        "SELECT c.id, c.nombre, c.rol FROM sesiones AS s"
        " JOIN cuentas AS c ON c.id = s.cuenta_id WHERE s.hash_token = ?",
        (hash_de(token),),
    ).fetchone()


@app.post("/salir")
def salir():
    respuesta = redirect("/entrar", 303)
    respuesta.delete_cookie("sesion")
    return respuesta
```

### Los permisos

```python
RUTAS = {
    "entrar": PUBLICA,
    "salir": PUBLICA,
    "ver_entregas": "ver",
    "ver_entrega": "ver",
    "ver_etiqueta": "ver",
    "marcar_seca": "secar",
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


def puede(cuenta, accion, entrega):
    if cuenta["rol"] == "cultivo":
        return accion == "ver" and entrega["cultivo_id"] == cuenta["id"]
    return True


@app.get("/entregas")
def ver_entregas():
    return render_template("lista.html", entregas=todas())


@app.get("/entregas/<int:numero>")
def ver_entrega(numero):
    entrega = buscar(numero)
    if entrega is None or not puede(persona_actual(), "ver", entrega):
        abort(404)
    return render_template("entrega.html", entrega=entrega)


@app.get("/entregas/<int:numero>/etiqueta")
def ver_etiqueta(numero):
    entrega = buscar(numero)
    if entrega is None:
        abort(404)
    return render_template("etiqueta.html", entrega=entrega)


@app.post("/entregas/<int:numero>/secar")
def marcar_seca(numero):
    entrega = buscar(numero)
    if entrega is None:
        abort(404)
    if not puede(persona_actual(), "secar", entrega):
        abort(403)
    cambiar_estado(numero, "seca")
    return redirect("/entregas", 303)


@app.get("/entregas/exportar")
def exportar():
    return render_template("exportar.html", entregas=todas())
```

### La API

La usan tres clases de cliente. Las balanzas cargan. `pagos`, en Python, lee `datos["gramos"]` y lo multiplica por el precio del gramo. Y una pantalla del galpón, en JavaScript, muestra `datos.cultivo` y `datos.gramos` con `textContent`. Los programas mandan su token en `Authorization`; la pantalla usa la cookie de quien entró.

| Operación | Recibe | Devuelve |
| --- | --- | --- |
| `GET /api/entregas/<número>` | El número, en la dirección | 200 y la entrega |
| `POST /api/entregas` | `cultivo`, `fecha` y `gramos`, en JSON. `gramos` es un entero de 1 a 5000 | 201 y la entrega guardada |

La entrega que sale por la API tiene **exactamente** `id`, `cultivo`, `fecha`, `gramos` y `estado`. Si algo falla, se contesta con el primero de estos que corresponda: 401 si no se sabe quién pide; 404 si no existe o no puede verla; 403 si su cuenta no puede hacer eso; 415 si el cuerpo no dice ser JSON; 400 si dice serlo y no se puede leer; 422 si un dato no cumple una regla.

`cuenta_del_token()` y `leer_entrega(cuenta)` ya cumplen ese orden. Esto es lo que se programó para cargar:

```python
@app.post("/api/entregas")
def api_cargar():
    cuenta = cuenta_del_token()
    datos = leer_entrega(cuenta)
    clave = request.headers.get("Idempotency-Key")
    try:
        numero = guardar(cuenta["id"], datos, clave)
    except sqlite3.IntegrityError:
        fila = conexion().execute(
            "SELECT id FROM entregas WHERE clave = ?", (clave,)
        ).fetchone()
        return jsonify(dict(buscar(fila["id"]))), 200
    return jsonify(dict(buscar(numero))), 201
```

En la tabla `entregas`, la columna es `clave TEXT UNIQUE`. `guardar` intenta el `INSERT` y, si la base lo rechaza por repetido, sale con `IntegrityError`. Sin `Idempotency-Key`, la clave es `None` y se guarda siempre.

El programa de cada balanza manda así. `pedir` devuelve el código y los datos, y corta a los 10 segundos con `TimeoutError`. `registro` es un archivo de la balanza que se le manda a quien la repara.

```python
def mandar(entrega):
    clave = entrega["cultivo"] + "-" + entrega["fecha"]
    for intento in range(3):
        try:
            return pedir("POST", "/api/entregas", entrega, clave)
        except TimeoutError:
            print("timeout", clave, "Authorization: Bearer " + TOKEN, file=registro)
```

### El 20 de octubre

Lo que pesó cada balanza, anotado a mano. Está bien:

| Hora | Balanza | De quién | Gramos |
| --- | --- | --- | --- |
| 08:10 | `balanza` | `ines` | 340 |
| 17:40 | `balanza` | `ines` | 215 |
| 18:05 | `balanza-2` | `ines` | 90 |

El registro de la primera balanza tiene un renglón de ese día. El token es inventado:

```text
08:10:12 timeout ines-2027-10-20 Authorization: Bearer 4vTqGm-inventado
```

El registro del servidor, completo para ese día. `cargada` quiere decir que guardó una fila nueva; `repetida`, que contestó con una que ya estaba:

```text
08:10:02 cargada  entrega=57 cuenta=balanza   clave=ines-2027-10-20
08:10:14 repetida entrega=57 cuenta=balanza   clave=ines-2027-10-20
17:40:31 repetida entrega=57 cuenta=balanza   clave=ines-2027-10-20
18:05:09 repetida entrega=57 cuenta=balanza-2 clave=ines-2027-10-20
```

## Qué tenés que hacer

1. **Las sesiones**<!-- con-niveles  (para profundizar)-->. Inés entra a las 08:00 en la tablet del galpón; un programa de la tablet guarda una copia de su token. Omar entra a las 09:00 en la tablet y a las 09:10 en su teléfono. Nadie más entra ese día.

   | | Momento |
   | --- | --- |
   | a | 08:30. Inés sale. Enseguida, la tablet pide `/entregas` |
   | b | 08:35. Alguien pide `/entregas` con la copia del token de Inés |
   | c | 09:30. Omar sale en la tablet. Enseguida, su teléfono pide `/entregas` |
   | d | 12:00. El teléfono de Omar pide `/entregas` |

   - Decí en cada momento si entra o si lo mandan a `/entrar`, **hoy** y **con tu arreglo**.
   - Escribí los cambios de `persona_actual` y de `salir`.
   - Escribí una prueba que hoy falle por lo del momento b y que con tu arreglo pase. Tenés `entrar(cuenta)`, que entra y devuelve el token, y `pedir(token, metodo, direccion)`, que manda ese token y devuelve el código. `pedir` no guarda cookies.
2. **Los permisos.** Escribí `puede` y las rutas que haya que cambiar, para que se cumpla la tabla de «Quién es quién». Después completá qué contesta cada pedido, **hoy** y **con tu versión**. Todas las cuentas de la lista ya entraron.

   | | Quién | Pedido |
   | --- | --- | --- |
   | a | Inés | `GET /entregas/41` |
   | b | Inés | `GET /entregas/42` |
   | c | Inés | `GET /entregas/42/etiqueta` |
   | d | Inés | `POST /entregas/41/secar` |
   | e | Inés | `POST /entregas/42/secar` |
   | f | Teo | `GET /entregas/41` |
   | g | Teo | `POST /entregas/41/secar` |
   | h | Lidia | `POST /entregas/42/secar` |
   | i | Alguien que no entró | `GET /entregas/41` |
   | j | Lidia | `GET /entregas/exportar` |
   | k | Inés | `GET /entregas`: qué entregas ve |
   | l | Lidia | `GET /entregas/99`, que no existe |

   Explicá la j: por qué contesta eso, y qué habría que decidir antes de cambiarlo.
3. **La API**<!-- con-niveles  (para profundizar)-->.
   - **a.** ¿Con qué código contesta cada uno, según el contrato?

     | | Pedido | Token | Cuerpo |
     | --- | --- | --- | --- |
     | 1 | `GET /api/entregas/41` | ninguno | |
     | 2 | `GET /api/entregas/41` | `balanza` | |
     | 3 | `GET /api/entregas/42` | `balanza-2` | |
     | 4 | `POST /api/entregas` | `pagos` | JSON, con `gramos` en −5 |
     | 5 | `POST /api/entregas` | `balanza` | Los datos bien, sin decir que es JSON |
     | 6 | `POST /api/entregas` | `balanza` | Dice ser JSON y está cortado a la mitad |
     | 7 | `POST /api/entregas` | `balanza` | JSON, con `gramos` en 0 |
     | 8 | `POST /api/entregas` | `balanza` | JSON, todo bien |
     | 9 | `POST /api/entregas` | ninguno | Dice ser JSON y está cortado a la mitad |

     ¿Qué cabecera tienen que llevar las respuestas 1 y 9?
   - **b.** ¿Qué sale hoy por la API que el contrato no dice? Escribí `publicar(entrega)` y dónde se usa.
   - **c.** Tres propuestas: sumar `"humedad": 12`; que `gramos` pase a llamarse `peso`; que `gramos` siga con ese nombre y traiga kilos, `0.34`. Con cada una, qué les pasa a la pantalla y a `pagos`, y cómo se enterarían.
4. **Los reintentos**<!-- con-niveles  (para profundizar)-->.
   - **a.** A las 08:10:12, ¿la balanza podía saber si la entrega se había guardado? ¿Qué renglón del servidor lo contesta después?
   - **b.** ¿Cuántas filas de ese día quedaron, y de cuántos gramos? ¿Qué recibió cada balanza a las 17:40 y a las 18:05? ¿Qué hay que volver a cargar?
   - **c.** Escribí qué cambia en `mandar`, en la tabla y en `api_cargar`. La balanza se puede apagar entre un intento y otro.
   - **d.** Con tu versión, ¿qué contesta el servidor y cuántas filas suma cada uno? Un reintento con la misma clave y los mismos datos; la misma clave de la misma cuenta con otros gramos; la segunda entrega de Inés en el día; `balanza-2` usando, por casualidad, una clave que ya usó `balanza`.
   - **e.** ¿Qué sobra en el registro de la balanza? ¿Qué hay que hacer con lo que ya quedó escrito?

## Qué entregás

Un solo texto con las cuatro partes<!-- con-niveles , o con la 2 si hacés la versión esencial-->. No hace falta copiar lo que no cambia. Un error de tipeo no importa si se entiende qué hace la línea.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae los cuatro momentos, las funciones corregidas, los doce pedidos antes y después, los códigos de la API y qué quedó de cada entrega.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna, y cada parte dice qué hace falta para que su objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Un pedido:** seguilo por el programa, `if` por `if`, hasta la respuesta.
   - **Un reintento:** anotá qué clave lleva y si la tabla la acepta.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno.<!-- con-niveles  En la versión esencial cuenta el segundo.--> Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá todas tus partes en un solo mensaje.<!-- con-niveles  En la esencial van sin lo que salteaste.-->
- **Por cada objetivo contesta** «logrado» o «todavía no»<!-- con-niveles  (o «no corresponde», si hiciste la esencial)-->, con un dato concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede confundir 403 con 404, saltearse una cuenta o dar por buena una clave que se repite. No le creas sin mirar:

- Pedile un pedido concreto: quién lo hace, qué contesta tu programa y en qué renglón se decide. Hacelo también cuando diga «logrado».
- Comprobá ese dato vos, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa exigencias, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

### En tu computadora, si querés

Es optativo. Los laboratorios de las clases 9 a 12 traen una aplicación parecida, con sesiones, permisos, API y reintentos. Podés probar ahí tus ideas. No hace falta para cumplir el desafío.

## Si te trabás

- **No sabés si un token entra después de salir.** Fijate qué quedó en la base, no en el navegador. Volvé a la [lectura 3 de la clase 9](../../clases/09-sesiones/lectura-3.md).
- **No sabés si va 403 o 404.** Preguntá primero si puede verla. Volvé a la [lectura 2 de la clase 10](../../clases/10-cada-pedido-pregunta/lectura-2.md).
- **Una cuenta puede de más.** Buscá qué contesta `puede` cuando ningún `if` coincide. Volvé a la [lectura 1](../../clases/10-cada-pedido-pregunta/lectura-1.md) y a la [lectura 3 de la clase 10](../../clases/10-cada-pedido-pregunta/lectura-3.md).
- **Un pedido a la API tiene dos problemas a la vez.** Vale el primero del orden del contrato. Volvé a la [lectura 2 de la clase 11](../../clases/11-una-api/lectura-2.md).
- **No sabés de qué es la clave.** Preguntate si dos entregas distintas podrían llevar la misma. Volvé a la [lectura 3 de la clase 12](../../clases/12-cuando-algo-falla/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que estás.

> **Fuente:** el caso, los programas y los registros son propios. Que salir tiene que valer en el servidor, de «Logout Button», en la [hoja de sesiones de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Negar por defecto, de la [hoja de autorización de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html). Los códigos 401, 403, 404, 415 y 422, del §15.5 de [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html). La clave por operación, de «[Idempotency-Key](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Idempotency-Key)», en MDN. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2. Todo en inglés y solo como enlace.
