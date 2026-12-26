---
original: a6d326e4f5c1
---
# Who is allowed, on every request

The practice adds up to 185 minutes in six parts. You can stop at the end of any of them: the “To pick up again” note says what to save.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the table or the code. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

The case is fictional: a housing cooperative writes down the **repairs** asked for by the people who live there. **A request** is always an HTTP request. The accounts, the names and the password are made up.

You need Python 3.10 or later, a browser and the Internet to install Flask once. After that, everything runs on your machine. The commands say `python3` until you activate the environment; on Windows, type `py`. If you can’t install it, do the table, the function and the predictions all the same, compare with the **saved output** at the end and write “read”, not “run”.

**If something fails,** don’t go on to the next step. Write down the command and the message, and look at “If something fails” in the README. A failing test, in parts 3 to 5, isn’t a fault in the lab: it’s what you’re about to fix.

The programs keep their names in Spanish. These are the ones you’ll see most: `arreglo` is repair, `persona` person, `accion` action, `puede` may, `tabla` table, `permisos` permissions, `pruebas` tests, `pedir` to make a request, `estado` status, `nadie` nobody, `vive` lives there, `propio` their own and `ajeno` someone else’s. The actions are `listar` (list), `cargar` (add), `ver` (view), `cambiar_estado` (change the status) and `salir` (sign out). The statuses are `nuevo` (new), `en_curso` (in progress) and `cerrado` (closed).

## 1. The table, before the code (30 min)

