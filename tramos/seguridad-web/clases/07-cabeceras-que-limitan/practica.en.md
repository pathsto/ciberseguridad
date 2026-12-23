---
original: 6f79f42c2223
---
# A policy for the workshop

**Help allowed: documentation** in parts 1 to 6: the class texts, the OWASP guides, MDN and the Flask and Python documentation. They are for looking up how something is written, not for getting the policy or the tests ready-made. In part 7, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it does not.

The practice adds up to 180 minutes in seven parts. You can stop at the end of any of them and carry on another day.

**What you need.** A terminal, a text editor, a browser and Python 3.10 or later. You need a connection only once, to install Flask.

**The files.** Download the repository, copy the starting folder and create a **virtual environment**: a folder, `.venv`, where Flask is installed without touching your system’s Python.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/07-cabeceras-que-limitan/inicial taller07
cd taller07
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`-m venv .venv` creates the environment, and `. .venv/bin/activate` activates it in that terminal. `pip` is Python’s installer, and `requirements.txt` says which version of Flask to install. If you open another terminal, go back to the folder and repeat only the line that activates it.

Without `git`, download the ZIP from the repository page and copy that folder by hand. The one in the ZIP is called `ciberseguridad-main`: write that name wherever the practice says `ciberseguridad`. On Windows, create the environment with `py -m venv .venv`, activate it with `.venv\Scripts\activate` and then write `python` wherever it says `python3`. We have not tried the practice on Windows or on Mac: if something comes out differently, note it down.

The programs keep their names and messages in Spanish. `taller` is workshop, `reparación` is repair and `cabeceras` is headers.

| File | What it is |
| --- | --- |
| `taller/cabeceras.py` | Empty. Your nonce and your headers go here |
| `taller/templates/reparacion.html` | The page for one repair. It has the flaw and three scripts of the workshop’s own |
| `taller/templates/nueva.html` | The form for entering a repair. It has another script of its own |
| `taller/static/` | The two scripts that are in files |
| `taller/reparaciones.py` | The routes. Near the beginning it sets a header |
| `recorrer.py` | Requests several pages and shows which headers each one brings. Two are missing |
| `pruebas/test_cabeceras.py` | A control. Your tests are missing |
| `servir.py` | Opens the workshop at `http://127.0.0.1:8018` |
| `otra_pagina.py` | A page of yours on port 8019, which tries to show the workshop in a frame |

`apoyo.py` sets up a test workshop with a temporary database. The rest of `taller/` deals with accounts and the database. It works and there is no need to read it. The case, the accounts and the data are fictional. Everything runs on your machine: `127.0.0.1` is the address a computer uses to talk to itself. Do not publish this copy, because it has a flaw on purpose, and do not try these texts on other people’s sites.

**If something fails, do not go on to the next step.** Write down the command and the message.

- `No module named 'flask'`: the environment is not active, or it still has to be installed.
- `No module named 'apoyo'` or `'taller'`: you are not in the `taller07` folder.
- `ensurepip is not available`: on Ubuntu and Debian, the `venv` module is installed separately, with the `python3-venv` package.
- `Address already in use`: there is already a `servir.py` open. Stop it with Ctrl and C in its terminal.
- **You changed something and the page is the same:** stop `servir.py`, open it again and reload.
- `'nonce' is undefined`: the template uses it and `cabeceras.py` does not offer it yet.
- If `pip` cannot download, carry on with the saved outputs, as explained below.

**If you cannot install Flask,** read the programs, write the predictions, the policy and the tests all the same, and compare with the outputs and warnings in the solution. In your report write “read”, not “run”.

## 1. What limits the workshop today (25 min)

Open [OWASP’s CSP guide](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html) and read “Strict CSP”. Then, in the [one on HTTP headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html), read “X-Content-Type-Options” and “Referrer-Policy”. Answer in your own words:

1. Why is it not a good idea to have a program that puts the nonce on every `<script>` tag?
2. OWASP’s nonce policy adds `'strict-dynamic'`. What does it allow? Does the workshop need it?
3. What has to be looked after across the whole site for `nosniff` to be of use?

If the pages do not open, answer with the readings and note that you did not check them.

Now the workshop:

1. In `recorrer.py`, add to the `respuestas` function the two requests that are missing: an address that does not exist and a server failure. `taller.romper()` deletes a table from the test database; after that, requesting `/reparaciones/1` fails.
2. **Prediction.** Read the first lines of `taller/reparaciones.py`, up to `visibles`. Which responses in the round are going to bring `nosniff`? Run `python3 recorrer.py` and save the output in `antes.txt`.
3. Open the workshop with `python3 servir.py`. The first time, it shows a random password for each account: write down the one for `ana`. Sign in at `http://127.0.0.1:8018`, open her repair and look at the tab title, the step (“Paso”), the characters left (“Quedan”) and the button «Mostrar u ocultar» (show or hide).
4. Leave these three comments, one at a time. **Prediction:** what will the title say after all three? What will be seen in the list?

   ```html
   Hola <script>document.title += " A"</script>
   ```

   ```html
   <img src="" onerror="document.title += ' B'">
   ```

   ```html
   <strong>El taller se mudó</strong>
   ```

   The second one is an image with no address. It cannot be loaded, and `onerror` says what to run when that happens.
