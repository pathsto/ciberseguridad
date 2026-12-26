---
original: b9978bf7fcfb
---
# Someone else’s text in five places

**Help allowed: documentation** in parts 1 to 5: the texts of the class, OWASP’s XSS guide and the documentation of Flask, Jinja, Python and MDN. They are for looking up how something is written, not for being handed the tests or the fix ready-made. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence shows and something it does not.

The practice adds up to 165 minutes in six parts. You can stop at the end of any of them and carry on another day.

**What you need.** A terminal, a text editor, a browser and Python 3.10 or later. A connection is needed just once, to install Flask, the tool the application is written with.

**The files.** Download the repository and copy the starting folder. Then set up a **virtual environment**: a folder, `.venv`, where Flask is installed without touching your system’s Python.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/06-texto-ajeno-en-cinco-lugares/inicial taller06
cd taller06
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`-m venv .venv` creates the environment, and `. .venv/bin/activate` activates it in that terminal. `pip` is Python’s installer, and `requirements.txt` says which version of Flask to install. If you close the terminal, go back to the folder and repeat only the line that activates.

Without `git`, download the ZIP from the repository’s page and copy that folder by hand. On Windows, create the environment with `py -m venv .venv`, activate it with `.venv\Scripts\activate` and then write `python` where it says `python3`. We have not tried the practice on Windows or on a Mac: if something comes out differently, write it down.

The programs keep their names and messages in Spanish. `titulo` is title, `apellido` surname, `foto` photo, `equipo` device, `comentario` comment and `resumen` summary.

| File | What it is |
| --- | --- |
| `taller/templates/reparacion.html` | The page of a repair. It has four of the five places |
| `taller/static/pagina.js` | That page’s program. It has the fifth |
| `taller/reparaciones.py` | The routes. You will touch `pagina` and `resumir` |
| `taller/templates/resumen.html` | The agent’s summary |
| `variantes.py` | The test text, with a variant for each place |
| `explorar.py` | Shows which HTML comes out with each variant |
| `servir.py` | Opens the workshop in your browser |
| `apoyo.py` | For the tests: it sets up a workshop with a temporary database and splits a page into elements |
| `pruebas/test_modelo.py` | Two finished tests, to use as a model |
| `pruebas/test_salida.py` | The control. Your tests are missing |
| `borrar_no_alcanza.py` | For part 5 |

The rest of `taller/` deals with accounts, sessions and the database. It works and there is no need to read it. The case, the accounts and the data are fictional. The agent is simulated: it uses no model.

**Only on your machine.** This copy has flaws on purpose. `servir.py` listens on `127.0.0.1`, which is your own computer, and it is not published on the internet. The test texts change the title of a tab and nothing more. Do not load them into other people’s pages: testing somebody’s system without written permission is not part of this class.

**If something fails, do not go on to the next step.** Write down the command and the message.

- `No module named 'flask'`: the environment is not active, or the installation is missing.
- `No module named 'apoyo'` or `'taller'`: you are not in the `taller06` folder.
- `ensurepip is not available`: on Ubuntu and Debian, the `venv` module is installed separately, with the `python3-venv` package.
- `Address already in use` or “Port 8018 is in use”: there is already a `servir.py` open in another terminal. Stop it there with Ctrl and C.
- `TemplateSyntaxError`: look at the line it points to. Usually a brace or an `{% endif %}` is missing.
- If `pip` cannot download, carry on with the saved outputs, as explained below.

**If you cannot install Flask,** read the programs, still write the predictions, the tests and the fix, and compare with the outputs that come in the solution, which include what was seen in two browsers. In your report write “read”, not “run”.

## 1. The five places, by reading (30 min)

