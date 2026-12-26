---
original: 4e2271255238
---
# The whole matrix, cell by cell

**Help allowed: documentation** in parts 1 to 5: the texts of the class, the OWASP guides and the Flask and Python documentation. They are for looking up how something is written, not for getting the matrix, the tests or the fix ready-made. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence shows and something it does not.

The practice adds up to 175 minutes in six parts. You can stop at the end of any of them and carry on another day. Downloading the files and installing Flask is not included.

**If in Software and web development you have already written and tested a permissions table**, use it as a model for the routes in part 1 and start with the fields: the second table in `matriz.py`, and `EDITABLES` in part 4.

**What you need.** A terminal, a text editor and Python 3.10 or later. A connection is needed only once, to install Flask.

**The files.** Download the repository and copy the starting folder. Then set up a **virtual environment**: a folder, `.venv`, where Flask is installed without touching your system’s Python.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/04-cada-rol-y-cada-campo/inicial taller04
cd taller04
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`-m venv .venv` creates the environment, and `. .venv/bin/activate` activates it in that terminal. `pip` is Python’s installer, and `requirements.txt` says which version of Flask to install. If you close the terminal, go back to the folder and repeat only the line that activates it.

Without `git`, download the ZIP from the repository page and copy that folder by hand. On Windows, create the environment with `py -m venv .venv`, activate it with `.venv\Scripts\activate` and then write `python` where it says `python3`. We did not test the practice on Windows or on a Mac: if something comes out different, write it down.

| File | What it is |
| --- | --- |
| `matriz.py` | The two tables to complete: routes and fields |
| `pruebas.py` | A model, a test of permission over the item and the place for yours |
| `taller.py` | The application. You will change `REGLAS`, `autorizar` and `EDITABLES`, which are at the beginning, and the functions that use them |
| `apoyo.py` | Sets up test workshops. It has `codigo` and `cambia`, which make one request per cell |
| `explorar.py` | For part 2 |
| `templates/reparacion.html` | The page of a repair |

The programs keep their names and messages in Spanish. The case, the accounts and the data are fictional. There is no sign-in page: each test leaves an account’s session open. To keep the code short, only the repair is shown as a page; the other routes answer with data. Nothing opens a port. Do not publish this application: it has flaws on purpose.

**If something fails, do not go on to the next step.** Write down the command and the message.

- `No module named 'flask'`: the environment is not active, or Flask still has to be installed.
- `No module named 'apoyo'` or `'taller'`: you are not in the `taller04` folder.
- `ensurepip is not available`: on Ubuntu and Debian, the `venv` module is installed separately, with the `python3-venv` package.
- `IndentationError` or `SyntaxError`: look at the line it points to and the one before.
- If `taller.py` ended up in a tangle, copy it again from `inicial/`.
- If `pip` cannot download, go on with the saved outputs, as explained below.

**If you cannot install Flask,** read the programs, write the matrix, the predictions, the tests and the fix all the same, and compare with the outputs in the solution. In your report write “read”, not “run”.

## 1. The matrix, before looking at the code (30 min)

**Do not open `taller.py` yet.** Read “Deny by Default” and “Validate the Permissions on Every Request” in the [OWASP authorization guide](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), and “Solutions” in the one on [mass assignment](https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html). Answer in your own words:

1. What does an application have to do when no rule matches the request?
2. Why does the first guide prefer one check for the whole application and not one per function?
3. What does the second guide say about using only a list of forbidden fields? And what is it that a list of fields does **not** replace?

If the pages do not open, answer from the readings and note that you did not check it against them.

These are the workshop’s rules:

> - Anyone can ask whether the application is running (`salud`), even without signing in.
> - For everything else, people must have signed in with an account that has one of the three roles.
> - All three roles see the list (`lista`) and the page of a repair (`ver`), and see and correct their own profile (`perfil`, `editar_perfil`). From the list and the pages, a customer gets only their own.
> - Repairs are entered by customers (`nueva`).
> - Coordination, and nobody else, assigns a repair (`asignar`) and looks at the costs (`costos`).
> - All three roles edit a repair (`editar`), each their own part. The customer corrects the title (`titulo`) and the detail (`detalle`). The technician changes the status (`estado`). Coordination changes the title, the detail, the status and the cost (`costo`).
> - In their profile, each person changes their name (`nombre`) and their phone (`telefono`).
> - Who does the repair (`tecnico_id`) is changed only with the assigning route, which checks that the account belongs to a technician. Whose repair it is (`cuenta_id`) and an account’s role (`rol`) are not changed from any form: the workshop does that outside this application.

