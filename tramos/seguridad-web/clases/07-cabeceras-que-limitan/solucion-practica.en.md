---
original: 877decd84706
---
# Solution: a policy for the workshop

The outputs are from 23 December 2026. They came from these same programs in the repository’s CI, the tests that run by themselves with each change, with Ubuntu 24.04, Python 3.12.3 and Flask 3.1.3. Each stage was also opened there in Chrome 158 and Firefox 161, without a window: a program read the title, the texts, the button and the frame. The console messages are from Chrome; we did not read Firefox’s. We did not try Windows, Mac or Safari.

Your programs do not have to be the same as these. Compare what they do and what they test.

## 1. What limits the workshop today

1. Because it would also put it on the `<script>` tags that arrived in a comment. The nonce is there to single out your own: if they all carry it, it singles out nothing.
2. That an approved script may load others without each one carrying its nonce. The workshop’s load none, so it is not needed. Adding it is not wrong.
3. That each response declares its `Content-Type` correctly.

The two requests that were missing, in `recorrer.py`:

```python
    yield "una dirección que no existe", ana.get("/no-existe")
    taller.romper()
    yield "una falla del servidor", ana.get("/reparaciones/1")
```

`antes.txt` (the columns are the status code, the four headers and the request; `sí` means yes):

```text
código CSP      aviso    nosniff  referrer pedido
200    -        -        -        -        ingresar, sin cuenta
200    -        -        sí       -        la lista
200    -        -        sí       -        una reparación
400    -        -        sí       -        un comentario vacío
200    -        -        -        -        un archivo
404    -        -        -        -        una dirección que no existe
500    -        -        sí       -        una falla del servidor
```

`nosniff` goes out with the list, the repair, the rejected comment and also the failure: all four are routes in the group in `reparaciones.py`, and `rutas.after_request` counts for that group. It does not go out when signing in, which is in another group, or with the file, or with the address that does not exist.

In the browser, the title ends in “A B”: the first comment’s `<script>` and the second one’s `onerror` both ran. The list shows “Hola” and “El taller se mudó”, in bold. The second comment leaves, at most, the space of a broken image. The frame at `http://127.0.0.1:8019` shows Ana’s repair, with her account.

**It proves** that a comment runs code on that repair’s page. **It does not prove** that it happened before, or that the other pages are fine.

## 2. The policy, in report-only

`taller/cabeceras.py`:

```python
"""Las cabeceras que salen con cada respuesta. create_app llama a instalar() una sola vez."""
import secrets

from flask import g

POLITICA = "script-src 'nonce-{}'; object-src 'none'; base-uri 'none'"


def nonce():
    """Un valor al azar por respuesta, el mismo para la cabecera y para la página."""
    if "nonce" not in g:
        g.nonce = secrets.token_urlsafe(16)
    return g.nonce


def agregar(respuesta):
    respuesta.headers["Content-Security-Policy-Report-Only"] = POLITICA.format(nonce())
    return respuesta


def instalar(app):
    app.after_request(agregar)
    app.jinja_env.globals["nonce"] = nonce
```

| Page | Which script it is | Our own? | Will it give a warning? |
| --- | --- | --- | --- |
| Repair | The file `reparacion.js` | Yes | Yes: it comes from the workshop, and carries no nonce |
| Repair | The block that writes the step | Yes | Yes |
| Repair | The button’s `onclick` | Yes | Yes |
| Repair | The first comment’s `<script>` | No | Yes |
| Repair | The second one’s `onerror` | No | Yes |
| New | The file `costo.js` | Yes | Yes |

The third comment gives no warning: it has no code.

In Chrome 158, the warning about the file said this. We replaced the nonce’s value with `…`:

> Loading the script 'http://127.0.0.1:8018/static/reparacion.js' violates the following Content Security Policy directive: "script-src 'nonce-…'". Note that 'script-src-elem' was not explicitly set, so 'script-src' is used as a fallback. The policy is report-only, so the violation has been logged but no further action has been taken.

It names the file, says it does not meet `script-src` and makes clear that it was only logged. The ones about a `<script>` written in the page start with “Executing inline script”, and the ones about an attribute, with “Executing inline event handler”. The one about the `onerror` came out twice: on the repair there were six lines for five scripts.

The title still ends in “A B”. Report-only mode does not block.

`recorrer.py` shows `sí` in the `aviso` column for all seven requests, because `app.after_request` counts for the whole application. `nosniff` is as it was.

## 3. Adapt your own and enforce

In `reparacion.html`, the button loses its `onclick` and the two tags gain the nonce:

```html
<button type="button" id="alternar">Mostrar u ocultar</button>
```

```html
<script nonce="{{ nonce() }}" src="{{ url_for('static', filename='reparacion.js') }}"></script>
<script nonce="{{ nonce() }}">
```

At the end of `static/reparacion.js`:

```js
document.getElementById("alternar").addEventListener("click", () => {
  document.getElementById("comentarios").toggleAttribute("hidden");
});
```

In `nueva.html`:

```html
<script nonce="{{ nonce() }}" src="{{ url_for('static', filename='costo.js') }}"></script>
```

Warnings are left for two scripts, both from the comments. In Chrome they are three lines, because the one about the `onerror` is repeated. That is when the header’s name is changed:

```python
    respuesta.headers["Content-Security-Policy"] = POLITICA.format(nonce())
```

| What | Without a policy | In report-only | Enforced |
| --- | --- | --- | --- |
| The comment’s `<script>` | It runs | It runs | It does not run |
| The comment’s `onerror` | It runs | It runs | It does not run |
| The comment’s `<strong>` | In bold | In bold | **In bold** |
| Step, counter, button and cost | They work | They work | They work, because they were adapted |

If it is enforced without adapting anything, the title is right and the step, the counter, the button and the cost stop working.

In the page source, the three comments are whole, with their tags. The flaw is the same as at the beginning. What changed is what the browser does with it.

**It proves** that those two texts no longer run in that browser. **It does not prove** that the workshop handles someone else’s text well: the third one shows that it does not.

## 4. In every response, with tests

They go inside the `Cabeceras` class, below the control:

```python
    def nonce_de(self, respuesta):
        politica = respuesta.headers.get("Content-Security-Policy", "")
        self.assertIn("'nonce-", politica)
        return politica.split("'nonce-")[1].split("'")[0]

    def test_cada_respuesta_trae_las_tres_cabeceras(self):
        for nombre, respuesta in respuestas(self.taller):
            with self.subTest(nombre):
                politica = respuesta.headers.get("Content-Security-Policy", "")
                for parte in ("script-src 'nonce-", "object-src 'none'", "base-uri 'none'",
                              "frame-ancestors 'none'"):
                    self.assertIn(parte, politica)
                self.assertEqual(respuesta.headers.get("X-Content-Type-Options"), "nosniff")
                self.assertEqual(respuesta.headers.get("Referrer-Policy"), "same-origin")

    def test_el_nonce_cambia_en_cada_respuesta(self):
        nonces = [self.nonce_de(respuesta) for _, respuesta in respuestas(self.taller)]
        self.assertEqual(len(set(nonces)), len(nonces))

    def test_los_scripts_llevan_el_nonce_de_su_cabecera(self):
        ana = self.taller.cliente("ana")
        for ruta in ("/reparaciones/1", "/reparaciones/nueva"):
            with self.subTest(ruta):
                respuesta = ana.get(ruta)
                scripts = respuesta.text.count("<script")
                self.assertGreater(scripts, 0)
                self.assertEqual(respuesta.text.count(f'nonce="{self.nonce_de(respuesta)}"'), scripts)
```

We chose `same-origin`: another site gets nothing, and the workshop’s forms still send their origin. `strict-origin-when-cross-origin`, `strict-origin`, `origin` and `origin-when-cross-origin` also comply: they send another site, at most, the origin. `no-referrer` does not send the path either. But our own forms arrive with `Origin: null`, and the workshop would reject those from a browser that does not send `Sec-Fetch-Site`, because then it decides with `Origin`. `unsafe-url` and `no-referrer-when-downgrade` do not comply: they send the path to other sites.

The lines of `rojo.txt` that matter, taken with `grep -E "^(FAIL|ERROR|AssertionError|Ran|OK)" rojo.txt` without the time and with `…` in place of the nonce:

```text
FAIL: test_cada_respuesta_trae_las_tres_cabeceras (test_cabeceras.Cabeceras.test_cada_respuesta_trae_las_tres_cabeceras) [ingresar, sin cuenta]
AssertionError: "frame-ancestors 'none'" not found in "script-src 'nonce-…'; object-src 'none'; base-uri 'none'"
FAIL: test_cada_respuesta_trae_las_tres_cabeceras (test_cabeceras.Cabeceras.test_cada_respuesta_trae_las_tres_cabeceras) [la lista]
AssertionError: "frame-ancestors 'none'" not found in "script-src 'nonce-…'; object-src 'none'; base-uri 'none'"
FAIL: test_cada_respuesta_trae_las_tres_cabeceras (test_cabeceras.Cabeceras.test_cada_respuesta_trae_las_tres_cabeceras) [una reparación]
AssertionError: "frame-ancestors 'none'" not found in "script-src 'nonce-…'; object-src 'none'; base-uri 'none'"
FAIL: test_cada_respuesta_trae_las_tres_cabeceras (test_cabeceras.Cabeceras.test_cada_respuesta_trae_las_tres_cabeceras) [un comentario vacío]
AssertionError: "frame-ancestors 'none'" not found in "script-src 'nonce-…'; object-src 'none'; base-uri 'none'"
FAIL: test_cada_respuesta_trae_las_tres_cabeceras (test_cabeceras.Cabeceras.test_cada_respuesta_trae_las_tres_cabeceras) [un archivo]
AssertionError: "frame-ancestors 'none'" not found in "script-src 'nonce-…'; object-src 'none'; base-uri 'none'"
FAIL: test_cada_respuesta_trae_las_tres_cabeceras (test_cabeceras.Cabeceras.test_cada_respuesta_trae_las_tres_cabeceras) [una dirección que no existe]
AssertionError: "frame-ancestors 'none'" not found in "script-src 'nonce-…'; object-src 'none'; base-uri 'none'"
FAIL: test_cada_respuesta_trae_las_tres_cabeceras (test_cabeceras.Cabeceras.test_cada_respuesta_trae_las_tres_cabeceras) [una falla del servidor]
AssertionError: "frame-ancestors 'none'" not found in "script-src 'nonce-…'; object-src 'none'; base-uri 'none'"
Ran 4 tests
FAILED (failures=7)
```

A single test fails, once for each response: `frame-ancestors` is missing, which is the first thing it does not find. The nonce ones pass, because the policy was already enforced. That is why step 7 is needed: to see them fail.

The end of `cabeceras.py` is left like this:

```python
POLITICA = "script-src 'nonce-{}'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'"
```

```python
def agregar(respuesta):
    respuesta.headers["Content-Security-Policy"] = POLITICA.format(nonce())
    respuesta.headers["X-Content-Type-Options"] = "nosniff"
    respuesta.headers["Referrer-Policy"] = "same-origin"
    return respuesta
```

`recorrer.py`, afterwards:

```text
código CSP      aviso    nosniff  referrer pedido
200    sí       -        sí       sí       ingresar, sin cuenta
200    sí       -        sí       sí       la lista
200    sí       -        sí       sí       una reparación
400    sí       -        sí       sí       un comentario vacío
200    sí       -        sí       sí       un archivo
404    sí       -        sí       sí       una dirección que no existe
500    sí       -        sí       sí       una falla del servidor
```

With a fixed nonce, `test_el_nonce_cambia_en_cada_respuesta` fails:

```text
FAIL: test_el_nonce_cambia_en_cada_respuesta (test_cabeceras.Cabeceras.test_el_nonce_cambia_en_cada_respuesta)
AssertionError: 1 != 7
Ran 5 tests
FAILED (failures=1)
```

The page looks the same: our own scripts work and the comments do not run. Looking at it once, you cannot tell. You can tell when someone copies the value.

At `http://127.0.0.1:8019`, the frame no longer shows the repair, and Chrome’s console says that `frame-ancestors` does not allow it. The port is enough to make it a different origin: with `'self'` it is not seen either.

**It proves** that the seven responses in the round carry the headers. **It does not prove** anything about a response that does not go through Flask.

## 5. The cause

```python
    def test_un_comentario_sale_como_texto(self):
        ana = self.taller.cliente("ana")
        ana.post("/reparaciones/1/comentarios",
                 data={"texto": 'Hola <script>document.title += " A"</script>'})
        pagina = ana.get("/reparaciones/1").text
        self.assertNotIn("<script>document.title", pagina)
        self.assertIn("Hola &lt;script&gt;document.title", pagina)
```

The second check makes sure the comment is still there: a page that does not show it also passes the first one.

In `reparacion.html`:

```html
{% for c in comentarios %}<li>{{ c.nombre }}: {{ c.texto }}</li>
```

The three comments are shown just as they were written, with their signs. The console has no warning from the policy, because there is nothing left to stop.

The tests and what the checker says about them (`si la aplicación…` is “if the application…”, and `falla al menos una` is “at least one fails”):

```text
.....
----------------------------------------------------------------------
Ran 5 tests

OK
```

