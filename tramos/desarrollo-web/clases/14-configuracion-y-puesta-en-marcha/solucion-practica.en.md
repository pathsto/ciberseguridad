---
original: 536569132c80
---
# A reference solution

There are many correct solutions. Compare what happens in each case, not the lines. The output is from the lab’s test, run in CI on 26 December 2026 with Ubuntu 24.04, Python 3.12.3, Flask 3.1.3 and Waitress 3.0.2.

## 1. Read and separate

- Flask: “only “true” and “false”, lowercase, are valid values”, and “any non-empty string is considered True by Python”.
- Twelve-Factor: that the code could be made public at any moment without compromising any credentials.
- Waitress: without `--host`, it listens on all the machine’s addresses.
- **They change from one installation to another:** the path of the database, the port, the session’s minutes and `Secure`.
- **They’re part of the application:** `HttpOnly`, because no installation gains anything by letting JavaScript read that cookie; the length of the title and the order of the list, because they’re rules for everyone.
- **The address** can be defended both ways. In another application it would be configuration. Here it stays fixed at `127.0.0.1` because this one lacks defences, and a variable would let someone open it up without meaning to.

## 2. The configuration

`Secure` is required because nobody would notice the mistake: without it, the page looks the same. The minutes can be missing: 480 is a reasonable value, and a shorter or longer session doesn’t open another database or take another port. Always asking for them can be defended too; what matters is the reason. The port could have a default value, because a wrong one is noticed straight away; the cooperative asks for it so that each instance chooses its own.

`configuracion.py`, complete. The messages say what each variable has to be, and which ones are missing:

```python
"""The configuration: what changes from one installation to another."""
import sys
from pathlib import Path


def entero(entorno, nombre, maximo, si_falta=""):
    texto = entorno.get(nombre, si_falta)
    if not texto.isdecimal() or not 1 <= int(texto) <= maximo:
        sys.exit(f"{nombre} has to be a whole number from 1 to {maximo}.")
    return int(texto)


def leer(entorno):
    """Takes the environment variables and returns the configuration, a dictionary."""
    obligatorias = ("ARREGLOS_DATABASE", "ARREGLOS_PUERTO", "ARREGLOS_COOKIE_SECURE")
    faltan = [nombre for nombre in obligatorias if not entorno.get(nombre)]
    if faltan:
        sys.exit("Missing: " + ", ".join(faltan) + ". See “Configure” in the README.")
    if not Path(entorno["ARREGLOS_DATABASE"]).is_absolute():
        sys.exit("ARREGLOS_DATABASE has to be a full path.")
    if entorno["ARREGLOS_COOKIE_SECURE"] not in ("true", "false"):
        sys.exit("ARREGLOS_COOKIE_SECURE has to be true or false.")
    return {
        "DATABASE": entorno["ARREGLOS_DATABASE"],
        "PUERTO": entero(entorno, "ARREGLOS_PUERTO", 65535),
        "MINUTOS_DE_SESION": entero(entorno, "ARREGLOS_MINUTOS_DE_SESION", 1440, "480"),
        "COOKIE_SECURE": entorno["ARREGLOS_COOKIE_SECURE"] == "true",
    }
```

- If several are missing, it names them together: whoever is installing sets them in one go.
- Accepting `False` and understanding it as false counts too. What doesn’t count is letting it turn `Secure` on.

The two values nobody was using. In `app.py`:

```python
        respuesta.set_cookie(sesiones.COOKIE, sesiones.abrir(cuentas[0]["id"]),
                             secure=app.config["COOKIE_SECURE"], httponly=True, samesite="Lax")
```

In `sesiones.py`, `MINUTOS` goes, `current_app` is added to what’s imported from `flask`, and the line for the expiry ends up like this:

```python
    vence = ahora() + timedelta(minutes=current_app.config["MINUTOS_DE_SESION"])
```

The test:

```python
    def test_cookie_secure(self):
        for secure in (True, False):
            with self.subTest(secure=secure):
                respuesta = self.entrar(self.cliente(secure=secure))
                partes = respuesta.headers["Set-Cookie"].split("; ")
                self.assertEqual("Secure" in partes, secure)
```

With a fixed `secure=False` the `True` case fails; with a fixed `secure=True` the `False` case fails. If you tested only one value, one of the two breakages gets through with no warning.

