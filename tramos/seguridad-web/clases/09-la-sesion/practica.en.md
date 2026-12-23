---
original: bdec0b53cdc9
---
# Letting the server cut off the session

**Help allowed: documentation** in parts 1 to 6: the class’s texts, OWASP’s session guide and the Flask, Python and MDN documentation. Use them to look up how to write something, not to be given the tests or the fix ready-made. In part 7, **no help**. Everything is free and needs no account.

**Before checking** write what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence shows and something it does not.

The practice adds up to 180 minutes in seven parts. You can stop at the end of any of them; the best place to split it over two days is after part 3.

**If you have already built a session table,** for example in Software and web development, prepare the files, run part 1’s programs without doing the reading and start with part 2.

**What you need.** A terminal, a text editor and Python 3.10 or later. You need a connection only once, to install Flask, the tool the application is written with.

**The files.** Download the repository and copy the starting folder. Then set up a **virtual environment**: a folder, `.venv`, where Flask is installed without touching your system’s Python.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/09-la-sesion/inicial taller09
cd taller09
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`-m venv .venv` creates the environment, and `. .venv/bin/activate` activates it in that terminal. `pip` is Python’s installer, and `requirements.txt` says which version of Flask to install. If you close the terminal, go back to the folder and repeat only the line that activates it.

Without `git`, download the ZIP from the repository’s page and copy that folder by hand. On Windows, create the environment with `py -m venv .venv`, activate it with `.venv\Scripts\activate` and then type `python` where it says `python3`. We have not tested the practice on Windows or on a Mac: if something comes out different, note it down.

The minutes for each part do not include this setup.

| File | What it is |
| --- | --- |
| `taller/sesion_firmada.py` | Flask’s session, in a signed cookie. It is the one the application uses at the start |
| `taller/sesion_tabla.py` | The session in a table. It works and lacks rules: it is where you will write |
| `taller/ingreso.py` | The routes for signing in, signing out and changing the password. You will change one line |
| `taller/__init__.py` | The configuration. You will change two lines |
| `apoyo.py` | A test workshop with a temporary database, a clock that can be moved forward and browsers that can be copied |
| `ver_cookie.py` | Reads the signed cookie without the key |
| `momentos.py` | Tries a copy of the cookie at eight moments |
| `pruebas/test_sesion.py` | Two controls. Your tests are missing |
| `servir.py` | Optional: opens the workshop in the browser, with the local configuration |

Flask calls `reconocer` before each request and `terminar` after it; both are in `ingreso.py`. The first uses `leer` and the second, `escribir_cookie`. `g` is a place to note data while that request lasts, and `current_app.config` is the configuration.

The programs keep their names and messages in Spanish. The ones you will use most: `entrar` (sign in), `salir` (sign out), `cambio_de_clave` (password change), `leer` (read), `crear` (create), `escribir_cookie` (write the cookie), `navegador` (browser), `copiar` (copy), `adentro` (inside, that is, signed in), `reloj` (clock) and `adelantar` (move forward).

The case, the accounts and the data are fictional. The programs send requests to the application without opening any port.

**If something fails, do not go on to the next step.** Note down the command and the message.

- `No module named 'flask'`: the environment is not active, or it has not been installed.
- `No module named 'apoyo'` or `'taller'`: you are not in the `taller09` folder.
- `ensurepip is not available`: on Ubuntu and Debian, the `venv` module is installed separately, with the `python3-venv` package.
- `IndentationError` or `SyntaxError`: look at the line it points to and the one before.
- If `pip` cannot download, go on with the saved outputs, as explained below.

**If you cannot install Flask,** read the programs, write the predictions, the tests and the rules all the same, and compare with the outputs in the solution. In your report write “read”, not “run”.

## 1. A copy of the signed cookie (30 min)

