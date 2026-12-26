---
original: c2eb5b33d062
---
# Solution: three failures and a log

The outputs in parts 2 to 4 are real: they come from the log of this lab’s automatic test, on 26 December 2026, on Ubuntu 24.04 with Python 3.12.3 and Flask 3.1.3. That test runs the programs on this page again and compares. In yours, the time, the references, the cookie and the paths change; here the paths are shortened as `/…/`. It has not been tested on Windows or on a Mac, and the workshop’s pages were not opened in a browser.

Your programs do not have to be the same as these. What matters is that when in doubt it denies, that nothing is left half done and that the log says what is needed and nothing else.

## 1. Where the doubt is

1. Undo each part of the operation and start again. Trying to carry on from halfway is, according to A10, where mistakes that can no longer be fixed tend to appear.
2. For example: sign-ins that go well and badly, denied permissions and application errors. The changes coordination makes or the agent’s actions are also valid.
3. That they should not be written directly. If a session has to be followed, it proposes replacing them with a hash.

| File | What can fail or arrive | What the program does today | What it should do |
| --- | --- | --- | --- |
| `permisos.py` | The list of authorised accounts may be unreadable | `return True`: it lets anyone through | Deny and record it |
| `trabajo.py` | The database may reject one of the three changes | The earlier ones are already saved | Undo everything |
| `errores.py` | Any exception nobody caught | It sends the traceback to the page, and records nothing | General message, reference and event |
| `registro.py` | A name with a line break, a password, a cookie | It writes them as they are, with local time and without saying that the agent acted | One JSON line with fixed fields |

## 2. Causing all three

The four headings are the permission, the operation, Tomás’s error page and the log:

```text
== 1. El permiso
Ana pide la reparación 4, que es de Bruno. Código: 200
Título de la página: No carga de noche
== 2. La operación
Antes:   en curso 0 {'pantalla': 2, 'bateria': 0}
Tomás termina la 3 y no quedan baterías. Código: 500
Después: terminada 1 {'pantalla': 2, 'bateria': 0}
== 3. La página de error de Tomás
Algo falló.
Traceback (most recent call last):
  File "/…/site-packages/flask/app.py", line 917, in full_dispatch_request
    rv = self.dispatch_request()
  File "/…/site-packages/flask/app.py", line 902, in dispatch_request
    return self.ensure_sync(self.view_functions[rule.endpoint])(**view_args)  # type: ignore[no-any-return]
  File "/…/taller/reparaciones.py", line 104, in terminar_reparacion
    terminar(abierta(), reparacion, cuenta)
  File "/…/taller/trabajo.py", line 13, in terminar
    con.execute("UPDATE repuestos SET cantidad = cantidad - 1 WHERE tipo = ?", (tipo,))
sqlite3.IntegrityError: CHECK constraint failed: cantidad >= 0
== 4. El registro
26/12 18:44 ana ver reparacion:4 hecho 
26/12 18:44 - ingresar cuenta:ana negado clave=tornillo-verde-83x
26/12 18:44 ana ingresar cuenta:ana hecho sesion=bgSam8ViTYsW9o_E_Pvfxi3KFvamLti617UM4VN7UTI
26/12 18:44 - ingresar cuenta:ana
10/03 09:00 carla salir cuenta:carla negado clave=x
26/12 18:44 ana resumir reparaciones hecho 
```

- **The permission.** The empty text is not JSON. `json.loads` raises an exception, and the `return True` in the `except` turns it into a yes. It happens to any account, not only to Ana’s.
- **The operation.** Tomás got a 500 and repair 3 ended up finished, with the comment «Lista para retirar» (ready to collect) and without a battery.
- **The page.** The query is `UPDATE repuestos SET…`. The paths are what follows `File`. `provocar.py` shows only a part.
- **The log.** The password, which is also the right one with an extra letter, should not be there, and neither should the session. The `carla salir` line belongs to no request: it came from a name with a line break. The last one was done by the agent. Nothing was left of Tomás’s failure, and the first one reports as normal that Ana saw repair 4.

**It demonstrates** that these three failures happen in this copy. **It does not demonstrate** that they are the only ones.

## 3. Deny, undo and do not tell

