# Solución: dos defensas contra un pedido ajeno

Todo lo que sigue es real y sale del registro de la prueba automática de este laboratorio, el 23 de diciembre de 2026, en Ubuntu 24.04 con Python 3.12.3 y Flask 3.1.3. Esa prueba vuelve a correr los programas de esta página y compara sus salidas. Lo del navegador lo hizo un programa que maneja Chrome 158 y Firefox 161, sin ventana, y aprieta los mismos botones que vos. No se probó en Safari, en Windows ni en Mac.

Tus programas no tienen que ser iguales a estos. Importa qué pedido cambia algo y cuál no.

## 1. Qué manda el navegador

Una cookie `Lax` viaja desde otro sitio si se cumplen las dos: el pedido cambia la página que se ve en la pestaña, y usa un método que no debería cambiar nada, como `GET`.

Lo que se vio:

| Cookie | Página | Botón | Cookie en Chrome 158 | Cookie en Firefox 161 | `Sec-Fetch-Site` | ¿Cambió? |
| --- | --- | --- | --- | --- | --- | --- |
| `Lax` | `localhost:8019` | 1. formulario | no | no | `cross-site` | No |
| `Lax` | `localhost:8019` | 2. enlace | sí | sí | `cross-site` | **Sí**, los avisos |
| sin el atributo, recién creada | `localhost:8019` | 1. formulario | sí | sí | `cross-site` | **Sí** |
| sin el atributo, con 125 segundos | `localhost:8019` | 1. formulario | **no** | **sí** | `cross-site` | En Chrome, no. En Firefox, **sí** |

Así se ven los dos primeros en `servir.py`, con Chrome:

```text
23:15:58 POST /correo | cookie: no | Sec-Fetch-Site: cross-site | Origin: http://localhost:8019 | contestó 303
23:15:59 GET /avisos | cookie: sí | Sec-Fetch-Site: cross-site | Origin: falta | contestó 303
```

El primero también contesta 303, y no cambió nada: sin cookie, el taller manda a ingresar. **El código no alcanza para saber qué pasó: hay que mirar la base o la página.** Además, en la pestaña terminás viendo «Mi cuenta», como si hubieras entrado. Es que la redirección es un `GET` que cambia la página, y ahí `Lax` sí deja viajar la cookie.

Las dos últimas filas son la misma cookie, en la misma aplicación. Coincide con lo que dice MDN: Chrome trata la cookie sin atributo como `Lax`, con la excepción de los dos minutos. Firefox 161 la mandó las dos veces. Sin el navegador y la versión, tu tabla parecería contradecir a la de otra persona, y las dos estarían bien.

**Demuestra** qué hicieron esas versiones con estos pedidos. **No demuestra** qué hace otro navegador ni qué va a hacer la versión que viene.

## 2. El mismo sitio y otro origen

Con `SameSite=Lax`, en los dos navegadores:

| Página | Botón | Cookie | `Sec-Fetch-Site` | ¿Cambió? |
| --- | --- | --- | --- | --- |
| `127.0.0.1:8019` | 1. formulario | sí | `same-site` | **Sí** |
| `127.0.0.1:8019` | 3. fetch | sí | `same-site` | **Sí**, y la página dice «No pude leer la respuesta.» |

Las dos direcciones tienen el mismo esquema, `http`, y el mismo nombre, `127.0.0.1`: son el mismo sitio. El puerto es distinto, y el origen lo cuenta: son dos orígenes. `SameSite` compara sitios, así que acá no limita nada, ni siquiera con `Strict`.

El renglón del `fetch` contradice a quien dice que el navegador bloquea el pedido. El pedido llegó, con la cookie, y el correo cambió. Lo que el navegador impidió fue que el script **leyera** la respuesta. CORS decide eso y nada más: por eso ponerlo o sacarlo no arregla esta falla.