5. In another terminal, with the environment active, run `python3 otra_pagina.py` and open `http://127.0.0.1:8019` in the same browser. What is seen inside the frame?

**To pick it up again:** keep `recorrer.py`, `antes.txt` and what you saw.

## 2. The policy, in report-only (30 min)

**Do not touch the templates yet, and do not remove `| safe`.**

1. In `taller/cabeceras.py`, write:
   - the `nonce()` function from reading 2, complete. At the very top go `import secrets` and `from flask import g`: without them, `servir.py` shows `NameError`;
   - a function `agregar(respuesta)` that sets `Content-Security-Policy-Report-Only` with `script-src` and the nonce, `object-src 'none'` and `base-uri 'none'`, and returns the response;
   - in `instalar(app)`, two lines: `app.after_request(agregar)` and `app.jinja_env.globals["nonce"] = nonce`. The second one lets the templates use `nonce()`.

   In `script-src` goes **only** the nonce. `'strict-dynamic'` is optional.
2. **Prediction.** Read `reparacion.html` and `nueva.html`. Complete this table with every script, the workshop’s own or from a comment:

   | Page | Which script it is | Our own? | Will it give a warning? |
   | --- | --- | --- | --- |

3. Stop `servir.py` and open it again. Open the browser’s tools (F12 in many of them) and find the console tab. Reload the repair, and then the page for entering a new one.
4. Compare the warnings with your table. The wording changes between browsers and versions: look for which script each one names and which directive it does not meet. Count scripts, not lines: the same one may appear more than once.
5. What does the title say now? Explain why.
6. Run `recorrer.py`. Which responses bring the report-only header (the `aviso` column)? And `nosniff`?

If the console shows nothing, look in the network tab, in the response headers, to see that the policy is there. If it is there and there are no warnings, check that you reloaded the page with the console open.

**To pick it up again:** keep your table, the warnings and `cabeceras.py`.

## 3. Adapt your own and enforce (35 min)

1. Adapt the workshop’s own scripts in both templates. Those in a tag carry `nonce="{{ nonce() }}"`. The button’s code goes to `static/reparacion.js`, with `addEventListener`.
2. **Prediction.** Which scripts will still give warnings, and whose are they? Restart, reload both pages and check.
3. If there is any left for one of our own scripts, go back to step 1. If not, change the header’s name to `Content-Security-Policy`.
4. **Prediction.** With the policy enforced, what will happen with each of the three comments, and with the step, the counter, the button and the cost on the new page? Restart and complete:

   | What | Without a policy | In report-only | Enforced |
   | --- | --- | --- | --- |

5. Open the page source (in many browsers, Ctrl and U). Look for the comments. How did they arrive? What does that say about the flaw?
6. Reload the page source twice and compare the nonce.

**To pick it up again:** keep the templates, `reparacion.js`, `cabeceras.py` and the table.

## 4. In every response, with tests (35 min)

**The tests first.** In `pruebas/test_cabeceras.py`, write three. `respuestas(self.taller)` gives you the name and the response of each request in the round.

A test is a function whose name starts with `test_`, inside the `Cabeceras` class; it receives `self`, which brings the test workshop. `self.assertEqual(a, b)` fails if the two values are different, and `self.assertIn(a, b)`, if the text `a` is not in `b`. `respuesta.headers.get("X-Content-Type-Options")` gives a header’s value, or `None` if it is not there.

1. **Every response** brings `X-Content-Type-Options: nosniff`, the `Referrer-Policy` you choose and an **enforced** CSP with the three directives you already have and `frame-ancestors 'none'`. `with self.subTest(nombre):` means that, if one fails, the rest are still looked at.
2. **The nonce changes** in each response.
3. **The page’s scripts carry the nonce of their own header**, in `/reparaciones/1` and in `/reparaciones/nueva`.

For `Referrer-Policy`, choose a value that does not send the page’s path to another site, and write down why that one.

4. **Prediction.** Which ones are going to fail? Run them and save the output in `rojo.txt`. `unittest` writes to the error output, and `2>` sends it to the file:

   ```sh
   python3 -m unittest discover -s pruebas 2> rojo.txt
   ```

   If any says `ERROR`, the test was cut short before comparing. Correct it.
5. Complete `agregar` until they pass. Remove the `no_adivinar` function from `reparaciones.py`, which is no longer needed.
6. Run `recorrer.py` and compare it with `antes.txt`.
7. **Break it on purpose.** Make `nonce()` always return the same text and run the tests. Which one fails? Can you tell by looking at the page? Put it back.
8. **Prediction.** What will be seen now at `http://127.0.0.1:8019`? Restart `servir.py`, reload that page and look at its console.

