---
original: fc72b042f430
---
# Four submissions the screen does not offer

**Help allowed: documentation** in parts 1 to 5: the class texts, OWASP’s validation guide and the Flask and Python documentation. They are for looking up how something is written, not for getting the tests or the fix ready-made. In part 6, **no help**. Everything is free and needs no account.

**Before checking** write down what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence demonstrates and something it does not.

The practice adds up to 170 minutes in six parts. You can stop at the end of any of them and carry on another day.

**If you have already sent forms to a server of your own without going through the page**, for example in Software and web development, prepare the files, read the four submissions in point 2 of part 2 and start with part 3.

**What you need.** A terminal, a text editor and Python 3.10 or later. You need a connection only once, to install Flask, the tool the application is written with.

**The files.** Download the repository and copy the starting folder. Then build a **virtual environment**: a folder, `.venv`, where Flask is installed without touching your system’s Python.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/02-lo-que-la-pantalla-no-permite/inicial taller02
cd taller02
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`-m venv .venv` creates the environment, and `. .venv/bin/activate` turns it on in that terminal. `pip` is Python’s installer, and `requirements.txt` says which version of Flask to install. If you close the terminal, go back to the folder and repeat only the line that activates it.

Without `git`, download the ZIP from the repository page and copy that folder by hand. On Windows, create the environment with `py -m venv .venv`, activate it with `.venv\Scripts\activate` and then type `python` where it says `python3`. We did not test the practice on Windows or on a Mac: if something comes out differently, write it down.

The programs keep their names and messages in Spanish. Each file is explained here:

| File | What it is |
| --- | --- |
| `taller/reparaciones.py` | The routes. The flaw is in `crear` (create), at the end. It is the only file of the application you will change |
| `taller/templates/nueva.html` | The form |
| `apoyo.py` | Builds a test workshop with a temporary database. It comes with `VALIDO`, a submission filled in properly |
| `explorar.py` | Sends submissions and shows what was saved. Four are missing |
| `pruebas/test_modelo.py` | The test from reading 2, and one more |
| `pruebas/test_crear.py` | The control. Your tests are missing |
| `validar_no_alcanza.py` | For part 5 |
| `servir.py` | Optional: opens the workshop in the browser |

The rest of `taller/` deals with accounts, sessions and pages. It works and you do not need to read it. The fields are `tipo` (type), `titulo` (title), `apellido` (surname of whoever collects it), `fecha` (date) and `costo` (cost). The case, the accounts and the data are fictional. For the tests, today is always 10 March 2027.

**If something fails, do not go on to the next step.** Write down the command and the message.

- `No module named 'flask'`: the environment is not active, or it still has to be installed.
- `No module named 'apoyo'` or `'taller'`: you are not in the `taller02` folder.
- `ensurepip is not available`: on Ubuntu and Debian, the `venv` module is installed separately, with the `python3-venv` package.
- `IndentationError` or `SyntaxError`: look at the line it points to and the one before.
- If `pip` cannot download, carry on with the saved outputs, as explained below.

**If you cannot install Flask,** read the programs, write the predictions, the tests and the fix anyway, and compare with the outputs in the solution. In your report write “read”, not “run”.

## 1. What the screen promises (25 min)

Open [OWASP’s validation guide](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) and read “Input Validation Strategies”. Then, in [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), read “Sending Requests with the Test Client”. Its examples use another testing tool, pytest; requests are sent the same way. Answer in your own words:

1. Which two things have to be validated in each piece of data? Give an example from the workshop that meets the first and not the second.
2. According to the guide, what happens with apostrophes if they are blocked?
3. Where do you look at the text of the response, and what do you use to send a form’s data?

Now read `taller/templates/nueva.html`. The server fills in whatever is between `{{ }}`. Build a table with one row per field, the hidden one included:

| Field | What limit the page gives it | Does `crear` repeat it? |
| --- | --- | --- |