Quizás probaste el tercer botón desde `localhost`. Ahí la cookie no viajó en ninguno de los dos, con el atributo ni sin él. Con `Lax` se explica porque `fetch` no cambia la página de la pestaña. En Firefox, sin el atributo, esa regla no corre: lo que encaja es otra protección, que separa por sitio las cookies que usa una página ajena. No cuentes con ella: el formulario sí la llevó.

**Demuestra** que `SameSite` deja afuera a una página ajena y no a la otra. **No demuestra** que en un sitio real alguien pueda publicar en otro subdominio: eso depende de cada organización.

## 3. Ningún GET cambia datos

Falla la primera prueba, porque el `GET` cambia los avisos. La segunda también falla: la ruta todavía no acepta `POST`.

```python
    def test_un_get_no_cambia_los_avisos(self):
        self.ana.pedir("GET", "/avisos?recibir=no")
        self.assertEqual(self.taller.guardado("ana", "avisos"), "si")

    def test_control_ana_cambia_sus_avisos(self):
        self.ana.pedir("POST", "/avisos", recibir="no", **self.ana.ocultos("/avisos"))
        self.assertEqual(self.taller.guardado("ana", "avisos"), "no")
```

Conviene probar con la cookie puesta porque el servidor no puede contar con que falte: depende del navegador, de su versión y de la página de origen. Es el peor caso.

En `cuenta.py` cambian dos renglones:

```python
@rutas.post("/avisos")
def avisos():
    cuenta = pedir_cuenta()
    recibir = request.form.get("recibir")
```

Y en `cuenta.html`, el enlace pasa a ser esto:

```html
<form method="post" action="{{ url_for('cuenta.avisos') }}">
  <button name="recibir" value="{{ otro }}">Cambiar a «{{ otro }}»</button>
</form>
```

Las otras rutas con `GET` son `/`, `/cuenta` e `/ingresar`, y solo muestran páginas. En cada pedido la aplicación actualiza la hora de uso de la sesión. Es un dato suyo, no algo que la persona pidió cambiar.

**Demuestra** que ese `GET` ya no cambia los avisos. **No demuestra** nada sobre el `POST`, que otra página todavía puede mandar.

## 4. De dónde salió el pedido

`sin-defensas.txt`:

```text
de dónde sale                       sin token   con el token de Ana
la página del taller                cambió      cambió
127.0.0.1:8019                      cambió      cambió
localhost:8019                      cambió      cambió
taller, sin Sec-Fetch-Site          cambió      cambió
127.0.0.1:8019, sin Sec-Fetch-Site  cambió      cambió
sin ninguna de las dos cabeceras    cambió      cambió
```

Las dos columnas son iguales porque todavía no hay token: los campos ocultos están vacíos.

La prueba. `FORMULARIOS` queda en la clase porque la parte 5 lo vuelve a usar:

```python
    FORMULARIOS = {"/correo": {"correo": "nuevo@example.org"}, "/avisos": {"recibir": "no"}}

    def sin_cambios(self):
        self.assertEqual(self.taller.guardado("ana", "correo"), "ana@example.com")
        self.assertEqual(self.taller.guardado("ana", "avisos"), "si")

    def test_otra_pagina_no_cambia_nada(self):
        ajenas = {
            "mismo sitio": MISMO_SITIO,
            "otro sitio": OTRO_SITIO,
            "solo Origin, ajeno": {"Origin": MISMO_SITIO["Origin"]},
            "ninguna cabecera": {},
        }
        for accion, datos in self.FORMULARIOS.items():
            ocultos = self.ana.ocultos(accion)
            for nombre, desde in ajenas.items():
                with self.subTest(accion, desde=nombre):
                    respuesta = self.ana.pedir("POST", accion, desde, **datos, **ocultos)
                    self.assertEqual(respuesta.status_code, 403)
        self.sin_cambios()

    def test_control_sin_sec_fetch_site_alcanza_con_el_origin_del_taller(self):
        desde = {"Origin": PROPIA["Origin"]}
        self.ana.pedir("POST", "/correo", desde, correo="nuevo@example.org", **self.ana.ocultos("/correo"))
        self.assertEqual(self.taller.guardado("ana", "correo"), "nuevo@example.org")
```