Read two texts: “Sessions”, in [Flask’s Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#sessions), and “Session Expiration”, up to and including “Logout Button”, in [OWASP’s session guide](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Answer in your own words:

1. According to Flask, what can the person who has the cookie do with it, and what not?
2. According to OWASP, on which side is ending the session mandatory?
3. What does the timeout for lack of use not limit, if someone already has the cookie?

If the pages do not open, answer with the class’s readings and note that you did not check it against them.

4. Read `ver_cookie.py` and run `python3 ver_cookie.py`. Where does the signing key appear?
5. Look in `momentos.py` at how each of the eight moments is set up. `navegador("ana")` is a browser where Ana has already signed in, and `copiar()` makes another with the same cookies.
6. **Prediction.** Fill in the first column of this table before running it. The other two are for later. The first column of the program’s output is in Spanish; this is the same order:

   | Moment | Copy, with the signed cookie | Copy, with the table as it comes | Copy, with your rules |
   | --- | --- | --- | --- |
   | copied before signing in (`copiada antes de entrar`) | | | |
   | just signed in (`recién entró`) | | | |
   | 31 minutes without use (`31 minutos sin uso`) | | | |
   | 8 hours and 1 minute, with use (`8 horas y 1 minuto, con uso`) | | | |
   | signed out (`salió`) | | | |
   | changed the password (`cambió la clave`) | | | |
   | changed the password on the phone (`cambió la clave en el teléfono`) | | | |
   | signed out on the phone (`salió en el teléfono`) | | | |

7. Run `python3 momentos.py` and save the output in `firmada.txt`:

   ```sh
   python3 momentos.py > firmada.txt
   ```

   `>` sends the output to a file. Look at it with the editor. `entra` means it gets in, and `no entra`, that it does not.
8. After `salió`, Ana’s browser does not get in and the copy does. What changed in each?

**To pick up later:** keep the table and `firmada.txt`.

## 2. The table, as it comes (15 min)

1. Read `taller/sesion_tabla.py` and the `sesiones` table in `taller/esquema.sql`. What does the browser keep and what does the database keep?
2. In `taller/ingreso.py`, change `sesion_firmada` to `sesion_tabla` in this line:

   ```python
   from . import sesion_firmada as sesion
   ```

3. **Prediction.** Fill in the second column. Which rows will change merely because the table is used?
4. Run `python3 momentos.py > tabla.txt` and compare with `firmada.txt`. The first line has to say `sesion_tabla`.
5. One row got worse. Explain why it did not happen with the signed cookie.

**To pick up later:** keep `tabla.txt`.

## The workshop’s rules

From here on, for each rule: **first the test, then see it fail and only then the fix**. A test that fails before and passes after shows that it looks at that rule.

| Moment | Rule |
| --- | --- |
| At sign-in | The person receives a new identifier. The one that browser had stops working |
| Without use | The session ends if more than 30 minutes go by between one request and the next |
| Total time | It ends when more than 8 hours have gone by since they signed in, even if they are using it |
| At sign-out | That browser’s session ends, for a copy too. The account’s other browsers go on |
| When the password changes | All the account’s sessions end, copies included. Whoever changed it stays in, with a new identifier |
| The cookie, in production | The name starts with `__Host-`; it carries `Secure`, `HttpOnly`, `SameSite=Lax` and `Path=/`, and does not carry `Domain` |

Another application could decide on other times, or close everything at sign-out. These are this workshop’s and the ones the checker looks at.

In `sesion_tabla.py`, change only the content of `leer`, `entrar`, `salir`, `cambio_de_clave` and `escribir_cookie`. The table stays as it is.

## 3. A new identifier at sign-in (25 min)

1. In OWASP’s guide, read “Renew the Session ID After Any Privilege Level Change”. What has to be done with the previous identifier?
2. Read the two controls in `pruebas/test_sesion.py` and run:

   ```sh
   python3 -m unittest discover -s pruebas
   ```

   `unittest` comes with Python. `discover -s pruebas` looks for the files in that folder that start with `test` and runs their tests. Each dot is one that passed.
3. Write the test, inside the `Sesion` class. A browser without an account asks for a page and receives its cookie; it is copied; then Ana signs in. Check both things: that she is in and that the copy is not. `assertTrue` and `assertFalse` expect a true value and a false one.
4. **Prediction.** On which line will it fail? Run the tests and save the output:

   ```sh
   python3 -m unittest discover -s pruebas 2>> antes.txt
   ```

   `unittest` writes to standard error; `2>>` adds it to the end of the file. It has to say `FAIL`, on the copy’s line. If it says `ERROR`, the test broke off for another reason: correct it.
5. Fix `entrar` in `sesion_tabla.py`. `crear(cuenta_id)` makes a new session and saves the changes with `commit`. `g.sesion` is the row this browser already had, or `None`.
6. Run everything again. The two controls have to go on passing: Ana still reaches the page she wanted.

**To pick up later:** keep `sesion_tabla.py`, `test_sesion.py` and `antes.txt`. It is a good place to stop.

## 4. Two timeouts, without waiting (30 min)

`self.taller.reloj.adelantar(31 * MINUTO)` moves forward the time the application sees. There is no need to wait.

1. Write three tests:
   - after 29 minutes without use, Ana is still in; after another 31, she is not;
   - with a request every 20 minutes, she is still in at 7 hours and 40, and no longer at 8 hours and 1 minute;
   - one of your choice to show that an expired session does not stop her from signing in again.
2. **Prediction.** Which ones will fail? Run them with `2>> antes.txt`.
3. A test that moves forward 9 hours at once and sees that Ana does not get in: which of the two timeouts does it check?
4. Fix `leer`. The constants `SIN_USO` (without use) and `TOTAL`, and the columns `creada` and `usada`, are already there. An expired session is as if there were none: `leer` returns `None`, and does not update `usada`.
5. Run everything again.

**To pick up later:** keep both files.

## 5. Signing out and changing the password (30 min)

1. Write the tests for these two moments. For each, decide which browsers you need: the one that makes the change, a copy of it, another browser of Ana’s and one of Bruno’s. `ana.salir()` and `ana.cambiar_clave("ana")` send the requests.
2. Each test has to look at what is cut off **and** at what stays open. Which bad fix would pass if you looked only at what is cut off?
3. **Prediction.** Write which ones will fail and on which line. Run them with `2>> antes.txt`.
4. Fix `salir` and `cambio_de_clave`. In `salir`, the change in the database needs its `commit`: `con = abierta()`, and at the end `con.commit()`.
5. Someone suggests deleting, when the password changes, “all the sessions except mine”. Who would stay in?

**To pick up later:** keep both files.

## 6. What the browser is asked to do (25 min)

1. Fill in one row per attribute, with reading 3 or with [Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie) on MDN:

   | Attribute | What it limits | A case it does not prevent |
   | --- | --- | --- |

   They are `HttpOnly`, `Secure`, `SameSite=Lax` and the `__Host-` prefix.
2. Write the production test. `Taller()` uses the configuration in `taller/__init__.py`, and `ana.recibidas` is the list of `Set-Cookie` headers that arrived, each one whole. Look at the one from signing in and the one from signing out. `renglon.split("; ")` separates the attributes.
3. Write the test for the local configuration. `Taller(COOKIE_NOMBRE="sesion", COOKIE_SEGURA=False)` is the same one as in `servir.py`: Ana has to be able to sign in, without `Secure` and still with `HttpOnly`.
4. Run them with `2>> antes.txt`. Then fix `escribir_cookie` and the values of `COOKIE_NOMBRE` (cookie name) and `COOKIE_SEGURA` (secure cookie) in `taller/__init__.py`. `set_cookie` and `delete_cookie` accept `path`, `secure`, `httponly` and `samesite`. The cookie that deletes carries the same attributes: a browser rejects a `__Host-` one without `Secure` or without `Path=/`, even if it is for deleting it.
5. Run the tests and save the output in `despues.txt`, with `2> despues.txt`.
6. **Prediction.** Fill in the last column of the table of moments. In which rows will the copy still get in? Run `python3 momentos.py > reglas.txt` and compare.
7. **Break it on purpose.** Remove one of your rules and run the tests. Does the one you expected fail? Put it back.
8. Run the checker from `taller09`, with the environment active. It can take up to a minute:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/09-la-sesion/check.sh .
   ```

   On Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\09-la-sesion\comprobar.py .`

The checker works on a copy. First it tries your application with its own cases. Then it makes thirteen changes to it, one at a time, and with each one some test of yours has to fail: ten undo a rule and three close too much. A “Todo bien” (all fine) does not say that your predictions and your explanations are right.

Your tests look at the header the server sends. What a browser does with it you do not see here.

**Optional.** `python3 servir.py` opens the workshop at `http://127.0.0.1:8018`, only for your machine, and shows a random password for each account. It uses the local configuration, written at the start of the file. Stop it with Ctrl and C.

**To pick up later:** keep the files, `despues.txt`, `reglas.txt` and the checker’s output.

## 7. No help: the recording studio (25 min)

On paper. Fictional case. A recording studio books rooms with an application of its own. It wants a session to end if more than 1 hour goes by without use or more than 12 hours in total. These are the pieces of the program that matter; `ahora` (now), `creada` and `usada` are in seconds, and the `commit` calls are elsewhere:

```python
SIN_USO = 1 * 3600
TOTAL = 12 * 3600


def vigente(fila, ahora):
    return ahora - fila["usada"] <= SIN_USO or ahora - fila["creada"] <= TOTAL


def cambiar_clave(con, cuenta_id, clave_nueva, huella_actual):
    con.execute("UPDATE cuentas SET clave = ? WHERE id = ?", (clave_nueva, cuenta_id))
    con.execute("DELETE FROM sesiones WHERE cuenta_id = ? AND huella <> ?",
                (cuenta_id, huella_actual))


def quitar_coordinacion(con, cuenta_id):
    con.execute("UPDATE cuentas SET rol = 'integrante' WHERE id = ?", (cuenta_id,))


def puede_borrar_reservas(fila):
    return fila["rol"] == "coordinacion"
```

`vigente` says whether a session is still valid; `quitar_coordinacion` removes the coordination role and leaves the person as a member; `puede_borrar_reservas` says who can delete bookings. `fila` is the request’s row in `sesiones`. Its `rol` column is copied from the account at sign-in. It is 12:00, and Lía, who coordinates, has four rows:

| | Browser | `creada` | `usada` | `rol` |
| --- | --- | --- | --- | --- |
| A | her laptop | today 9:00 | today 11:50 | coordinacion |
| B | her phone | yesterday 23:30 | today 11:40 | coordinacion |
| C | the computer in the studio room | today 10:00 | today 10:05 | coordinacion |
| D | a tablet | yesterday 20:00 | yesterday 21:00 | coordinacion |

At 12:05, Lía changes the password from the laptop, because someone copied that laptop’s cookies at 9:30. At 12:10 she stops coordinating, and `quitar_coordinacion` is called.

Whoever wrote it noted: “There are two timeouts and both are tested: the test leaves a session 13 hours without use and afterwards it does not get in. When the password changes the other sessions are closed, so whoever has copied a cookie is locked out”.

Hand in:

- which rows get in at 12:00 according to the program and which ones should get in according to what the studio wants;
- who is still in at 12:06;
- who can delete bookings at 12:11, and two different fixes for that;
- a verdict on the note: which part is true and which conclusion does not follow;
- what you cannot know with what is here.

**To pick up later:** save your answer before opening the solution.