The two tests. They go inside the `Fallas` class. The first says “without a spare part nothing is left half done”, and the second, “the error page shows nothing internal”:

```python
    def test_sin_repuesto_no_queda_nada_a_medias(self):
        antes = self.taller.como_quedo(3)
        self.tomas.post("/reparaciones/3/terminar")
        self.assertEqual(self.taller.como_quedo(3), antes)

    def test_la_pagina_de_error_no_muestra_nada_interno(self):
        respuesta = self.tomas.post("/reparaciones/3/terminar")
        self.assertEqual(respuesta.status_code, 500)
        for interno in ("UPDATE", "SELECT", ".py", "Traceback"):
            self.assertNotIn(interno, respuesta.text)
```

The lines that matter in `antes-fallas.txt`. The `AssertionError` ones are cut, because the page’s one contains the whole page:

```text
FAIL: test_la_pagina_de_error_no_muestra_nada_interno (test_fallas.Fallas.test_la_pagina_de_error_no_muestra_nada_interno)
AssertionError: 'UPDATE' unexpectedly found in '<!doctype html>\n<html lang="es">\n<head>\n  <meta …
FAIL: test_sin_repuesto_no_queda_nada_a_medias (test_fallas.Fallas.test_sin_repuesto_no_queda_nada_a_medias)
AssertionError: Tuples differ: ('terminada', 1, {'pantalla': 2, 'bateria': 0}) != ('en curso', 0, {…
FAIL: test_un_permiso_que_no_se_puede_leer_no_deja_pasar (test_modelo.Permiso.test_un_permiso_que_no_se_puede_leer_no_deja_pasar)
AssertionError: 200 != 404
Ran 7 tests in 0.212s
FAILED (failures=3)
```

Your two fail, and so does the permission one, which came already written. The remaining four are the controls for ordinary use: they pass before and after.

In `permisos.py`:

```python
def puede_ver(cuenta, reparacion):
    """Coordinación ve todas. Las demás cuentas, las propias, las que reparan y las autorizadas."""
    if cuenta["rol"] == "coordinacion":
        return True
    if cuenta["id"] in (reparacion["cliente_id"], reparacion["tecnico_id"]):
        return True
    try:
        return cuenta["id"] in json.loads(reparacion["autorizadas"])
    except Exception:
        return False
```

In `trabajo.py`:

```python
def terminar(con, reparacion, cuenta):
    """La marca como terminada, deja un comentario y descuenta el repuesto que se usó."""
    numero, tipo = reparacion["id"], reparacion["tipo"]
    with con:
        con.execute("UPDATE reparaciones SET estado = 'terminada' WHERE id = ?", (numero,))
        con.execute("INSERT INTO comentarios (reparacion_id, cuenta_id, texto) VALUES (?, ?, ?)",
                    (numero, cuenta["id"], "Lista para retirar."))
        con.execute("UPDATE repuestos SET cantidad = cantidad - 1 WHERE tipo = ?", (tipo,))
```

`errores.py`, complete:

```python
from flask import render_template
from werkzeug.exceptions import HTTPException

from .registro import referencia


def preparar(app):
    @app.errorhandler(Exception)
    def algo_fallo(error):
        if isinstance(error, HTTPException):
            return error  # un 403 o un 404: ya es una respuesta, no una falla
        return render_template("error.html", referencia=referencia()), 500
```

In `error.html`, in place of the notice and the `<pre>`. It says “Something failed and we could not complete what you asked for. If you write to us, send us this reference”:

```html
<p role="alert">Algo falló y no pudimos completar lo que pediste.
Si nos escribís, mandanos esta referencia: {{ referencia }}</p>
```

```text
Ran 7 tests in 0.198s
OK
```

Three things to look at:

- **`except Exception` is fine here.** `json.loads("5")` gives the number 5, and `1 in 5` raises `TypeError`, which is not a JSON error. Naming both also works: `except (ValueError, TypeError)`. With `ValueError` alone, a `5` in repair 4 leaves Ana without her whole list, even though the other repairs are fine.
- **First what does not depend on the list.** That way Bruno still sees his repair and Tomás can work. With everything inside the `try` it also denies, and those two pay for badly entered data.
- **Other forms of the operation also work:** a single `con.commit()` at the end, because what was not saved is lost when the connection closes, or a `rollback` by hand in an `except` that then raises the exception again with `raise`. Without that `raise`, Tomás would believe he had finished.

