---
original: 254ca2208773
---
# Solution: two defences against another page’s request

Everything below is real and comes from the log of this lab’s automatic test, on 23 December 2026, on Ubuntu 24.04 with Python 3.12.3 and Flask 3.1.3. That test runs the programs on this page again and compares their outputs. The browser part was done by a program that drives Chrome 158 and Firefox 161, with no window, and presses the same buttons as you. It wasn’t tried on Safari, Windows or Mac.

Your programs don’t have to be the same as these. What matters is which request changes something and which doesn’t.

## 1. What the browser sends

A `Lax` cookie travels from another site if both of these hold: the request changes the page shown in the tab, and it uses a method that shouldn’t change anything, such as `GET`.

What was seen:

| Cookie | Page | Button | Cookie in Chrome 158 | Cookie in Firefox 161 | `Sec-Fetch-Site` | Did it change? |
| --- | --- | --- | --- | --- | --- | --- |
| `Lax` | `localhost:8019` | 1. form | no | no | `cross-site` | No |
| `Lax` | `localhost:8019` | 2. link | yes | yes | `cross-site` | **Yes**, the notices |
| without the attribute, just set | `localhost:8019` | 1. form | yes | yes | `cross-site` | **Yes** |
| without the attribute, 125 seconds old | `localhost:8019` | 1. form | **no** | **yes** | `cross-site` | In Chrome, no. In Firefox, **yes** |

This is how the first two look in `servir.py`, with Chrome:

```text
23:15:58 POST /correo | cookie: no | Sec-Fetch-Site: cross-site | Origin: http://localhost:8019 | contestó 303
23:15:59 GET /avisos | cookie: sí | Sec-Fetch-Site: cross-site | Origin: falta | contestó 303
```

The first one also answers 303, and it changed nothing: without a cookie, the shop sends you to sign in. **The code isn’t enough to know what happened: you have to look at the database or the page.** Besides, in the tab you end up seeing “Mi cuenta”, as if you had signed in. That’s because the redirect is a `GET` that changes the page, and there `Lax` does let the cookie travel.

The last two rows are the same cookie, in the same application. It matches what MDN says: Chrome treats the cookie without the attribute as `Lax`, with the two-minute exception. Firefox 161 sent it both times. Without the browser and its version, your table would seem to contradict someone else’s, and both would be right.

**It proves** what those versions did with these requests. **It doesn’t prove** what another browser does or what the next version will do.

## 2. The same site and another origin

With `SameSite=Lax`, in both browsers:

| Page | Button | Cookie | `Sec-Fetch-Site` | Did it change? |
| --- | --- | --- | --- | --- |
| `127.0.0.1:8019` | 1. form | yes | `same-site` | **Yes** |
| `127.0.0.1:8019` | 3. fetch | yes | `same-site` | **Yes**, and the page says “No pude leer la respuesta.” (I couldn’t read the response) |

Both addresses have the same scheme, `http`, and the same name, `127.0.0.1`: they’re the same site. The port is different, and the origin counts it: they’re two origins. `SameSite` compares sites, so here it limits nothing, not even with `Strict`.

The `fetch` line contradicts whoever says the browser blocks the request. The request arrived, with the cookie, and the email changed. What the browser prevented was the script **reading** the response. CORS decides that and nothing else: that’s why adding or removing it doesn’t fix this flaw.

Perhaps you tried the third button from `localhost`. There the cookie didn’t travel in either browser, with the attribute or without it. With `Lax`, that’s because `fetch` doesn’t change the tab’s page. In Firefox, without the attribute, that rule doesn’t apply: what fits is another protection, which keeps the cookies used by another site’s page separate for each site. Don’t count on it: the form did carry the cookie.

**It proves** that `SameSite` keeps out one of the other pages and not the other. **It doesn’t prove** that on a real site someone can publish on another subdomain: that depends on each organization.

## 3. No GET changes data

The first test fails, because the `GET` changes the notices. The second fails too: the route doesn’t accept `POST` yet.

```python
    def test_un_get_no_cambia_los_avisos(self):
        self.ana.pedir("GET", "/avisos?recibir=no")
        self.assertEqual(self.taller.guardado("ana", "avisos"), "si")

    def test_control_ana_cambia_sus_avisos(self):
        self.ana.pedir("POST", "/avisos", recibir="no", **self.ana.ocultos("/avisos"))
        self.assertEqual(self.taller.guardado("ana", "avisos"), "no")
```

It’s better to test with the cookie in place because the server can’t count on it being absent: that depends on the browser, its version and the page the request comes from. It’s the worst case.

In `cuenta.py` two lines change:

```python
@rutas.post("/avisos")
def avisos():
    cuenta = pedir_cuenta()
    recibir = request.form.get("recibir")
```

And in `cuenta.html`, the link becomes this:

```html
<form method="post" action="{{ url_for('cuenta.avisos') }}">
  <button name="recibir" value="{{ otro }}">Cambiar a «{{ otro }}»</button>
</form>
```

The other routes with `GET` are `/`, `/cuenta` and `/ingresar`, and they only show pages. On every request the application updates the time the session was last used. That’s its own data, not something the person asked to change.

**It proves** that this `GET` no longer changes the notices. **It doesn’t prove** anything about the `POST`, which another page can still send.

## 4. Where the request came from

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

Both columns are the same because there’s no token yet: the hidden fields are empty.

The test. `FORMULARIOS` goes in the class because part 5 uses it again:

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

Ana’s hidden fields mean that, later on, those requests carry the correct token. If they answer 403, the origin check did it and nobody else. Without that, the token would cover up a flaw in this part.

Before the fix all eight cases fail. With MDN’s rule two are left:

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