For the last column read the `crear` function, at the end of `taller/reparaciones.py`, and the `reparaciones` table in `taller/esquema.sql`. In `crear`, `pedir_rol("cliente")` stops with 403 if no client account has signed in; `abierta()` gives the connection to the database; `cursor.lastrowid` is the number of the new row, and `redirect(url_for(...), 303)` sends you to that repair’s page. In your fix, all four stay as they are.

If the pages do not open, answer with the three readings in this class and write down that you did not check it against them. That is enough to carry on.

**To pick up later:** save the table.

## 2. Sending what the screen does not allow (30 min)

1. Run `python3 explorar.py`. It sends the valid submission and shows what ended up in the database.
2. You are going to send four submissions, each with **a single** change from `VALIDO`:
   - a type that is not on the list: `television`;
   - a cost of `1`;
   - the previous day’s date: `2027-03-09`;
   - without the `titulo` field. Not empty: absent.
3. **Prediction.** Before writing anything, fill in this table:

   | Submission | Which code does it answer? | Is it saved? What ends up in that field? |
   | --- | --- | --- |

4. Add them to the `ENVIOS` dictionary in `explorar.py` and run it.
5. Which one surprised you? Explain what ended up in `titulo`, and why there was no error.
6. What would the workshop’s screen say about these four repairs? Who would notice, and when?

**To pick up later:** save `explorar.py` and its output.

## 3. The tests, red first (35 min)

**Do not touch `crear` yet.**

1. Read `pruebas/test_modelo.py` and run:

   ```sh
   python3 -m unittest discover -s pruebas
   ```

   `discover -s pruebas` looks for the files in that folder that start with `test` and runs their tests. Each dot is one that passed.
2. In `pruebas/test_crear.py`, write four tests, one per submission. They have to look at **the database**, with `self.nuevas()` (the new rows), and also at the code when the submission is rejected. A rejected submission answers 400.
3. With the cost there is a decision to make: the server can reject the submission or it can save it with the correct cost. Choose one and write the test for that.
4. **Prediction.** How many will pass, how many will say `FAIL` and how many `ERROR`? On which line will each one stop?
5. Run them and save the output in `antes.txt` (before):

   ```sh
   python3 -m unittest discover -s pruebas 2> antes.txt
   ```

   `unittest` writes to the error output. `2>` sends it to the file.
6. Read the reason for each failure. If any says `ERROR`, or fails because of something else, correct the test. If any passes, find out why: there is no fix yet.

**To pick up later:** save `test_crear.py` and `antes.txt`.

## 4. The fix, on the server (45 min)

These are the rules:

| Field | Rule |
| --- | --- |
| `tipo` | Required. One of those in `COSTOS` |
| `titulo` | Required. Between 1 and 80 characters, not counting the spaces at both ends |
| `apellido` | Required. Between 1 and 60 characters, not counting the spaces at both ends |
| `fecha` | Required. A date that exists, from today up to 90 days later, both ends included |
| `costo` | The server works out the one that is saved from the type. If a different one arrives, correct it or reject the submission, depending on what you chose in part 3. A submission that does not bring this field also has to get in |

A submission that does not comply answers 400, saves nothing and shows the form again with what has to be corrected. If you prefer code 422, that works too: use it for all of them, and in your tests.

1. In `taller/reparaciones.py`, write a function that takes the data and today’s date, and returns the checked values and the errors, like `revisar_turno` in reading 3. Today is `current_app.config["HOY"]()`. Do not use `date.today()`: the test could not choose the day. You will need `date`: add it to the `datetime` `import`.
2. Use it in `crear`. To show the page again, `formulario(datos, errores)` is already made.
3. **Prediction.** How many tests pass now? Run the tests and save the output in `despues.txt` (after).
4. Add tests for what **still has to get in**: a surname with an apostrophe, one with an accent and a title with an emoji. Check that it is saved exactly as it was sent.
5. Add the edges: today, 90 days later and 91 days later; a title of 80 characters and one of 81. `"t" * 80` builds the first. Run everything again and save the output in `despues.txt` once more.
6. **Break it on purpose.** Remove one of the rules and run the tests. Does the one you expected fail, and only that one? Put it back.
7. Run the checker from `taller02`, with the environment active:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/02-lo-que-la-pantalla-no-permite/check.sh .
   ```

   On Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\02-lo-que-la-pantalla-no-permite\comprobar.py .`