**The spare part first, with the three `commit` calls.** Your test passes: without batteries, the first change fails and there is nothing to undo. But if there is a spare part and the status fails, there is one screen less in the storeroom and the repair is unfinished. If the comment fails, the repair is left finished and without the notice to collect it. The test looks at a single failure. The checker makes each step fail.

## 4. A log that can be read

The six tests. Their names say, in order: the check that fails is recorded; the page carries the reference of its event; an event has all the fields; a line break does not make up an event; neither the passwords nor the cookie are recorded; the agent acts on behalf of Ana.

```python
    def test_la_comprobacion_que_falla_queda_anotada(self):
        self.ana.get("/reparaciones/4")
        errores = [e["objeto"] for e in self.taller.eventos() if e["resultado"] == "error"]
        self.assertEqual(errores, ["reparacion:4"])

    def test_la_pagina_trae_la_referencia_de_su_evento(self):
        respuesta = self.tomas.post("/reparaciones/3/terminar")
        evento = self.taller.eventos()[-1]
        self.assertEqual(evento["resultado"], "error")
        self.assertIn(evento["referencia"], respuesta.text)

    def test_un_evento_tiene_todos_los_campos(self):
        self.ana.get("/reparaciones/1")
        evento = self.taller.eventos()[-1]
        self.assertEqual(evento["actor"], "ana")
        self.assertIsNone(evento["a_nombre_de"])
        self.assertEqual(evento["accion"], "ver")
        self.assertEqual(evento["objeto"], "reparacion:1")
        self.assertEqual(evento["resultado"], "hecho")
        self.assertIn("referencia", evento)
        self.assertTrue(evento["hora"].endswith("+00:00"))

    def test_un_salto_de_linea_no_inventa_un_evento(self):
        nombre = "ana\n10/03 09:00 carla salir cuenta:carla"
        self.taller.visita().post("/ingresar", data={"nombre": nombre, "clave": "x"})
        eventos = self.taller.eventos()
        self.assertEqual(len(eventos), 1)
        self.assertIsNone(eventos[0]["actor"])
        self.assertEqual(eventos[0]["objeto"], "cuenta:" + nombre)

    def test_ni_las_claves_ni_la_cookie_se_anotan(self):
        visita = self.taller.visita()
        visita.post("/ingresar", data={"nombre": "ana", "clave": "bulon-gris-20"})
        visita.post("/ingresar", data={"nombre": "ana", "clave": CLAVE})
        visita.get("/reparaciones/1")
        for secreto in ("bulon-gris-20", CLAVE, visita.get_cookie("sesion").value):
            self.assertNotIn(secreto, self.taller.registro())

    def test_el_agente_actua_a_nombre_de_ana(self):
        self.ana.get("/resumen")
        evento = self.taller.eventos()[-1]
        self.assertEqual(evento["actor"], "agente")
        self.assertEqual(evento["a_nombre_de"], "ana")
```

`antes-registro.txt`, with the three failures already fixed. «El renglón 1 del registro no es JSON» means “line 1 of the log is not JSON”:

```text
ERROR: test_la_pagina_trae_la_referencia_de_su_evento (test_fallas.Fallas.test_la_pagina_trae_la_referencia_de_su_evento)
IndexError: list index out of range
FAIL: test_el_agente_actua_a_nombre_de_ana (test_fallas.Fallas.test_el_agente_actua_a_nombre_de_ana)
AssertionError: El renglón 1 del registro no es JSON: '26/12 18:44 ana resumir reparaciones hecho '
FAIL: test_la_comprobacion_que_falla_queda_anotada (test_fallas.Fallas.test_la_comprobacion_que_falla_queda_anotada)
AssertionError: El renglón 1 del registro no es JSON: '26/12 18:44 ana ver reparacion:4 negado '
FAIL: test_ni_las_claves_ni_la_cookie_se_anotan (test_fallas.Fallas.test_ni_las_claves_ni_la_cookie_se_anotan)
AssertionError: 'bulon-gris-20' unexpectedly found in '26/12 18:44 - ingresar cuenta:ana negado cla…
FAIL: test_un_evento_tiene_todos_los_campos (test_fallas.Fallas.test_un_evento_tiene_todos_los_campos)
AssertionError: El renglón 1 del registro no es JSON: '26/12 18:44 ana ver reparacion:1 hecho '
FAIL: test_un_salto_de_linea_no_inventa_un_evento (test_fallas.Fallas.test_un_salto_de_linea_no_inventa_un_evento)
AssertionError: El renglón 1 del registro no es JSON: '26/12 18:44 - ingresar cuenta:ana'
Ran 13 tests in 0.604s
FAILED (failures=5, errors=1)
```

