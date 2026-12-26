---
original: b1fe836dab39
---
# A failure that explains itself and a retry that doesn’t duplicate

The practice adds up to 195 minutes in six parts. You can stop at the end of any of them: the “To pick up again” note says what to save.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

The case is fictional: a housing cooperative keeps track of its **repairs**. Whoever lives there sees their own on a page. A **simulated agent**, a program with no model, sees them all and can add one through the **API**, the addresses that answer in JSON for other programs. The page knows who you are from a **cookie**; the agent sends a **token** in the `Authorization` header. All that is already done. **A request** is always an HTTP request.

The application is in Spanish: *arreglo* is repair; *caso*, case; *cuenta*, account; *ruta*, path; *falla*, failure; *clave*, key, and in the sign-in form, password.

You need Python 3.10 or later, a browser and the Internet to install Flask once. After that, everything runs on your machine. The commands say `python3` until you activate the environment; on Windows, type `py`. If you can’t install it, use the **saved output** at the end: still write your code and your predictions before looking at it, and note “read”, not “ran”.

**If something fails** and it isn’t the failure you’re looking for, don’t go on to the next step. Note the command and the message, and look at “If something fails” in the README.

## 1. Read and prepare (30 min)

1. Read “Unhandled Exceptions” in [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/#unhandled-exceptions), from Flask. Note where the original error is left and what changes in debug mode.
2. Read “Data to exclude” in the [OWASP cheat sheet on logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html#data-to-exclude). Mark which things on the first list pass through an application with accounts and an API.
3. Read [§9.2.2 of RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2). Copy the two conditions that allow repeating a request that isn’t idempotent.
4. Get the lab. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings the repository; if you don’t have Git, download [the .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Go into `tramos/desarrollo-web/labs/12-cuando-algo-falla`, build your copy and go into it. `en` asks for the table and the messages in English:

   ```sh
   python3 laboratorio.py preparar en
   cd trabajo
   ```

   **From here on, everything runs in `trabajo`.**
5. Create a **virtual environment**, a folder with its own Python and its own packages, and activate it. On Linux and macOS:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   On Windows:

   ```sh
   py -m venv .venv
   .venv\Scripts\activate
   ```

   If you open another terminal, activate it there too. Install Flask 3.1.3 and the packages it needs, with the versions and the hashes in `requirements.txt`:

   ```sh
   python -m pip install -r requirements.txt
   ```

6. Create the database and start the server. Leave that terminal in view:

   ```sh
   python -m flask --app app crear-base
   python servir.py
   ```

   The first command shows the passwords of `vera` and `taller`, which are made up and change every time: note down the one for `vera`. It also stores the agent’s token in `token-agente.txt`. The second serves only your machine, at `http://127.0.0.1:8121`, without debug mode.

**New database.** You’ll need it in parts 3 and 4. It’s four steps: close the server with Ctrl-C, delete `arreglos.db`, run `crear-base` and start the server again. The data are made up; with real data it isn’t done like this.

**To pick up again:** save your notes. Next time, go into `trabajo`, activate the environment and run `python servir.py`.

## 2. The message and the log (45 min)

1. Sign in at `http://127.0.0.1:8121/entrar` with the account `vera` and a wrong password, `prueba-123`. Then with the right one. Open the three repairs on the list. Which one fails? Note what Vera sees and what appears in the server’s terminal.
2. In **another terminal**, in `trabajo` and with the environment activated, have the agent add a repair:

   ```sh
   python agente.py
   ```

3. The application already logs two events: a rejected sign-in (`entrada rechazada`) and a stored repair (`arreglo guardado`). **Predict** what you’ll find in the log and what shouldn’t be there. Look at it:

   ```sh
   python buscar.py
   ```

   Mark two secrets. Don’t copy those lines into your notes.
4. In `registro.py`, fix `anotar`. Each event carries the method, the path without what follows the `?`, the account (`usuario`) if it’s known, and whatever comes in `datos`. Nothing else from the request. The person is in `g.persona`, but may be missing: `g.get("persona")` returns `None` in that case.
5. Close the server and **delete `registro.jsonl`**. Why isn’t it enough to fix the function? If this were an application in use, what else would have to be changed?
6. In `fallas.py`, write inside `agregar_fallas` the function that handles `InternalServerError`. It has to:
   - build a `caso` that’s different for each failure, of at least four characters;
   - log **one** event with that `caso` and the original exception, with `anotar`;
   - answer 500. On a page, with `falla.html`; if the path starts with `/api/`, with JSON and two fields, `error` and `caso`;
   - show no internal detail.
7. In `templates/falla.html`, write the message. Vera has to know what to do now. Don’t promise anything that page can’t know.
8. Start the server, cause the failure again and look for it by its number:

   ```sh
   python buscar.py NUMBER
   ```

   Read the traceback from the bottom. Which function stopped, and with what value?
9. Fix that function in `app.py`, not the value: there may be more rows like it. Restart the server and check the three repairs.

Flask doesn’t notice changes in the code. **After touching a `.py` or a template, close the server and start it again.**

**To pick up again:** save `registro.py`, `fallas.py`, `falla.html` and the failure’s event.

## 3. The response that didn’t arrive (25 min)

1. Prepare a **new database**, but start the server with the practice option:

   ```sh
   python servir.py --demora 4
   ```

   That way, after storing a repair added through the API, the server waits four seconds before answering. The agent waits two.
2. Open `casos.txt` and fill in “expected” for cases 1 and 2: how many “Revisar los matafuegos” (check the fire extinguishers) repairs there will be.
3. Run the agent once. Read what it says. Then look at the database and the log:

   ```sh
   python agente.py
   python filas.py
   python buscar.py
   ```

   Fill in what you observed in case 1. Which line explains what happened? What does the server’s terminal say about that request, and why doesn’t that prove that the response arrived?
4. The agent has no response, so it tries again. Run `python agente.py` and fill in case 2.
5. Without looking at the reading: why isn’t it enough for the agent to ask for the list before repeating?

**To pick up again:** save `casos.txt` and the log lines.

## 4. One key per operation (50 min)

This is the contract you’re going to meet. The header is optional, because there are already programs that add repairs without it:

| What arrives | The server |
| --- | --- |
| No `Idempotency-Key` | Always stores, as it does now |
| A key that account hasn’t used | Stores and answers 201 |
| The same account, the same key and the same content | Doesn’t store. Answers 201 with the repair that was already there |
| The same account and the same key, with another title, detail or area | Doesn’t store. Answers 422 |
| The same key from another account | Stores: it’s another operation |

1. Fill in “expected” for cases 3 and 4 in `casos.txt`.
2. In `esquema.sql`, add to `arreglos` the column `clave_operacion`, a text that may be missing, and the UNIQUE constraint on `creado_por` and `clave_operacion`.
3. In `base.py`, change `guardar_arreglo` so that it receives the key. Have it **try to store** and, if the database rejects it, decide. The rejection arrives as `sqlite3.IntegrityError`. It may come from another of the table’s rules: in that case, let the exception go its way. Think about how it tells its caller about each of the three endings.
4. In `api.py`, read the header with `request.headers.get("Idempotency-Key")` and answer according to the contract. Have the log tell a stored repair from a retry. The delay only applies when something is stored.
5. In `agente.py`, have each operation carry its key:
   - before sending anything, it stores in `pendiente.json` a new key, `str(uuid.uuid4())`, with the data;
   - if that file is already there on starting, it uses that key and those data;
   - it sends the key in the header;
   - if no response arrived, or a code of 500 or above did, it leaves the file, says so and ends with 1;
   - with any other response, it deletes the file.
6. Prepare a **new database**, with `--demora 4`. Why does it have to be created again for the column to appear? Run the agent, look at `filas.py` and fill in case 3. Run it again and fill in case 4. What does the log say now?

**To pick up again:** save the four files, `casos.txt` and the output of `buscar.py`.

## 5. The tests of the retry (20 min)

1. Open `prueba.py` and `test_reintento.py`. Each test uses a new database and makes requests without a server, with Flask’s test client. `self.cargar(quien, clave, titulo)` adds a repair and returns the response; `self.cuantos()` counts the rows. To simulate a lost response, it’s enough not to use it.
2. Write three tests: the same request twice, the same key with another title and the same key from another account. In each one look at the code **and** the database.

   ```sh
   python -m unittest test_reintento
   ```

3. Remove for a moment the UNIQUE constraint from `esquema.sql`. If it was the table’s last line, remove the comma from the line before it too: otherwise all four fail with a syntax error. Predict which tests fail, run them and put it back.
4. **Before checking**, note which part you have most doubts about. Then run:

   ```sh
   python ../laboratorio.py revisar
   ```

   It uses another database and other accounts, in a temporary folder. It also breaks your server in four ways, to see whether your tests notice. It takes less than a minute.

**To pick up again:** save `test_reintento.py` and the output, and close the server.

## 6. The garden’s turns (25 min)

On paper, no help. Fictional case: the code was written for the class.

A community garden hands out watering turns (*turnos*), for a plot (*cantero*) and a day (*dia*). A program requests them like this; `pedir` returns `None` as the code if no response arrived:

```python
def reservar(datos):
    for intento in range(3):
        clave = str(uuid.uuid4())
        codigo, turno = pedir("POST", "/api/turnos", datos, {"Idempotency-Key": clave})
        if codigo is not None:
            return codigo, turno
    return None, None
```

On the server, the table and the function that stores. The header is mandatory: with no key, the route answers 400 before getting here.

```sql
CREATE TABLE turnos (
  id              INTEGER PRIMARY KEY,
  cantero         TEXT NOT NULL,
  dia             TEXT NOT NULL,
  creado_por      INTEGER NOT NULL REFERENCES personas (id),
  clave_operacion TEXT NOT NULL UNIQUE
);
```

```python
def guardar_turno(base, datos, persona, clave):
    anterior = base.execute("SELECT id FROM turnos WHERE clave_operacion = ?", (clave,)).fetchone()
    if anterior:
        return anterior["id"]
    numero = base.execute(
        "INSERT INTO turnos (cantero, dia, creado_por, clave_operacion) VALUES (?, ?, ?, ?)",
        (datos["cantero"], datos["dia"], persona["id"], clave),
    ).lastrowid
    base.commit()
    return numero
```

And what happens when something fails. `anotar` adds to the log the method, the path, the account and whatever it receives; `falla.html` shows the case and the reason (*motivo*):

```python
@app.errorhandler(InternalServerError)
def contestar_falla(error):
    original = error.original_exception or error
    caso = secrets.token_hex(4)
    anotar("falla", error=original, caso=caso, pedido=dict(request.headers))
    return render_template("falla.html", caso=caso, motivo=str(original)), 500
```

Bruno maintains it and wrote six sentences:

1. “If the first attempt’s response is lost, the second doesn’t create another turn: it travels with a key.”
2. “If two accounts send the same key, each one gets its own turn.”
3. “Two requests with the same key that arrive at once can’t leave two turns in the database.”
4. “With the case number the person sees, you can find the full error in the log.”
5. “The person never sees an internal detail: the page only has a message.”
6. “The log can be sent to another team as it is: it has nothing that lets anyone in.”

Hand in:

- each sentence, true or false, with the line that decides it; if it’s false, an example that shows it;
- the changes you’d make to the code, written out;
- for sentence 3, what each of the two requests sees;
- which change you’d make first and why.

**To pick up again:** save your ruling before opening the solution.

## Saved output

This is real output from this lab, run by its `probar.sh` on December 26, 2026, on Ubuntu 24.04. `[…]` marks what was cut or changes on each run: times, keys, case numbers. Look at it only after predicting.

**A. Part 1, the database**, with `python -m flask --app app crear-base`:

```text
vera    […]
taller  […]
agente  token-agente.txt
```

**B. Part 2, what Vera receives** when opening repair 3, before your changes:

```text
<!doctype html>
<html lang=en>
<title>500 Internal Server Error</title>
<h1>Internal Server Error</h1>
<p>The server encountered an internal error and was unable to complete your request. Either the server is overloaded or there is an error in the application.</p>
```

**C. Part 2, the server’s terminal** at that moment, last lines only:

```text
ValueError: time data '2026-12-05 11:40' does not match format '%Y-%m-%d %H:%M:%S'
127.0.0.1 - - […] "GET /arreglos/3 HTTP/1.1" 500 -
```

**D. Part 2, the agent**, with `python agente.py`:

```text
cargar 201 4
```

**E. Part 2, the log as it comes**, with `python buscar.py`. The real token was there in full; it’s covered here:

```text
[…] | INFO | entrada rechazada | metodo=POST | cabeceras={[…]} | formulario={'usuario': 'vera', 'clave': 'prueba-123'}
[…] | INFO | arreglo guardado | arreglo=4 | metodo=POST | cabeceras={[…] 'Authorization': 'Bearer […]', […]} | formulario={}
```

**F. Part 2, the log** with the solution, after repeating the same steps:

```text
[…] | INFO | entrada rechazada | metodo=POST | ruta=/entrar | cuenta=None
[…] | ERROR | falla | metodo=GET | ruta=/arreglos/3 | cuenta=vera | caso=[…]
[…] | INFO | arreglo guardado | metodo=POST | ruta=/api/arreglos | cuenta=agente | arreglo=4
```

**G. Part 2, the case**, with `python buscar.py NUMBER`:

```text
hora: […]
nivel: ERROR
suceso: falla
metodo: GET
ruta: /arreglos/3
cuenta: vera
caso: […]
error: Traceback (most recent call last):
[…]
  File "[…]app.py", line 22, in fecha_corta
    return datetime.strptime(creado_en, "%Y-%m-%d %H:%M:%S").strftime("%d/%m/%Y")
[…]
ValueError: time data '2026-12-05 11:40' does not match format '%Y-%m-%d %H:%M:%S'
```

**H. Part 3, the agent** with the delayed server:

```text
cargar: sin respuesta / no answer: timed out
```

**I. Part 3, the database and the log** after that run, with `python filas.py` and `python buscar.py`:

```text
1 | Luz quemada en la escalera | persona 1 | clave: sin columna / no column
2 | Canilla que gotea | persona 1 | clave: sin columna / no column
3 | Baldosa floja | persona 1 | clave: sin columna / no column
4 | Revisar los matafuegos | persona 3 | clave: sin columna / no column
```

```text
[…] | INFO | arreglo guardado | metodo=POST | ruta=/api/arreglos | cuenta=agente | arreglo=4
```

**J. Part 3, the database** after the second run:

```text
1 | Luz quemada en la escalera | persona 1 | clave: sin columna / no column
2 | Canilla que gotea | persona 1 | clave: sin columna / no column
3 | Baldosa floja | persona 1 | clave: sin columna / no column
4 | Revisar los matafuegos | persona 3 | clave: sin columna / no column
5 | Revisar los matafuegos | persona 3 | clave: sin columna / no column
```

**K. Part 3, the server’s terminal**, after both:

```text
127.0.0.1 - - […] "POST /api/arreglos HTTP/1.1" 201 -
127.0.0.1 - - […] "POST /api/arreglos HTTP/1.1" 201 -
```

**L. Part 4, the agent with a key**, the first time and the second:

```text
cargar: queda pendiente / still pending: timed out
```

```text
cargar 201 4
```

**M. Part 4, the database and the log** after both runs:

```text
1 | Luz quemada en la escalera | persona 1 | clave: None
2 | Canilla que gotea | persona 1 | clave: None
3 | Baldosa floja | persona 1 | clave: None
4 | Revisar los matafuegos | persona 3 | clave: […]
```

```text
[…] | INFO | arreglo guardado | metodo=POST | ruta=/api/arreglos | cuenta=agente | arreglo=4 | clave=[…]
[…] | INFO | reintento reconocido | metodo=POST | ruta=/api/arreglos | cuenta=agente | arreglo=4 | clave=[…]
```

**N. The agent with the server stopped**, which also leaves the operation pending. The error number changes with the system:

```text
cargar: queda pendiente / still pending: <urlopen error [Errno 111] Connection refused>
```

**O. Part 5, without the UNIQUE constraint:** `test_mismo_pedido` and `test_otro_contenido` fail; the other two pass.

> **Source:** linked and read in part 1: [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/), by Flask, from Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt); the [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en), and [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), which is only linked. The contract in part 4 follows [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Idempotency-Key), [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.en), with changes. Virtual environments, from the [Python tutorial](https://docs.python.org/3/tutorial/venv.html), which is only linked. The lab and the cases are our own.