The checker works on a copy. It sends submissions of its own to your application and then makes seven changes to it, one at a time: each change has to make one of your tests fail. It writes in Spanish: `bien` is fine, `FALLA` is a failure and «Todo bien» means all fine. A «Todo bien» does not say that your predictions and your explanations are right.

**Optional.** The hidden field is no longer needed. Take it out of `nueva.html`, together with the `<script>` line, and run everything again. If you want to see the form, `python3 servir.py` opens the workshop at `http://127.0.0.1:8018`, only for your machine, and shows a random password for each account. Ctrl and C stops it.

**To pick up later:** save `reparaciones.py`, `test_crear.py`, `despues.txt` and the checker’s output.

## 5. Correct data, badly used (12 min)

1. Read `validar_no_alcanza.py` (“validating is not enough”). The surname and the title comply with all your rules.
2. **Prediction.** Write what each of the four points will show. Then run it.
3. Your `crear` saves `D'Ávila` without trouble. Which part of `crear` makes that possible: your validation or something else?
4. Someone proposes rejecting the apostrophe and the `<` sign, “and that way we close off injection”. Answer them in three sentences: who it leaves out, what it does not cover and where each fix goes.

**To pick up later:** save the output and your answer.

## 6. No help: the bicycle rental (23 min)

On paper. Fictional case. A shop rents bicycles by the day. The form has a `<select>` with two plans, two dates that do not let you choose past days and a quantity between 1 and 4. In the code, `desde` is the first day, `hasta` the last, `cantidad` the quantity and `dias` the days. The server does this, and today is 10 March 2027:

```python
from datetime import date

PRECIOS = {"paseo": 3000, "montaña": 5000}


def revisar(datos, hoy):
    errores = []
    if datos.get("plan") not in PRECIOS:
        errores.append("plan")
    try:
        desde = date.fromisoformat(datos.get("desde", ""))
        hasta = date.fromisoformat(datos.get("hasta", ""))
        if desde < hoy or hasta < hoy:
            errores.append("fechas")
    except ValueError:
        errores.append("fechas")
    try:
        cantidad = int(datos.get("cantidad", ""))
        if cantidad > 4:
            errores.append("cantidad")
    except ValueError:
        errores.append("cantidad")
    return errores


def total(datos):
    desde = date.fromisoformat(datos["desde"])
    hasta = date.fromisoformat(datos["hasta"])
    dias = (hasta - desde).days + 1
    return PRECIOS[datos["plan"]] * int(datos["cantidad"]) * dias
```

If `revisar` returns no errors, the rental is saved with what `total` gives. Six submissions arrive:

| | plan | desde | hasta | cantidad | another field |
| --- | --- | --- | --- | --- | --- |
| A | `paseo` | `2027-03-10` | `2027-03-12` | `2` | |
| B | `gratis` | `2027-03-10` | `2027-03-12` | `2` | |
| C | `paseo` | `2027-03-10` | `2027-03-12` | `-2` | |
| D | `paseo` | `2027-03-15` | `2027-03-12` | `2` | |
| E | `paseo` | `2027-03-10` | `2027-03-12` | `2` | `total` = `1` |
| F | `paseo` | `2027-03-15` | `2027-03-12` | `-2` | |

Whoever wrote it noted: “All the fields are validated on the server and the server works out the total, so nobody can pay less. There is also a test: it sends the plan `gratis` (free), checks that nothing is saved and passes. It also passed before adding `revisar`, and the response was always 403”.

Hand in:

- what happens with each submission and, if it is saved, with what total;
- a verdict on the note: which part is true and which conclusion does not follow;
- the missing rules, written in words or in code, and why it is not enough to add only “the total has to be greater than zero”;
- what that test really says, and what you would change in it;
- what you cannot know with what is here.

**To pick up later:** save your answer before opening the solution.
