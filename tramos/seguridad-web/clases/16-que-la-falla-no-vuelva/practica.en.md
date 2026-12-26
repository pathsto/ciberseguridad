---
original: 57be63206d10
---
# From the report to the test that looks after everything

**Help allowed: documentation** in parts 1 to 4: the class texts, OWASP’s guides and the Flask and Python documentation. They are for looking up how something is written, not for getting the tests or the searcher ready-made. In part 5, **no help**. Everything is free and needs no account.

**Before checking** write down what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence demonstrates and something it does not.

The practice adds up to 205 minutes in five parts. The best places to stop are the end of part 3 and the end of part 4.

**What you need.** A terminal, a text editor and Python 3.10 or later. You need a connection only once, to install Flask, the tool the application is written with.

**The files.** Download the repository, copy the starting folder and set up a **virtual environment**: a folder, `.venv`, where Flask is installed without touching your system’s Python.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/16-que-la-falla-no-vuelva/inicial taller16
cd taller16
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`-m venv .venv` creates the environment, and `. .venv/bin/activate` activates it in that terminal. `pip` is Python’s installer, and `requirements.txt` says which version of Flask to install. If you open another terminal, go back to the folder and repeat only the line that activates it.

Without `git`, download the ZIP from the repository’s page and copy that folder by hand. The one in the ZIP is called `ciberseguridad-main`: write that name where the practice says `ciberseguridad`. On Windows, create the environment with `py -m venv .venv`, activate it with `.venv\Scripts\activate` and then type `python` where it says `python3`. We have not tested the practice on Windows or on a Mac: if something comes out different, note it down.

| File | What it is |
| --- | --- |
| `taller/reparaciones.py` | The repairs: viewing, adding and changing them. It has the shared permission, `buscar_permitida` |
| `taller/listados.py` | Searches, exporting, the simulated agent and the prices |
| `taller/fotos.py`, `taller/ingreso.py` | The photos; and signing in, the session, the roles, the headers and the log |
| `apoyo.py` | Sets up a test workshop, with a temporary database, and makes requests |
| `matriz.py` | Who can use each route. It is half filled in |
| `buscador.py` | The searcher. It is half written |
| `pruebas/` | Two files of tests, with room for yours |
| `cambio/` | A change delivered by an assistant. Do not open it until part 4 |

The programs keep their names and messages in Spanish. The ones you will use most: `buscar_permitida` (find it if allowed), `visibles` (the ones this account can see), `permitir` (allow these roles), `comprobante` (receipt), `garantia` (warranty), `comentar` (comment), `cancelar` (cancel), `asignar` (assign), `editar` (edit), `cambiar_estado` (change the status), `exportar` (export), `resumen` (summary), `ordenadas` (sorted), `buscar` (search), `lista` (list), `mostrar` (show), `subir` (upload), `pedir` (request), `nuevo` (new), `guardado` (saved), `rutas` (routes), `marcadas` (flagged) and `ACEPTADAS` (accepted).

The case, the accounts and the data are fictional. Ana and Bruno are customers, Tomás and Teo do the repairs and Carla coordinates. Repairs 1 and 3 are Ana’s; 2 is Bruno’s. Tomás has 1 and 2 assigned.

**The workshop’s rule:** each customer reaches only their own repairs; whoever does the repairs, only the ones assigned to them; coordination, all of them. Whoever is not entitled gets **404**, just as if it did not exist.

The tests use Flask’s test client: they make requests without opening any port. This copy has flaws on purpose: do not publish it, and do not try these requests on other people’s applications.

**If something fails, do not go on to the next step.** Note down the command and the message.

- `No module named 'flask'`: the environment is not active, or it has not been installed.
- `No module named 'apoyo'`, `'taller'` or `'matriz'`: you are not in the `taller16` folder.
- `ensurepip is not available`: on Ubuntu and Debian, the `venv` module is installed separately, with the `python3-venv` package.
- `IndentationError` or `SyntaxError`: look at the line it points to and the one before.
- If a test says `ERROR` and not `FAIL`, it broke off before comparing: read the last line of that block.

**If you cannot install Flask,** the searcher works all the same, and so does the step that sets up the rehearsal. Read the rest, write the predictions and the tests, and compare with the outputs in the solution. In your report write “read” for what you did not run.

## 1. One report, one test (25 min)

Open [OWASP’s authorization guide](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) and read “Create Unit and Integration Test Cases for Authorization Logic”. Answer in your own words: which flaws does it say these tests are good for, and what do they not replace? If the page does not open, answer with reading 3 and note that you did not check it against the guide.

This report arrived, from Bruno:

> I signed in with my account and opened `/reparaciones/1/comprobante`. I saw a repair that is not mine.

1. In `pruebas/test_aviso.py`, read `UsoComun` (ordinary use). `self.taller.pedir("reparaciones.ver", "ana", 1)` requests that route, by its name, with Ana’s session and for repair 1. The name is the file’s plus the function’s.
2. In the class `Aviso` (report) write two tests. One: Bruno requests `reparaciones.comprobante` for repair 1 and gets 404, without “Vidrio partido” (broken glass, the title of that repair) in the text. The other: Ana requests it and gets it. Each test is a function whose name starts with `test_`.
3. **Prediction.** Which one fails, and with what message? Run:

   ```sh
   python3 -m unittest discover -s pruebas
   ```

   `discover -s pruebas` looks for the files in that folder that start with `test` and runs their tests.
