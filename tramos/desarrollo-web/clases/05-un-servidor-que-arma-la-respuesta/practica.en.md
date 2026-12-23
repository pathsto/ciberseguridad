---
original: 723146926091
---
# The two repair pages

The practice adds up to 170 minutes in six parts. You can stop at the end of any of them: the “To pick up again” note says what to save.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

The case is fictional: a housing cooperative wants each **repair** to have its page. The application is in Spanish: its word for repair is *arreglo*, and `titulo`, `detalle`, `sector` and `estado` are title, detail, area and status. **A request** is always an HTTP request.

You need Python 3.10 or later, a browser and the Internet to install Flask once. After that, everything runs on your machine. The commands say `python3` until you activate the environment; on Windows, type `py`. If you can’t install it, use the **saved output** at the end: still write your two routes and your predictions before looking at it, and note “read”, not “ran”.

**If something fails,** don’t go on to the next step. Note the command and the message, and look at “If something fails” in the README. You can close and open the server whenever you like.

## 1. Read and install (30 min)

1. Read “Routing”, “Rendering Templates” and “HTML Escaping” in Flask’s [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/). Copy the sentence that says which methods a route accepts if nothing is specified.
2. Read §12.2, “Creating Virtual Environments”, in [the Python tutorial](https://docs.python.org/3/tutorial/venv.html). A **virtual environment** is a folder with its own Python and its own packages: what you install there doesn’t mix with other programs. What problem does it solve if two applications need different versions?
3. Get the lab. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings the repository; if you don’t have Git, download [the .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Go into `tramos/desarrollo-web/labs/05-un-servidor-que-arma-la-respuesta`, build your copy and go into it. `en` asks for the table and the messages in English:

   ```sh
   python3 laboratorio.py preparar en
   cd trabajo
   ```

   **From here on, everything runs in `trabajo`.**
4. Create the environment in a `.venv` folder and activate it. On Linux and macOS:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   On Windows:

   ```sh
   py -m venv .venv
   .venv\Scripts\activate
   ```

   `-m venv` runs the Python module that creates environments. Activating it means that, **in that terminal**, `python` is the environment’s. The beginning of the line changes and shows `(.venv)`. If you open another terminal, you have to activate it there too.
5. Open `requirements.txt`. It says which packages to install and in which version: **Flask 3.1.3** and six more. Under each one there are **hashes**, fingerprints of the published files. If what’s downloaded doesn’t match any of them, `pip`, Python’s installer, refuses to install it. You asked for Flask: what do you think Jinja2 is in the list for?
6. Install and look at what’s there:

   ```sh
   python -m pip install -r requirements.txt
   python -m pip list
   ```

   `-r` means “what this file says”. In [“Dependencies”](https://flask.palletsprojects.com/en/stable/installation/#dependencies), look up what each package is for, and correct your answer about Jinja2.

**To pick up again:** save the sentence from step 1 and the list from step 6. Next time, go into `trabajo` and activate the environment; there’s no need to install again.

## 2. A server on your machine (20 min)

1. Open `app.py` with a text editor. `create_app` is a function that creates the application and returns it; Flask looks for it by that name. The data are in `datos.py`, in the list `ARREGLOS`. One route is already written. Which address does it handle, and what does it do if the number isn’t there?
2. Start the server and leave that terminal in view:

   ```sh
   python -m flask --app app run --host 127.0.0.1 --port 8051
   ```

   - `--app app` says that the application is in `app.py`.
   - `--host 127.0.0.1` means that only your machine can connect.
   - `--port 8051` is the port. Without it, it uses 5000, which is often taken on macOS.
3. Read what it shows. It has to say `Debug mode: off` and `Running on http://127.0.0.1:8051`. **Debug mode** shows errors in the browser and, from there, allows running Python code on your machine. Read the warning in [Debugging Application Errors](https://flask.palletsprojects.com/en/stable/debugging/). Why isn’t the PIN enough? In this class it’s never used.
4. Open **another terminal** in `trabajo` and activate the environment. Request the route that’s already there with `pedir.py`, a program that makes a request and shows the code and the HTML just as it arrived:

   ```sh
   python pedir.py GET /pegado/7
   ```

   Which line of `app.py` built what you see? Which new line appeared in the server’s terminal?
5. Close the server with Ctrl-C and repeat the request. Does a code arrive? Why?

**To pick up again:** save the command from step 2.

## 3. The list (30 min)

1. The HTML is already done: `templates/lista.html` has a sample row, written by hand. It’s a table: `<tr>` is a row, `<td>` a cell and `<a href="…">` a link. Without changing anything yet, point out which parts are the same for every repair and which come from the data. There are four that change, and one is inside the link.
2. In `app.py`, where the comment is, write the route `GET /arreglos`. The function has to return the template `lista.html` and pass it the list. It goes **inside** `create_app`, with the same indentation as the route that’s already there.
3. Turn the sample row into a `for` that builds one per repair. Each one’s link goes to `/arreglos/` and its number.
4. **Predict** how many rows will come out and what will be seen in the title of repair 12. Start the server and open `http://127.0.0.1:8051/arreglos` in the browser.
5. The links don’t lead anywhere yet. What code does one give, and who answers it?

Without debug mode, Flask doesn’t notice the changes. **After touching a file, close the server with Ctrl-C and start it again.** If the page hasn’t changed, begin there.

**To pick up again:** save the files and close the server.

## 4. The detail (30 min)

1. Write the detail route: `GET /arreglos/` and a number, with the `int` converter. The function searches `ARREGLOS` for the one with that `id` and returns `detalle.html` with that repair.
2. If it isn’t there, answer 404 with `abort` and a `description` of your own, for example “That repair isn’t in the list.”. It will help you to know who answered.
3. Convert `templates/detalle.html`: there are four pieces of data to replace, and this time nothing is repeated.
4. **Predict** what would happen if, instead of searching, you wrote `ARREGLOS[numero]` and requested repair 7. There’s no need to try it: look at how many there are in the list.
5. Start the server, go to the list and follow the three links.

**To pick up again:** save `app.py` and the two templates.

## 5. Six requests (35 min)

1. Open `pedidos.txt`. **Before testing**, complete “expected” on the six lines. On paper, add what the content will say. They’re an address that exists, one that doesn’t, a repair that isn’t there, something that isn’t a number, a method the route doesn’t accept and a title with `<b>`. From here on, don’t change any “expected”.
2. Make the six requests with `pedir.py` and complete “observed”:

   ```sh
   python pedir.py GET /arreglos
   python pedir.py GET /arreglo
   python pedir.py GET /arreglos/99
   python pedir.py GET /arreglos/siete
   python pedir.py POST /arreglos/7
   python pedir.py GET /arreglos/12
   ```

3. Complete “answered”: `function` if one of your functions ran, `flask` if Flask answered without calling it. There are three 404s. Which one is your function’s, and how can you tell? In the 405, what does the `Allow` line say?
4. **The same title, two pages.** Predict what will be seen in the browser at `/arreglos/12` and at `/pegado/12`. Open both. In which one can you read the `<b>` signs? In which one does the word SALIDA look different from the rest of the sentence?
5. Now look at the HTML that arrived: `python pedir.py GET /pegado/12`, and compare it with the last request’s. You can also use the browser’s “View page source” (in Firefox, Ctrl-U or, on a Mac, Cmd-U). Complete the last two lines of `pedidos.txt`.
6. Whoever added repair 12 wrote the signs. Which of the two pages shows what they wrote? Which line of `app.py` makes the difference?
7. **Before checking**, note which line you’re least sure of. Then run, without leaving `trabajo`:

   ```sh
   python ../laboratorio.py revisar
   ```

   It doesn’t use the server: it makes the requests directly to your application, first with other repairs, to check that the pages come from the data. Having predicted wrongly isn’t a mistake.

**To pick up again:** save `pedidos.txt` and close the server.

## 6. The vet’s appointments (25 min)

On paper, no help. Fictional case: the code and the log were written for the class.

A vet’s practice shows its appointments with this application. `turno` is appointment and `dia`, day. These are all its routes, in `turnos.py`:

```python
@app.get("/turnos/<int:numero>")
def ver_turno(numero):
    for turno in TURNOS:
        if turno["numero"] == numero:
            return render_template("turno.html", turno=turno)
    return render_template("no-esta.html")


@app.get("/turnos/<dia>")
def ver_dia(dia):
    elegidos = [turno for turno in TURNOS if turno["dia"] == dia]
    return "<h1>Turnos del " + dia + "</h1>" + render_template("dia.html", turnos=elegidos)
```

`<dia>`, with no converter, accepts any text that doesn’t have a slash. The three templates write the data with `{{ … }}` and don’t use `|safe`. You don’t have the list `TURNOS`. The server’s log is complete; `martes` is Tuesday:

```text
"GET /turnos/7 HTTP/1.1" 200 -
"GET /turnos/70 HTTP/1.1" 200 -
"GET /turnos/martes HTTP/1.1" 200 -
"GET /turno/7 HTTP/1.1" 404 -
"POST /turnos/7 HTTP/1.1" 405 -
```

Nadia maintains the application and wrote:

1. “Appointment 70 is in the data: it answered 200.”
2. “`/turno/7` gave 404 because appointment 7 isn’t in the data.”
3. “`/turnos/martes` was handled by `ver_dia`.”
4. “The POST reached `ver_turno`, and the function rejected it.”
5. “Everything goes through templates, so a text with `<` always arrives as text.”

Hand in:

- a ruling on each sentence: which line supports it, contradicts it or isn’t enough;
- the two changes you’d make to the code, written out;
- after your changes, what code each request in the log would give, and which ones you can’t be sure of without seeing `TURNOS`;
- which request you’d make to check each change, and what you’d look at in what arrives.

**To pick up again:** save your ruling before opening the solution.

## Saved output

This is real output from this lab, run by its `probar.sh` on 23 December 2026 on Ubuntu 24.04, with Python 3.12.3 and the application from the solution. The colours, and the address and the date of each line, were removed from the log.

**A. The packages**, with `python -m pip list`:

```text
Package      Version
------------ -------
blinker      1.9.0
click        8.5.1
Flask        3.1.3
itsdangerous 2.2.0
Jinja2       3.1.6
MarkupSafe   3.0.4
pip          24.0
Werkzeug     3.1.9
```

**B. The server as it starts.** `WARNING` says that this server is for development, which is how we use it:

```text
 * Serving Flask app 'app'
 * Debug mode: off
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://127.0.0.1:8051
Press CTRL+C to quit
```

**C. The given route**, with `python pedir.py GET /pegado/7`:

```text
GET /pegado/7 -> 200 OK
Content-Type: text/html; charset=utf-8

<!doctype html>
<p>Luz quemada en el pasillo</p>
```

**D. The six requests**, with the application from the solution. Look at them only after predicting. Only a part of the list and of the detail is shown; `[…]` marks what’s missing. The solution’s `description` is in Spanish: “Ese arreglo no está en la lista.” means “That repair isn’t in the list.”. In `Allow`, the order of the methods may change from one time to another:

```text
GET /arreglos -> 200 OK
Content-Type: text/html; charset=utf-8

[…]
        <tbody>

          <tr>
            <td><a href="/arreglos/12">Cambiar el cartel &lt;b&gt;SALIDA&lt;/b&gt; del garaje</a></td>
            <td>Garaje</td>
            <td>nuevo</td>
          </tr>

          <tr>
            <td><a href="/arreglos/9">Canilla del patio que gotea</a></td>
            <td>Patio</td>
            <td>en_curso</td>
          </tr>

          <tr>
            <td><a href="/arreglos/7">Luz quemada en el pasillo</a></td>
            <td>Pasillo</td>
            <td>cerrado</td>
          </tr>

        </tbody>
[…]
```

```text
GET /arreglo -> 404 NOT FOUND
Content-Type: text/html; charset=utf-8

<!doctype html>
<html lang=en>
<title>404 Not Found</title>
<h1>Not Found</h1>
<p>The requested URL was not found on the server. If you entered the URL manually please check your spelling and try again.</p>
```

```text
GET /arreglos/99 -> 404 NOT FOUND
Content-Type: text/html; charset=utf-8

<!doctype html>
<html lang=en>
<title>404 Not Found</title>
<h1>Not Found</h1>
<p>Ese arreglo no está en la lista.</p>
```

```text
GET /arreglos/siete -> 404 NOT FOUND
Content-Type: text/html; charset=utf-8

<!doctype html>
<html lang=en>
<title>404 Not Found</title>
<h1>Not Found</h1>
<p>The requested URL was not found on the server. If you entered the URL manually please check your spelling and try again.</p>
```

```text
POST /arreglos/7 -> 405 METHOD NOT ALLOWED
Content-Type: text/html; charset=utf-8
Allow: GET, HEAD, OPTIONS

<!doctype html>
<html lang=en>
<title>405 Method Not Allowed</title>
<h1>Method Not Allowed</h1>
<p>The method is not allowed for the requested URL.</p>
```

```text
GET /arreglos/12 -> 200 OK
Content-Type: text/html; charset=utf-8

[…]
    <main>
      <h1>Cambiar el cartel &lt;b&gt;SALIDA&lt;/b&gt; del garaje</h1>
      <p>Tiene que decir SALIDA en letras gruesas, como el anterior.</p>
      <dl>
        <dt>Sector</dt>
        <dd>Garaje</dd>
        <dt>Estado</dt>
        <dd>nuevo</dd>
      </dl>
      <p><a href="/arreglos">Volver a la lista</a></p>
    </main>
[…]
```

**E. The title of repair 12 in the given route**, with `python pedir.py GET /pegado/12`. In Chrome you see “Cambiar el cartel SALIDA del garaje”, with SALIDA in bold. On the detail page you see the signs:

```text
GET /pegado/12 -> 200 OK
Content-Type: text/html; charset=utf-8

<!doctype html>
<p>Cambiar el cartel <b>SALIDA</b> del garaje</p>
```

**F. The server’s log** for the six requests in D:

```text
"GET /arreglos HTTP/1.1" 200 -
"GET /arreglo HTTP/1.1" 404 -
"GET /arreglos/99 HTTP/1.1" 404 -
"GET /arreglos/siete HTTP/1.1" 404 -
"POST /arreglos/7 HTTP/1.1" 405 -
"GET /arreglos/12 HTTP/1.1" 200 -
```

> **Source:** Flask’s [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/), [Installation](https://flask.palletsprojects.com/en/stable/installation/) and [Debugging Application Errors](https://flask.palletsprojects.com/en/stable/debugging/), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt), are linked; the command for starting the server and the warning about debug mode come from there. Virtual environments, from the [Python tutorial](https://docs.python.org/3/tutorial/venv.html), which is only linked. How to view the source, from [Firefox’s documentation](https://firefox-source-docs.mozilla.org/devtools-user/view_source/index.html). The lab and the cases are our own.
