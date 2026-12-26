---
original: d245d052d547
---
# A reference solution

There are many correct solutions. Compare what each request answers, not the lines. The output is from the lab’s test, run in the CI on 23 December 2026 with Python 3.12.3, Flask 3.1.3 and SQLite 3.45.1.

## 1. Read and prepare

- MDN: the cookies that keep a session on the server’s side don’t need to be available to JavaScript, which is why they carry `HttpOnly`. The browser that doesn’t make the exception for `localhost` is Safari.
- OWASP, what storing the hash doesn’t protect against: “It does not protect against stolen cookies, modification of session records, or compromise of the application”.
- Where it’s invalidated: “the web application must invalidate the session at least on server side”.
- When the account doesn’t exist, `comprobar` compares against `DE_NADIE` (“nobody’s”), the hash of a password nobody knows. The result isn’t used: it’s there to do the same work and take a similar time.

## 2. Two accounts

`crear_cuenta`, in `cuentas.py`:

```python
@click.command("crear-cuenta")
@click.argument("usuario")
@click.argument("nombre")
@click.option("--rol", type=click.Choice(["vive", "mantenimiento"]), default="vive")
def crear_cuenta(usuario, nombre, rol):
    clave = click.prompt("Contraseña", hide_input=True, confirmation_prompt=True)
    try:
        with conexion() as con:
            con.execute(
                "INSERT INTO personas (usuario, nombre, rol, hash_clave) VALUES (?, ?, ?, ?)",
                (usuario, nombre, rol, generate_password_hash(clave)),
            )
    except sqlite3.IntegrityError:
        raise click.ClickException(f"La cuenta {usuario} ya existe. No se cambió nada.")
    click.echo(f"Lista la cuenta {usuario}.")
```

- The terminal keeps a history of commands. A password typed there is left in a file, in view of whoever opens it.
- The method is `scrypt`, with its three numbers. They’re at the front so that the check knows how to redo the calculation.
- The account `cuaderno` has no hash: it’s there so that the repairs from the notebook have someone to point to. Whoever tries to sign in with it receives the same 422 as anyone.
- Letting the second `INSERT` fail with its error, or asking first whether the account is there, is also valid. What doesn’t meet the requirement is replacing the row: it would leave the person unable to sign in.

**What this doesn’t prove:** that the password is a good one. The command accepts any that isn’t empty.

## 3 and 4. Sign in, ask and sign out

From `sesiones.py`, the three functions:

```python
def abrir(persona_id, minutos):
    token = secrets.token_urlsafe()
    with conexion() as con:
        con.execute(
            "INSERT INTO sesiones (hash_token, persona_id, vence_en) VALUES (?, ?, ?)",
            (hash_de(token), persona_id, momento(minutos)),
        )
    return token


def quien(token):
    if token is None:
        return None
    return conexion().execute(
        "SELECT p.id, p.usuario, p.nombre, p.rol"
        " FROM sesiones AS s JOIN personas AS p ON p.id = s.persona_id"
        " WHERE s.hash_token = ? AND s.vence_en > ?",
        (hash_de(token), momento()),
    ).fetchone()


def cerrar(token):
    if token is None:
        return
    with conexion() as con:
        con.execute("DELETE FROM sesiones WHERE hash_token = ?", (hash_de(token),))
```

`app.py`, complete:

```python
import os

from flask import Flask, abort, redirect, render_template, request

import base
import cuentas
import sesiones

AVISO = "La cuenta o la contraseña no coinciden."


def create_app(config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = os.path.join(app.root_path, "arreglos.db")
    app.config["MINUTOS_DE_SESION"] = 480
    app.config.update(config or {})
    base.registrar(app)
    cuentas.registrar(app)

    @app.get("/arreglos")
    def ver_lista():
        persona = sesiones.quien(request.cookies.get("sesion"))
        if persona is None:
            return redirect("/entrar", 303)
        filas = base.conexion().execute(
            "SELECT id, titulo, estado FROM arreglos ORDER BY creado_en DESC, id DESC"
        ).fetchall()
        return render_template("lista.html", arreglos=filas, persona=persona)

    @app.get("/arreglos/<int:numero>")
    def ver_arreglo(numero):
        persona = sesiones.quien(request.cookies.get("sesion"))
        if persona is None:
            return redirect("/entrar", 303)
        fila = base.conexion().execute(
            "SELECT titulo, detalle, sector, estado, creado_en FROM arreglos WHERE id = ?",
            (numero,),
        ).fetchone()
        if fila is None:
            abort(404, description="Ese arreglo no está en la base.")
        return render_template("detalle.html", arreglo=fila, persona=persona)

    @app.get("/entrar")
    def ver_entrada():
        return render_template("entrar.html")

    @app.post("/entrar")
    def entrar():
        persona = cuentas.comprobar(request.form.get("usuario", ""), request.form.get("clave", ""))
        if persona is None:
            return render_template("entrar.html", error=AVISO), 422
        token = sesiones.abrir(persona["id"], app.config["MINUTOS_DE_SESION"])
        respuesta = redirect("/arreglos", 303)
        respuesta.set_cookie("sesion", token, httponly=True, samesite="Lax")
        return respuesta

    @app.post("/salir")
    def salir():
        sesiones.cerrar(request.cookies.get("sesion"))
        respuesta = redirect("/entrar", 303)
        respuesta.delete_cookie("sesion")
        return respuesta

    return app
```

- The two responses to an attempt that doesn’t match are the same: the same code, the same text and no cookie.
- The token isn’t in the database. Its SHA-256 is, with 64 letters and numbers. Signing in twice gives two tokens and leaves two rows: they’re two sessions of the same person.
- In `/arreglos/<id>` it asks who it is **before** looking up the repair. The other way round, someone without a session would know which numbers exist from the difference between the 404 and the 303.
- The session lasts 480 minutes, eight hours. It’s a choice: the OWASP sheet gives between 4 and 8 hours as an example for someone who uses the application during their working day.
- Working out the expiry in Python, or giving the cookie a `max_age`, is also valid. What isn’t enough is putting it only in the cookie.
- In the console, `document.cookie` doesn’t show `sesion`. In Chrome, tested in the CI, it returned an empty text.
- On clicking “Back”, the browser can show the page it had stored, without making any request; in Chrome, tested in the CI, that’s what happened. The session is closed all the same: on reloading, the server sends to `/entrar`. To keep it from being stored, the header `Cache-Control: no-store` is used, which this class doesn’t add.

| Case | Observed | Why |
| --- | --- | --- |
| 1. No cookie | 303 | `quien` receives `None` |
| 2. Another password | 422 | The hash doesn’t match |
| 3. The account doesn’t exist | 422 | It’s compared against nobody’s hash |
| 4. Rows after 2 and 3 | 0 | `abrir` only runs when they match |
| 5. The token just handed over | 200 | There’s a row with its hash, and it hasn’t expired |
| 6. One letter changed | 303 | The hash is another, and there’s no row |
| 7. After signing out | 303 | The row is no longer there |
| 8. Expired | 303 | The row is there, but its time has passed |
| 9. `GET /salir` | 405 | The route accepts only POST, and it closes nothing |

**What this doesn’t prove:** who can see what. Today everyone who signs in sees all the repairs. Knowing who is asking is one thing, and deciding whether they may, another.

## 5. The test that has to fail

The three tests, inside the class `Sesiones`:

```python
    def test_salir(self):
        token = self.token()
        self.assertEqual(self.pedir("GET", "/arreglos", token).status_code, 200)
        self.pedir("POST", "/salir", token)
        self.assertEqual(self.pedir("GET", "/arreglos", token).status_code, 303)

    def test_vencida(self):
        token = self.token()
        self.assertEqual(self.pedir("GET", "/arreglos", token).status_code, 200)
        self.cambiar_base("UPDATE sesiones SET vence_en = '2001-01-01 00:00:00'")
        self.assertEqual(self.pedir("GET", "/arreglos", token).status_code, 303)

    def test_mismo_mensaje(self):
        otra_clave = self.entrar(clave="no es la frase")
        otra_cuenta = self.entrar(usuario="nadie", clave="no es la frase")
        self.assertEqual(otra_clave.status_code, 422)
        self.assertEqual(otra_cuenta.status_code, 422)
        self.assertEqual(otra_clave.text, otra_cuenta.text)
```

- **`use_cookies=False`** makes the client not behave like a browser. With cookies turned on, on signing out it would delete its own, and the last request would go without a token: the test would pass even if the row were still there.
- With `pass` instead of the `DELETE`, the output that matters is this. The 200 says that the token got in again:

  ```text
  AssertionError: 200 != 303
  ```

- The first `assertEqual` in `test_salir` and `test_vencida` is needed too. Without it, an application that rejects everything would pass both.

A possible `pendientes.txt`:

- **HTTPS and `Secure`.** Without that, whoever is on the path between the browser and the server can read the password and the cookie.
- **A full defence against CSRF.** `SameSite=Lax` stops POST forms from another site in the browsers that respect it, but it doesn’t replace a token in each form.
- Others that are valid: there’s no limit on attempts; changing the password doesn’t exist, and it wouldn’t end the other sessions; expired rows pile up; the scrypt cost Werkzeug brings by default is lower than the minimum OWASP recommends; the page can be left stored in the browser.

## 6. The garden’s tools

1. **False.** `quien` doesn’t look at `vence_en`: the column is stored and nobody reads it. The `max_age` asks the browser to delete the cookie, but a request made nine hours later by a program that kept the token gets in.
2. **True.** `salir` deletes all of that member’s rows, and that token’s is among them. `quien` no longer finds it.
3. **False.** The `INSERT` stores `token` as it is. The hash is in the passwords. Whoever has the copy puts that value in the cookie and gets in while the row is still in the garden’s database.
4. **True.** The `DELETE` filters by `socia_id`, not by the token.
5. **True.** It’s what `httponly=True` asks.
6. **False.** That client keeps cookies and deletes `huerta` when `delete_cookie` asks it to. The last request goes without a token and gives 303 with the `DELETE` or with `pass`.

**The changes.** Store the hash and check the expiry:

```python
    with conexion() as con:
        con.execute(
            "INSERT INTO sesiones (hash_token, socia_id, vence_en) VALUES (?, ?, ?)",
            (hash_de(token), socia["id"], momento(480)),
        )
```

```python
def quien(token):
    if token is None:
        return None
    return conexion().execute(
        "SELECT s.id, s.nombre FROM sesiones AS x JOIN socias AS s ON s.id = x.socia_id"
        " WHERE x.hash_token = ? AND x.vence_en > ?",
        (hash_de(token), momento()),
    ).fetchone()
```

The column is now called `hash_token`. The old rows have tokens without a hash and are deleted: each member signs in again once. In the test, a client with `use_cookies=False` that sends the same token before and after signing out.

**First.** There are two answers that can be defended. The expiry first, because today a forgotten session works for ever, and it’s one line. Or the hash first, if there are copies of the database in more hands than the application. What isn’t a good idea is to start with the test and leave the two faults open: the test warns, it doesn’t correct.

**Statement 4 is a decision**, and the code fulfils it. In your practice the cooperative asked for the opposite. OWASP allows both: ending the session that signs out is the minimum, and ending the others as well is a broader rule. The question for the garden: “If you sign out on the garden’s computer, do you want your phone to be closed too?”. If you marked it as a fault, check which rule in the case it breaks.

> **Source:** the quoted sentences, from “Server-Side Session Token Storage” and “Logout Button”, in the [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); the example hours, from “Session Expiration”, and `no-store`, from “Web Content Caching and Clear-Site-Data”, on the same sheet. The minimum for scrypt, from the [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html). The code and the cases are our own.
