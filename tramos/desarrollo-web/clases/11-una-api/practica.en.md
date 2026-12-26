---
original: c201af328c6b
---
# An API for the repairs

The practice adds up to 220 minutes in seven parts. You can stop at the end of any of them: the “To pick up again” note says what to save. The best place to leave it for another day is the end of part 4: by then the API is complete and only the clients are missing.

**Help allowed: documentation** in parts 1 to 6: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 7, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

The case is fictional: a housing cooperative keeps track of its **repairs**. Residents ask for a repair and see their own. Maintenance sees them all and changes the status. The pages are already made, with accounts, sessions and permissions. What’s missing is the API, for a button on the page and for a **simulated agent**: a program that decides with two written rules, without any model. **A request** is always an HTTP request.

The application is in Spanish: *arreglo* is a repair, and `titulo`, `detalle`, `sector` and `estado` are title, detail, area and status. A status can be `nuevo`, `en_curso` or `cerrado`: new, in progress or closed. In the contract, `nadie` is nobody, `vive` is a resident, `mantenimiento` is maintenance and `token-falso`, a fake token.

You need Python 3.10 or later, a browser and the Internet to install Flask once. After that, everything runs on your machine. If you can’t install it, use the **saved outputs** at the end: still write the contract, the code and your predictions before looking at them, and note “read”, not “ran”.

**If something fails,** don’t go on to the next step. Write down the command and the message, and look at “If something fails” in the README.

## 1. Read and prepare (30 min)

