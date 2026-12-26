---
original: f04a42f14f23
---
# Signing in and out

The practice adds up to 200 minutes in six parts. You can stop at the end of any of them: the “To pick up again” note says what to save.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

The case is fictional: a housing cooperative shows on a page the **repairs** that need doing. The application is in Spanish. These are the words you’ll meet:

- *arreglo* is repair; *entrar*, sign in; *salir*, sign out; *usuario*, account name; *clave* and *contraseña*, password;
- *quién*, who; *abrir*, open; *cerrar*, close; *vence_en*, expires at; *Entraste como…*, “You signed in as…”.

**A request** is always an HTTP request. The application already works, with the data in a SQLite database, and it answers anyone. You’re going to make it ask who they are.

You need Python 3.10 or later, a browser and the Internet to install Flask once. After that, everything runs on your machine. The commands say `python3` until you activate the environment; on Windows, type `py`. If you can’t install it, use the **saved output** at the end: still write your code and your predictions before looking at it, and note “read”, not “ran”.

**If something fails,** don’t go on to the next step. Note the command and the message, and look at “If something fails” in the README. The data are made up: if the database is left in a bad state, close the server, delete `arreglos.db` and repeat from part 2, step 3.

## 1. Read and prepare (35 min)

1. Read “Block access to your cookies” in [Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies), from MDN. Why does it say that a session cookie should carry `HttpOnly`? Look as well for which browser doesn’t make the exception for `localhost`.
2. Read “Server-Side Session Token Storage” and “Logout Button” in the [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), from OWASP. Copy the sentence that says what storing the hash does **not** protect against, and the one that says where the session has to be invalidated on signing out. The sheet also describes a token in two parts; in this practice there’s just one.
3. Get the lab. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings the repository; if you don’t have Git, download [the .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Go into `tramos/desarrollo-web/labs/09-sesiones`, build your copy and go into it. `en` asks for the table and the checker’s messages in English:

   ```sh
   python3 laboratorio.py preparar en
   cd trabajo
   ```

   **From here on, everything runs in `trabajo`.**
4. Create a **virtual environment**, a folder with its own Python and its own packages, and activate it. On Linux and macOS:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   On Windows:

   ```sh
   py -m venv .venv
   .venv\Scripts\activate
   ```

   If you open another terminal, activate it there too. Install Flask 3.1.3 and the packages it needs, with the versions and hashes listed in `requirements.txt`:

   ```sh
   python -m pip install -r requirements.txt
   ```

5. Open `app.py`, `cuentas.py` and `sesiones.py`. Look for what says “missing” or “Part” and note which function you’re going to write in each file. Read `comprobar`, which is already done: what does it compare the password against when the account doesn’t exist, and what for?
6. Open `casos.txt`. **Before going on**, complete “expected” on the nine lines. Think of the finished application: a page without a valid session answers 303 and sends to `/entrar`; a form that breaks a rule, 422. From here on, don’t change any “expected”.

**To pick up again:** save the two sentences and `casos.txt`. Next time, go into `trabajo` and activate the environment.

## 2. Two accounts (25 min)

1. In `cuentas.py`, finish `crear_cuenta`. It already asks for the password twice without showing it. It has to:
   - store a row in `personas` with `usuario`, `nombre`, `rol` and the password’s hash in `hash_clave`, made with `generate_password_hash`;
   - commit the change. `with conexion() as con:` commits at the end of the block, and if something fails it goes back;
   - not overwrite an account that is already there. `usuario` is unique in the table: SQLite stops the second `INSERT` with `sqlite3.IntegrityError`. Decide what is shown.

   Remove the `raise NotImplementedError`, which was there to warn that it was missing.
2. Why does the command ask for the password, instead of receiving it typed next to the name? Think about what your terminal keeps of each command.
3. Create the database, the two accounts and three sample repairs. Make up the passwords now: **don’t use any that you use somewhere else**.

   ```sh
   python -m flask --app app crear-base
   python -m flask --app app crear-cuenta rsolis "Renata Solís"
   python -m flask --app app crear-cuenta taller "Mantenimiento" --rol mantenimiento
   python cargar.py
   ```

   `--app app` says that the application is in `app.py`. While you type the password nothing is seen, not even asterisks.
4. `python mirar.py` shows the accounts and the sessions in your database. Which hash method appears? Which account has none? **Predict** what will happen if someone tries to sign in with it.

**To pick up again:** save `cuentas.py` and the output of `mirar.py`.

## 3. Sign in (40 min)

1. In `sesiones.py`, write `abrir`. It generates a new token with `secrets.token_urlsafe()`, stores its hash, the person and the expiry in `sesiones`, and returns the token. `hash_de` and `momento` are already there. Don’t forget to commit.
2. In `app.py`, write `POST /entrar`:
   - it reads the fields `usuario` and `clave` with `request.form.get`, and asks `cuentas.comprobar`;
   - if they don’t match, it shows `entrar.html` again with `error=AVISO` and code 422;
   - if they match, it opens the session with the minutes in `app.config["MINUTOS_DE_SESION"]`, and answers 303 to `/arreglos` with a cookie called **`sesion`**, with `HttpOnly` and `SameSite=Lax`. Don’t give it `Secure`: today there’s no HTTPS.
3. Start the server and leave that terminal in view:

   ```sh
   python -m flask --app app run --host 127.0.0.1 --port 8091
   ```

   It has to say `Debug mode: off`. Without debug mode, Flask doesn’t find out about changes in the code: **after touching a `.py` file, close the server with Ctrl-C and start it again.**
4. In **another terminal**, in `trabajo` and with the environment activated, test cases 2 and 3. `pedir.py` asks for the password and shows the code, the headers and the page:

   ```sh
   python pedir.py POST /entrar rsolis
   python pedir.py POST /entrar nadie
   python mirar.py
   ```

   Both times, type a password that isn’t the one for `rsolis`. How do the two responses differ? Complete cases 2, 3 and 4.
5. Now sign in with the right password. Copy the token, which is what’s between `sesion=` and the first `;`, and run `mirar.py`. Is that token in the database? What is there in its place?
6. Sign in again with the same account. **Predict** first: is it the same token?, how many rows are left?

**To pick up again:** save `sesiones.py`, `app.py` and `casos.txt`, and close the server. You can ask for the token again.

## 4. Ask who it is, and sign out (40 min)

1. In `sesiones.py`, write `quien`. It returns the person (`id`, `usuario`, `nombre` and `rol`) only if a token came, there’s a row with its hash and it hasn’t expired. If not, `None`. The first two parts are like what you completed in the reading.
2. In `app.py`, make `/arreglos` and `/arreglos/<id>` ask first. The token is in `request.cookies.get("sesion")`. Without a person, they answer 303 to `/entrar` and show nothing else. With one, they pass `persona=persona` to the template, which already knows how to show the name and the “Salir” button, which signs out.
3. In `sesiones.py`, write `cerrar`. **The cooperative asked for signing out to end that session and no other**, not even another one of the same person. If no token came, it does nothing.
4. In `app.py`, write `POST /salir`: it closes the session, asks the browser to delete the cookie with `delete_cookie("sesion")` and answers 303 to `/entrar`.
5. Restart the server and complete the remaining cases. Replace `TOKEN` with yours; if you don’t have it, sign in again:

   ```sh
   python pedir.py GET /arreglos
   python pedir.py GET /arreglos --token TOKEN
   ```

   The first is case 1, and the second, case 5. For 6, change one letter of the token. For 7, sign out and request the list **with the same token as before**:

   ```sh
   python pedir.py POST /salir --token TOKEN
   python pedir.py GET /arreglos --token TOKEN
   ```

   For 8, sign in again, copy the new token and bring forward the expiry of all the sessions with `python mirar.py vencer`. Then request the list with that token. Case 9 is `python pedir.py GET /salir`.
6. Look at the same thing in the browser. Open `http://127.0.0.1:8091/arreglos`, sign in and open the developer tools: in Firefox, the “Storage” tab; in Chrome, “Application”. Look for the cookie and its `HttpOnly` and `SameSite` columns. In the console, type `document.cookie`: does `sesion` appear? Then use the “Salir” button.
7. Click “Back”. If you see the list, is it a new request or a page the browser had stored? Look at it in the server’s terminal and reload.

**To pick up again:** save the three files and `casos.txt`, and close the server.

## 5. The test that has to fail (35 min)

1. Open `test_sesiones.py`. `setUp` builds, before each test, a temporary database with one account, “prueba”. Read the two tests that are already there and the methods that help them. Why is the client created with `use_cookies=False`?
2. Write `test_salir`: it signs in, checks that the token gets in, signs out with it and checks that **the same token** no longer gets in.
3. Run the tests. The other two will fail, because they’re missing:

   ```sh
   python -m unittest -v test_sesiones
   ```

4. Does your test warn? **Predict** on which line it will fail. Then replace with `pass` the line in `cerrar` that deletes the row, and run it again. `test_salir` has to fail. If it passes, it’s looking at something else: check which token the last request sends.
5. **Put the line back** and run the tests again: `test_salir` has to pass.
6. Write `test_vencida`: it signs in, puts that session’s `vence_en` in the past with `self.cambiar_base(…)` and checks that the token doesn’t get in.
7. Write `test_mismo_mensaje`: it compares what is answered to an attempt with the account “prueba” and another password with what is answered to one with an account that doesn’t exist. Compare the code and also the text, `respuesta.text`.
8. **Before checking**, note which part you have most doubts about. Then run, without leaving `trabajo`:

   ```sh
   python ../laboratorio.py revisar
   ```

   It doesn’t use the server or your `arreglos.db`. It tests your application with other accounts and runs your tests four times: with your application as it is and with three parts broken on purpose. Having predicted a case wrong isn’t a mistake.
9. Create `pendientes.txt`, your list of pending items, and note what’s missing before other people use this application. At least two things: **HTTPS**, with `Secure` on the cookie, and **a full defence against CSRF**. Next to each one, what could happen while it’s missing. Add another that you noticed yourself.

**To pick up again:** save `test_sesiones.py`, `casos.txt` and `pendientes.txt`.

## 6. The garden’s tools (25 min)

On paper, no help. Fictional case: the code was written for the class.

A community garden lends out tools and keeps track of the loans with a Flask application. *Socia* is member, *cuenta* is account, *herramientas* are tools and *huerta* is garden. This is the part with the sessions:

```python
@app.post("/entrar")
def entrar():
    socia = comprobar(request.form.get("cuenta", ""), request.form.get("clave", ""))
    if socia is None:
        return render_template("entrar.html", error="No coinciden."), 422
    token = secrets.token_urlsafe()
    with conexion() as con:
        con.execute(
            "INSERT INTO sesiones (token, socia_id, vence_en) VALUES (?, ?, ?)",
            (token, socia["id"], momento(480)),
        )
    respuesta = redirect("/herramientas", 303)
    respuesta.set_cookie("huerta", token, max_age=480 * 60, httponly=True, samesite="Lax")
    return respuesta


def quien(token):
    return conexion().execute(
        "SELECT s.id, s.nombre FROM sesiones AS x JOIN socias AS s ON s.id = x.socia_id"
        " WHERE x.token = ?",
        (token,),
    ).fetchone()


@app.get("/herramientas")
def ver_herramientas():
    socia = quien(request.cookies.get("huerta"))
    if socia is None:
        return redirect("/entrar", 303)
    return render_template("herramientas.html", socia=socia)


@app.post("/salir")
def salir():
    socia = quien(request.cookies.get("huerta"))
    if socia is not None:
        with conexion() as con:
            con.execute("DELETE FROM sesiones WHERE socia_id = ?", (socia["id"],))
    respuesta = redirect("/entrar", 303)
    respuesta.delete_cookie("huerta")
    return respuesta
```

`comprobar` stores and compares password hashes, like yours. `momento(480)` gives the UTC time eight hours from now, and `conexion()` is the same as your application’s. There’s no other code that touches the sessions: nothing deletes rows on its own.

Benicio maintains it and wrote six statements:

1. “A session nobody closes stops working after eight hours, wherever the request comes from.”
2. “After signing out, the token used to sign out doesn’t get in again.”
3. “If someone takes a copy of today’s database, they can’t use the sessions that are open: what is stored is a hash.”
4. “If a member signed in on their phone and on the computer, signing out on one also ends the session on the other.”
5. “The cookie goes out with an attribute that asks the browser not to show it to the page’s JavaScript.”
6. “We have a test with `app.test_client()` that signs in, signs out, requests `/herramientas` and expects a 303. If someone replaces the `DELETE` line with `pass` by mistake, that test fails.”

Hand in:

- each statement, true or false, with the line that decides it; if it’s false, a request or a situation that shows it;
- the changes you’d make in the code and in the test, written out;
- which change you’d make first and why;
- whether statement 4 describes a fault or a decision, and what you’d ask the garden.

**To pick up again:** save your verdict before opening the solution.

## Saved output

This is real output from this lab, run by its `probar.sh` on 23 December 2026 on Ubuntu 24.04, with the solution’s application. What’s in square brackets, such as `[token]`, changes in each run; `[vencimiento]` is the expiry, `[SHA-256 del token]` is the token’s SHA-256 and `[segundos]` is seconds. Look at it only after predicting.

**A. The database and the accounts**, with `crear-base`, `crear-cuenta rsolis "Renata Solís"` and `cargar.py`:

```text
Listo. / Done.
```

```text
Contraseña:
Repeat for confirmation:
Lista la cuenta rsolis.
```

```text
arreglos / repairs: 3
```

If `rsolis` is already there, it says that the account exists and nothing was changed:

```text
Error: La cuenta rsolis ya existe. No se cambió nada.
```

**B. What was stored**, with `python mirar.py`. The program shows only the beginning of each hash:

```text
personas (usuario | nombre | rol | hash_clave)
  rsolis | Renata Solís | vive | scrypt:32768:8:1$[salt]…
  taller | Mantenimiento | mantenimiento | scrypt:32768:8:1$[salt]…
  cuaderno | Anotado en el cuaderno | vive | -
sesiones (hash_token | usuario | vence_en)
  total: 0
```

**C. An attempt that doesn’t match.** It came out the same with `rsolis` and another password, with `nadie` and with `cuaderno`. `mirar.py` went on saying `total: 0`:

```text
POST /entrar -> 422 UNPROCESSABLE ENTITY

<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width">
    <title>Entrar</title>
    <link rel="stylesheet" href="/static/estilos.css">
  </head>
  <body>
    <main>
      <h1>Entrar</h1>
      <p role="alert">La cuenta o la contraseña no coinciden.</p>
      <form method="post" action="/entrar">
        <p><label for="usuario">Cuenta</label> <input id="usuario" name="usuario" autocomplete="username" required></p>
        <p><label for="clave">Contraseña</label> <input id="clave" name="clave" type="password" autocomplete="current-password" required></p>
        <p><button>Entrar</button></p>
      </form>
    </main>
  </body>
</html>
```

**D. Signing in**, with `python pedir.py POST /entrar rsolis` and the right password:

```text
POST /entrar -> 303 SEE OTHER
Location: /arreglos
Set-Cookie: sesion=[token]; HttpOnly; Path=/; SameSite=Lax
```

After signing in twice, the two tokens were different, and there were two rows in the table:

```text
  [SHA-256 del token] | rsolis | [vencimiento]
  [SHA-256 del token] | rsolis | [vencimiento]
  total: 2
```

**E. Requesting the list** without a cookie. The same arrived with one letter changed, with an expired session and with the token after signing out:

```text
GET /arreglos -> 303 SEE OTHER
Location: /entrar
```

With the token:

```text
GET /arreglos -> 200 OK

<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width">
    <title>Arreglos de la cooperativa</title>
    <link rel="stylesheet" href="/static/estilos.css">
  </head>
  <body>
    <header>
      <p>Entraste como Renata Solís.</p>
      <form method="post" action="/salir"><button>Salir</button></form>
    </header>
    <main>
      <h1>Arreglos</h1>
      <ul>
        <li><a href="/arreglos/13">Portero eléctrico que no suena</a> (nuevo)</li>
        <li><a href="/arreglos/9">Canilla del patio que gotea</a> (en_curso)</li>
        <li><a href="/arreglos/7">Luz quemada en el pasillo</a> (cerrado)</li>
      </ul>
    </main>
  </body>
</html>
```

**F. Signing out**, first with `GET /salir` and then with `POST /salir`. The other session of `rsolis` went on getting in. In `Allow`, the order can change:

```text
GET /salir -> 405 METHOD NOT ALLOWED
Allow: POST, OPTIONS
```

```text
POST /salir -> 303 SEE OTHER
Location: /entrar
Set-Cookie: sesion=; Expires=Thu, 01 Jan 1970 00:00:00 GMT; Max-Age=0; Path=/
```

**G. The tests**, with the solution’s three:

```text
test_con_el_token (test_sesiones.Sesiones.test_con_el_token) ... ok
test_mismo_mensaje (test_sesiones.Sesiones.test_mismo_mensaje) ... ok
test_salir (test_sesiones.Sesiones.test_salir) ... ok
test_sin_cookie (test_sesiones.Sesiones.test_sin_cookie) ... ok
test_vencida (test_sesiones.Sesiones.test_vencida) ... ok

----------------------------------------------------------------------
Ran 5 tests in [segundos]s

OK
```

With `pass` instead of the line that deletes the row only one failed, `test_salir`. This is how it ends:

```text
AssertionError: 200 != 303

----------------------------------------------------------------------
Ran 5 tests in [segundos]s

FAILED (failures=1)
```

**H. In the browser**, with Chrome without a window: the cookie was listed with `HttpOnly` and `SameSite=Lax`, `document.cookie` returned an empty text and the “Salir” button led to `/entrar`. “Back” showed the list again without any request reaching the server, and reloading led to `/entrar`. It wasn’t tested in Firefox or in Safari.

> **Source:** [Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/), and the [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), are linked and read in part 1. The browser’s tools, from the same MDN page. Virtual environments, from the [Python tutorial](https://docs.python.org/3/tutorial/venv.html), which is only linked. The lab and the cases are our own.
