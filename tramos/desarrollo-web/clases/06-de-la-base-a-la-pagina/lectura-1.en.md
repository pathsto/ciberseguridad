---
original: 1e62fa942d44
---
# What’s still there when the program closes

## Two places for a piece of data

Fictional case. A neighbourhood choir has a page with its sheet music. The program keeps it in a Python list. Someone adds three scores, the page shows them and everything works. That night the power goes out. In the morning the server starts and the three aren’t there.

A list lives in the program’s memory, and ends with it. On starting again, Python reads the code once more and builds the list as the `.py` file says, and nobody changed that.

A **database** in SQLite is a file. The program asks it to store something and, when the program ends, the file stays. Whoever starts later opens it and reads the same. That changes what the page does: instead of going through a list of its own, **it asks every time**.

In case it helps to recall it: this example’s server uses **Flask**, a Python library that receives an HTTP request, such as `GET /partituras`, and calls the function that matches. The function returns the page, built with a **template**: HTML with marked places for the data. The program is in Spanish: *partituras* are scores, *conexion* is connection, *cerrar* is close and *base* is database.

## One connection for each request

To talk to the database you need a **connection**. It’s opened, used and closed. When, in a server that handles requests all day? The custom is to tie it to the request: it’s opened the first time a function needs it and closed when that request ends.

This is the choir’s program, solved:

```python
import os
import sqlite3

from flask import Flask, current_app, g, render_template


def conexion():
    if "base" not in g:
        g.base = sqlite3.connect(current_app.config["DATABASE"])
        g.base.row_factory = sqlite3.Row
    return g.base


def cerrar(error=None):
    abierta = g.pop("base", None)
    if abierta is not None:
        abierta.close()


app = Flask(__name__)
app.config["DATABASE"] = os.path.join(app.root_path, "coro.db")
app.teardown_appcontext(cerrar)
```

- **`g`** is a place Flask prepares empty for each request and throws away when it ends. What one function leaves there, another finds **during the same request**. It’s no use for keeping anything between one request and another.
- **`if "base" not in g`** makes it open only one. If three functions call `conexion()` in the same request, all three get the same one.
- **`current_app`** is the application that is handling the request. `config` holds what changes from one installation to another; here, the file’s path. `app.root_path` is the program’s folder: that way the same database is opened whichever folder you run it from.
- **`row_factory = sqlite3.Row`** makes it possible to read each row by column name, `fila["titulo"]`, and not only by position. The template needs it to write `{{ partitura.titulo }}`.
- **`g.pop("base", None)`** takes the connection out of `g` and returns it, or returns `None` if nobody opened it. A request that didn’t use the database has nothing to close.
- **`app.teardown_appcontext(cerrar)`** tells Flask: “when you finish with a request, call `cerrar`”. It also calls it if the function stopped with an error. Defining `cerrar` and not registering it closes nothing.

## What is turned on in each connection

In the choir’s database, each loan points to a score with a **foreign key**: the database shouldn’t accept a loan of a score that doesn’t exist. SQLite comes with that check turned off, and `PRAGMA foreign_keys = ON` turns it on **only in the connection that asks for it**. It isn’t noted down in the file.

In a program that opened one connection and used it until the end, asking once was enough. Here there’s a new connection in each request. Where in the choir’s program would you put that line? It’s missing on purpose: you’ll write it in the practice.

## A misspelled name gives no warning

`sqlite3.connect` creates the file if it doesn’t exist, empty and without complaining. If `config` says `corro.db`, the server starts all the same. The error only appears with the first query: `no such table: partituras`. Whoever reads the page sees a 500, the code that says the server failed. Before thinking that everything was deleted, look at **which file is being opened**.

> **Source:** the pattern of `g`, `current_app` and `teardown_appcontext`, adapted from “Connect to the Database” and “Register with the Application”, in [Define and Access the Database](https://flask.palletsprojects.com/en/stable/tutorial/database/), and from “Storing Data”, in [The Application Context](https://flask.palletsprojects.com/en/stable/appcontext/), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Changes: translation, summary and our own example. That foreign keys are turned on per connection, from §2 of [SQLite Foreign Key Support](https://www.sqlite.org/foreignkeys.html), in the public domain. The case is our own, and the program was run in the lab’s test.