Los campos ocultos de Ana hacen que, más adelante, esos pedidos lleven el token correcto. Si contestan 403, lo hizo la comprobación del origen y nadie más. Sin eso, el token taparía una falla de esta parte.

Antes del arreglo fallan los ocho casos. Con la regla de MDN quedan dos:

```text
FAIL: test_otra_pagina_no_cambia_nada (test_origen.Origen.test_otra_pagina_no_cambia_nada) [/correo] (desde='mismo sitio')
AssertionError: 303 != 403
FAIL: test_otra_pagina_no_cambia_nada (test_origen.Origen.test_otra_pagina_no_cambia_nada) [/avisos] (desde='mismo sitio')
AssertionError: 303 != 403
FAIL: test_otra_pagina_no_cambia_nada (test_origen.Origen.test_otra_pagina_no_cambia_nada)
AssertionError: 'nuevo@example.org' != 'ana@example.com'
Ran 5 tests
FAILED (failures=3)
```

`regla-mdn.txt`:

```text
de dónde sale                       sin token   con el token de Ana
la página del taller                cambió      cambió
127.0.0.1:8019                      cambió      cambió
localhost:8019                      no, 403     no, 403
taller, sin Sec-Fetch-Site          cambió      cambió
127.0.0.1:8019, sin Sec-Fetch-Site  no, 403     no, 403
sin ninguna de las dos cabeceras    no, 403     no, 403
```

El ejemplo de MDN confía en todo el sitio. `127.0.0.1:8019` es del mismo sitio, así que su cabecera dice `same-site` y entra. Aceptarlo tiene sentido si todas las páginas del sitio son tuyas y confiás en ellas. Acá, no.

La regla del taller:

```python
def origen_propio():
    """¿Este pedido salió de una página del taller?"""
    sitio = request.headers.get("Sec-Fetch-Site")
    if sitio is not None:
        return sitio == "same-origin"
    return request.headers.get("Origin") == request.host_url.rstrip("/")
```

`solo-origen.txt`:

```text
de dónde sale                       sin token   con el token de Ana
la página del taller                cambió      cambió
127.0.0.1:8019                      no, 403     no, 403
localhost:8019                      no, 403     no, 403
taller, sin Sec-Fetch-Site          cambió      cambió
127.0.0.1:8019, sin Sec-Fetch-Site  no, 403     no, 403
sin ninguna de las dos cabeceras    no, 403     no, 403
```

`Origin` se compara entero. Con `startswith`, `http://127.0.0.1:8018.example.org` pasaría. En un servidor detrás de otro, `host_url` puede no ser la dirección que ve la persona: ahí conviene escribir el origen propio en la configuración.

En el navegador, con la cookie sin `SameSite` y recién creada, para que viaje siempre:

| Página | `Sec-Fetch-Site` | Con la regla de MDN | Con la regla del taller |
| --- | --- | --- | --- |
| `localhost:8019` | `cross-site` | 403 | 403 |
| `127.0.0.1:8019` | `same-site` | **303, cambió** | 403 |
| el taller | `same-origin` | 303, cambió | 303, cambió |

Fue igual en Chrome 158 y en Firefox 161. En las filas ajenas la cookie llegó, así que el 403 es de esta defensa y no de `SameSite`.

**Demuestra** que esta comprobación, sola y sin token, rechaza a las dos páginas. **No demuestra** qué pasa con un navegador que no manda `Sec-Fetch-Site`: eso lo prueban las cabeceras escritas a mano de `quien_pasa.py`.

## 5. Un token por sesión

OWASP pide, entre otras cosas, que el token sea secreto, que no se pueda predecir y que sea único para cada sesión. Y que el servidor lo compare con el de la sesión que hace el pedido, no solo que exista.

