---
original: 340301296cb5
---
# The same code, another folder

The practice adds up to 200 minutes in six parts. You can stop at the end of any of them: the “To pick up again” note says what to save. A good place to split it over two days is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

The case is fictional: a housing cooperative notes on a page the **repairs** that need doing. The application is in Spanish: its word for repair is *arreglo*; `/entrar`, `/salir` and `/estado` are sign in, sign out and status; `titulo`, `detalle` and `sector` are title, detail and area; `usuario` and `clave` are account and password. **A request** is always an HTTP request. The application already works: it has accounts, sessions and a SQLite database. You don’t add features to it; you get it ready for someone else to install.

You need Python 3.10 or later, Git, a browser and the Internet to download the packages. Everything runs on your machine, and it’s **not published on the Internet**: the application lacks HTTPS and other defences. The commands are for Linux and macOS; where they change, the PowerShell one, for Windows, is there too. There, `python3` is `py`. If you can’t install it, use the **saved output** at the end: still write your code and your predictions before looking at it, and note “read”, not “ran”.

**If something fails,** don’t go on to the next step. Note the command and the message, and look at “If something fails” in the lab’s README.

## 1. Read and separate (30 min)

1. Read “Configuring from Environment Variables” in Flask’s [Configuration Handling](https://flask.palletsprojects.com/en/stable/config/). Copy the sentence that says which boolean values it accepts and the one that says what Python does with a text that isn’t empty.
2. Read [Config](https://12factor.net/config), from The Twelve-Factor App. Note the test it proposes for knowing whether the configuration is well separated.
3. Read “Running” and “Binding Externally” in Flask’s [Waitress](https://flask.palletsprojects.com/en/stable/deploying/waitress/) page. What happens if `--host` isn’t written? In the practice you won’t use that page’s command, but the `serve` function, which has the same options.
4. Get the lab. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings the repository. Go into `tramos/desarrollo-web/labs/14-configuracion-y-puesta-en-marcha` and build your copy. `en` asks for the table and the messages in English:

   ```sh
   python3 laboratorio.py preparar en
   cd trabajo/cooperativa
   ```

   `trabajo/cooperativa` is a new Git repository, with one commit. **Until part 4, everything runs there.**
5. Create a **virtual environment**, a folder with its own Python and its own packages; activate it and install what `requirements.txt` says:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

   In PowerShell, the second command is `.venv\Scripts\Activate.ps1`. If you open another terminal, activate it there too.
6. These eight things are in the code today. Look for each one in `configuracion.py`, `app.py`, `sesiones.py`, `servir.py` and the templates. For each one, decide whether it changes from one installation to another or is part of the application, and why: the path of the database; the port; the minutes a session lasts; whether the cookie carries `Secure`; whether the cookie carries `HttpOnly`; the maximum length of a title; the order of the list; and which address it listens on, which isn’t written yet.

**To pick up again:** save your notes and your list. Next time, go into `trabajo/cooperativa` and activate the environment.

## 2. The configuration (45 min)

The cooperative decided this:

| Variable | Required? | What it accepts | In the dictionary |
| --- | --- | --- | --- |
| `ARREGLOS_DATABASE` | Yes | A full path. The file may not exist yet | `DATABASE`, text |
| `ARREGLOS_PUERTO` | Yes | A whole number from 1 to 65535: the port | `PUERTO`, number |
| `ARREGLOS_COOKIE_SECURE` | Yes | `true` or `false` | `COOKIE_SECURE`, `True` or `False` |
| `ARREGLOS_MINUTOS_DE_SESION` | No: if missing, 480 | A whole number from 1 to 1440: the session’s minutes | `MINUTOS_DE_SESION`, number |

1. In your own words: why is `ARREGLOS_COOKIE_SECURE` required and the minutes aren’t? Think about who notices if the default value wasn’t the one that was needed.
2. Open `../comprobaciones.txt`, your table of checks. **Before going on**, complete “expected” in the eleven lines. You’ll check them in parts 2 to 5. From here on, don’t change any “expected”.
3. In `configuracion.py`, rewrite `leer(entorno)`. It receives a dictionary with the variables and returns another one with the four values, each with its type. If something required is missing, is empty or is no good, it ends with a message that **names the variable**. Ending with `sys.exit` or with an exception both count.
4. Test it without touching your terminal, with a dictionary written by hand:

   ```sh
   python -c "from configuracion import leer; print(leer({'ARREGLOS_PUERTO': '8141'}))"
   ```

   Change the dictionary and also check 1 and 2 of your table. In 2, the rest of the variables have to be right.
5. Reading a value isn’t using it. Two of the four are still fixed in another file. Find them and make them come from the configuration. In a route in `app.py` it’s in `app.config["…"]`; in `sesiones.py`, in `current_app.config["…"]`, which is imported from `flask`.
6. In `test_app.py`, write `test_cookie_secure`. It has to look at the `Set-Cookie` header with the test client and fail if the application pays no attention to the configuration, **for either of the two values**. `self.cliente(secure=True)` and `self.entrar(cliente)` are already done. Run them all:

   ```sh
   python -m unittest
   ```

7. Break it on purpose: put a fixed `secure=False` back in `app.py`. Predict which test fails and run them. Try a fixed `secure=True` too. Then leave the configuration’s value and complete 3.
8. Save the change in a commit. First, look at what’s going in:

   ```sh
   git status
   git add configuracion.py app.py sesiones.py test_app.py
   git diff --staged
   git commit -m "Read the configuration from the environment"
   ```

**To pick up again:** the commit is enough. Save your table separately.

## 3. Serve, warn and fail (35 min)

1. In `servir.py`, change the last line: show which database is going to be used and call `serve` with the application, the configuration’s port and `127.0.0.1`. The address stays fixed in the code, on purpose: this application isn’t ready for others to reach it. **Don’t run it until you’ve written the address.**
2. Run `python servir.py` without setting any variable. What does your message name? Then set them, create the database and start the server:

   ```sh
   export ARREGLOS_DATABASE="$PWD/arreglos.db"
   export ARREGLOS_PUERTO=8141
   export ARREGLOS_COOKIE_SECURE=false
   python crear_base.py
   python servir.py
   ```

   `$PWD` is the folder you’re in. In PowerShell:

   ```powershell
   $env:ARREGLOS_DATABASE = "$PWD\arreglos.db"
   $env:ARREGLOS_PUERTO = "8141"
   $env:ARREGLOS_COOKIE_SECURE = "false"
   ```

   Waitress doesn’t show each request. Leave that terminal in view.
3. In **another terminal**, in `trabajo/cooperativa`, with the environment activated, run `escucha.py`. It tries the port on `127.0.0.1` and on the address your machine has on its network, without showing it. Complete 8: `si` is yes. If it says `sin_dato`, your machine isn’t on any network: note that.

   ```sh
   python ../escucha.py 8141
   ```

4. `/estado` always answers the same. Change it so that it reads a row from `arreglos` and answers 503 if the database fails. The error to catch is `sqlite3.Error`. The response says that the database isn’t answering and nothing else. Close the server with Ctrl-C, start it again and request it from the other terminal. Complete 4:

   ```sh
   python ../pedir.py 8141 GET /estado
   ```

5. Without closing the server, rename the database, `mv arreglos.db guardada.db`, and make these two requests. Complete 5, 6 and 7:

   ```sh
   python ../pedir.py 8141 GET /estado
   python ../pedir.py 8141 POST /entrar usuario=taller clave=solo-para-practicar
   ```

   Compare what the visitor received with what appeared in the server’s terminal. Then give it back its name, `mv guardada.db arreglos.db`, and check that `/estado` recovers without a restart.
6. Why isn’t `SELECT 1` enough? Look for a case in which `/estado` would say everything works and the list would give an error.
7. Close the server and look at `git status`. There’s a file that mustn’t go into any commit. Add to `.gitignore` a rule that works for any database, not just this one. Then save the three files you changed in a commit, or in more than one.

**To pick up again:** `git status` has to be clean. This is a good place to stop.

## 4. A clean folder (40 min)

1. Read the application’s `README.md` without correcting it. **Predict** at which step someone who follows only that will get stuck.
2. Open a **new terminal**, without activating any environment or setting any variable. Go into `trabajo` and clone:

   ```sh
   git clone cooperativa limpia
   cd limpia
   ```

   Before going on, run `ls -a` (in PowerShell, `ls -Force`). What did `cooperativa` have that isn’t here?
3. Follow the README to the letter. Each time something doesn’t work, or you have to use something the README doesn’t say, note a row: **step, what happened, what I had to guess**. Solve it and carry on until you see the list of repairs.
4. Correct the README in `cooperativa`, not in the clone. It has to have, with the commands to copy and in the order they’re used: what’s needed before starting, installing, **setting each required variable** and what each of the four accepts, creating the database, running the tests, serving, and which account to sign in with. Also warn that it isn’t ready to be published. Save it in a commit.
5. Close the previous clone’s server with Ctrl-C. New terminal, new clone: `git clone cooperativa limpia-2`. Follow the corrected README without opening any other file. If you guessed something, go back to step 4 and use another clone. You’re done when the list of what had to be guessed is empty.
6. In that last clone, after doing everything, run this and complete 11:

   ```sh
   git status --porcelain
   ```

   It shows one line for each changed or untracked file, and nothing if there are none.

**To pick up again:** save the list of what you guessed and the name of the last clone. Close the servers.

## 5. Two instances (30 min)

Everything happens in the last clone, with two terminals, the environment activated in both and **the same code**.

1. In the first, instance one: database `uno.db`, port 8141. In the second, two: database `dos.db`, port 8142. In each one, set the three variables, create the database and start the server.
2. In a **third terminal**, in the clone, add a repair in one and request both lists. Complete 9 and 10 with the total each one shows:

   ```sh
   python ../pedir.py 8141 POST /arreglos --como taller titulo="Puerta que no cierra" detalle="Roza abajo." sector="Entrada"
   python ../pedir.py 8141 GET /arreglos --como taller
   python ../pedir.py 8142 GET /arreglos --como taller
   ```

3. Now with the browser. Sign in at `http://127.0.0.1:8141/entrar` with the account `taller` and the password `solo-para-practicar`. In another tab, sign in at `http://127.0.0.1:8142/entrar`. **Predict** what you’ll see on going back to the first and reloading `/arreglos`. Then do it. Did the databases mix? What was shared?
4. Rename `uno.db` and request `/estado` on both ports. What does that show about the two instances? Give it back its name.
5. **Before reviewing**, note which part gives you the most doubts. Close the servers, go back to `trabajo/cooperativa`, with its environment activated, and run:

   ```sh
   python ../../laboratorio.py revisar
   ```

   It starts no servers and doesn’t use your databases. It clones your repository and looks in the README for what part 4 asks; whether it’s enough for someone else was shown by your last clone. Having predicted wrongly isn’t a mistake.

**To pick up again:** save `comprobaciones.txt` and the checker’s output.

## 6. The allotment’s turns (20 min)

On paper, without help. Fictional case: the code was written for the class.

A community allotment shares out its watering turns, *turnos*, with an application like yours. `configuracion.py`:

```python
def leer(entorno):
    return {
        "DATABASE": entorno.get("HUERTA_DATABASE", "turnos.db"),
        "PUERTO": int(entorno["HUERTA_PUERTO"]),
        "COOKIE_SECURE": bool(entorno.get("HUERTA_COOKIE_SECURE", "false")),
    }
```

The end of `servir.py`, and the status route, which answers “fine”:

```python
if __name__ == "__main__":
    config = leer(os.environ)
    serve(create_app(config), port=config["PUERTO"])
```

```python
    @app.get("/estado")
    def estado():
        return "bien\n"
```

The rest is the same as your application: `crear_base.py` uses the same `leer`, and on signing in `set_cookie` is called with `secure=app.config["COOKIE_SECURE"]`. There are two differences: `base.py` opens the database with `sqlite3.connect(current_app.config["DATABASE"])`, and in `sesiones.py` the session’s length is fixed.

Malena maintains it and wrote six sentences:

1. “With `HUERTA_COOKIE_SECURE=false`, the cookie goes out without `Secure`.”
2. “If `HUERTA_PUERTO` is missing, it doesn’t start and the error names the variable.”
3. “If `HUERTA_DATABASE` is missing, `servir.py` doesn’t start.”
4. “The program makes the server listen only on `127.0.0.1`.”
5. “Two instances started from the same folder, with another port and without `HUERTA_DATABASE`, use the same database.”
6. “If `/estado` answers 200, the database is answering.”

Hand in:

- each sentence, true or false, with the line that decides it; if it’s false, what happens instead;
- the changes you’d make in the code, written out;
- which change you’d make first and why;
- how you’d check sentence 1 without opening a browser.

**To pick up again:** save your verdict before opening the solution.

## Saved output

They’re from the lab’s test, run in CI on 26 December 2026 with Ubuntu 24.04, Python 3.12.3, Flask 3.1.3 and Waitress 3.0.2, and with the solution’s code. Your program’s messages may use other words. **They show the answers to your table:** complete “expected” before going on.

**Part 2.** `leer` with only the port:

```text
Missing: ARREGLOS_DATABASE, ARREGLOS_COOKIE_SECURE. See “Configure” in the README.
```

With the three required ones and `ARREGLOS_COOKIE_SECURE=False`:

```text
ARREGLOS_COOKIE_SECURE has to be true or false.
```

`Set-Cookie` with `true` and then with `false`. The token was replaced with `…`:

```text
sesion=…; Secure; HttpOnly; Path=/; SameSite=Lax
sesion=…; HttpOnly; Path=/; SameSite=Lax
```

The tests, with the time replaced:

```text
Ran 4 tests in …s

OK
```

**Part 3.** `servir.py` without variables, `crear_base.py`, and `servir.py` with all three:

```text
Missing: ARREGLOS_DATABASE, ARREGLOS_PUERTO, ARREGLOS_COOKIE_SECURE. See “Configure” in the README.
Listo / Done: 2 personas, 3 arreglos.
http://127.0.0.1:8141 with the database /…/cooperativa/arreglos.db
```

`escucha.py`:

```text
127.0.0.1: si
la otra dirección / the other address: no
```

`/estado`, with the database in its place and then renamed:

```text
GET /estado -> 200 OK

en marcha
```

```text
GET /estado -> 503 SERVICE UNAVAILABLE

la base no contesta
```

`POST /entrar` with the database renamed, and the last line of the error in the server’s terminal:

```text
POST /entrar -> 500 INTERNAL SERVER ERROR

<!doctype html>
<html lang=en>
<title>500 Internal Server Error</title>
<h1>Internal Server Error</h1>
<p>The server encountered an internal error and was unable to complete your request. Either the server is overloaded or there is an error in the application.</p>
```

```text
sqlite3.OperationalError: unable to open database file
```

**Part 4.** Where the initial README gets stuck. In the last clone, `git status --porcelain` showed nothing:

```text
ModuleNotFoundError: No module named 'waitress'
```

**Part 5.** Adding one in the first, and the total each one shows, 8141 first. Of the page, only that line:

```text
POST /arreglos -> 303 SEE OTHER
Location: /arreglos
```

```text
GET /arreglos -> 200 OK
<p>Total: 4. <a href="/arreglos/nuevo">Cargar uno</a></p>
```

```text
GET /arreglos -> 200 OK
<p>Total: 3. <a href="/arreglos/nuevo">Cargar uno</a></p>
```

In Chrome 158, signing in to the second and going back to the first led to `/entrar`. There was only one cookie.

> **Source:** [Configuration Handling](https://flask.palletsprojects.com/en/stable/config/) and [Waitress](https://flask.palletsprojects.com/en/stable/deploying/waitress/), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt), and [Config](https://12factor.net/config), by Adam Wiggins and contributors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), are linked and read in part 1. Virtual environments, from the [Python tutorial](https://docs.python.org/3/tutorial/venv.html), which is only linked. The lab and the cases are our own.