**What this doesn’t prove:** what each browser does with that cookie. The test client reads the header; it doesn’t decide whether to store it. In the lab’s test, Chrome 158 signed in anyway with `Secure` on, at `http://127.0.0.1`. That Safari doesn’t do so on `localhost` is what MDN says; we didn’t test it.

## 3. Serve, warn and fail

The end of `servir.py`:

```python
if __name__ == "__main__":
    config = leer(os.environ)
    print(f"http://127.0.0.1:{config['PUERTO']} with the database {config['DATABASE']}", flush=True)
    serve(create_app(config), host="127.0.0.1", port=config["PUERTO"])
```

The status route, with `import sqlite3` at the beginning of `app.py`. The text of the 503 says that the database isn’t answering:

```python
    @app.get("/estado")
    def estado():
        try:
            base.filas("SELECT id FROM arreglos LIMIT 1")
        except sqlite3.Error:
            app.logger.exception("La base no contesta")
            return "la base no contesta\n", 503
        return "en marcha\n"
```

- With the database renamed, `/estado` gives 503 and `POST /entrar`, 500. The 500 page says there was an internal error, with no code, paths or queries. Everything is in the server’s terminal: `sqlite3.OperationalError: unable to open database file`, with the line that caused it.
- When the name is back, `/estado` gives 200 without a restart: one connection is opened per request.
- `SELECT 1` doesn’t read any table. With an empty file it answers fine, and the list fails with `no such table`.
- `escucha.py` says `si` for `127.0.0.1` and `no` for the other address. Without `host` it would have said `si` twice.

`.gitignore` gains one line. A rule just for `arreglos.db` wouldn’t cover the databases in part 5:

```text
*.db
```

**What this doesn’t prove:** that the service works well. `/estado` only says that that table could be read at that moment.

## 4. A clean folder

The initial README gets stuck at `python servir.py`. This is what had to be guessed:

| Step | What happened | What had to be guessed |
| --- | --- | --- |
| `python servir.py` | `No module named 'waitress'` | That the packages are in `requirements.txt` |
| `python servir.py` | `Missing: ARREGLOS_DATABASE, …` | The variables and what each one accepts |
| Signing in | Error 500 | That `crear_base.py` has to be run |
| Signing in | “no coinciden” (they don’t match) | Which account to sign in with: it’s in `datos.py` |

What nobody notices because it gives no error is missing too: that there are tests to run and that it isn’t to be published. In the clone there was no `.venv`, `arreglos.db` or `__pycache__`: Git ignores them.

A `README.md` that’s enough:

````markdown
# The cooperative’s repairs

A Flask application for viewing and adding repairs, with the data in SQLite. It runs on your machine, on `127.0.0.1`. **It isn’t ready to be published on the Internet**: it lacks HTTPS and a full defence against CSRF.

You need Python 3.10 or later and the Internet the first time. Everything runs in this folder and in the same terminal.

## 1. Install

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows, with PowerShell: `py -m venv .venv`, `.venv\Scripts\Activate.ps1` and the same `pip install`.

## 2. Configure

| Variable | What it is |
| --- | --- |
| `ARREGLOS_DATABASE` | Required. The full path of the database |
| `ARREGLOS_PUERTO` | Required. The port, from 1 to 65535 |
| `ARREGLOS_COOKIE_SECURE` | Required. `true` only if there’s HTTPS; if not, `false` |
| `ARREGLOS_MINUTOS_DE_SESION` | The session’s minutes, from 1 to 1440. If missing, 480 |

```sh
export ARREGLOS_DATABASE="$PWD/arreglos.db"
export ARREGLOS_PUERTO=8141
export ARREGLOS_COOKIE_SECURE=false
```

In PowerShell you write `$env:ARREGLOS_PUERTO = "8141"`, and the same way with the others. They hold in this terminal: if you open another one, you have to set them again.

## 3. Create the database

```sh
python crear_base.py
```

If it already has accounts, it changes nothing.

## 4. Test

```sh
python -m unittest
```

It uses a temporary database, not yours.

## 5. Start it

```sh
python servir.py
```

Open the address it shows and sign in with the account `taller` and the password `solo-para-practicar`. They’re made-up data, from `datos.py`. It’s closed with Ctrl-C. `/estado` answers 200 if the database responds and 503 if it doesn’t.
````