MDN’s example trusts the whole site. `127.0.0.1:8019` is on the same site, so its header says `same-site` and it gets in. Accepting it makes sense if all the pages on the site are yours and you trust them. Here, it doesn’t.

The shop’s rule:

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

`Origin` is compared whole. With `startswith`, `http://127.0.0.1:8018.example.org` would get through. On a server behind another one, `host_url` may not be the address the person sees: there it’s better to write your own origin in the configuration.

In the browser, with the cookie without `SameSite` and just set, so that it always travels:

| Page | `Sec-Fetch-Site` | With MDN’s rule | With the shop’s rule |
| --- | --- | --- | --- |
| `localhost:8019` | `cross-site` | 403 | 403 |
| `127.0.0.1:8019` | `same-site` | **303, it changed** | 403 |
| the shop | `same-origin` | 303, it changed | 303, it changed |

It was the same in Chrome 158 and Firefox 161. In the rows for the other pages the cookie arrived, so the 403 comes from this defence and not from `SameSite`.

**It proves** that this check, alone and with no token, rejects both pages. **It doesn’t prove** what happens with a browser that doesn’t send `Sec-Fetch-Site`: that is tested by the hand-written headers in `quien_pasa.py`.

## 5. One token per session

OWASP asks, among other things, for the token to be secret, impossible to predict and unique to each session. And for the server to compare it with that of the session making the request, not just check that it exists.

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

If you don’t check that the old fields bring something, and you forget the field in the template, all three cases send the same thing: nothing. All three would give 403 and the test would look complete. That’s why, before the fix, it stops at that line.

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

`bool(guardado)` answers the question about the old session. Empty against empty is equal, and without that the sessions opened before the change would be left with no defence. The cost is that this session can’t do anything, not even sign out with the button: you have to delete the cookie or wait for it to expire. In an application with people signed in, it would be best to end every session when publishing the change.

The field goes in the three forms of someone who has signed in: the email, the notices and “Salir”. The sign-in one doesn’t carry it.

`despues.txt`:

```text
......
----------------------------------------------------------------------
Ran 6 tests

OK
```

`quien_pasa.py`, with both defences:

```text
de dónde sale                       sin token   con el token de Ana
la página del taller                no, 403     cambió
127.0.0.1:8019                      no, 403     no, 403
localhost:8019                      no, 403     no, 403
taller, sin Sec-Fetch-Site          no, 403     cambió
127.0.0.1:8019, sin Sec-Fetch-Site  no, 403     no, 403
sin ninguna de las dos cabeceras    no, 403     no, 403
```

The cost of a per-session token: a tab left open from before signing out and in again has the old token, and its form gives 403. Reloading the page fixes it.

## 6. What each one stops, and what neither stops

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

The flaw shows only in the second column. In the first, everything gives 403 and it looks as if the origin check works. The one answering there is the token.

The console shows 43: that code read the whole token. And a request of its own goes out with `Sec-Fetch-Site: same-origin`, because it comes from the shop’s page. Somebody else’s script that gets in through an XSS flaw is in that same place: it has the token, it has the origin, and the browser adds the cookie, even if it’s `HttpOnly`. Both defences tell which page the request came from. If the script is already in the page, there’s no difference to see. That is fixed where the XSS flaw is.

The last part of the checker:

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

**It proves** that those rules are in the application and that your tests look after them one by one. **It doesn’t prove** that there’s no other way to change data in a route that doesn’t exist yet: each new form needs its field, and your list of tests, its line.

## 7. The tool library

| | Does Nora’s cookie travel? | `origen_ok` | `token_ok` | The booking |
| --- | --- | --- | --- | --- |
| A | No: it’s another site, and `Strict` doesn’t send it even when following a link | Passes, being a `GET` | Passes, being a `GET` | Doesn’t change: with no session there’s no owner |
| B | Yes: the forum is on the same site | Passes, being a `GET` | Passes, being a `GET` | **It’s cancelled** |
| C | Yes | Passes: it says `same-site`, which isn’t `cross-site` | 403 | Doesn’t change |
| D | Yes | Passes, as in C | Passes: that token exists in the table | **It’s extended** |
| E | Yes | Passes, being a `GET` | Passes, being a `GET` | Doesn’t change. The request arrives, and the browser doesn’t let the script read the response: it doesn’t get the token |
| F | Yes | Passes: `same-origin` | Passes | It’s extended, as Nora wanted |

**The changes.**

1. Cancelling becomes a `POST` with its token. It corrects B: a link sends a `GET`, and that route no longer accepts it. The other two rules then look after it.
2. `origen_ok` accepts only `same-origin`. It corrects D, and C is now rejected before reaching the token.
3. `token_ok` compares with the token of the session making the request, not with any in the table. It also corrects D.

Changes 2 and 3 both correct row D, and both are needed: each one holds if the other fails.

**The flaw that doesn’t show.** `startswith` accepts `https://prestamos.example.org.otra.example.net`, which belongs to somebody else. It matters only if `Sec-Fetch-Site` is missing, as in an old browser. It’s tested with a `POST` without that header, with that `Origin` and with a correct token, so that the rejection doesn’t come from the token. It’s also valid to point out that it accepts `Sec-Fetch-Site: none`, or a value it doesn’t know: that’s tested by sending it.

**Verdict.** It’s true that with no token it gave 403. It doesn’t follow that both checks work: the origin one let that request through, and the token answered. It should have been sent from the forum with the correct token. Nor is it true that `Strict` stops any other page: it stops those on another site, and the forum is on the same one.

**You can’t know** whether there are other routes with `GET` that change data, whether `prestamos.example.org` has an XSS flaw, or whether someone uses a browser that doesn’t know `SameSite` or `Sec-Fetch-Site`.