```text
== Tus pruebas
bien  con tu aplicación pasan las 5
bien  si la aplicación no manda la política en el 404, falla al menos una
bien  si la aplicación no manda nosniff en el 500, falla al menos una
bien  si la aplicación no manda Referrer-Policy en el 200, falla al menos una
bien  si la aplicación manda la política en solo aviso, falla al menos una
bien  si la aplicación no manda frame-ancestors, falla al menos una
bien  si la aplicación repite el nonce, falla al menos una
bien  si la aplicación pone en la página otro nonce, falla al menos una
bien  si la aplicación muestra los comentarios sin escape, falla al menos una
Todo bien.
```

| Header | What it limits | What it does not | How it was checked |
| --- | --- | --- | --- |
| CSP, `script-src` with a nonce | Running code without that response’s nonce: tags, attributes and `javascript:` | Someone else’s HTML without code. Nor what a script of our own does | The round and the nonce, with tests. That it does not run, in the browser |
| CSP, `frame-ancestors` | Another page showing it in a frame | Being linked, copied or sent a form | That it is there, with the test. The empty frame, in the browser |
| `X-Content-Type-Options` | The browser changing the declared type | A wrongly declared type | That it is there, with the test. What it does, read |
| `Referrer-Policy` | What another site is told on leaving | What stays in the history and the logs | That it is there, with the test. What it does, read |

## 6. HSTS, on paper

1. Nothing. The browser ignores it if it arrives over HTTP, and does not keep HSTS for an IP address either.
2. `includeSubDomains` reaches `stock.taller.example`. Any phone that has visited `https://taller.example` is going to request the inventory over HTTPS, where there is nobody to answer. It lasts until `max-age`, 63072000 seconds, two years, counted from the last response that brought the header. Someone who only visits the inventory does not notice, and that is why the problem looks erratic.
3. No. The browser has already kept it. `max-age=0` has to be sent over HTTPS, and it counts for whoever visits `https://taller.example` again. Moving the inventory to HTTPS fixes it for everyone. If they also asked to go into the `preload` list, getting out of it is another procedure, and a slow one.
4. One possible answer: `Strict-Transport-Security: max-age=86400`, with nothing else. Before going up to a week and then to months, check that all of `taller.example` works over HTTPS and that the certificate has renewed itself at least once. `includeSubDomains`, only when the inventory and the other names work over HTTPS. `preload`, at the end, or never. Another short period is also valid, if you say what would make it go up.
5. Clients who have already kept it cannot carry on anyway: they are left out until it is renewed. Without HSTS, the browser warns and leaves the option of carrying on. That is what is intended, because that option is the one used by whoever gets in the middle. But it means the renewal has to be looked after.

HSTS does not cover the first visit over HTTP either, before the browser knows about it, and it has nothing to do with XSS.

## 7. No help: the vegetable garden

The CI also built the garden, with a beginning that reads the notices and the requests from a file, and tried the seven cases in the same browsers. The title ended up as “Huerta” in A, as “B” in B and as “C” in C.

| Case | What happens |
| --- | --- |
| A | It does not run. The home page sends the policy, and that script carries no nonce |
| B | **It runs.** `NONCE` is calculated once, when the program starts. The copied value works until the next restart, for anyone who opens the home page |
| C | **It runs.** `/pedidos` has the same flaw and sends no enforced policy. The report-only one is about frames, and does not block |
| D | It is shown as one of the page’s headings. It is not code |
| E | Nothing happens. The `onclick` is the garden’s own and the policy blocks it: one of its functions was broken |
| F | It is shown. `frame-ancestors` is only in the report-only header |
| G | It answers 404 with the report-only header. It does not bring `nosniff`, which goes out only with the 200, or an enforced CSP |

**Verdict.** It is true that the home page has a policy with a nonce, that the title was right and that the date appeared. It does not follow that the notices cannot run anything (B) or that nobody can put them in a frame (F). That nosniff always goes out is false (G). What they tested is that a script of their own works. They did not test a notice with code, or the button, or the other page, or an error.

**Changes, in order:**

1. Remove `| safe` from both templates. It is the cause, and it settles A, B, C and D.
2. A new nonce per response, instead of a constant.
3. Move the policy to `limitar`, enforced and without the `if`, with `frame-ancestors 'none'` and nosniff. It is advisable to send it in report-only first and go through both pages.
4. Move the `onclick` to a script with a nonce.

**Minimal tests.** Two requests in a row to the home page, with a different nonce. `/`, `/pedidos` and an address that does not exist, with the same enforced headers. A notice and a request with `<`, which come out as written. And in the browser, press the button and look at the frame.

**What cannot be known.** Whether someone has already left a notice like that: you have to look at the saved ones. Who can write notices and requests. Which headers another server in front adds or removes, if there is one.
