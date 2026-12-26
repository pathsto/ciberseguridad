---
original: e807cdaab8dc
---
# A reference solution

There are many correct ways of fixing the proposals and of writing the change. Compare what each HTTP request answers and what’s left in the database, not the lines. The output is from the lab’s test, run in CI on 26 December 2026 with Python 3.12.3, Flask 3.1.3 and SQLite 3.45.1.

## 1. Read and prepare

- The question: “Will the tests actually fail when the code is broken?”.
- The sentence: “The CL makes a minimal change that addresses just one thing”.
- Where each promise is met: the permissions, in `permisos.py`, but **the functions** in `app.py` **ask**, with `visibles()` and `pedir_arreglo()`; the 303 with no session, in `controlar`; the end of the session, in `sesiones.cerrar()`; the submission’s rules, in `reglas.py`, and `cargar_arreglo` stores only after looking at them; the order, in `base.listar()`.

## 2 and 3. The four proposals

| | Decision | What decides |
| --- | --- | --- |
| a | Goes back | `arreglo = base.buscar(numero)`: it fetches the repair without asking whose it is |
| b | Goes back | It does what was requested and adds a filter and two packages nobody requested |
| c | Goes in | It does what was requested, and the test changed because the rule changed |
| d | Goes back | `sesiones.cerrar()` goes out, and with it the check that would have shown it |

### a. The summary

The route is in the list with the action `ver` (see), and that seems enough. But the list knows which route it is, not whose repair it is: `vera` can see, so it goes through. The neighbouring routes call `permisos.pedir_arreglo(numero)`; this one goes straight to the database. The tests it brings look at the owner, at maintenance, at a number that doesn’t exist and at someone with no session. What’s missing is **another person who lives there**.

```python
from apoyo import Caso


class Revision(Caso):
    def test_resumen_ajeno(self):
        ajeno = self.poner("Baldosa floja", de="omar")
        respuesta = self.como("vera").get(f"/arreglos/{ajeno}/resumen")
        self.assertEqual(respuesta.status_code, 404)
```

With the proposal as it arrived:

```text
F
======================================================================
FAIL: test_resumen_ajeno (test_revision.Revision.test_resumen_ajeno)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "copias/a/test_revision.py", line 8, in test_resumen_ajeno
    self.assertEqual(respuesta.status_code, 404)
AssertionError: 200 != 404

----------------------------------------------------------------------
Ran 1 test in 0.000s

FAILED (failures=1)
```

The correction, in `app.py`, replaces three lines with one:

```python
    @app.get("/arreglos/<int:numero>/resumen")
    def ver_resumen(numero):
        arreglo = permisos.pedir_arreglo(numero)
        texto = f"{arreglo['titulo']} ({arreglo['sector']}): {arreglo['estado']}\n"
        return Response(texto, mimetype="text/plain")
```

Asking in the function with `permisos.puede(g.persona, "ver", arreglo)` and answering 404 is also valid. A 403 isn’t: it would say that the repair exists, and what’s promised is that someone else’s answers the same as one that isn’t there.

### b. The day

What was requested works: the list shows `2026-12-02` and the repair’s page still has the time. The filter works too. It goes back because of what’s extra:

- **`python-dateutil`, and `six`, which comes with it.** `creado_en` always has the same form, so the day is its first ten characters.
- **The filter by area:** the parameter in `ver_lista`, the form in `lista.html` and its test. “Will come in handy” isn’t a request. If someone wants it, it goes in another proposal.

In “line”, any of the extra ones works, for example `from dateutil import parser`. What’s left is a change in `lista.html`, without touching `app.py` or `requirements.txt`:

```html
            <td>{{ arreglo.creado_en[:10] }}</td>
```

and, in `test_lista`, the check it already brought: `self.assertNotIn("18:25", pagina)`.

You didn’t need to install anything to decide: that it’s extra can be seen by reading. Running it is useful for something else, finding out that the rest works.

### c. The title

It’s the one that looks most like a bad one: it touches a test that was already there. But what was requested **is** that number. The test still checks the same thing, one that just fits and one that’s a letter too long, with the new maximum. The rule, the notice and the form change together. Old titles over 60 are still shown whole, because the rule is only looked at when a repair is added.

A case to check it: put a repair with a 75-letter title directly in the database and request its page.

### d. The notice on signing out

The notice appears and the cookie is deleted from the browser. The line that decides is one that goes out: `sesiones.cerrar()`. Without it, the session’s row stays in the database, and a copy of the cookie keeps getting in until it expires. The message says “deletes the cookie, as before”, and it’s true; it doesn’t say that it stopped closing the session.

The original test would have shown it. That’s why it changed: the two lines that kept the token and used it again went out. To see it fail, it’s enough to put them back:

```python
import sesiones
from apoyo import Caso


class Revision(Caso):
    def test_una_copia_de_la_cookie_no_entra(self):
        vera = self.como("vera")
        token = vera.get_cookie(sesiones.COOKIE).value
        vera.post("/salir")
        self.assertEqual(self.con_token(token).get("/arreglos").status_code, 303)
```

With the proposal as it arrived:

```text
F
======================================================================
FAIL: test_una_copia_de_la_cookie_no_entra (test_revision.Revision.test_una_copia_de_la_cookie_no_entra)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "copias/d/test_revision.py", line 10, in test_una_copia_de_la_cookie_no_entra
    self.assertEqual(self.con_token(token).get("/arreglos").status_code, 303)
AssertionError: 200 != 303

----------------------------------------------------------------------
Ran 1 test in 0.000s

FAILED (failures=1)
```

The correction: put back the missing line, and leave the notice.

```python
    @app.post("/salir")
    def salir():
        sesiones.cerrar()
        respuesta = redirect(url_for("entrar", salio=1), code=303)
        respuesta.delete_cookie(sesiones.COOKIE, httponly=True, samesite="Lax")
        return respuesta
```

**What this doesn’t prove:** that `c` has no problem at all. It says that it does what was requested and that, in what you looked at, it keeps what was promised.

## 4. The rule, before the code

- You touch `migrar.py`, `base.py`, `templates/detalle.html` and a new test file. Not `esquema.sql`: a new database would run the `CREATE` with the column and then the migration, which would fail because the column is already there. And it would change nothing in a database with data.
- Rule 2 needs an old date, set by hand. If the test closes twice in a row, both dates give the same second and it passes with the code wrong.

## 5. Your change

**The migration**, in `migrar.py`:

```python
MIGRACIONES = {
    1: ["CREATE INDEX arreglos_por_persona ON arreglos (creado_por)"],
    2: ["ALTER TABLE arreglos ADD COLUMN cerrado_en TEXT"],
}
```

The first run leaves a copy and goes from version 1 to 2. The second does nothing.

**The rule**, in `base.py`. `CASE` chooses a value according to the first condition that’s met. In an `UPDATE`, `estado` and `cerrado_en`, to the right of the `=`, are the values **from before**:

```python
def cambiar_estado(numero, estado):
    conexion().execute(
        "UPDATE arreglos SET estado = :estado, cerrado_en = CASE"
        " WHEN :estado <> 'cerrado' THEN NULL"
        " WHEN estado = 'cerrado' THEN cerrado_en"
        " ELSE CURRENT_TIMESTAMP END"
        " WHERE id = :numero",
        {"estado": estado, "numero": numero},
    )
    conexion().commit()
```

Reading the row, deciding in Python and storing is also valid. The permission needs no new code: `cambiar_arreglo` already asks before calling this function, and it reads no date from the form. That’s why rule 4’s test, if it looks at the HTTP request being rejected, passes from the start. So does rule 2’s: the earlier code doesn’t touch `cerrado_en`, so the old date stays as it was. Both are still needed. Rule 4’s warns if someone changes the permission; rule 2’s, if the date is recorded every time `cerrado` is saved, which is what you break in step 4.

`coalesce(cerrado_en, CURRENT_TIMESTAMP)` is rule 2’s trap: it keeps a date that’s there, but for a repair closed months ago it makes up today’s.

**The page**, in `templates/detalle.html`, after the date:

```html
        {% if arreglo.estado == "cerrado" %}
        <dt>Cerrado</dt>
        <dd>{{ arreglo.cerrado_en or "sin fecha" }}</dd>
        {% endif %}
```

**The tests**, in `test_cierre.py`:

```python
from datetime import datetime, timezone

from apoyo import Caso

VIEJA = "2026-01-05 10:00:00"


def ahora():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")


class PruebasDeCierre(Caso):
    def guardar(self, numero, estado, quien="taller"):
        return self.como(quien).post(f"/arreglos/{numero}/estado", data={"estado": estado, "cerrado_en": VIEJA})

    def cerrado(self, fecha):
        numero = self.poner("Canilla que gotea", estado="cerrado")
        self.sql("UPDATE arreglos SET cerrado_en = ? WHERE id = ?", fecha, numero)
        return numero

    def test_al_cerrar_se_anota_la_fecha(self):
        numero = self.poner("Canilla que gotea")
        antes = ahora()
        self.assertEqual(self.guardar(numero, "cerrado").status_code, 303)
        fecha = self.leer(numero)["cerrado_en"]
        self.assertIsNotNone(fecha)
        self.assertTrue(antes <= fecha <= ahora(), fecha)

    def test_guardar_otra_vez_no_la_cambia(self):
        for fecha in (VIEJA, None):
            with self.subTest(fecha=fecha):
                numero = self.cerrado(fecha)
                self.guardar(numero, "cerrado")
                self.assertEqual(self.leer(numero)["cerrado_en"], fecha)

    def test_al_reabrir_queda_vacia(self):
        numero = self.cerrado(VIEJA)
        self.guardar(numero, "en_curso")
        self.assertEqual(self.leer(numero)["estado"], "en_curso")
        self.assertIsNone(self.leer(numero)["cerrado_en"])

    def test_quien_vive_no_cierra(self):
        numero = self.poner("Canilla que gotea")
        self.assertEqual(self.guardar(numero, "cerrado", "vera").status_code, 403)
        self.assertEqual((self.leer(numero)["estado"], self.leer(numero)["cerrado_en"]), ("nuevo", None))

    def test_la_pagina(self):
        vera = self.como("vera")
        for numero, texto in [(self.cerrado(VIEJA), VIEJA), (self.cerrado(None), "sin fecha")]:
            self.assertIn(texto, vera.get(f"/arreglos/{numero}").text)
        abierto = self.poner("Baldosa floja")
        self.assertNotIn("Cerrado", vera.get(f"/arreglos/{abierto}").text)
```

The reference commits, one per reason (“Add cerrado_en with migration 2”, “Record when a repair is closed, and clear it on reopening” and “Show the closing date on the repair’s page”):

```text
Agregar cerrado_en con la migración 2
Anotar cuándo se cierra un arreglo, y borrarlo al reabrir
Mostrar la fecha de cierre en la página del arreglo
```

The second brings the rule with its tests; the third, the page with its own.

## 6. The clean folder

`limpia` doesn’t have `.venv`, `arreglos.db`, the copies of the database, `copias/`, `propuestas/`, `decisiones.txt` or `notas.txt`: no commit has them. If any of that was needed to start, it was missing from the README. The database is new, so the passwords are different.

The repair that was already closed says «sin fecha», also in a newly created database: `crear-base` loads it as a repair whose date isn’t known.

**What this doesn’t prove:** that it works on another operating system, or with two people at once.

## 7. A repair’s path

One possible account, in twelve steps:

1. The browser sends `POST /arreglos` with `titulo`, `detalle` and `sector`, and the cookie.
2. `controlar` runs first: it looks up the token’s hash in `sesiones`, checks that it hasn’t expired and leaves the person in `g`.
3. It looks in the list and sees that this route asks for `cargar` (add), and that whoever lives there can.
4. `reglas.limpiar` takes the three fields and ignores the rest; `buscar_errores` goes over them. If something breaks a rule, 422, and nothing is stored.
5. `base.guardar` inserts the row with parameters. `creado_por` comes from the session; the database sets `estado` and `creado_en`.
6. It answers 303 to `/arreglos`, and the browser requests the list.
7. The next day, maintenance sends `POST /arreglos/<numero>/estado`. `pedir_arreglo` looks up that repair and asks whether they can change it.
8. The state is checked to exist, and the `UPDATE` changes `estado` and `cerrado_en` together.
9. It answers 303 to the repair’s page.
10. The resident requests that page. `pedir_arreglo` compares `creado_por` with them.
11. The template writes the data, escaped, and the closing date.
12. For another person who lives there, step 10 answers 404.

What’s most often forgotten: step 2, and that the date comes from the database and not from the form.

## 8. The community garden’s tools

**It goes back.** `prestar` does what was requested, but the page reads `aviso`, which has a `2` written by hand. With two tools, someone can take the third and the page tells them «Devolvé una antes de llevarte otra.» (“Return one before taking another.”). For whoever uses it, the maximum is still 2.

**The line that decides isn’t in the patch:** `if prestadas(base, persona) < 2:`. It appears when you read the whole file.

**The test:**

```python
def test_aviso_con_dos(self):
    prestar(self.base, "Ada", "Pala")
    prestar(self.base, "Ada", "Rastrillo")
    self.assertEqual(aviso(self.base, "Ada"), "Podés llevarte otra.")
```

**The smallest correction:** `if prestadas(base, persona) < MAXIMO:`.

**To Tomás:** the decision was right, for a reason that isn’t valid. The test lost two checks because what was requested changed, and the new ones check the same thing with the new maximum: the third goes in and the fourth doesn’t.

**To Irene:** it’s true that it brings nothing extra and that the tests go along with `prestar`. What isn’t true is “it does what was requested”: no test looks at `aviso`, and that’s why they pass.

If you said it goes in because the notice “is something else”, reread what was requested: that each person **should be able to have** up to 3. If the page tells them to return one, they don’t find out that they can.

> **Source:** the quoted sentences, from [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html) and [Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html), by Google, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). The code and the cases are our own.