```python
    def test_el_token_es_el_de_esta_sesion(self):
        viejos = {accion: self.ana.ocultos(accion) for accion in self.FORMULARIOS}
        self.ana.pedir("POST", "/salir", **self.ana.ocultos("/salir"))
        self.ana.ingresar("ana")
        bruno = self.taller.navegador("bruno")
        for accion, datos in self.FORMULARIOS.items():
            self.assertTrue(any(viejos[accion].values()), "el formulario no trae ningún token")
            casos = {"ausente": {}, "viejo": viejos[accion], "de otra sesión": bruno.ocultos(accion)}
            for nombre, ocultos in casos.items():
                with self.subTest(accion, token=nombre):
                    respuesta = self.ana.pedir("POST", accion, **datos, **ocultos)
                    self.assertEqual(respuesta.status_code, 403)
        self.sin_cambios()
```

Si no mirás que los campos viejos traigan algo, y te olvidás el campo en la plantilla, los tres casos mandan lo mismo: nada. Los tres darían 403 y la prueba parecería completa. Por eso, antes del arreglo, corta en esa línea.

```python
def token_nuevo():
    """El token de una sesión que empieza. Queda guardado en su fila de la tabla sesiones."""
    return secrets.token_urlsafe(32)


def token_correcto():
    """¿El formulario trajo el token de esta sesión? g.sesion es la fila de la sesión."""
    guardado = g.sesion["token"]
    trajo = request.form.get("token", "")
    return bool(guardado) and hmac.compare_digest(trajo.encode(), guardado.encode())
```

`bool(guardado)` contesta la pregunta de la sesión vieja. Vacío contra vacío da igual, y sin eso las sesiones abiertas antes del cambio quedarían sin defensa. El costo es que esa sesión no puede hacer nada, ni siquiera salir con el botón: hay que borrar la cookie o esperar a que venza. En una aplicación con gente adentro, al publicar el cambio convendría terminar todas las sesiones.

El campo va en los tres formularios de quien ya entró: el correo, los avisos y «Salir». El de ingresar no lo lleva.

`despues.txt`:

```text
......
----------------------------------------------------------------------
Ran 6 tests

OK
```

`quien_pasa.py`, con las dos defensas:

```text
de dónde sale                       sin token   con el token de Ana
la página del taller                no, 403     cambió
127.0.0.1:8019                      no, 403     no, 403
localhost:8019                      no, 403     no, 403
taller, sin Sec-Fetch-Site          no, 403     cambió
127.0.0.1:8019, sin Sec-Fetch-Site  no, 403     no, 403
sin ninguna de las dos cabeceras    no, 403     no, 403
```

El costo del token por sesión: una pestaña que quedó abierta desde antes de salir y volver a entrar tiene el token viejo, y su formulario da 403. Se arregla recargando la página.

## 6. Qué frena cada una, y qué no frena ninguna

`regla-mdn-con-token.txt`:

```text
de dónde sale                       sin token   con el token de Ana
la página del taller                no, 403     cambió
127.0.0.1:8019                      no, 403     cambió
localhost:8019                      no, 403     no, 403
taller, sin Sec-Fetch-Site          no, 403     cambió
127.0.0.1:8019, sin Sec-Fetch-Site  no, 403     no, 403
sin ninguna de las dos cabeceras    no, 403     no, 403
```

La falla se nota solo en la segunda columna. En la primera, todo da 403 y parece que la comprobación del origen anda. Quien contesta ahí es el token.

La consola muestra 43: ese código leyó el token entero. Y un pedido suyo sale con `Sec-Fetch-Site: same-origin`, porque sale de la página del taller. Un script ajeno que entra por una falla de XSS está en ese mismo lugar: tiene el token, tiene el origen y el navegador agrega la cookie, aunque sea `HttpOnly`. Las dos defensas distinguen de qué página salió el pedido. Si el script ya está en la página, no hay diferencia que ver. Eso se arregla donde está la falla de XSS.