1. Complete `matriz.py` with `SI` (yes) and `NO`. The `salud` row is already there. In the table of routes, the columns are not signed in, customer, technician and coordination, and the customer’s column is for a customer with **their own** repair.
2. Count the “no” cells in each table. Which one made you hesitate? Write down which sentence decides it.
3. Which row of the table of routes is not enough to describe the rule, so that the other table was needed?

**To pick up later:** save `matriz.py` and your answers.

## 2. What Alma can do (15 min)

Alma is a customer. `explorar.py` requests the following with her account, in this order:

1. the page of her repair, to see whether it shows the “Asignar” (assign) button;
2. assigning her repair to Tere;
3. editing her repair with `costo=1`;
4. the workshop’s costs;
5. changing her profile with `rol=coordinacion`;
6. the costs, once more.

**Prediction.** With your matrix, write down what each one **should** answer. Then open `taller.py`, find the functions and write down what it **will** answer and what will be left in the database. Only then run:

```sh
python3 explorar.py
```

Explain lines 4 and 6: it is the same account, the same session and the same route. Is the function `costos` badly written?

**To pick up later:** save the output and your explanation.

## 3. The tests, red first (35 min)

**Do not touch `taller.py` yet.**

1. Read `test_salud` in `pruebas.py` and run `python3 pruebas.py`. Each dot is a test that passed.
2. Write `test_rutas`, below `test_salud`: it goes through the **whole** `RUTAS` table, with one `subTest` pass per cell. `.items()` gives you each route with its four cells.
3. Write `test_campos`: it goes through `CAMPOS` (fields). `cambia(rol, campo)` sends that field with that account, looks at the database and returns `True` if it changed. `ROLES` has the three columns in order.
4. **Prediction.** How many cells will fail in each table? Which ones? Use what you read in `taller.py`.
5. Run the tests and save the output:

   ```sh
   python3 pruebas.py 2> antes.txt
   ```

   `unittest` writes to the error output, and `2>` sends it to the file. The lines that start with `FAIL` say which cell it is.
6. Compare with your prediction. If a cell you expected does not fail, or another one does, look for the cause: it may be in the matrix, in the test or in the code. If any says `ERROR`, the test stopped before comparing: correct it.

**To pick up later:** save `pruebas.py` and `antes.txt`.

## 4. The two causes (45 min)

**First: the decision is scattered, and forgetting it lets people through.**

1. Complete `REGLAS` with the nine routes. The key is the name of the function, as in your matrix.
2. Write `autorizar`. It is already registered with `before_request`: it runs before each request. Take care of three cases: the public route, whoever has not signed in and the route that has no rule. The role comes from `cuenta_actual()`.
3. Run the tests. Which cells were fixed and which are still the same?
4. Take out `exigir_rol` and the lines that call it: the decision is left in a single place. Run again. Did anything change?

**Second: everything that arrives gets saved.**

5. Complete `EDITABLES`, by table and by role.
6. Use it in `editar` and in `editar_perfil`, before `guardar`. Decide whether a field that is not allowed makes the request be rejected or is ignored, and write down why.
7. **Prediction**, and then run the tests. Save the output in `despues.txt`.
8. Run `explorar.py` again and compare with part 2.
9. **Break it on purpose.** Add `"costo"` to the customer’s fields and run the tests. Does only the cell you expected fail? Put it back.

Do not change the names of the functions or of `COLUMNAS`: the checker uses them.

**To pick up later:** save `taller.py`, `antes.txt` and `despues.txt`.

## 5. What does not exist yet, and what no longer counts (25 min)

