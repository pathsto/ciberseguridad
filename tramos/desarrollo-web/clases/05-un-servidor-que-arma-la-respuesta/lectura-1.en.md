---
original: 3756b37c9d35
---
# From the address to the function

## A page nobody saved

Fictional case. A neighbourhood club lends tools. Each one has its page, at an address such as `/herramientas/18`, that says where it’s kept. The list changes often and nobody writes those pages: there’s no `18.html` file on the server.

Two sentences to recall how you talk to a server. A **request** starts with a method and a path: `GET /herramientas/18` means “bring me this”. The **response** brings a code, such as 200 if it went well or 404 if there’s nothing there, and almost always some content, which for a page is HTML.

A file server looks for a file with that name and delivers it. This one does something else: it **runs a program** and delivers what the program builds. What you write is a function, and the same one works for every tool.

## A worked case

The program uses **Flask**, a Python library that receives the requests, finds which function handles each one and sends the response. The programs in this class keep their names in Spanish: `herramienta` is tool, `numero` number, `nombre` name and `lugar` place. This is `herramientas.py`, complete:

```python
from flask import Flask, abort, render_template

HERRAMIENTAS = [
    {"numero": 31, "nombre": "Escalera de tijera", "lugar": "Depósito"},
    {"numero": 18, "nombre": "Taladro", "lugar": "Estante 2"},
]

app = Flask(__name__)


@app.get("/herramientas/<int:numero>")
def ver_herramienta(numero):
    for herramienta in HERRAMIENTAS:
        if herramienta["numero"] == numero:
            return render_template("ficha.html", herramienta=herramienta)
    abort(404, description="Esa herramienta no está en la lista.")
```

- **`app = Flask(__name__)`** creates the application. `__name__` is the name of this file, and Flask uses it to know which folder to look in for the rest.
- **The line with `@`** is called a **decorator** and it’s about the function right below it. It says: “when a `GET` arrives at an address with this form, call this function”. That link between an address and a function is a **route**.
- **`<int:numero>`** is the part that changes. Flask takes whatever is in that place, converts it to an integer and passes it to the function.
- **`return`** delivers the page. How it’s built comes in the next reading.
- **`abort(404, …)`** stops the function right there and answers 404. `description` is the text that goes with it; here it says that the tool isn’t in the list.

Let’s follow `GET /herramientas/18`. The form matches, `numero` is 18, the loop finds the drill (*Taladro*) and its page comes back, with 200. With `GET /herramientas/40` the form matches too and the function runs just the same. But the loop ends without finding anything, and the function answers 404.

## When the function doesn’t run

Before calling anyone, Flask compares the request with the routes that are written. There are two ways to be left out:

- **No route has that form.** Flask answers 404 on its own. It happens with a misspelt word, and also if there’s something that isn’t a number in the number’s place: for `<int:numero>`, that address doesn’t match.
- **The form matches, but the method doesn’t.** `@app.get` accepts `GET` and doesn’t accept `POST`. Flask answers **405** (*Method Not Allowed*) and adds a header, `Allow`, with the methods that address does accept.

So a 404 can come from two places: from Flask, because it didn’t find the route, or from your function, because it didn’t find the data. The code is the same. The text that arrives helps to tell them apart, if you gave it one of your own.

## The number isn’t the position

The drill is tool 18 and it’s second in the list. `HERRAMIENTAS[18]` doesn’t bring it: it asks for position 18, which doesn’t exist, and the program stops with an error. That’s why the function **searches** for the one with that number. The number in the address was written by someone outside, and it can be anything.

> **Source:** routes, variable parts, converters and methods, adapted from “Routing”, in [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#routing), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt); `abort` with `description`, from [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/), under the same licence. Changes: translation, summary and our own example. The 405 and `Allow`, from [405 Method Not Allowed](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/405), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). The case is our own, and the program was run in the lab’s test.