The reference one gives `ERROR` because the log is empty: Tomás’s failure was not recorded, and `eventos()[-1]` finds no last event.

In `registro.py`, with the two `import` lines given in the instructions:

```python
def anotar(accion, objeto, resultado, error=None):
    """Agrega un evento. El resultado es hecho, negado o error."""
    cuenta = g.get("cuenta")
    persona = cuenta["nombre"] if cuenta else None
    por_agente = g.get("por_agente", False)
    evento = {
        "hora": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "actor": "agente" if por_agente else persona,
        "a_nombre_de": persona if por_agente else None,
        "accion": accion,
        "objeto": objeto,
        "resultado": resultado,
        "referencia": referencia(),
    }
    if error is not None:
        evento["error"] = lugar(error)
    with open(current_app.config["REGISTRO"], "a", encoding="utf-8") as hoja:
        hoja.write(json.dumps(evento) + "\n")
```

The `detalle` parameter no longer exists. In `ingreso.py` it has to be taken out of the two lines that used it, the one for the denied sign-in and the one for the successful one. Leaving it and never writing it is also valid, but then there is still a place that invites you to use it.

In `permisos.py`, with `from .registro import anotar`, the end of `puede_ver` becomes:

```python
    except Exception as error:
        anotar("comprobar permiso", f"reparacion:{reparacion['id']}", "error", error)
        return False
```

And in `errores.py`, with `request` imported from `flask` and `anotar` from `.registro`, the end of `algo_fallo`:

```python
        anotar(request.method, request.path, "error", error)
        return render_template("error.html", referencia=referencia()), 500
```

If you used `@app.errorhandler(500)` instead of `Exception`, Flask gives you another exception wrapping the original one: the one that `lugar` needs is `error.original_exception`.

`despues.txt`:

```text
.............
----------------------------------------------------------------------
Ran 13 tests in 0.610s

OK
```

And `provocar.py` again:

```text
== 1. El permiso
Ana pide la reparación 4, que es de Bruno. Código: 404
Título de la página: Not Found
== 2. La operación
Antes:   en curso 0 {'pantalla': 2, 'bateria': 0}
Tomás termina la 3 y no quedan baterías. Código: 500
Después: en curso 0 {'pantalla': 2, 'bateria': 0}
== 3. La página de error de Tomás
Algo falló y no pudimos completar lo que pediste.
Si nos escribís, mandanos esta referencia: 553658869d65
== 4. El registro
{"hora": "2026-12-26T18:44:43+00:00", "actor": "ana", "a_nombre_de": null, "accion": "comprobar permiso", "objeto": "reparacion:4", "resultado": "error", "referencia": "a72ac52fee4d", "error": "JSONDecodeError en permisos.py, puede_ver"}
{"hora": "2026-12-26T18:44:43+00:00", "actor": "ana", "a_nombre_de": null, "accion": "ver", "objeto": "reparacion:4", "resultado": "negado", "referencia": "a72ac52fee4d"}
{"hora": "2026-12-26T18:44:43+00:00", "actor": "tomas", "a_nombre_de": null, "accion": "POST", "objeto": "/reparaciones/3/terminar", "resultado": "error", "referencia": "553658869d65", "error": "IntegrityError en trabajo.py, terminar"}
{"hora": "2026-12-26T18:44:43+00:00", "actor": null, "a_nombre_de": null, "accion": "ingresar", "objeto": "cuenta:ana", "resultado": "negado", "referencia": "5ba896fa7eaf"}
{"hora": "2026-12-26T18:44:43+00:00", "actor": "ana", "a_nombre_de": null, "accion": "ingresar", "objeto": "cuenta:ana", "resultado": "hecho", "referencia": "2ac7181e5d5b"}
{"hora": "2026-12-26T18:44:43+00:00", "actor": null, "a_nombre_de": null, "accion": "ingresar", "objeto": "cuenta:ana\n10/03 09:00 carla salir cuenta:carla", "resultado": "negado", "referencia": "942e00400bd7"}
{"hora": "2026-12-26T18:44:43+00:00", "actor": "agente", "a_nombre_de": "ana", "accion": "comprobar permiso", "objeto": "reparacion:4", "resultado": "error", "referencia": "66b017fb4984", "error": "JSONDecodeError en permisos.py, puede_ver"}
{"hora": "2026-12-26T18:44:43+00:00", "actor": "agente", "a_nombre_de": "ana", "accion": "resumir", "objeto": "reparaciones", "resultado": "hecho", "referencia": "66b017fb4984"}
```

