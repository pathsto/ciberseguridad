---
original: 4b064b3df510
---
# Three failures and a log

**Help allowed: documentation** in parts 1 to 5: the class texts, the OWASP guides and the Python and Flask documentation. They are for looking up how something is written, not for being given the tests or the fix ready-made. In part 6, **no help**. Everything is free and needs no account.

**Before checking,** write what you expect to see. **Afterwards,** compare and explain the difference. Close each part with something your evidence demonstrates and something it does not.

The practice adds up to 195 minutes in six parts. The best place to stop is at the end of part 3: up to there it is the three failures, and then comes the log. The minutes for each part do not include the preparation.

**The failures are caused only in this copy of the workshop,** which runs on your machine with made-up data. Causing errors in someone else’s application, without written authorisation, is not part of this practice and is not right.

**What you need.** A terminal, a text editor and Python 3.10 or later. A connection is needed only once, to install Flask, the tool the application is written with.

**The files.** Download the repository and copy the starting folder. Then set up a **virtual environment**: a folder, `.venv`, where Flask is installed without touching your system’s Python.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/15-fallar-sin-abrir-la-puerta/inicial taller15
cd taller15
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`cp -R` copies a folder with everything inside it. `-m venv .venv` creates the environment, and `. .venv/bin/activate` activates it in that terminal. `pip` is Python’s installer, and `requirements.txt` says which version of Flask to install. If you close the terminal, go back to the folder and repeat only the line that activates.

Without `git`, download the ZIP from the repository’s page and copy that folder by hand. On Windows, create the environment with `py -m venv .venv`, activate it with `.venv\Scripts\activate` and from then on write `python` where it says `python3`. We have not tested the practice on Windows or on a Mac: if something comes out different, write it down.

The programs, the pages and the messages are in Spanish. This guide explains the words you need.

| File | What it is |
| --- | --- |
| `taller/permisos.py` (permissions) | Who can see each repair |
| `taller/trabajo.py` (work) | Finishing a repair: three changes in the database |
| `taller/errores.py` and `taller/templates/error.html` | The page that is seen when something fails. The second is its **template**: the HTML, with gaps `{{ }}` that the program fills in |
| `taller/registro.py` (log) | Records the events |
| `taller/ingreso.py` (sign-in) | Signing in and out. Two lines are changed |
| `provocar.py` (cause) | Causes the three failures and shows what was left |
| `apoyo.py` (support) | Sets up a test workshop, with a temporary database and log |
| `pruebas/test_modelo.py` | The permission test, to use as a model, and the controls for ordinary use |
| `pruebas/test_fallas.py` | Your eight tests go here |
| `servir.py` | Optional: opens the workshop in the browser |

The rest works and there is no need to read it. The case, the accounts and the data are fictional. Ana and Bruno are customers, Tomás repairs and Carla coordinates. Repairs 1, 3 and 5 are Ana’s, and 2 and 4, Bruno’s. Bruno authorised Ana to see 2. In repair 4, the list of authorised accounts was left empty by mistake. There are two screens left (`pantalla`) and no batteries (`bateria`).

**If something fails, do not go on to the next step.** Write down the command and the message.

- `No module named 'flask'`: the environment is not active, or it still has to be installed.
- `No module named 'apoyo'` or `'taller'`: you are not in the `taller15` folder.
- `ensurepip is not available`: on Ubuntu and Debian, the `venv` module is installed separately, with the `python3-venv` package.
- `NameError`: an `import` is missing at the top of that file.
- If a test says `ERROR` and not `FAIL`, it stopped before comparing: read the last line of that block.
- If a page gives 500 and you do not know why, look at the `error` field in the log, or run the test and read what the terminal shows.

**If you cannot install Flask,** read the programs, make the predictions, write the tests and the fixes anyway, and compare with the solution’s outputs. In your report write “read” for what you did not run.

## 1. Where the doubt is (25 min)

Read three short sections, all three in English:

- “How to prevent”, in [A10 of OWASP Top 10:2025](https://top10.owasp.org/2025/A10_2025-Mishandling_of_Exceptional_Conditions/).
- “Which events to log” and “Data to exclude”, in the [OWASP logging guide](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html).

Answer in your own words:

1. According to A10, what should be done with an operation that failed halfway? What is the risk of trying to carry on with it?
2. From the list of what should always be recorded, choose three events that exist in this workshop.
3. What does the guide say about session identifiers? Is there a way to follow a session without writing it down?

Now read `permisos.py`, `trabajo.py`, `errores.py` and `registro.py`, and fill in one row for each:

| File | What can fail or arrive | What the program does today | What it should do |
| --- | --- | --- | --- |

If the pages do not open, answer with the readings and write down that you did not check it against them.

**To pick up again:** keep the table.

## 2. Causing all three (25 min)

1. **Prediction.** `provocar.py` does this in a test workshop: Ana asks for repair 4, which is Bruno’s; Tomás finishes repair 3 with no batteries in the storeroom; someone tries to sign in with different names and passwords, and Ana asks the agent for a summary. Write which code each request will get, how repair 3 will end up and which lines the log will have.
2. Run `python3 provocar.py`, keep the output and compare. The database shows the status of the repair (`en curso`, in progress, or `terminada`, finished), how many comments it has and the spare parts left. `Antes` means before, and `Después`, after.
3. What did the error page show that was not needed? Mark one query and one path.
4. In the log, look for: a piece of data that should not be there, a line that belongs to no request, something the agent did that appears as done by Ana, and what was recorded of Tomás’s failure.
5. Why did Ana see repair 4 without anyone giving her permission? Point to the line in `permisos.py`.

**To pick up again:** keep the output.

## 3. Deny, undo and do not tell (40 min)

**Do not touch the `taller` folder yet.**

1. Read `pruebas/test_modelo.py`. The permission test is already written.
2. In `pruebas/test_fallas.py` write two:
   - that, if finishing repair 3 fails, everything stays **as it was**. `self.tomas.post("/reparaciones/3/terminar")` sends the request. `self.taller.como_quedo(3)` gives the status, the number of comments and the spare parts: save it before and compare afterwards;
   - that the error page does not show the query, the path or the traceback.
3. **Prediction.** Which ones will fail? Run the tests and keep the output:

   ```sh
   python3 -m unittest discover -s pruebas 2> antes-fallas.txt
   ```

   `discover -s pruebas` looks for the files in that folder that start with `test` and runs their tests. `2>` sends the error output to the file, which is where `unittest` writes.
4. Fix the three failures. These are the rules:

   | What | Rule |
   | --- | --- |
   | The permission | If the list of authorised accounts cannot be read, it authorises nobody. Allowing for the empty text is not enough: it can also say `5` or `null`, which are JSON and are not a list. Broken data in one repair leaves nobody without the list of the others |
   | The operation | The three changes are saved together or none is saved, whichever one fails. The response says that it could not be done |
   | The page | For anything unexpected, code 500, a general message and the reference. No queries, paths, file names or exception types. 403s and 404s stay the same |

   For the reference, `registro.py` already has the function `referencia()`: it gives a random code, the same one throughout the request. In `errores.py` it is imported with `from .registro import referencia`. What you pass to `render_template` with a name is shown in the template under that name: `{{ referencia }}`.
5. Run the tests again.
6. Someone proposes another fix for the operation: take out the spare part first and leave the three `commit` as they are. Does your test pass with that? What can still end up half done?

**If you get stuck:** `with con:` goes in place of the `commit` calls, with the three changes inside. If after the fix all the tests give `ERROR`, read the last line of the first block: usually an `import` is missing.

**If you would rather tell Tomás “there are no batteries left”** with a 400 or 409 code, that is fine: it is an expected error, and in part 4 it goes in the log as `negado` (denied). Give that answer only if what failed is the storeroom: `IntegrityError` also comes up when another rule of the database is broken. To test the general page, cause another failure, for example with `self.taller.en_la_base("DROP TABLE comentarios")`, which deletes the comments table in the test database, and then asking for `/reparaciones/1` with Ana’s account.

**To pick up again:** keep the files and the two outputs.

## 4. A log that can be read (60 min)

1. These are the rules. One event per line, each one a JSON object:

   | Field | Rule |
   | --- | --- |
   | `hora` (time) | UTC, ending in `+00:00` or in `Z`. You get it with `datetime.now(timezone.utc).isoformat(timespec="seconds")` |
   | `actor` | The name of the account that signed in. `agente`, if the agent acts. `null`, if nobody signed in. In Python, `null` is written `None` |
   | `a_nombre_de` (on behalf of) | With the agent, the person’s name. Otherwise, `null` |
   | `accion`, `objeto`, `resultado` (action, object, result) | Those `anotar` already receives |
   | `referencia` | The one from `referencia()` |

   Errors have one more field, `error`, with which exception it was and in which function: `lugar(error)` builds it. No other data goes in: no passwords, no cookies, no tokens, no exception message, and nothing that comes after the `?` in an address.
2. In `test_fallas.py` write six more tests:
   - that, when Ana asks for repair 4, there is an event with the result `error` on `reparacion:4`;
   - that the reference on the error page is the one in its event;
   - that, when Ana sees repair 1, the event has the seven fields with what belongs in them;
   - that a name with a line break, `"ana\n10/03 09:00 carla salir cuenta:carla"`, leaves a single event and no `actor`;
   - that neither the passwords nor the cookie are recorded. Sign in first with a wrong password and then with `CLAVE`, the right one, ask for one more page and look for the three things in the log;
   - that what the agent does at `/resumen` (summary) appears on behalf of Ana.

   `self.taller.registro()` gives the log as text and `self.taller.eventos()`, as a list of dictionaries: the last one is `eventos()[-1]`. `self.taller.visita()` gives a client that has not signed in yet, and you sign in with `visita.post("/ingresar", data={"nombre": ..., "clave": ...})`, where `nombre` is the name and `clave`, the password. `visita.get_cookie("sesion").value` is the value of its cookie.
3. **Prediction.** How many will fail? Run the tests and keep the output in `antes-registro.txt`.
4. Change `anotar` (record) in `registro.py`. At the top of the file you need `import json` and `from datetime import datetime, timezone`. `g.get("cuenta")` gives the account of the request, or `None`. `g.get("por_agente", False)` gives `True` when the agent acts; the summary’s route already sets it. Today `anotar` receives a `detalle` (detail), and that is where `ingreso.py` sends the password and the session: decide whether that place still exists.
5. Have the two failures that leave no trace today recorded:
   - in `permisos.py`, that the check could not be done. The `except` can give the exception a name: `except Exception as error:`;
   - in `errores.py`, the unexpected. As action and object you can use `request.method` and `request.path`: the method and the address, without what comes after the `?`. `request` is imported from `flask`.
6. Run all the tests, keep the output in `despues.txt` and run `provocar.py` again. Compare the log with the one from part 2.

**To pick up again:** keep the files and the outputs.

## 5. Break it and check (15 min)

1. **Break it on purpose.** Choose a fix, undo it and run the tests. Does the one you expected fail? Put it back.
2. Run the checker from `taller15`, with the environment active:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/15-fallar-sin-abrir-la-puerta/check.sh .
   ```

   On Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\15-fallar-sin-abrir-la-puerta\comprobar.py .`

The checker works on a copy. It causes failures at each step, tries odd names and reads your log. Then it makes eleven changes to your application, one at a time: with each one, some test of yours has to fail. `bien` means fine and `FALLA`, failure. A «Todo bien» (all fine) does not say that your table and your explanations are right.

**To pick up again:** keep the checker’s output.

## 6. No help: the toy library (30 min)

On paper. A fictional case. A toy library lends board games. Its program records each sign-in and everything that is done with a loan: seeing it, renewing it, changing its date or deleting it, also when it is denied or fails. Operations that fail are undone whole. At the toy library it is three hours earlier than in UTC. This is the complete log for the night of 3 June, from 21:00 to 23:00. In it, `prestamo` is loan; `cambiar fecha`, change the date; `borrar`, delete; and `renovar`, renew:

```json
{"hora": "2027-06-04T00:12:08+00:00", "actor": "nuria", "a_nombre_de": null, "accion": "ver", "objeto": "prestamo:31", "resultado": "hecho", "referencia": "4e1a90c2b7d5"}
{"hora": "2027-06-04T00:15:40+00:00", "actor": "olmo", "a_nombre_de": null, "accion": "ver", "objeto": "prestamo:31", "resultado": "negado", "referencia": "a07f33e61c48"}
{"hora": "2027-06-04T00:41:02+00:00", "actor": "agente", "a_nombre_de": "nuria", "accion": "cambiar fecha", "objeto": "prestamo:31", "resultado": "hecho", "referencia": "c95d0b7724ae"}
{"hora": "2027-06-04T01:03:19+00:00", "actor": null, "a_nombre_de": null, "accion": "ingresar", "objeto": "cuenta:olmo\n2027-06-04T01:02:00+00:00 nuria borrar prestamo:31 hecho", "resultado": "negado", "referencia": "1f6be2093da8"}
{"hora": "2027-06-04T01:26:55+00:00", "actor": "olmo", "a_nombre_de": null, "accion": "POST", "objeto": "/prestamos/18/renovar", "resultado": "error", "referencia": "73c8d41e5f02", "error": "OperationalError en prestamos.py, renovar"}
{"hora": "2027-06-04T01:27:31+00:00", "actor": "olmo", "a_nombre_de": null, "accion": "renovar", "objeto": "prestamo:18", "resultado": "hecho", "referencia": "d20b96fa13c7"}
```

Answer three questions. For each one, cite the fields that support your answer. **One cannot be answered:** say which one and which field the log is missing.

1. Olmo writes: “Last night, at about half past ten, I got an error with the reference 73c8d41e5f02. What was I doing? Did it get renewed?”.
2. What return date did loan 31 have before the change?
3. Who changed that date, at whose request and at what time at the toy library?

Someone read the log and noted: “At 22:02, Nuria deleted loan 31. A minute later, Olmo tried to sign in and got the password wrong”.

4. What does the log really say about each of those two sentences?

Finally, the program makes this check before renewing. `puede_renovar` means “can renew”, and `socio`, member. `consultar_deuda` asks another program how much that person owes (`deuda`, debt). If the other one does not answer in time, it raises `TimeoutError`:

```python
def puede_renovar(socio):
    deuda = 0
    try:
        deuda = consultar_deuda(socio)
    except TimeoutError:
        anotar("consultar deuda", f"socio:{socio}", "error")
    return deuda == 0
```

5. What does it answer if there is no debt, if there is, and if the other program does not respond? Where is the problem? Write the fix and the test that would look after it.

**To pick up again:** keep your answer before opening the solution.
