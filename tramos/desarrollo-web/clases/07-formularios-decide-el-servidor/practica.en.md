---
original: 6726951d9779
---
# Ten submissions for a form

The practice adds up to 200 minutes in six parts. You can stop at the end of any of them: the “To pick up again” note says what to save.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

The case is fictional: in a housing cooperative, whoever lives there asks for a **repair** with a form. The application is in Spanish: its word for repair is *arreglo*, and `titulo`, `detalle`, `sector` and `estado` are title, detail, area and status. **A request** is always an HTTP request; what you send with the form, or with your program, is a **submission** (*envío*). The data are made up and everything happens on your machine: send submissions only to your own application.

You need Python 3.10 or later, a browser and the Internet to install Flask once. The commands say `python3` until you activate the environment; on Windows, type `py`. If you can’t install it, use the **saved output** at the end: still write your submissions, your rules, your route and your predictions before looking at it, and note “read”, not “ran”.

**If something fails,** don’t go on to the next step. Note the command and the message, and look at “If something fails” in the README. You can close and open the server whenever you like.

## 1. Read and start the application (35 min)

1. Read “The POST method” in MDN’s [Sending form data](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Sending_and_retrieving_form_data#the_post_method). In which part of the request do the data go?
2. Read the beginning of [Client-side form validation](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation), up to “Different types of client-side validation”. Copy the sentence that says why it isn’t enough.
3. Read “Input Validation Strategies” in the [OWASP cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html#input-validation-strategies). What does it say about values that come from a drop-down menu?
4. Get the lab. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings the repository; if you don’t have Git, download [the .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Go into `tramos/desarrollo-web/labs/07-formularios-decide-el-servidor`, build your copy and go into it. `en` asks for the table and the messages in English:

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

   From now on, **in that terminal**, `python` is the environment’s. If you open another one, you have to activate it there too. Install Flask, in the version the list says:

   ```sh
   python -m pip install -r requirements.txt
   ```

6. Create the database and count the repairs it brings:

   ```sh
   python base.py crear
   python base.py contar
   ```

   The database is a single file, `arreglos.db`. `crear` (create) doesn’t delete anything if it’s already there; `contar` is count.
7. Start the server and leave that terminal in view:

   ```sh
   python -m flask --app app run --host 127.0.0.1 --port 8057
   ```

   `--app app` says the application is in `app.py`. With `--host 127.0.0.1` only your machine can connect, and `--port` is the port. It has to say `Debug mode: off`: debug mode allows code to be run from the browser, and it’s never used here.
8. Open `http://127.0.0.1:8057/arreglos` and go into “Pedir un arreglo” (ask for a repair). Ask for one, whichever you like, and **reload the page you’re left on**. If the browser warns that it’s going to repeat the submission, accept. How many are there in the list now? Look in the server’s terminal at which requests arrived.

Without debug mode, Flask doesn’t notice changes. **After touching a file, close the server with Ctrl-C and start it again.**

**To pick up again:** save the commands from steps 5 and 7. The next time, go into `trabajo` and activate the environment; there’s no need to install or create the database again.

## 2. The application without rules (40 min)

1. Open `app.py` and find the function `guardar` (save), with its `@app.post`. Today it saves whatever arrives. Then open `base.py` and read the table `arreglos`: which things doesn’t it let in?
2. Complete `envios.py`. There are ten submissions, and each comment says what’s special about its own. 1, 4 and 5 are done. “The rest is fine” means the other fields could be saved: if two things fail at once, you won’t know which one stopped it. Number 10 is yours to think up.
3. Complete `mandar` (send), in `enviar.py`. It’s the program that sends a `POST` without opening the page. You need three things:
   - `urlencode(campos)` builds the text `titulo=Timbre+sin+sonido&…`. With `.encode("ascii")` it becomes bytes, which is what travels.
   - `CLIENTE.open(direccion, data=cuerpo, timeout=10)` makes the request; with `data`, it’s a `POST`. The response has `.status`, `.headers.get("Location")` and `.read()`, which gives bytes: `.decode("utf-8")` turns them into text.
   - If the code doesn’t start with 2, `open` doesn’t return the response: it **raises** `urllib.error.HTTPError`. With `try` and `except … as error` you catch it, and `error` is used just like a response.
4. `CLIENTE` already comes made so as **not to follow** a 303. If it did, it would request the next page on its own and show you that one’s code. There’s no 303 yet: write down what this will be useful for.
5. **Before sending,** complete “expected” on the ten `without` lines of `envios.txt`, with `gets in` or `stays out`, and how many new rows you expect. Don’t change them from here on.
6. In **another terminal**, in `trabajo` and with the environment activated:

   ```sh
   python base.py contar
   python enviar.py
   python base.py contar
   ```

   It shows the submission’s number, the code and, if there is one, the address in `Location`. If you have to repeat the batch, the rows are added again: subtract before from after.
7. Complete “code” and “stopped by” on the `without` lines, and the row count. To know whether one got in, look at the rows, not just the code (`ver` is see):

   ```sh
   python base.py ver
   ```

8. In the server’s terminal, find the last line of the error for the ones that gave 500. Which rule of the table stopped them? Run `python enviar.py 8`, which also shows what arrived: what does that page tell someone who forgot a field?

**To pick up again:** save `envios.txt` and close the server.

## 3. The rules, in their function (30 min)

1. On paper, build the table of rules with the columns from the second reading: field, whether it’s required, what’s accepted and what you say if not. These are the ones the cooperative asked for:
   - `titulo`: required, up to 80 characters;
   - `detalle`: required, up to 500;
   - `sector`: one of the five in `SECTORES`.
2. Open `reglas.py`. `limpiar` is already done: it takes the three fields, puts `""` if one is missing and removes the spaces at the ends. It also changes `\r\n` into `\n`: a browser sends each line break in the detail as two characters, and while typing it’s counted as one.
3. Write `revisar`. It receives what `limpiar` returned and returns a dictionary with the reason for **each** field that doesn’t meet its rule, or `{}`. The reasons say what to do, in whichever language you like.
4. **Predict** which fields it will point out in each of your ten submissions. Then check it without a server:

   ```sh
   python reglas.py
   ```

   Is there one that’s rejected and should get in? A function that rejects everything also stops the bad ones.

**To pick up again:** save the table of rules and `reglas.py`.

## 4. The response (30 min)

1. Change the function `guardar` in `app.py`. It has to clean, check and choose:
   - if there are errors, return `nuevo.html` with `datos`, `errores` and `sectores=SECTORES`, and the code 422;
   - if there aren’t any, save with `base.guardar(datos)` and answer 303, to the list or to the repair just saved. `base.guardar` returns its number.
2. Open `templates/nuevo.html`. The field `titulo` already shows what was typed and its reason. Do the same with `detalle` and with `sector`. In the `<textarea>` the value goes between the tags; in the `<select>`, `selected` goes in the option that matches: `{% if sector == datos.sector %}selected{% endif %}`.
3. Don’t remove `required` or `maxlength`. What are they for, if the server checks anyway?
4. **Predict** what you’ll see if you send, from the page, a title of three spaces, a properly written detail and an area. Start the server and try it. Did the detail come back? Is the area still chosen?

**To pick up again:** save `app.py` and `nuevo.html`, and close the server.

## 5. All ten, in two ways (40 min)

1. Start with a new database and keep the earlier one. With the server closed, rename `arreglos.db` to `sin-reglas.db` (without rules) and run `python base.py crear`. Do your new rules fix what was left in `sin-reglas.db`?
2. **Before sending,** complete “expected” on the ten `with` lines of `envios.txt`, with the code, and the rows you expect with the program and with the screen.
3. **With the program.** Start the server, count, run `python enviar.py` once and count again. Complete “program” and the rows counted.
4. **With the browser.** Try all ten at `http://127.0.0.1:8057/arreglos/nuevo`, copying the values from `envios.py`. Write down the code, which you can see in the server’s terminal: it’s the one for the `POST`. Write `no` if the page didn’t let you build it or send it **exactly as it is**. Don’t change the page to manage it. Take care with three things:
   - In number 4, count what’s left in the field. If it was cut, it’s already another submission: don’t send it.
   - There are submissions the page has no way of building, because it doesn’t offer that option or that field. That’s also `no`.
   - Count the rows before and after.
5. Complete “stopped by”: the first thing that stopped it **from the screen**. It’s `browser`, `server`, `database` or `nothing`. If you put `no` under “screen”, it’s `browser`, also when the page has no way of building that submission: it never left the page.
6. Send number 1 from the page and **reload the one you’re left on**. Was another row added? Compare it with what happened in step 8 of part 1 and look at which request was repeated. Do it after counting, so that it doesn’t get into the count.
7. Look with `python base.py ver` at the status of the repair from submission 9. Why is that?
8. **Before checking**, note which line you have most doubts about. Then run, without leaving `trabajo`:

   ```sh
   python ../laboratorio.py revisar
   ```

   It doesn’t use your server or your database: it sends your submissions, and others, to the two versions of the application, with temporary databases. It works out the screen part from the limits your page has. Having predicted wrong isn’t an error.

**To pick up again:** save `envios.txt` and close the server.

## 6. The games library’s bookings (25 min)

On paper, no help. Fictional case: the code was written for the class.

A games library lends board games. This is the part that handles the form; `reservas` is bookings, `nombre` name, `juego` game and `dias` days:

```python
@app.post("/reservas")
def reservar():
    nombre = request.form.get("nombre", "")
    juego = request.form.get("juego", "")
    dias = request.form["dias"]
    errores = {}
    if nombre == "":
        errores["nombre"] = "Escribí tu nombre."
    elif "'" in nombre:
        errores["nombre"] = "Escribí tu nombre sin signos."
    if not dias.isdecimal() or int(dias) > 14:
        errores["dias"] = "Se presta por 1 a 14 días."
    if errores:
        return render_template("reserva.html", datos=request.form, errores=errores)
    guardar(nombre, juego, int(dias))
    return redirect("/reservas", code=303)
```

The reasons say “write your name”, “write your name without signs” and “lent for 1 to 14 days”. `isdecimal()` says whether a text has only digits. `guardar` does an `INSERT` with parameters into this table:

```sql
CREATE TABLE reservas (
    id      INTEGER PRIMARY KEY,
    nombre  TEXT NOT NULL,
    juego   TEXT NOT NULL,
    dias    INTEGER NOT NULL CHECK (dias >= 1)
);
```

On the page, all three fields have `required`; `dias` is `type="number"` with `min="1"` and `max="14"`, and `juego` is a drop-down list with Damas (draughts), Dominó and Ludo. The library wants to lend only those three, for 1 to 14 days, and to know in whose name. It wrote no other rule about names.

A program sends these six submissions:

| | `nombre` | `juego` | `dias` |
| --- | --- | --- | --- |
| a | `Nora` | `Damas` | `3` |
| b | `Nora` | `Ajedrez` (chess) | `3` |
| c | `Tomás D'Amico` | `Ludo` | `7` |
| d | three spaces | `Dominó` | `2` |
| e | `Nora` | `Damas` | `0` |
| f | `Nora` | `Damas` | doesn’t arrive |

Hand in:

- for each one, which code the program receives, whether a row is left and what stopped it;
- which ones the page would let through, exactly as they are, and what would happen;
- the changes you’d make in the code, written out, so that what should get in does and the rest receives a reason;
- after your changes, what each one would give;
- two more submissions you’d try, one that should get in and another that shouldn’t.

**To pick up again:** save your ruling before opening the solution.

## Saved output

This is real output from this lab, run by its `probar.sh` on 23 December 2026 on Ubuntu 24.04, with Python 3.12.3, Flask 3.1.3 and the solution’s code. From the log we removed the colours, the style sheet, and each line’s address and date.

**A. The server on starting.** `WARNING` says this server is for development, which is how we use it:

```text
 * Serving Flask app 'app'
 * Debug mode: off
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://127.0.0.1:8057
Press CTRL+C to quit
```

**B. Reloading in the version without rules** (part 1). The log, after saving a repair from Firefox 161 without a window and reloading, accepting the warning. There were three repairs and five were left:

```text
"GET /arreglos/nuevo HTTP/1.1" 200 -
"POST /arreglos HTTP/1.1" 200 -
"POST /arreglos HTTP/1.1" 200 -
```

**C. The ten submissions, without rules** (part 2): `contar`, `enviar.py` and `contar` again. Look at them only after predicting:

```text
arreglos: 3
 1  200
 2  200
 3  200
 4  500
 5  200
 6  200
 7  200
 8  500
 9  200
10  200
arreglos: 11
```

The rows, with `python base.py ver`:

```text
1 | 'Luz quemada en el pasillo' | Pasillo | cerrado | 1
2 | 'Canilla del patio que gotea' | Patio | en_curso | 1
3 | 'Baldosa floja en la entrada' | Entrada | nuevo | 1
4 | 'Timbre sin sonido' | Entrada | nuevo | 1
5 | '' | '' | nuevo | 1
6 | '   ' | Patio | nuevo | 1
7 | 'Botón del ascensor que hay que apretar varias veces para que pare en el piso dos' | Ascensor | nuevo | 1
8 | 'Barandas flojas' | Sótano | nuevo | 1
9 | 'Llave del patio' | Patio | nuevo | 1
10 | 'Espejo rajado' | Ascensor | nuevo | 1
11 | 'Humedad en la pared' | Pasillo | nuevo | 1
arreglos: 11
```

The last line of each error, in the server’s terminal:

```text
sqlite3.IntegrityError: CHECK constraint failed: length(titulo) <= 80
sqlite3.IntegrityError: NOT NULL constraint failed: arreglos.sector
```

What submission 8 received:

```text
 8  500
<!doctype html>
<html lang=en>
<title>500 Internal Server Error</title>
<h1>Internal Server Error</h1>
<p>The server encountered an internal error and was unable to complete your request. Either the server is overloaded or there is an error in the application.</p>
```

**D. The rules, without a server** (part 3), with `python reglas.py`. The reasons are the ones in the solution, in Spanish:

```text
1 {}
2 {'titulo': 'Escribí qué hay que arreglar.', 'detalle': 'Contá qué pasa y dónde.', 'sector': 'Elegí un sector de la lista.'}
3 {'titulo': 'Escribí qué hay que arreglar.'}
4 {'titulo': 'Usá 80 caracteres o menos. Ahora son 81.'}
5 {}
6 {'sector': 'Elegí un sector de la lista.'}
7 {}
8 {'sector': 'Elegí un sector de la lista.'}
9 {}
10 {'detalle': 'Usá 500 caracteres o menos. Ahora son 501.'}
```

**E. The ten submissions, with rules** (part 5), with a new database:

```text
arreglos: 3
 1  303  /arreglos/4
 2  422
 3  422
 4  422
 5  303  /arreglos/5
 6  422
 7  303  /arreglos/6
 8  422
 9  303  /arreglos/7
10  422
arreglos: 7
```

The server’s log. There’s no `GET`, because the program doesn’t follow the 303:

```text
"POST /arreglos HTTP/1.1" 303 -
"POST /arreglos HTTP/1.1" 422 -
"POST /arreglos HTTP/1.1" 422 -
"POST /arreglos HTTP/1.1" 422 -
"POST /arreglos HTTP/1.1" 303 -
"POST /arreglos HTTP/1.1" 422 -
"POST /arreglos HTTP/1.1" 303 -
"POST /arreglos HTTP/1.1" 422 -
"POST /arreglos HTTP/1.1" 303 -
"POST /arreglos HTTP/1.1" 422 -
```

The rows:

```text
1 | 'Luz quemada en el pasillo' | Pasillo | cerrado | 1
2 | 'Canilla del patio que gotea' | Patio | en_curso | 1
3 | 'Baldosa floja en la entrada' | Entrada | nuevo | 1
4 | 'Timbre sin sonido' | Entrada | nuevo | 1
5 | 'Botón del ascensor que hay que apretar varias veces para que pare en el piso dos' | Ascensor | nuevo | 1
6 | 'Llave del patio' | Patio | nuevo | 1
7 | 'Espejo rajado' | Ascensor | nuevo | 1
arreglos: 7
```

**F. The form that comes back** with submission 3, with `python enviar.py 3`. It’s the part with the three fields:

```text
        <p>
          <label for="titulo">Qué hay que arreglar</label>
          <input id="titulo" name="titulo" type="text" required maxlength="80" value=""
            aria-invalid="true" aria-describedby="error-titulo">
          <strong class="error" id="error-titulo">Escribí qué hay que arreglar.</strong>
        </p>
        <p>
          <label for="detalle">Detalle</label>
          <textarea id="detalle" name="detalle" rows="4" required maxlength="500"
            >Se cayó una maceta.</textarea>

        </p>
        <p>
          <label for="sector">Sector</label>
          <select id="sector" name="sector" required
            >
            <option value="">Elegí un sector</option>

            <option value="Ascensor" >Ascensor</option>

            <option value="Entrada" >Entrada</option>

            <option value="Garaje" >Garaje</option>

            <option value="Pasillo" >Pasillo</option>

            <option value="Patio" selected>Patio</option>

          </select>

        </p>
```

**G. The same ten, from the page** (part 5). Chrome 158 and Firefox 161, without a window, gave the same. Numbers 1, 5 and 7 got 303, and number 3 got 422. Number 2 wasn’t sent: the browser asked for the title to be filled in. In 4 and 10 it cut what was typed, leaving 80 and 500 characters. Numbers 6, 8 and 9 can’t be put together on the page. There were three repairs and six were left. On reloading after the 303 they didn’t ask anything.

**H. Reloading after the 303.** Saving, the page that follows and the reload. No row was added:

```text
"POST /arreglos HTTP/1.1" 303 -
"GET /arreglos/7 HTTP/1.1" 200 -
"GET /arreglos/7 HTTP/1.1" 200 -
```

> **Source:** we link to [Sending form data](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Sending_and_retrieving_form_data) and [Client-side form validation](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/), and the [Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). How to send a `POST` and what happens with a 303, from [urllib.request](https://docs.python.org/3/library/urllib.request.html), and what `maxlength` counts, from [maxlength](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/maxlength). The lab and the cases are our own.
