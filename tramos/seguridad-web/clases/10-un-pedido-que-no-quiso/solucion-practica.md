# Solución: dos defensas contra un pedido ajeno

@@INTRO@@

Tus programas no tienen que ser iguales a estos. Importa qué pedido cambia algo y cuál no.

## 1. Qué manda el navegador

Una cookie `Lax` viaja desde otro sitio si se cumplen las dos: el pedido cambia la página que se ve en la pestaña, y usa un método que no debería cambiar nada, como `GET`.

@@NAVEGADOR1@@

## 2. El mismo sitio y otro origen

@@NAVEGADOR2@@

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

@@S:sin-defensas@@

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

@@S:rojo-mdn@@

`regla-mdn.txt`:

@@S:regla-mdn@@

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

@@S:solo-origen@@

`Origin` se compara entero. Con `startswith`, `http://127.0.0.1:8018.example.org` pasaría. En un servidor detrás de otro, `host_url` puede no ser la dirección que ve la persona: ahí conviene escribir el origen propio en la configuración.

@@NAVEGADOR4@@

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

@@S:despues@@

`quien_pasa.py`, con las dos defensas:

@@S:las-dos@@

El costo del token por sesión: una pestaña que quedó abierta desde antes de salir y volver a entrar tiene el token viejo, y su formulario da 403. Se arregla recargando la página.

## 6. Qué frena cada una, y qué no frena ninguna

`regla-mdn-con-token.txt`:

@@S:regla-mdn-con-token@@

La falla se nota solo en la segunda columna. En la primera, todo da 403 y parece que la comprobación del origen anda. Quien contesta ahí es el token.

La consola muestra @@LARGO@@: ese código leyó el token entero. Y un pedido suyo sale con `Sec-Fetch-Site: same-origin`, porque sale de la página del taller. Un script ajeno que entra por una falla de XSS está en ese mismo lugar: tiene el token, tiene el origen y el navegador agrega la cookie, aunque sea `HttpOnly`. Las dos defensas distinguen de qué página salió el pedido. Si el script ya está en la página, no hay diferencia que ver. Eso se arregla donde está la falla de XSS.

La última parte del verificador:

@@S:verificador@@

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
