---
original: 30fd72ea7052
---
# Three tests and six changes

The practice adds up to 165 minutes in six parts. You can stop at the end of any of them: the “To pick it up again” note says what to save.

**Help allowed: documentation** in parts 1 to 5: the class’s texts, the lab’s README and the linked pages. It’s for finding out how something is written, not for being given the tests or the answers. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

The case is fictional: a housing cooperative keeps a record of its **repairs**, the ones its residents ask for. In the code, a repair is an `arreglo`. **A request** is always an HTTP request. The application is already made and you don’t change it today: you write its tests. Its pages and its code are in Spanish; the words you need are explained as they come up.

You need Python 3.10 or later and an internet connection to install Flask once. After that, everything runs on your machine and without starting a server. The commands say `python3` until you activate the environment; on Windows, type `py`. If you can’t install Flask, write the tests and the predictions anyway, compare them with the **saved output** at the end and note “read”, not “run”. Part 6 and the planted error don’t need it.

**If something fails,** don’t go on to the next step. Write down the command and the message, and look at “If something fails” in the README.

## 1. Read and get ready (30 min)

1. Read “Organizing test code” in the [unittest](https://docs.python.org/3/library/unittest.html#organizing-test-code) documentation. It’s enough to read up to the paragraph about the *test fixture*. Copy the words that say how often `setUp()` runs, and the ones that say what the difference is between a failure and an error.
2. Read “Sending Requests with the Test Client”, with “Form Data”, in [Flask’s documentation](https://flask.palletsprojects.com/en/stable/testing/#sending-requests-with-the-test-client). It uses `pytest`; you’re going to write the same thing with `unittest`. Which part of the response gives you the text of the page?
3. Get the lab. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings the repository; if you don’t have Git, download [the .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Go into `tramos/desarrollo-web/labs/08-pruebas-que-fallan`, build your copy and go into it:

   ```sh
   python3 laboratorio.py preparar en
   cd trabajo
   ```

   `preparar` means “get ready”, and `en` leaves your files and the messages in English. **From here on, everything is run in `trabajo`.**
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

   It applies to that terminal: if you open another one, activate it there too.
5. Install Flask and the packages it needs, in the versions the file says:

   ```sh
   python -m pip install -r requirements.txt
   ```

6. Open `app.py` and `reglas.py` (“rules”), and find where each thing that was **promised** is carried out:
   - `GET /arreglos` shows every repair, in any status.
   - `POST /arreglos` stores the title (`titulo`), the detail (`detalle`) and the area (`sector`) as they were typed, except for spaces at the ends, and answers 303. The repair starts in the status `nuevo` (“new”).
   - If the title is missing, if it’s longer than 80 characters or if the area isn’t on the list, it answers 422 and stores nothing.
   - There are no accounts to sign in with yet: `creado_por` (“created by”) is set by the server and is always 1, a made-up person.
7. `arreglos.db` is the **working database**, the one the application would use. It has four repairs. Write down its fingerprint, a number that comes from the whole content of the file and changes if the file changes. `huella` means “fingerprint”:

   ```sh
   python ../laboratorio.py huella
   ```

**To pick it up again:** save the two sentences, the fingerprint and the `trabajo` folder. Next time, go into it and activate the environment.

## 2. The list (25 min)

1. Open `test_arreglos.py`. It already has the temporary folder and two helpers: `poner` (“put”), which adds a repair directly to the database, and `guardados` (“stored”), which returns what’s in it. Why does neither of them run as a test?
2. `setUp` is missing three lines. Write them: `crear_base(…)` builds the tables in the file it’s given; `create_app({…})` takes the configuration, with `"TESTING"` and `"BASE"`; and `self.cliente` keeps the test client. **If you forget `"BASE"`, the application uses the working database.**
3. Write the first test, the one for the list. Put in at least two repairs, request `/arreglos` and look at the code and at each title being on the page. `self.assertIn(a, b)` requires `a` to be inside `b`. First, reread what was promised and decide **which status** to give each one: `nuevo`, `en_curso` (“in progress”) or `cerrado` (“closed”).
4. Predict what it’s going to show and run:

   ```sh
   python -m unittest -v
   ```

   With `-v` it shows the name of each test.
5. Change a title in the `assertIn` to one you didn’t put in, run it and read the failure. `F` or `E`? Put it right again.

**To pick it up again:** save `test_arreglos.py` with one test that passes.

## 3. A submission that gets in and one that doesn’t (30 min)

The areas on the list are `Escalera` (stairs), `Garaje` (garage), `Lavadero` (laundry room), `Patio` and `Terraza` (terrace).

1. **The valid one.** Send a `POST` to `/arreglos` with a title, a detail and an area. Look at both things: the code and what `guardados()` returns.
2. **The rejected one.** Choose **a single** rule to break and write down which. Look at both things here too.
3. Run all three. If one fails, read what arrived and what you expected before touching anything: is the test wrong or is the application? Today, the application that comes with the lab does what was promised.
4. Copy the rejected one on paper and cover the line that looks at `guardados()`. Which error in the application would it let through like that?
5. Run `python ../laboratorio.py huella` and compare it with the one you wrote down.

**To pick it up again:** save the three tests. Don’t add any more for now.

## 4. Six changes (35 min)

The lab comes with six changes. **Five break something that was promised and one only changes an internal name.** Each one is applied in a copy, with your tests inside.

1. Apply the first one. `cambio` means “change”:

   ```sh
   python ../laboratorio.py cambio 1
   ```

   It shows which lines go out, with `-`, and which come in, with `+`. The ones that start with a space don’t change.
2. **Before running anything**, decide whether something that was promised is different for whoever uses the application. Then write in `cambios.txt`, under “expected”, the name of the test you expect to fail, or `none`.
3. Run your tests on the copy. `-s` says which folder to look for them in:

   ```sh
   python -m unittest discover -s copias/cambio-1
   ```

4. Write under “first time” what failed. Read the reason: if the test you expected fails for **another** reason, that counts as a surprise too.
5. Repeat with the other five, one at a time. Don’t change any “expected” after running, and don’t touch your tests between one and the next.

**To pick it up again:** save `cambios.txt`. The copies can be deleted: they get built again.

## 5. What nobody was looking at (20 min)

1. Set aside the rows that say `none`. Which one is the name change? The others, if there are any, are changes that break something and got through.
2. **If one got through,** write down which behavior went unchecked. Add the missing test, or the missing check to one you already have.

   **If none did,** remove one of your own checks, predict which change will slip through and apply that change again. Then put the check back.
3. Run them all with no changes: they have to pass. Apply all six again, because each copy carries the tests from the moment it was built, and complete “at the end”.
4. Compare the working database’s fingerprint with the one from part 1.
5. **Before reviewing**, write down which row you’re least sure about. Then run (`revisar` means “review”):

   ```sh
   python ../laboratorio.py revisar
   ```

   It runs your tests, together and one by one, on the application and on each change, and compares with your table. A wrong prediction isn’t an error.

**To pick it up again:** save `test_arreglos.py` and `cambios.txt`.

## 6. The bicycle workshop (25 min)

On paper, no help. Fictional case: the code was written for the class.

A workshop takes bookings through a page. Each booking (`turno`) is for one, two or three bicycles (`bicis`):

```python
@app.post("/turnos")
def reservar():
    nombre = request.form.get("nombre", "").strip()
    bicis = request.form.get("bicis", "")
    avisos = []
    if not nombre:
        avisos.append("Falta el nombre.")
    if bicis not in ("1", "2", "3"):
        avisos.append("Elegí de 1 a 3 bicicletas.")
    if avisos:
        return " ".join(avisos), 422
    with closing(sqlite3.connect(app.config["BASE"])) as base:
        base.execute("INSERT INTO turnos (nombre, bicis) VALUES (?, ?)", (nombre, int(bicis)))
        base.commit()
    return redirect("/turnos", code=303)
```

The two messages say “The name is missing.” and “Choose from 1 to 3 bicycles.”. Lorena wrote the tests. Each one builds its database, and `guardados()` returns the rows as pairs, for example `[("Ema", 2)]`. All three pass:

```python
def test_reserva(self):
    respuesta = self.cliente.post("/turnos", data={"nombre": "Ema", "bicis": "2"})
    self.assertEqual(respuesta.status_code, 303)
    self.assertEqual(len(self.guardados()), 1)

def test_rechaza_nueve_bicis(self):
    respuesta = self.cliente.post("/turnos", data={"bicis": "9"})
    self.assertEqual(respuesta.status_code, 422)
    self.assertEqual(self.guardados(), [])

def test_falta_el_nombre(self):
    respuesta = self.cliente.post("/turnos", data={"nombre": "", "bicis": "1"})
    self.assertIn("Falta el nombre.", respuesta.text)
```

`test_rechaza_nueve_bicis` means “rejects nine bicycles”. Four changes, each in its own copy:

- **A.** The two lines that check `bicis` are deleted.
- **B.** In the `INSERT`, `int(bicis)` becomes `1`.
- **C.** The message “Falta el nombre.” now says “Escribí tu nombre.” (“Write your name.”). The workshop asked for it.
- **D.** The two lines that check `nombre` are deleted.

Hand in:

- for each change, which tests fail, and the line of the test or of the code that explains it;
- the lines you’d change in the tests so that they warn about the changes on this list that slip through today, and nothing but those;
- in C, which one you’d correct, the application or the test, and why;
- a verdict on this sentence of Lorena’s: “There’s a test for the nine bicycles and it passes, so that rule is guarded”.

**To pick it up again:** save your verdict before opening the solution.

## Saved output

This is real output from this lab, run by its `probar.sh` on 23 December 2026 on Ubuntu 24.04, with Python 3.12.3, Flask 3.1.3 and the solution’s tests. It shows test names and reasons: look at it only after writing yours. The file paths were shortened, and the times, which change on every run, were set to zero.

**A. The first three tests, with no changes**, with `python -m unittest -v`:

```text
test_envio_sin_titulo (test_arreglos.PruebasDeArreglos.test_envio_sin_titulo) ... ok
test_envio_valido (test_arreglos.PruebasDeArreglos.test_envio_valido) ... ok
test_lista (test_arreglos.PruebasDeArreglos.test_lista) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK
```

**B. Change 2 with those three tests:**

```text
.F.
======================================================================
FAIL: test_envio_valido (test_arreglos.PruebasDeArreglos.test_envio_valido)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "copias/cambio-2/test_arreglos.py", line 49, in test_envio_valido
    self.assertEqual(self.guardados(), [{
AssertionError: Lists differ: [] != [{'titulo': 'Portón que no cierra', 'detal[74 chars]: 1}]

Second list contains 1 additional elements.
First extra element 0:
{'titulo': 'Portón que no cierra', 'detalle': 'Queda abierto.', 'sector': 'Garaje', 'estado': 'nuevo', 'creado_por': 1}

- []
+ [{'creado_por': 1,
+   'detalle': 'Queda abierto.',
+   'estado': 'nuevo',
+   'sector': 'Garaje',
+   'titulo': 'Portón que no cierra'}]

----------------------------------------------------------------------
Ran 3 tests in 0.000s

FAILED (failures=1)
```

**C. Change 3 with those three tests:**

```text
F..
======================================================================
FAIL: test_envio_sin_titulo (test_arreglos.PruebasDeArreglos.test_envio_sin_titulo)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "copias/cambio-3/test_arreglos.py", line 57, in test_envio_sin_titulo
    self.assertEqual(self.guardados(), [])
AssertionError: Lists differ: [{'titulo': '', 'detalle': 'Queda abierto.[54 chars]: 1}] != []

First list contains 1 additional elements.
First extra element 0:
{'titulo': '', 'detalle': 'Queda abierto.', 'sector': 'Garaje', 'estado': 'nuevo', 'creado_por': 1}

+ []
- [{'creado_por': 1,
-   'detalle': 'Queda abierto.',
-   'estado': 'nuevo',
-   'sector': 'Garaje',
-   'titulo': ''}]

----------------------------------------------------------------------
Ran 3 tests in 0.000s

FAILED (failures=1)
```

**D. Change 6 with those three tests:**

```text
...
----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK
```

**E. The working database**, at the start and at the end. Your fingerprint will be a different one, because the file also holds the time it was created. If you prepared your copy in English, it says `4 repairs, fingerprint`:

```text
arreglos.db: 4 arreglos, huella 0e75536abaf0eb08
```

> **Source:** “Organizing test code” and “Test Discovery”, from the [unittest](https://docs.python.org/3/library/unittest.html) documentation, and virtual environments, from the [Python tutorial](https://docs.python.org/3/tutorial/venv.html), by the Python Software Foundation: link and paraphrase only. The test client, from [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt); changes: summary, and our own examples with `unittest`. The lab and the cases are our own.