In the lab’s test, the commands in this README were run in a new clone, with no variable set beforehand: `git status --porcelain` showed nothing.

**What this doesn’t prove:** that it’s enough on another system. It was tested on Ubuntu.

## 5. Two instances

- After adding one in the first, the total is 4 on port 8141 and 3 on 8142.
- In the browser, on going back to the first and reloading, it asks you to sign in again. The cookie has the same name and the browser doesn’t separate by port: the second one’s overwrote the first one’s. That token isn’t in `uno.db`, so the first doesn’t recognise it. The databases didn’t mix; the browser was shared. With two profiles, or with a private window for one of the two, it doesn’t happen.
- With `uno.db` renamed, `/estado` gives 503 on 8141 and 200 on 8142.

The table of checks:

| No. | Observed | Why |
| --- | --- | --- |
| 1 | no | `leer` ends before the application is created |
| 2 | no | `False` is neither `true` nor `false`. If your `leer` understands it as false, yes |
| 3 | yes | The value gets all the way to `set_cookie` |
| 4 | 200 | The table could be read |
| 5 | 503 | `mode=rw` doesn’t create the missing file: it fails |
| 6 | 500 | The function stopped with an error nobody caught |
| 7 | no | The detail stays in the terminal |
| 8 | no | `host="127.0.0.1"` |
| 9 | 4 | Three examples and the new one |
| 10 | 3 | It’s another file |
| 11 | 0 | Everything that was created is ignored |

## 6. The allotment’s turns

1. **False.** `bool("false")` is `True`: it’s a text that isn’t empty. The cookie goes out with `Secure`, and also if the variable is missing, because the default value is the same text.
2. **True.** `entorno["HUERTA_PUERTO"]` stops with `KeyError: 'HUERTA_PUERTO'`. It isn’t a kind message, but it names the variable.
3. **False.** It uses `turnos.db`, in the folder it’s run from. `connect` creates it if it isn’t there, and nobody warns.
4. **False.** `serve` doesn’t receive `host`, and the default value is `0.0.0.0`: all the addresses.
5. **True.** Both open `turnos.db` in the same folder. The port doesn’t separate the data.
6. **False.** The function doesn’t touch the database: it answers 200 even if the file isn’t there.

**The changes**, which need `sys`, `Path` and `sqlite3` to be imported. The messages say what’s missing, that it has to be a full path, and that it has to be true or false:

```python
def leer(entorno):
    for nombre in ("HUERTA_DATABASE", "HUERTA_PUERTO", "HUERTA_COOKIE_SECURE"):
        if not entorno.get(nombre):
            sys.exit(f"Falta {nombre}.")
    if not Path(entorno["HUERTA_DATABASE"]).is_absolute():
        sys.exit("HUERTA_DATABASE tiene que ser una ruta completa.")
    if entorno["HUERTA_COOKIE_SECURE"] not in ("true", "false"):
        sys.exit("HUERTA_COOKIE_SECURE tiene que ser true o false.")
    return {
        "DATABASE": entorno["HUERTA_DATABASE"],
        "PUERTO": int(entorno["HUERTA_PUERTO"]),
        "COOKIE_SECURE": entorno["HUERTA_COOKIE_SECURE"] == "true",
    }
```

```python
if __name__ == "__main__":
    config = leer(os.environ)
    serve(create_app(config), host="127.0.0.1", port=config["PUERTO"])
```

```python
    @app.get("/estado")
    def estado():
        try:
            base.filas("SELECT id FROM turnos LIMIT 1")
        except sqlite3.Error:
            return "la base no contesta\n", 503
        return "bien\n"
```

**First, `host`.** It’s the only one that may let other people on the network reach the application while you correct the rest. You can also start with the database: with two instances, one’s turns are already being stored with the other’s. What matters is that your reason compares which damage keeps growing.

**The check:** with the test client, sign in with `HUERTA_COOKIE_SECURE` set to `false` and read `Set-Cookie`. Before the change `Secure` appears; afterwards, it doesn’t. And repeat it with `true`.

> **Source:** the quoted sentences, from Flask’s [Configuration Handling](https://flask.palletsprojects.com/en/stable/config/), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). The code and the cases are our own.