1. Read “Deny by Default” and “Validate the Permissions on Every Request” in OWASP’s [authorization guide](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html). What does the application have to do if no rule matches? Why does the second one prefer a configuration for the whole application?
2. Read [§15.5.4 of RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4), on the 403. What can a server answer if it doesn’t want to show that something exists?
3. Get the lab. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings the repository; if you don’t have Git, download [the .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Go into `tramos/desarrollo-web/labs/10-cada-pedido-pregunta`, set up your copy and go into it:

   ```sh
   python3 laboratorio.py preparar en
   cd trabajo
   ```

   `en` makes the checker answer in English. **From here on, everything is run in `trabajo`.**
4. These are the cooperative’s rules:

   > - There are accounts with three roles: `vive`, `mantenimiento` (maintenance) and `agente` (agent).
   > - Someone who lives there sees the list, asks for new repairs and sees their own. They don’t change the status of any.
   > - Maintenance sees the list and every repair, and changes the status of any of them.
   > - Anyone who has signed in can sign out.
   > - Nobody else can do anything. The `agente` account is for a program that hasn’t been made yet. There’s a repair under its name, left over from a test.

   And these are the codes:

   > - Not signed in: 303, which sends them to `/entrar`.
   > - A repair the account can’t view: 404, for any action on it.
   > - A repair it views and can’t change: 403.
   > - An action that isn’t about one repair, such as listing or asking for a new one, and that the account can’t do: 403. It’s no secret that those pages exist.
   > - If it’s allowed: 200 when viewing, and 303 after saving or signing out.

5. Open `tabla.py` and complete the 23 rows that are missing with `True` or `False` and the code. **Don’t open `permisos.py` or `app.py` yet.**
6. Count the yeses and the noes. Which two rows made you hesitate, and which rule decides them?

**To pick up again:** save `tabla.py`.

## 2. One button fewer (30 min)

1. Create a **virtual environment**, a folder with its own Python and its packages, and activate it. On Linux and macOS:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   On Windows, `py -m venv .venv` and `.venv\Scripts\activate`. Activating it only counts for that terminal: if you open another one, repeat the line that activates.
2. Install Flask and create the database with the made-up accounts and repairs:

   ```sh
   python -m pip install -r requirements.txt
   python crear_base.py
   ```

   `requirements.txt` says which version to install and brings each file’s **hash**: if what arrives doesn’t match, `pip` doesn’t install it.
3. Start the server and leave that terminal in view:

   ```sh
   python -m flask --app app run --host 127.0.0.1 --port 8101
   ```

   `--app app` says that the application is in `app.py`; `--host 127.0.0.1`, that only your machine can connect; `--port 8101`, on which port. It has to say `Debug mode: off`.
4. Open `http://127.0.0.1:8101/entrar`. Sign in with the username `rsolis` and the password `solo-para-practicar`. It’s the account of Renata, who lives there. Open “Luz quemada en el pasillo” (a burnt-out light in the corridor), which is one of Renata’s. What does Renata see on that page that, according to your table, this account can’t use?
5. In `templates/detalle.html`, make the status form appear only for maintenance. `{% if … %}` and `{% endif %}` show what they enclose only if the condition holds; the role is in `persona.rol`. Close the server with Ctrl-C, start it again and reload. Without debug mode, Flask doesn’t notice the changes.
6. **Predict** what’s going to happen if a program, with Renata’s account, sends the same thing the button sent. Which code arrives? Does the status change?
7. Open **another terminal** in `trabajo`, activate the environment and try it. `pedir.py` signs in with that account, makes one request and shows what arrived:

   ```sh
   python pedir.py rsolis POST /arreglos/7/estado estado=en_curso
   python pedir.py rsolis GET /arreglos/7
   ```

   It’s your application, on your machine and with a made-up account. What was hiding the form good for, and what wasn’t it?

**To pick up again:** save the two outputs and close the server. `python crear_base.py --de-nuevo` puts the database back as it was at the start.

## 3. A single function (25 min)

1. Open `permisos.py`. `puede` receives a person, an action and a repair, and answers `True` or `False`. Today it lets everything through.
2. First, the test. A **test** is a function that calls your code and warns you if the result isn’t the expected one. In `pruebas.py` there’s one already made, with `unittest`, which comes with Python. Write `test_funcion`: it goes through `TABLA` and compares what `puede` answers with the fourth column. The helpers in `apoyo.py` bring what the function needs:

   ```python
   la_persona("vive")               # their dictionary: id, usuario, nombre, rol…
   el_arreglo("vive", "ajeno")      # someone else's repair
   ```

   Enclose each round in `with self.subTest(quien=quien, accion=accion, cual=cual):`. That way, if one row fails, the rest are tested all the same and the message says which one it was.
3. **Predict** how many rows are going to fail with today’s function. Run:

   ```sh
   python pruebas.py
   ```

   The last line says how many, in `failures`. Are they the ones you said?
4. Write `puede`. Two things to take care of: `persona` may be `None`, and the last line has to be the answer for everything you didn’t write.
5. Run the tests until they pass. Then look for the word `agente` in your function. Is it there? Does it need to be?

You wrote the table’s columns by hand. What would a test prove if it worked them out by calling `puede`?

**To pick up again:** save `permisos.py` and `pruebas.py`.

## 4. On every request for a repair (40 min)

1. Who calls `puede` in `app.py`? Look for it before going on.
2. Write `test_pedidos`. `hacer(quien, accion, cual)` builds an application with its own database, makes that row’s request and returns a `codigo` (code) and `hecho` (done): whether what was asked for got done, looking at the page or at what’s stored. Compare both with your table. Why isn’t the code enough? Look at the row `nadie`, `cargar` and the row `vive`, `cargar`.
3. Write `test_lista`: `lista("vive")` returns the set of numbers that the list shows to Renata. `datos.py` says whose each repair is: `creado_por` (created by) is the account’s `id`. Write by hand the numbers you expect for `vive` and for `mantenimiento`.
4. **Predict** which rows fail today, with the function well written. Run the tests and compare.
5. In `app.py`, change `pedir_arreglo`, which the two routes that work with a repair go through. It has to ask **two things, in order**: whether the person may view that repair and, then, whether they may do what they asked. Someone else’s repair has to answer **the same, letter for letter,** as one that doesn’t exist.
6. In `ver_lista`, leave only the repairs the person may view, with the same function.
7. Run the tests. **Three rows have to remain failing.** Which ones, and what do they have in common?
8. Start the server and repeat the request from part 2. Then compare these two:

   ```sh
   python pedir.py rsolis POST /arreglos/7/estado estado=en_curso
   python pedir.py rsolis GET /arreglos/13
   python pedir.py rsolis GET /arreglos/99
   ```

   The repairs go up to 16 and Renata sees their own with their number. What can Renata suppose about 13, even though a 404 arrives?

**To pick up again:** save the files and the list of the three rows.

## 5. The route that forgot to ask (35 min)

1. Add this route in `app.py`, inside `create_app`. It’s on purpose: it neither asks for a session nor calls `puede`. It shows everyone’s name and contact.

   ```python
       @app.get("/contactos")
       def ver_contactos():
           return "\n".join(f"{p['nombre']}: {p['contacto']}" for p in base.filas("SELECT * FROM personas"))
   ```

2. **Predict** what it answers to `nadie`, to `rsolis` and to `taller`, which is maintenance. Run the tests: apart from the three rows from before, does any of them warn you? Start the server again and request it:

   ```sh
   python pedir.py nadie GET /contactos
   ```

3. Read [`before_request`](https://flask.palletsprojects.com/en/stable/api/#flask.Flask.before_request) in Flask’s documentation. What happens if that function returns something? And if it returns `None`?
4. Complete `RUTAS` (routes) in `permisos.py`. The key is the **endpoint**, the name Flask knows each route by: unless another is given, it’s its function’s name. Each one goes with its action, the same word as in your table, or with `PUBLICA` (public). `ver_formulario`, the page for asking for a repair, has no row of its own: it takes the same action as `cargar_arreglo`, which saves it. The sign-in page, `estado` and `static`, the route Flask adds on its own for the styles folder, are public. **Don’t add `ver_contactos`.**
5. Complete `controlar` (to check), in `app.py`, which is already registered with `before_request`. In this order:
   - if `request.endpoint` is `None`, no route matches: let it carry on, and Flask answers 404 or 405;
   - if the route isn’t in `RUTAS`, 403;
   - if it’s public, let it carry on;
   - if the person hasn’t signed in, `sesiones.con_sesion()` stops and sends them to `/entrar`;
   - if the action isn’t in `SOBRE_UN_ARREGLO` (about one repair), ask `puede`. The ones on that list are asked by the route, which knows which repair it’s about.
6. Write `test_ruta_que_no_figura` (a route that isn’t listed). `with aplicacion() as app:` gives you a new application; `app.add_url_rule("/olvidada", "olvidada", lambda: "hola")` adds a route to it, and `pedir(app, "vive", "GET", "/olvidada")` requests it with that account. The code is in `.status_code`.
7. **Predict** what `/contactos`, `/no-existe` and `/static/estilos.css` now answer to someone who hasn’t signed in. Run the tests, start the server and check it with `pedir.py`.
8. `/contactos` ended up closed for maintenance too. Is that an error? What would have to be decided before opening it? Afterwards, delete the route.
9. **Before checking**, write down which part gives you the most doubts. Then run, without leaving `trabajo`:

   ```sh
   python ../laboratorio.py revisar
   ```

   It checks your table, your function, the requests and the check. Then it runs your tests on eight copies, each with a different fault, to see whether they warn you. It doesn’t change your files.

**To pick up again:** save the output and close the server.

## 6. The academy’s reports (25 min)

On paper, no help. Fictional case: the code was written for the class.

A language academy publishes one report per student. Its rules:

> - Each student sees their report and doesn’t correct it.
> - Whoever teaches sees and corrects their students’ reports.
> - Management sees all of them and corrects none.
> - Nobody else can do anything, or even find out that a report they can’t view exists.

In the code, `informe` is report, `imprimir` print, `corregir` correct, `planilla` spreadsheet, `docente` teacher, `estudiante` student and `direccion` management.

```python
RUTAS = {
    "entrar": PUBLICA,
    "ver_informe": "ver",
    "imprimir_informe": "ver",
    "corregir_informe": "corregir",
}


def puede(persona, accion, informe):
    if persona["rol"] == "direccion":
        return True
    if persona["rol"] == "docente" and informe["docente_id"] == persona["id"]:
        return accion in ("ver", "corregir")
    if persona["rol"] == "estudiante" and informe["estudiante_id"] == persona["id"]:
        return accion == "ver"
    return False


@app.before_request
def controlar():
    if request.endpoint is None:
        return None
    if request.endpoint not in RUTAS:
        abort(403)
    if RUTAS[request.endpoint] != PUBLICA and persona_actual() is None:
        return redirect("/entrar", 303)
    return None


@app.get("/informes/<int:numero>")
def ver_informe(numero):
    informe = buscar(numero)
    if informe is None or not puede(persona_actual(), "ver", informe):
        abort(404)
    return render_template("informe.html", informe=informe)


@app.get("/informes/<int:numero>/imprimir")
def imprimir_informe(numero):
    informe = buscar(numero)
    if informe is None:
        abort(404)
    return render_template("imprimir.html", informe=informe)


@app.post("/informes/<int:numero>")
def corregir_informe(numero):
    informe = buscar(numero)
    if informe is None:
        abort(404)
    if not puede(persona_actual(), "corregir", informe):
        abort(403)
    guardar(informe, request.form)
    return redirect(f"/informes/{numero}", 303)


@app.get("/planilla")
def ver_planilla():
    return render_template("planilla.html", informes=todos())
```

`buscar` returns the report, or `None` if it isn’t there. `guardar` saves the corrections. `persona_actual` returns who has signed in, or `None`. The academy has no more routes and no other check, and the pages use no files from `static`. Report 31 is Tomás’s and 32 is Lara’s; both are students of Ciro, who teaches. Berta is in management.

Olga maintains the application and says: “Every route goes through the check, so nobody can get to another person’s report”.

Hand in:

- which code each of these requests gives today, and who decides it: Tomás, `GET /informes/31`, `GET /informes/32`, `GET /informes/32/imprimir`, `POST /informes/32` and `POST /informes/31`; Berta, `POST /informes/31` and `GET /planilla`; and without having signed in, `GET /informes/31`;
- what doesn’t follow the rules, with the line that causes it, and what looks odd but does follow them;
- the changes, written out, and what each request would give afterwards;
- a verdict on Olga’s sentence;
- for each change, the test that would have warned.

**To pick up again:** save your verdict before opening the solution.

## Saved output

This is real output from this lab, run by its `probar.sh` on 23 December 2026 on Ubuntu 24.04, with Python 3.12.3 and Flask 3.1.3. Look at it only after predicting. How many rows fail in each part is in the solution. In the messages, “Podés ver este arreglo, pero no cambiarlo” means “you can view this repair, but not change it”; “No hay un arreglo con ese número”, “there’s no repair with that number”, and “Esta ruta no tiene un permiso asignado”, “this route has no permission assigned”.

**A. The request without the form in view**, in part 2:

```text
rsolis: POST /arreglos/7/estado -> 303 SEE OTHER
Location: /arreglos/7

rsolis: GET /arreglos/7 -> 200 OK
Luz quemada en el pasillo
La segunda desde el ascensor, en el primer piso.
Sector
Pasillo
Estado
en_curso
Volver a la lista
```

**B. The three requests in part 4**, with `pedir_arreglo` corrected:

```text
rsolis: POST /arreglos/7/estado -> 403 FORBIDDEN
Forbidden
Podés ver este arreglo, pero no cambiarlo.

rsolis: GET /arreglos/13 -> 404 NOT FOUND
Not Found
No hay un arreglo con ese número.

rsolis: GET /arreglos/99 -> 404 NOT FOUND
Not Found
No hay un arreglo con ese número.
```

**C. `/contactos` without the check:**

```text
nadie: GET /contactos -> 200 OK
Renata Solís: rsolis@example.org
Mantenimiento: taller@example.org
Ismael Luna: iluna@example.org
Agente: agente@example.org
```

**D. With the check**, for someone who hasn’t signed in and for maintenance, and an address that doesn’t exist:

```text
nadie: GET /contactos -> 403 FORBIDDEN
Forbidden
Esta ruta no tiene un permiso asignado.

taller: GET /contactos -> 403 FORBIDDEN
Forbidden
Esta ruta no tiene un permiso asignado.

nadie: GET /no-existe -> 404 NOT FOUND
Not Found
The requested URL was not found on the server. If you entered the URL manually please check your spelling and try again.
```

> **Source:** OWASP’s [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4), which is only linked, and Flask’s [API](https://flask.palletsprojects.com/en/stable/api/#flask.Flask.before_request), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt), which is where what `before_request` does comes from. The lab and the cases are our own.