La última parte del verificador:

```text
== Tus pruebas
bien  con tu aplicación pasan las 6
bien  si la aplicación cambia los avisos con un GET, falla al menos una
bien  si la aplicación acepta pedidos del mismo sitio y otro origen, falla al menos una
bien  si la aplicación acepta pedidos de otro sitio, falla al menos una
bien  si la aplicación acepta un Origin ajeno cuando falta Sec-Fetch-Site, falla al menos una
bien  si la aplicación acepta un pedido sin ninguna de las dos cabeceras, falla al menos una
bien  si la aplicación acepta el correo sin token, falla al menos una
bien  si la aplicación acepta un token de otra sesión de la misma cuenta, falla al menos una
bien  si la aplicación acepta el token de otra cuenta, falla al menos una
bien  si la aplicación no revisa el formulario de los avisos, falla al menos una
bien  si la aplicación rechaza su propio formulario cuando falta Sec-Fetch-Site, falla al menos una
bien  si la aplicación rechaza su propio formulario de los avisos, falla al menos una
Todo bien.
```

**Demuestra** que esas reglas están en la aplicación y que tus pruebas las cuidan una por una. **No demuestra** que no haya otra manera de cambiar datos en una ruta que todavía no existe: cada formulario nuevo necesita su campo, y tu lista de pruebas, su renglón.

## 7. La biblioteca de herramientas

| | ¿Viaja la cookie de Nora? | `origen_ok` | `token_ok` | La reserva |
| --- | --- | --- | --- | --- |
| A | No: es otro sitio, y `Strict` no la manda ni al seguir un enlace | Pasa, por ser `GET` | Pasa, por ser `GET` | No cambia: sin sesión no hay dueña |
| B | Sí: el foro es del mismo sitio | Pasa, por ser `GET` | Pasa, por ser `GET` | **Se cancela** |
| C | Sí | Pasa: dice `same-site`, que no es `cross-site` | 403 | No cambia |
| D | Sí | Pasa, igual que en C | Pasa: ese token existe en la tabla | **Se extiende** |
| E | Sí | Pasa, por ser `GET` | Pasa, por ser `GET` | No cambia. El pedido llega, y el navegador no le deja leer la respuesta al script: no consigue el token |
| F | Sí | Pasa: `same-origin` | Pasa | Se extiende, como quería |

**Los cambios.**

1. Cancelar pasa a ser un `POST` con su token. Corrige B: un enlace manda un `GET`, y esa ruta ya no lo acepta. Queda cuidado por las otras dos reglas.
2. `origen_ok` acepta solo `same-origin`. Corrige D, y C pasa a rechazarse antes de llegar al token.
3. `token_ok` compara con el token de la sesión que hace el pedido, no con cualquiera de la tabla. También corrige D.

Los cambios 2 y 3 corrigen los dos la fila D, y hacen falta los dos: cada uno sostiene si el otro falla.

**La falla que no se ve.** `startswith` acepta `https://prestamos.example.org.otra.example.net`, que es de otra persona. Solo importa si falta `Sec-Fetch-Site`, como en un navegador viejo. Se prueba con un `POST` sin esa cabecera, con ese `Origin` y con un token correcto, para que el rechazo no venga del token. También vale señalar que acepta `Sec-Fetch-Site: none`, o un valor que no conoce: se prueba mandándolo.

**Dictamen.** Es cierto que sin token dio 403. No se sigue que las dos comprobaciones funcionen: la del origen dejó pasar ese pedido, y contestó el token. Hacía falta mandarlo desde el foro con el token correcto. Tampoco es cierto que `Strict` frene a cualquier otra página: frena a las de otro sitio, y el foro es del mismo.

**No podés saber** si hay otras rutas con `GET` que cambien datos, si `prestamos.example.org` tiene una falla de XSS, ni si alguien usa un navegador que no conoce `SameSite` o `Sec-Fetch-Site`.