4. In `taller/reparaciones.py`, compare the functions `ver` and `comprobante`. Both have `@permitir`. Write the **cause** in one sentence, without naming the receipt.
5. Fix `comprobante` with what the workshop already has for that. Run the tests again.

**To pick up later:** keep the sentence with the cause and both outputs.

## 2. The same cause somewhere else (50 min)

**In this part you search and take notes. Do not fix anything else yet.**

1. Ask Flask for the list of routes:

   ```sh
   python3 -m flask --app taller routes
   ```

   `--app taller` says which folder has the application. The first column is each route’s name and the last, its address. `<int:numero>` is a number that arrives in the address.
2. Make this table, with one row for each route that shows or changes repairs. There are fifteen, not counting `crear` (create), which adds a new one. The last column comes from reading each function:

   | Route | How does it know which repair or repairs? | Where does it check whose they are? |
   | --- | --- | --- |

   `buscar_permitida` and `visibles` are two good ways. Is there another?
3. Now, the searcher. The rule is this: flag each function that **is a route**, **receives a `numero` parameter** and **does not call `buscar_permitida`**. In `buscador.py`, complete the two functions and the loop, where it says `Completá`. `es_ruta` (is a route) is already written, to use as a model. Reading 2 has the nodes you need.
4. **Prediction.** With your table beside you, which functions will it flag? Run `python3 buscador.py` and compare.
5. **Try it with a bad example and a good one.** In a new folder, `muestra` (sample), write a file with four made-up functions: a route that does not call `buscar_permitida`, another that calls it inside an `if`, another that only names it in a comment and a function with `numero` that is not a route. It does not need to work: the searcher reads it and does not run it. Run `python3 buscador.py muestra`. Which ones does it have to flag?
6. Write down, with the name of each function:
   - what it **flagged too much**, and why that function is fine;
   - which flaw in your table it **cannot see**, and what it would have to look at to see it;
   - two other ways of writing this flaw that would escape it.

**If you get stuck:** if it flags nothing, try each of the three conditions separately with `print(nodo.name)`. If it breaks off with `AttributeError`, you are asking for `id` on a node that is not a `Name`: ask first with `isinstance`.

**To pick up later:** keep the table, `buscador.py`, its output and the notes.

## 3. One test for every route (45 min)

Open [OWASP’s guide on authorization testing](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Testing_Automation_Cheat_Sheet.html) and read “Preparing to automate the authorization matrix”. Which two things does it ask you to do before automating?

1. Read `matriz.py` and complete the missing rows in both tables. `CON_NUMERO` means “with a number” and `SIN_NUMERO`, “without a number”. For each route with a number goes an account that is allowed, another **with the same role** that is not, and the complete data. For the ones without a number, where it gets the repairs from.
2. In `pruebas/test_rutas.py`, write four tests in `TodasLasRutas` (all the routes). `self.nuevo()` sets up a workshop where repair 1 already has a photo; use a new one for each request, so that one does not change another’s result.
   - **The matrix names every route**, and none too many. The workshop’s `rutas()` returns a dictionary with each route’s name and whether its address carries a number.
   - **Whoever is allowed gets through:** with each row of `CON_NUMERO`, a code lower than 400.
   - **Someone else’s account gets 404 and changes nothing:** `guardado()` returns what is in the tables, to compare before and after.
   - **The routes without a number do not bring in what is not theirs:** in the list, the search, the sorted list, the summary and the export, Ana sees “Vidrio partido” and Bruno does not.

   In the ones that walk through a table, `with self.subTest(ruta):` means that, if one route fails, the others are still looked at. With `pedir`, the data goes in `datos=...`.
3. In `Buscador`, write the fifth: what `marcadas` flags, without the line number, equals what is in `ACEPTADAS`. That is where you put what you have already looked at and is fine, with its reason.
4. **Prediction.** Which routes will fail, and in which test? Run it and keep the output in `rojo.txt` (red). `unittest` writes to the error output, and `2>` sends it to the file:

   ```sh
   python3 -m unittest discover -s pruebas 2> rojo.txt
   ```

5. Fix what is missing in `taller/`, each one where it originates. Run it again.
6. **Break it on purpose**, one thing at a time, undoing each change:
   - in `cancelar`, move the check to the end, after saving. Which part of the test notices?
   - take a row out of the matrix. What fails?

From now on, **a single command runs everything**, the searcher too: the one in step 4 of this part, with or without the `2>`.

**To pick up later:** keep `matriz.py`, the tests and `rojo.txt`.

## 4. The change that arrived finished (25 min)

An assistant delivered a new route, the invoice for each repair. The team has tests like yours, written in its own way.