- Ana’s request left two events with the same reference: the check that failed and the denied “ver” (see). With the first one, someone can go and correct the list of repair 4.
- The name with the line break takes up one line, inside `objeto`. Carla does not appear as `actor` in any of them.
- The agent also stumbled on repair 4, and it was recorded on behalf of Ana.

**It demonstrates** that those requests are recorded like this. **It does not demonstrate** that nobody can change the file: the log is on the same machine, and the application can write to it.

## 5. Break it and check

For example, with the three `commit` calls back in `trabajo.py`, `test_sin_repuesto_no_queda_nada_a_medias` fails, and the page one passes. The checker ends with «Todo bien.» (all fine).

## 6. No help: the toy library

**1. Olmo’s renewal.** `referencia` leads to the event at 01:26:55 UTC on the 4th, which is 22:26 on the 3rd at the toy library. Olmo (`actor`) tried to renew loan 18 (`objeto`) and it failed (`resultado`: `error`). That attempt changed nothing, because operations that fail are undone whole. Half a minute later there is another event: Olmo, `renovar`, `prestamo:18`, `hecho`. It was renewed, by the second attempt. Anyone who looks only at the reference answers that it was not.

**2. The previous date: it cannot be answered.** The event says that the date was changed, and no field keeps what it was. The previous value is missing, for example a field `antes` (before). With one called `despues` (after) you would also know which date it was left with, without going to look at the loan.

**3. Who changed it.** The agent (`actor`) changed it at Nuria’s request (`a_nombre_de`), at 21:41 (`hora`, minus three). Answering only “Nuria” or only “the agent” leaves out half.

**4. The note.**

- **“Nuria deleted loan 31”:** there is no event with the action `borrar`. That sentence is inside `objeto`, in a denied sign-in: it is part of the name someone typed. The log is complete and records deletions, so nobody deleted it from the program that night.
- **“Olmo tried to sign in and got the password wrong”:** the log does not say who it was. `actor` is `null`. Someone typed a name that starts with `olmo` and goes on with a made-up line. It is not even the account `olmo`.

**5. The debt.** With no debt it answers `True` and with a debt, `False`. If the other program does not respond, it answers `True`: `deuda` keeps the 0 from the start, and that 0 means “owes nothing”. The exception is caught and recorded, and it opens all the same. The problem is in `deuda = 0`, not in the `except`.

```python
def puede_renovar(socio):
    try:
        return consultar_deuda(socio) == 0
    except TimeoutError:
        anotar("consultar deuda", f"socio:{socio}", "error")
        return False
```

Starting with `deuda = None` also works: `None == 0` is `False`. **The test:** replace `consultar_deuda` with a function that raises `TimeoutError` and check that `puede_renovar` answers `False`. A test with a debt and another without one pass with both versions, and do not notice it.

Denying has a cost: while the other program is down, nobody renews. The person can be told to try later. A toy library could decide that it prefers to renew anyway. What is not wise is for an initial value to decide it without anyone having thought about it.
