---
original: 4d037560369b
---
# A reference solution

There are many correct solutions. Compare what each request answers, not the lines. The output is from the lab’s test, run in CI on 23 December 2026 with Python 3.12.3, Flask 3.1.3 and Chrome 158 without a window.

## 1. Read and install

- The Quickstart’s sentence: “By default, a route only answers to `GET` requests”. If nothing is specified, a route answers only `GET`. Flask adds `HEAD` and `OPTIONS` on its own.
- Without environments, the two applications share a single version of each package, and one of them is left with the one that’s no good for it. With one environment each, there’s no conflict.
- Jinja2 fills in the templates. It came because Flask needs it, just like the other five: Werkzeug receives and answers the requests, MarkupSafe escapes, Click builds the `flask` command, ItsDangerous signs data and Blinker gives notice when something happens.

**What this doesn’t prove:** that the packages are good. The hash says that the file is the one in the list. Nor that the environment locks the program in: it separates packages, and what runs in there can read your files like any other program.

## 2. A server on your machine

- The given route handles `/pegado/` and a number. If it isn’t there, `abort(404)`.
- The PIN protects the way into the debugger, but the documentation warns that it shouldn’t be relied on: whoever gets through can run code on your machine.
- `GET /pegado/7` left one line in the log, with 200. What arrived was built in the `return` that adds texts together.
- With the server closed no code arrives: there’s nobody to answer. `pedir.py` shows a connection error.

## 3 and 4. The two routes

`app.py`, complete:

```python
from flask import Flask, abort, render_template

from datos import ARREGLOS


def create_app(config=None):
    app = Flask(__name__)
    app.config.update(config or {})

    @app.get("/arreglos")
    def ver_lista():
        return render_template("lista.html", arreglos=ARREGLOS)

    @app.get("/arreglos/<int:numero>")
    def ver_arreglo(numero):
        for arreglo in ARREGLOS:
            if arreglo["id"] == numero:
                return render_template("detalle.html", arreglo=arreglo)
        abort(404, description="Ese arreglo no está en la lista.")

    # Given route, to compare in part 5. It has a flaw on purpose.
    @app.get("/pegado/<int:numero>")
    def ver_pegado(numero):
        for arreglo in ARREGLOS:
            if arreglo["id"] == numero:
                return "<!doctype html>\n<p>" + arreglo["titulo"] + "</p>\n"
        abort(404)

    return app
```

In `templates/lista.html` only what’s inside `<tbody>` changes:

```html
        <tbody>
          {% for arreglo in arreglos %}
          <tr>
            <td><a href="/arreglos/{{ arreglo.id }}">{{ arreglo.titulo }}</a></td>
            <td>{{ arreglo.sector }}</td>
            <td>{{ arreglo.estado }}</td>
          </tr>
          {% endfor %}
        </tbody>
```

In `templates/detalle.html`, what’s inside `<main>`:

```html
    <main>
      <h1>{{ arreglo.titulo }}</h1>
      <p>{{ arreglo.detalle }}</p>
      <dl>
        <dt>Sector</dt>
        <dd>{{ arreglo.sector }}</dd>
        <dt>Estado</dt>
        <dd>{{ arreglo.estado }}</dd>
      </dl>
      <p><a href="/arreglos">Volver a la lista</a></p>
    </main>
```

- **Three** rows come out, one per repair. In the title of number 12 you can read the `<b>` signs.
- Before you write the detail, each link gives 404, and Flask answers it: no route has that form.
- `ARREGLOS[7]` asks for position 7 of a list of three. Python stops with `IndexError` and the server answers 500. `ARREGLOS[1]` would be worse: it would return a repair, and not the one that was requested.
- Writing the link with `url_for`, showing “En curso” instead of `en_curso` or building a dictionary by `id` are valid too.

## 5. Six requests