1. Read `cambio/nota.txt` and `cambio/cambio.diff`. In a **diff**, `-` is a line taken out and `+` one added; the others help you find the place. Read `cambio/facturas.py` too. The note, translated:

   > I added the invoice for each repair. The route uses `@permitir("cliente")`, like the others, and it is already in the matrix. One test was failing because of the sample data and I adjusted it. I did not take out any test. I ran them all and they end in OK. Ready to merge.

   In the diff, the reason given for accepting the route is “it shows only the total, not the repair”. The two comments say “repair used by each test, when it is not 1” and “repair 3 is not finished yet”.
2. **Before running anything**, write your verdict: which statements in the note are true, what each change did in the tests and whether you would merge it. To know which repairs have an invoice, look at `FACTURAS` in `taller/base.py`.
3. Add the route to your copy, without the lines it changed in the tests:

   ```sh
   cp cambio/facturas.py taller/
   ```

   In `taller/__init__.py` make the two changes from the diff, and in your matrix add the row for `facturas.ver`. **Prediction:** which of your tests will fail? Run them.
4. Do in your tests the same as the assistant did and run them. What does the result say about the invoice?
5. Undo those changes in your tests, fix the route and run everything.
6. Write in two or three sentences **how you can tell** that the change weakened the test, for someone who only sees “OK”.
7. Run the checker from `taller16`, with the environment active:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/16-que-la-falla-no-vuelva/check.sh .
   ```

   On Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\16-que-la-falla-no-vuelva\comprobar.py .`

The checker works on a copy. In our tests it took less than 15 seconds; on your computer it may take longer. It makes requests to your application, gives your searcher a sample and then breaks the application in twelve ways, one at a time: with each one, some test of yours has to fail. `bien` is fine and `FALLA`, fails. A “Todo bien” (all good) does not say that your table, your notes and your verdict are right.

**To pick up later:** keep the verdict and the checker’s output.

## 5. No help: the rehearsal (60 min)

A script sets up another copy of the workshop with the permission fixed and **five flaws** chosen at random, with other causes. It does not say which. It takes your tests and your searcher.

1. From `taller16`:

   ```sh
   python3 ../ciberseguridad/tramos/seguridad-web/labs/16-que-la-falla-no-vuelva/fallas.py poner ../ensayo16 --en
   cd ../ensayo16
   ```

   `poner` means “put” and `ensayo`, “rehearsal”. `--en` gives the explanations in English. The active environment works there too. In the lab’s folder, `banco.py` and `registro_nuevo.py` have the answers: do not open them.
2. **Prediction.** Will your tests pass? Run them. What does that say about them? If you rewrote a route that was already fine, the searcher may flag it again: the rehearsal has it as it came. Add it to `ACEPTADAS`, with its reason.
3. Read `taller/` for **25 minutes** and write down each flaw in `informe.md` (report): file and function, cause, what it allows and how you checked it. To try out a suspicion, write a test and watch it fail. These are the stage’s ideas. Not all of them have a flaw:

   | Idea | Question |
   | --- | --- |
   | The server does not trust the screen | Is there a value the server has to decide that arrives in the request? |
   | Permission by data, by role and by field | Who reaches each route, which data and which field? |
   | Data does not become part of a command | Is anything pasted into a query? |
   | Someone else’s text comes out as text | Does any template let it through without converting it? |
   | Headers limit the damage | Do they go out in every response? |
   | Signing in does not reveal who has an account | Does the response change if the account does not exist? |
   | The server cuts off the session | What is left in the table on signing out and as time passes? |
   | A change comes from one of our own pages | Which values does the origin check accept? |
   | Someone else’s file does not choose its type | Who decides which type it is delivered as? |
   | The server chooses who it connects to | Is the whole host compared? |
   | An error gives no details, a log keeps no secrets | What does whoever made the request see? What is written down? |

4. Choose **three** and write, for each one, a test that fails, in `pruebas/test_ensayo.py`. Only then, fix it. If the application has to reject something, use the same code it already uses for similar cases. `apoyo.py` has some help: `anonimo()` (a client that has not signed in), `cliente(cuenta)` (one that has), `poner_clave` (set a password), `mensajes()` (the simulated emails), `romper()`, which causes an error, and `reloj`, which moves the clock forward.
5. Complete in the report **what your tests do not cover**.
6. Only then, compare:

   ```sh
   python3 ../ciberseguridad/tramos/seguridad-web/labs/16-que-la-falla-no-vuelva/fallas.py comparar .
   ```

   It shows the five flaws. For each one it says whether your application fixed it and whether your tests detect it in a copy that has only that one. It asks for three complete ones, ordinary use working and all your tests green.
7. Add to the report what you **missed** and what would have made you see it. If you wrote down something that is not on the list, it may be a mistake of yours or a flaw nobody put in on purpose: decide it with a test.

**If you do not get to three,** write how far you got and compare all the same. You can repeat it another day with a new folder: chance chooses again.

The same script keeps other flaws and a log for the stage’s assessment, with `--evaluacion`. Do not run it now: it is useful if you have not seen them.

**To pick up later:** keep `informe.md`, `test_ensayo.py` and the output.