1. Read “Returning API Errors as JSON” in [Flask’s documentation](https://flask.palletsprojects.com/en/stable/errorhandling/#returning-api-errors-as-json). What arrives if nobody deals with the errors, and why is it no use to a program?
2. Read “Validate content types” and the “HTTP Return Code” table in [OWASP’s cheat sheet on REST services](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html). Copy what it says about 400, 401, 403 and 415. Which of this class’s codes isn’t in that table?
3. Get the lab. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings the repository; if you don’t have Git, download [the .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Go into `tramos/desarrollo-web/labs/11-una-api`, build your copy and the virtual environment, the folder where this application’s packages are installed without mixing with others:

   ```sh
   python3 laboratorio.py preparar en
   cd trabajo
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

   On Windows, `py` instead of `python3`, and `.venv\Scripts\activate` to activate the environment. **From here on, everything runs in `trabajo`, with the environment activated.**
4. Create the database:

   ```sh
   python -m flask --app app crear-base
   ```

   It shows three made-up accounts with their passwords, generated at random on your machine. **Write them down: they aren’t shown again.** The agent has no password: its token was left in `token-agente.txt`. Open that file. Is that text in the database? Look for the answer in `huella`, in `cuentas.py`.
5. Start the server, only for your machine and without debug mode, and keep that terminal in view:

   ```sh
   python -m flask --app app run --host 127.0.0.1 --port 8111
   ```

   Open `http://127.0.0.1:8111/arreglos`, sign in as `vera` and then as `taller`. What does each one see? In repair 2, which piece of someone else’s data does `taller` see?
6. Look at `permisos.py`. It has the `PERMISOS` table, the function `puede`, which denies whatever isn’t listed, and `pedir_arreglo`, which answers 404 or 403. In `app.py`, `controlar` runs before each request. What does it do with a route that isn’t in `ACCIONES`?

**To pick up again:** save the passwords and close the server with Ctrl-C. Next time, go into `trabajo` and activate the environment; there’s no need to install or create the database again.

## 2. The contract (30 min)

Nothing gets programmed yet.

1. Open `contrato.txt`. At the top is what’s already been agreed. Complete the four operations: what each one receives, what it returns if it goes well and which codes it can fail with.
2. Complete the code for the 16 cases. Decide each one with the four questions in the second reading, in order. The agent sees all the repairs and can add one, but doesn’t change the status of any.
3. Add two cases of your own, 17 and 18, that don’t repeat an earlier request. Choose something you have doubts about.
4. The contract can be run: `test_contrato.py` makes one request per line, each with a new database, and compares the code. **Predict** which ones will pass now, when there’s no API. Then:

   ```sh
   python -m unittest test_contrato
   ```

5. Some passed without you writing a line. Which ones? Who answered, and what does it show, then, that a test passes before you program?

**To pick up again:** save `contrato.txt`. From here on, don’t change a code so that a test passes: if you change your mind, write down why.

## 3. Who is asking (25 min)

1. In `cuentas.py`, write `persona_del_token`. It’s almost the same as `persona_de_la_sesion`, which is above it: the table changes, and the token comes as a parameter. The `tokens` table has the hash, not the token.
2. Write `quien_pide`. If the request brings the `Authorization` header, the token decides; if it doesn’t, the cookie. `request.headers["Authorization"]` returns the whole text, `Bearer` included. What has to happen if it says something else, for example `Basic`?
3. If a fake token arrives together with a good cookie, what does your function do? Write why it’s not a good idea to try the cookie then.
4. In `permisos.py`, add the role `agente` to the `PERMISOS` table. Three actions, and on which repairs.
5. Where is it written that the agent **can’t** change a status?

**To pick up again:** save both files.

## 4. The four operations (55 min)

In `api.py`, inside `agregar_api`, with the same indentation as `contestar_error`. Use the functions that are already imported: they’re the pages’ own.

1. **List.** Write `GET /api/arreglos`, which returns `{"arreglos": [...]}` with what `visibles()` gives. Before that, write the function that chooses the fields that go out. Which two pieces of someone else’s data does the query in `base.py` bring?
2. Run `test_contrato`. Case 1 gives 403. Why, if the agent can list? Fix it in `permisos.py`. Do the same with each route you add.
3. **The 401.** `contestar_error` already builds the errors in JSON, but it’s missing the header the standard requires in a 401. Add it with `respuesta.headers["WWW-Authenticate"] = …`. Start the server and look at the two responses:

   ```sh
   python pedir.py GET /api/arreglos
   python pedir.py GET /api/arreglos --token
   ```

   `pedir.py` makes a request and shows what arrived. `--token` sends the agent’s. Look for any contact data in what arrived: there mustn’t be any.
4. **View.** It’s one line, with `pedir_arreglo`.
5. **Create.** With `request.get_json()`, `limpiar`, `buscar_errores` and `guardar_arreglo`. Return the stored repair, with 201. OWASP also asks for the address of what was created, in the `Location` header: `url_for` builds it. Add it.
6. Run `test_contrato`. With the rules as they came, case 9 gives 500. Read the last line of the error. Why did it never happen with the form? Correct it in `reglas.py`, which belongs to both: a field that isn’t text gives 422, and the page has to carry on the same. Turning everything into text with `str()` doesn’t meet the contract. Why not?
7. And if the JSON is read fine, but isn’t an object, like `[]`? Decide it with the contract.
8. **Change the status.** Ask about the permission first and look at the body afterwards. The valid statuses are in `ESTADOS`.
9. All 18 cases have to pass. But a code doesn’t say everything. In `test_api.py` there’s an example test; write three:
   - each repair’s fields are the contract’s, and no others;
   - the 401 brings `WWW-Authenticate`;
   - after the agent’s 403, the repair is still as it was.

   ```sh
   python -m unittest test_api
   ```

10. **Check that they warn you.** For each one, break the API on purpose, see that test fail and put it right again. For example, return `dict(arreglo)`.

**To pick up again:** save everything. The API is finished here: it’s the best point to continue another day.

## 5. The button (30 min)

1. Read “Checking response status” in [Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch#checking_response_status), on MDN. Does a 404 make `fetch` fail?
2. Start the server, sign in as `taller` and open repair 2. Press “Marcar en curso” (mark as in progress). What does the message say? What does the status say, and what does it say if you reload?
3. Look at the server’s terminal or the “Network” panel of the developer tools. Which code arrived? Look for the cause in `static/estado.js` and correct it.
4. Put on the page the status the server **returned**, with `textContent`, instead of assuming it.
5. Now open the list in another tab and press “Salir” (sign out). Go back to the first one, without reloading. **Predict** what the message will say and press the button. Make the message tell the truth: if the request didn’t go well, it should show the code and the error the API sent.
6. Sign in again, open repair 2 and close the server. Press the button. What can the page claim about the change? Catch that case.
7. How did the API know you were `taller`, if the JavaScript doesn’t send any credential? What could anyone who opens the page do if you put the agent’s token there?

The browser may keep a copy of `estado.js`. After changing it, reload the page.

**To pick up again:** save `static/estado.js`.

## 6. The agent (30 min)

1. Read `agente.py`. What are its two rules? Which fields does it read from each repair? The second rule attempts something it can’t do, on purpose.
2. With the server open, run `python agente.py`. How does it differ from what `fetch` did with a 401?
3. In `pedir`, add the header with the token, which `leer_token()` gives. **Predict** how many lines it will show before stopping, and run it.
4. Catch `HTTPError` so that `pedir` always returns the code and what arrived. Run it again. Why does it now say “ya estaba” (it was already there)?
5. Open the list as `taller` and look for the agent’s repair. Whose name is it under, and who decided that?
6. **Three changes in the API.** First complete this table, without trying anything:

   | Change in what the API returns | The button? | The agent? | `test_contrato`? | `test_api`? |
   | --- | --- | --- | --- | --- |
   | `prioridad` (priority) is added | | | | |
   | `titulo` is renamed `nombre` | | | | |
   | `estado` is renamed `situacion` | | | | |

   Make each change in the function that chooses the fields, restart the server, try both clients and the tests, and leave everything as it was. Which of the failures gives no error at all?
7. **Before checking**, write down which part you have most doubts about. Then run, without leaving `trabajo`:

   ```sh
   python ../laboratorio.py revisar
   ```

   It uses another database, with other people. It also breaks your API in four ways to see whether your tests warn you. It only reads the button: what it does is seen in the browser.

**To pick up again:** save the table and close the server.

## 7. The rehearsal studio (20 min)

On paper, without help. Fictional case: the code and the log were written for the class.

A rehearsal studio has an API with two operations. It’s used by the **office** (`administracion`) and by a program that controls the **door** (`puerta`). The permissions table says that the door can view bookings, and that the office can view and cancel them (`cancelar`). An earlier check answers 401 if it doesn’t recognise who is asking.

```python
@app.get("/api/reservas/<int:numero>")
def api_ver(numero):
    reserva = buscar_reserva(numero)
    if reserva is None:
        abort(404)
    return jsonify(dict(reserva))


@app.post("/api/reservas/<int:numero>/cancelar")
def api_cancelar(numero):
    datos = request.get_json(silent=True) or {}
    cancelar(numero, datos.get("motivo", ""))
    if not puede(g.persona, "cancelar"):
        abort(403)
    return jsonify(estado="cancelada")
```

- `buscar_reserva` returns the database row, with `id`, `sala` (room), `hora` (time), `grupo` (band) and `telefono` (phone number), or `None` if it isn’t there.
- `cancelar` marks the booking as cancelled, stores the reason (`motivo`) and commits the change to the database.
- `silent=True` makes `get_json` return `None` instead of answering 415 or 400.

The day’s log is complete (`sin token` means “no token”):

```text
puerta          GET  /api/reservas/31           200
puerta          POST /api/reservas/31/cancelar  403
sin token       GET  /api/reservas/31           401
administracion  POST /api/reservas/32/cancelar  200
puerta          GET  /api/reservas/90           404
```

Renata maintains the API and wrote:

1. “Booking 31 wasn’t cancelled: the door’s request gave 403.”
2. “The door received the phone number of the band in booking 31.”
3. “For the door to be able to cancel, it has to be given a new token for its same account.”
4. “A reason was stored along with the cancellation of 32.”
5. “Booking 90 wasn’t in the database when the door asked for it.”

Hand in:

- a verdict on each sentence: which line supports it, contradicts it or isn’t enough;
- the two corrected functions;
- what each request in the log would get after your changes, and which one you can’t be sure about;
- the test that would show the failure in sentence 1, and why looking at the code of the response isn’t enough.

**To pick up again:** save your verdict before opening the solution.

## Saved outputs

They’re for anyone who can’t install the lab. They came from the CI test, run on 26 December 2026 on Ubuntu 24.04 with Python 3.12.3, Flask 3.1.3 and Chrome 158 without a window. Don’t look at them before writing your prediction. `[…]` marks what changes in each run, such as a password or a time, and the lines that were taken out.

**A. Part 1. `crear-base`:**

```text
vera    […]
omar    […]
taller  […]
agente  token-agente.txt
```

**B. Part 2. `test_contrato`, with the solution’s 18 cases and without the API.** The last line:

```text
FAILED (failures=15)
```

**C. Part 4. `pedir.py`, without the token and with the token.** The error says “A valid session or token is missing”:

```text
GET /api/arreglos -> 401 UNAUTHORIZED
Content-Type: application/json
WWW-Authenticate: Bearer realm="arreglos"

{"error": "Falta una sesión o un token válidos."}
```

```text
GET /api/arreglos -> 200 OK
Content-Type: application/json

{"arreglos":[{"id":3,"titulo":"Baldosa floja","detalle":"","sector":"Terraza","estado":"en_curso","creado_en":"2026-12-05 11:40:00"},{"id":2,"titulo":"Canilla que gotea","detalle":"La del fondo.","sector":"Patio","estado":"nuevo","creado_en":"2026-12-02 18:25:00"},{"id":1,"titulo":"Luz quemada en la escalera","detalle":"Entre el primer piso y el segundo.","sector":"Escalera","estado":"cerrado","creado_en":"2026-11-30 09:10:00"}]}
```

**D. Part 4. Case 9, with the rules as they came.** The cause and what the test says:

```text
AttributeError: 'int' object has no attribute 'strip'
AssertionError: '500' != '422'
```

**E. Part 4. `python pedir.py POST /api/arreglos --token --json nuevo.json`, with the API finished:**

```text
POST /api/arreglos -> 201 CREATED
Content-Type: application/json
Location: /api/arreglos/5

{"id":5,"titulo":"Persiana trabada","detalle":"","sector":"Lavadero","estado":"nuevo","creado_en":"[…]"}
```

**F. Part 5. What the server logged when the button was pressed:** as it came, corrected, and after signing out in another tab:

```text
"POST /api/arreglos/2/estado HTTP/1.1" 415 -
"POST /api/arreglos/2/estado HTTP/1.1" 200 -
"POST /api/arreglos/2/estado HTTP/1.1" 401 -
```

With the button as it came, the message said “Listo.” (done) and the status on the page was still `nuevo`.

**G. Part 6. The agent as it came, against the finished API.** The last line:

```text
urllib.error.HTTPError: HTTP Error 401: UNAUTHORIZED
```

**H. Part 6. The agent with the token, without catching the error:**

```text
listar 200
cargar 201
[…]
urllib.error.HTTPError: HTTP Error 403: FORBIDDEN
```

**I. Part 6. The finished agent, run after the previous one.** The error says “Your account can’t do that”:

```text
listar 200
ya estaba: 4
cambiar 403 Tu cuenta no puede hacer eso.
```

**J. What the server logged in G, H and I:**

```text
"GET /api/arreglos HTTP/1.1" 401 -
"GET /api/arreglos HTTP/1.1" 200 -
"POST /api/arreglos HTTP/1.1" 201 -
"POST /api/arreglos/4/estado HTTP/1.1" 403 -
"GET /api/arreglos HTTP/1.1" 200 -
"POST /api/arreglos/4/estado HTTP/1.1" 403 -
```

**K. Part 6. The agent’s last line with each change.** `prioridad` is added:

```text
cambiar 403 Tu cuenta no puede hacer eso.
```

`titulo` is renamed `nombre`:

```text
KeyError: 'titulo'
```

`estado` is renamed `situacion`:

```text
cambiar 403 Tu cuenta no puede hacer eso.
```

With all three changes, `test_contrato` ended in `OK` and `test_api`, in `FAILED`. With the two changes of name, the button’s message said “Listo.”.

> **Source:** the documentation of [Flask](https://flask.palletsprojects.com/en/stable/errorhandling/), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt); [REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), and [Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/), are linked. The lab and the cases are our own.