Open [OWASP’s XSS guide](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) and read “Output Encoding” and “Safe Sinks”. You can skip what is about CSS. Then read “Cross-Site Scripting (XSS)” in Flask’s [Security Considerations](https://flask.palletsprojects.com/en/stable/web-security/). Answer in your own words:

1. Why are there several ways of encoding an output and not just one?
2. According to the guide, why do an attribute’s quotes matter even if the value is escaped?
3. Which two cases does Flask say Jinja’s escaping does not protect you from?
4. What do the destinations the guide calls safe have in common?

Now read `reparacion.html` and `pagina.js`, and look for where each text lands. Draw up the table you will fill in throughout the practice:

| Text | Where it lands | Does the variant work? Prediction | Observed | Fix | Test |
| --- | --- | --- | --- | --- | --- |

It has six rows: `titulo`, `apellido`, `foto`, `equipo`, `comentario` and the agent’s summary.

Read `variantes.py` and fill in the **prediction** for each row: whether it is going to work, and whether somebody has to do something, such as a click. Explain in one sentence which part of each variant is the one that breaks the place.

If the pages do not open, answer with the readings and note that you did not check it against them.

**To pick up later:** save the table.

## 2. What comes out and what happens (35 min)

1. Run `python3 explorar.py`. It loads each variant into a temporary database and shows the line of HTML the server sends. It opens no browser. On each line, point out where what the workshop wrote ends and where someone else’s text begins.
2. Run `python3 servir.py`. It shows two passwords and five addresses, one per place. Open `http://127.0.0.1:8018/ingresar` and sign in as `carla`, with her password. Carla coordinates and sees every repair.
3. Open the five addresses, one at a time. Look at the title on the tab: normally it says “Reparación” and the number. In `apellido`, touch the field. In `foto`, touch the link. Write down in the table what you **observed**.
4. Open `http://127.0.0.1:8018/resumen`. What does the tab say? Who wrote the text that did it?
5. Open repair 2. In whose name is it, according to the field, and what does the database say? The surname is at the end of `taller/base.py`. Which place explains the difference?
6. In that same repair, load the **title** variant as a comment: `<script>document.title = 'cambiado'</script>`. **Prediction** before pressing the button. What happened? Can it be said that this place is safe?
7. Did any prediction fail? Explain which rule of the browser you had not taken into account.

Stop the server with Ctrl and C. The database is deleted, and the next time it starts afresh with other passwords.

**To pick up later:** save the output of `explorar.py` and the table.

## 3. The tests, red first (30 min)

**Do not fix anything yet.** A test that fails before the fix and passes afterwards shows that it notices the difference.

1. Read `pruebas/test_modelo.py`. `Pagina`, in `apoyo.py`, splits the HTML into elements: `buscar("h1")` returns a list, and each element has `"etiqueta"` (tag), `"atributos"` (attributes) and `"texto"` (text). `datos()` returns what the page leaves in `REPARACION`. It runs nothing.

   A `class` groups the tests on one topic, and `self` keeps what they share. `setUp` runs before each one and sets up a new workshop. `self.assertEqual(a, b)` fails if they are not equal, and `self.assertIn(a, b)`, if `a` is not in `b`. In `test_salida.py`, `self.ver(titulo="...")` loads a repair with that data and returns its page, already split into elements.
2. Run the tests that are included:

   ```sh
   python3 -m unittest discover -s pruebas
   ```

   `unittest` is Python’s module for tests. `discover -s pruebas` looks in that folder for the files that start with `test` and runs the functions that start the same way. Each dot is one that passed.
3. In `pruebas/test_salida.py` write one test for each of these five texts:
   - **title:** the `h1` shows exactly what was written;
   - **surname:** `value` has the whole surname and the field gained no attributes;
   - **photo:** no link leads to an address with a scheme that is not allowed. Try the variant and two more;
   - **device:** `datos()` brings the device as it was written and there is no extra script. First check how many scripts there are;
   - **the agent’s summary:** it shows as text a title and a comment that are someone else’s, with no new elements.
4. Add a sixth with **ordinary texts** that have signs in them, such as `Cambiar <b>vidrio</b> & marco` or `D'Ávila de la Fuente`: they have to look the same.
5. The comment is left out of these tests. Write why.
6. **Prediction.** Which ones will say `FAIL` and which `ERROR`? `FAIL` means the comparison did not match; `ERROR`, that the test was cut short before comparing.
7. Run them and save the output in `antes.txt` (before):

   ```sh
   python3 -m unittest discover -s pruebas 2> antes.txt
   ```

   `unittest` writes to the error output. `2>` sends it to the file.
8. Read the reason for each failure. If one says `ERROR`, or fails for another reason, correct the test. If one passes, find out why: there is no fix yet.

**To pick up later:** save `test_salida.py` and `antes.txt`.

## 4. One fix per place (35 min)

Fix them one at a time, and run the tests after each one: did the one you expected stop failing?

| Text | What goes there |
| --- | --- |
| `titulo` | Jinja’s escaping |
| `apellido` | Quotes, as well as escaping |
| `foto` | A list of allowed schemes, with `https` and `http`. If it is not on the list, the page does not put in the link |
| `equipo` | `tojson`. The page has to keep leaving `const REPARACION = ...` with `numero` and `equipo`, because `pagina.js` uses them |
| `comentario` | `textContent` |
| Summary | Escaping, without a `<br>` left written in view |

1. Make the six fixes. The texts are still saved as they were written: the precaution goes in the output. The list of schemes can go in `reparaciones.py` or in the template.
2. Run the tests and save the output in `despues.txt` (after). Run `explorar.py` as well and compare with the output from part 2.
3. Open `servir.py` again: templates are read at startup, so you have to stop it and run it again. Repeat steps 2 to 5 of part 2. Write down what is seen now, apart from the title on the tab: does what the person wrote read in full?
4. **Break it on purpose.** Put `| safe` back in the title and run the tests. Does the one you expected fail? Take it out. Then put `innerHTML` back in `pagina.js`. Does any test notice? Leave `textContent`.
5. Run the checker from `taller06`, with the environment active:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/06-texto-ajeno-en-cinco-lugares/check.sh .
   ```

   On Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\06-texto-ajeno-en-cinco-lugares\comprobar.py .`

The checker works on a copy. It sends texts of its own to your application and then makes seven changes to it, one at a time: each change has to make some test of yours fail. It only reads `pagina.js`; it does not run it. That is why the comment is checked in the browser. A «Todo bien» (all fine) does not say that your predictions and your explanations are right.

**To pick up later:** save the files you changed, `despues.txt`, the table and the checker’s output.

## 5. Deleting is not enough (12 min)

`borrar_no_alcanza.py` has a function that deletes `<script` from a text. It only shows texts in the terminal.

1. Run it. With the title variant, it seems to work.
2. Add to `EJEMPLOS` (examples) two texts that try to change the title of the page and are still whole **after** the deletion:
   - one that does not carry `<script`. You already have several;
   - one that does carry it, and in which what is left, once joined, builds the tag again.
3. **Prediction.** Write what it will show for each one. Then run it.
4. Write an honest comment that this function ruins.
5. Somebody proposes: “we repeat the deletion until none is left, and we add `onerror` and `javascript:` to the list”. Answer in three sentences: what is still not covered, who it harms and where the fix goes.

**To pick up later:** save the output and your answer.

## 6. No help: the club’s noticeboard (23 min)

On paper. Fictional case. A club has a noticeboard where anyone posts a notice. The page is made with Flask, and Jinja’s autoescaping is on. This is a function the template uses; `limpiar` is clean and `direccion`, address:

```python
def limpiar(direccion):
    return direccion.replace("javascript:", "")
```

And these are the outputs. `aviso` is the notice, with its title, site and email; `sugerencia` is a suggestion:

```html
<h2>{{ aviso.titulo }}</h2>
<img src="/tapa.png" alt={{ aviso.titulo }}>
<a href="{{ limpiar(aviso.sitio) }}">Más datos</a>
<a href="mailto:{{ aviso.correo }}">Escribir</a>
<script>const AVISO = "{{ aviso.titulo }}";</script>
<p>{{ sugerencia | safe }}</p>
```

In order, they are A, B, C, D, E and F. The club’s agent writes `sugerencia` after reading the notice. In another file there is a seventh, G:

```js
autor.textContent = "Publicado por " + AUTOR;
```

Whoever made it noted: “Jinja escapes everything, and we also delete `javascript:` from the links. I posted a notice with the title `<b>hola</b>` and the heading reads `<b>hola</b>`, signs included. It is proven that no one else’s text runs on this page”.

Hand in:

- for each letter, whether the output is the one that goes in that place. If it is not, which text shows it and what you would put;
- one letter in which the problem can also be seen with an ordinary notice, with no bad intention, and what would be seen;
- a verdict on the note: which part is true, what that test shows and which conclusion does not follow;
- what you would check with the test client and what in the browser;
- what you cannot know from what is here.

**To pick up later:** save your answer before opening the solution.