**To pick it up again:** keep the tests, `rojo.txt`, `cabeceras.py` and the output of `recorrer.py`.

## 5. The cause (15 min)

The policy stops the scripts, and the workshop keeps pasting someone else’s text.

1. Write a fourth test: leave the first comment from part 1 and check that it comes out on the page as text, not as a tag. Watch it fail.
2. In `reparacion.html`, remove `| safe`. It was telling Jinja, the program that builds the pages, that this text did not need escaping.
3. Run the tests and reload the page. How do the three comments look now?
4. Run the checker from `taller07`, with the environment active:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/07-cabeceras-que-limitan/check.sh .
   ```

   On Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\07-cabeceras-que-limitan\comprobar.py .`
5. Complete the table, one row per header: `Content-Security-Policy` (`script-src`), `Content-Security-Policy` (`frame-ancestors`), `X-Content-Type-Options` and `Referrer-Policy`.

   | Header | What it limits | What it does not | How you checked it |
   | --- | --- | --- | --- |

   In the last column, separate what a program tested, what you saw in the browser and what you only read.

The checker works on a copy. It sends requests to your application and then makes eight changes to it, one at a time: each change has to make one of your tests fail. It does not open a browser. A «Todo bien» (all fine) does not say that your buttons work, or that your table is right.

**To pick it up again:** keep the table and the checker’s output.

## 6. HSTS, on paper (15 min)

Fictional case. The workshop is going to have a public address, `taller.example`, with HTTPS and a certificate that is renewed every 90 days. The spare parts inventory is at `stock.taller.example`, which for now works only over HTTP, and the staff use it from their phones. Someone copied this line from a guide:

```text
Strict-Transport-Security: max-age=63072000; includeSubDomains; preload
```

`preload` asks for the name to go into a list that browsers bring built in.

1. What would happen if `servir.py` sent that header today, at `http://127.0.0.1:8018`?
2. What would happen to someone who uses the inventory and also visits `https://taller.example`? For how long?
3. The next day they remove the line. Is it fixed?
4. Write the value you would begin with and what would have to happen before each increase.
5. One day the certificate renewal fails. What changes for the clients because of HSTS?

## 7. No help: the vegetable garden (25 min)

On paper. Fictional case. A community garden has a page with notices that any member can write, and another with requests for seeds:

```python
NONCE = secrets.token_urlsafe(16)


@app.get("/")
def inicio():
    respuesta = make_response(render_template("inicio.html", nonce=NONCE, avisos=leer_avisos()))
    respuesta.headers["Content-Security-Policy"] = (
        f"script-src 'nonce-{NONCE}'; object-src 'none'; base-uri 'none'")
    return respuesta


@app.get("/pedidos")
def pedidos():
    return render_template("pedidos.html", pedidos=leer_pedidos())


@app.after_request
def limitar(respuesta):
    respuesta.headers["Content-Security-Policy-Report-Only"] = "frame-ancestors 'none'"
    if respuesta.status_code == 200:
        respuesta.headers["X-Content-Type-Options"] = "nosniff"
    return respuesta
```

This is `inicio.html`, the home page (`avisos` are the notices; the button says “I’ll water today”):

```html
<title>Huerta</title>
<ul>{% for aviso in avisos %}<li>{{ aviso | safe }}</li>{% endfor %}</ul>
<button id="regar" onclick="this.textContent = 'Anotado'">Hoy riego yo</button>
<p id="fecha"></p>
<script nonce="{{ nonce }}">document.getElementById("fecha").textContent = "Turno de hoy";</script>
```

And this one, `pedidos.html`, the requests:

```html
<title>Pedidos</title>
<ul>{% for pedido in pedidos %}<li>{{ pedido | safe }}</li>{% endfor %}</ul>
```

The program is restarted once a week. These things happen:

- **A.** Someone leaves a notice with `<script>document.title = "A"</script>`.
- **B.** Someone looks at the page source, copies the nonce and leaves a notice with `<script nonce="…">document.title = "B"</script>`, with that value.
- **C.** Someone leaves a request with `<script>document.title = "C"</script>`.
- **D.** Someone leaves a notice with `<h2>Hoy no se riega</h2>` (no watering today).
- **E.** Someone presses «Hoy riego yo».
- **F.** A page on another site shows the garden’s home page in a frame.
- **G.** Someone requests an address that does not exist.

Whoever wrote it noted: “The notices can no longer run anything, because there is a policy with a nonce. Nobody can put us in a frame, and nosniff always goes out. I tested it: I opened the home page, the title was right and the date appeared”.

Hand in:

- what happens in each case, from A to G. In G, say which headers the response brings;
- a verdict on the note: which part is true and which part does not follow from what they tested;
- the changes you would make, in order: first the one that fixes the cause;
- the minimal tests that would have shown it;
- what you cannot know from what is here.

**To pick it up again:** keep your answer before opening the solution.