1. Write `test_una_ruta_sin_regla_queda_cerrada` (a route without a rule stays closed), in the `Permisos` class. It adds a route to `self.taller.app` and requests it with each account in `QUIENES`, as in reading 2.
2. Write `test_un_rol_retirado_ya_no_pasa` (a role that was taken away no longer gets through). Cora opens a session and requests the costs: she has to be able to. Then `self.taller.cambiar_rol(CORA, None)` takes the role away in the database. With **the same session**, she requests them again.
3. Both pass the first time, because the fix is already there. To know that they look at what they have to look at, you are going to see them fail. **Prediction:** how many cells fail in each case?
   - Make `autorizar` let a route without a rule through. Run, write it down and put it back.
   - Make the role come from `session.get("rol")`. Run, write it down and put it back.
4. After the role is taken away, the page of a repair may still show the button to someone who used to be in coordination. Find out why in `templates/reparacion.html`. Is it a security flaw? Would you change it?
5. Run the checker from `taller04`, with the environment active:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/04-cada-rol-y-cada-campo/check.sh .
   ```

   On Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\04-cada-rol-y-cada-campo\comprobar.py .`

The checker works on a copy. First it makes requests to your application with new accounts. Then it flips each cell of the matrix, one at a time, and looks at whether your tests warn you. It takes a while. Each line starts with `bien` (fine) or `REVISAR` (review). A “Todo coincide” (everything matches) does not say that your explanations are right, nor that these rules are the ones a workshop needs.

**To pick up later:** save `pruebas.py` and the checker’s output.

## 6. No help: the tool library (25 min)

On paper. Fictional case. A neighbourhood lends out tools. The application has three roles: `socio` (member), `mostrador` (front desk) and `tesoreria` (treasury). The session saves the account and the role it had at sign-in. `cuenta_actual()` reads the account from the database and stops with `401` if nobody signed in. The table of members has the columns `nombre` (name), `telefono` (phone), `multa` (fine), `rol` (role) and `vence`, the day the membership ends.

```python
REGLAS = {
    "inicio": "publica",
    "catalogo": {"socio", "mostrador", "tesoreria"},
    "prestar": {"mostrador"},
    "multas": {"tesoreria"},
    "editar_ficha": {"socio", "mostrador"},
}
PROHIBIDOS = {"socio": {"multa", "rol"}, "mostrador": {"multa"}}


@app.before_request
def autorizar():
    regla = REGLAS.get(request.endpoint)
    if regla == "publica":
        return
    cuenta = cuenta_actual()
    if regla is None:
        app.logger.warning("ruta sin regla: %s", request.endpoint)
        return
    if session["rol"] not in regla:
        abort(403)


@app.post("/ficha")
def editar_ficha():
    """Cada persona corrige su propia ficha."""
    cuenta = cuenta_actual()
    for campo, valor in request.form.items():
        if campo not in PROHIBIDOS[cuenta["rol"]]:
            cuenta[campo] = valor      # queda guardado en la base
    return "guardado"
```

`PROHIBIDOS` means forbidden; the warning says “route without a rule”; in `editar_ficha`, each person corrects their own card, and the assignment is saved in the database. All the routes exist. `/informe` (report) was added last week and shows what each member owes. These requests arrive, each with the data as it was at the beginning:

| | Who | Request |
| --- | --- | --- |
| A | a member | `GET /multas` |
| B | nobody signed in | `GET /informe` |
| C | a member | `GET /informe` |
| D | someone at the front desk | `POST /ficha` with `rol=tesoreria` |
| E | a member | `POST /ficha` with `vence=2030-12-31` |
| F | someone who used to be in treasury: today they were given the role `socio`, and their session has been open since yesterday | `GET /multas` |
| G | someone at the front desk | `POST /prestar` |
| H | a member with a fine of 900 | `POST /ficha` with `multa=0` |

Whoever wrote it noted: “All the requests go through a single function, so the application denies by default. The tests go through `REGLAS`, with someone not signed in and the three roles: that is 20 cells and they all pass”.

Hand in:

- what each request answers and, in those to the card, what is saved;
- a verdict on the note: which part is true and which conclusion does not follow;
- the causes, each with its fix, in words or in code. If two requests come from the same cause, put them together;
- why those 20 cells found nothing, and which three tests you would add;
- what you cannot know from what is here.

**To pick up later:** save your answer before opening the solution.