| Request | Code | Answered | How you can tell |
| --- | --- | --- | --- |
| `GET /arreglos` | 200 | function | The three rows |
| `GET /arreglo` | 404 | Flask | Flask’s own text: no route has that form |
| `GET /arreglos/99` | 404 | function | Your `description` is there |
| `GET /arreglos/siete` | 404 | Flask | The same text of Flask’s: `siete` isn’t an integer |
| `POST /arreglos/7` | 405 | Flask | `Allow` names the methods it does accept |
| `GET /arreglos/12` | 200 | function | The title, with `&lt;b&gt;` |

The `POST` gives 405 even though repair 7 exists: Flask never got to search for it. It wouldn’t search for it with 99 either.

**The same title, two pages:**

| | Arrives in the HTML | Seen in the browser |
| --- | --- | --- |
| `/arreglos/12` | `Cambiar el cartel &lt;b&gt;SALIDA&lt;/b&gt; del garaje`: text | The signs `<b>` and `</b>`, and SALIDA the same as the rest of the title |
| `/pegado/12` | `Cambiar el cartel <b>SALIDA</b> del garaje`: element | No signs, and SALIDA in bold |

The first one shows what was written. The difference is in the `return` of `ver_pegado`, which adds the title to the HTML: there the browser receives a tag that the program didn’t write. In the detail, the same data came in through `{{ arreglo.titulo }}` and Jinja escaped it.

**What this doesn’t prove:** that the whole application is safe. The title was checked; if someone adds texts together in another route tomorrow, that one has to be looked at too.

## 6. The vet’s appointments

1. **“Appointment 70 is in the data”: not enough.** `ver_turno` answers 200 if it finds it and also if it doesn’t, because it returns `no-esta.html` without giving another code. You have to read the page or the list. The code refutes the reason, not the claim: appointment 70 may be in the data all the same.
2. **“It gave 404 because appointment 7 isn’t there”: the code contradicts it.** No route starts with `/turno/`, in the singular. It would give 404 even if the appointment were there, and neither of the two functions answers 404.
3. **“It was handled by `ver_dia`”: it holds.** `martes` isn’t an integer, so the first route doesn’t match. The second accepts that text.
4. **“It reached `ver_turno`”: the code and the 405 contradict it.** Both routes are `@app.get`. Flask answered without calling either, and there’s nothing in `ver_turno` that rejects anything.
5. **“It always arrives as text”: the code contradicts it.** `ver_dia` adds `dia` to the HTML before the template, and `dia` comes from the address. Templates escape what goes through them; that part doesn’t.

**The two changes**, in `turnos.py`:

```python
@app.get("/turnos/<int:numero>")
def ver_turno(numero):
    for turno in TURNOS:
        if turno["numero"] == numero:
            return render_template("turno.html", turno=turno)
    abort(404, description="Ese turno no está.")


@app.get("/turnos/<dia>")
def ver_dia(dia):
    elegidos = [turno for turno in TURNOS if turno["dia"] == dia]
    return render_template("dia.html", dia=dia, turnos=elegidos)
```

In `dia.html` you add `<h1>Turnos del {{ dia }}</h1>`. Keeping `no-esta.html` is valid too, if it’s returned with its code: `return render_template("no-esta.html"), 404`.

**Afterwards:** `/turnos/martes` stays at 200, `/turno/7` at 404 and the `POST` at 405. There’s no certainty about `/turnos/7` and `/turnos/70`: 200 if they’re in the data, 404 if not. Before, they gave 200 in both cases.

**The checks:** for the 404, request a number you know isn’t in the data and look at the code: before, it gives 200; afterwards, 404. For the day, request `/turnos/<b>martes` with a program that shows the HTML. Before, `<b>` arrives; afterwards, `&lt;b&gt;` has to arrive. Looking only at the screen isn’t enough to know which characters travelled. The closing `</b>` can’t be put in that address, because it contains a slash and the route doesn’t accept it.

> **Source:** the sentence about `GET` and what each package is for, from [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#http-methods) and [Installation](https://flask.palletsprojects.com/en/stable/installation/#dependencies); the PIN, from [Debugging Application Errors](https://flask.palletsprojects.com/en/stable/debugging/). All from Flask, by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). The code and the cases are our own.
