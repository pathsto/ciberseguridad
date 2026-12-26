---
original: ab803d80a91e
---
# Two readers for the same failure

## What each one needs

Fictional case. A community library lets you renew books from a page. One Tuesday, Rocío presses “Renovar” (renew) and sees this:

```text
ValueError: time data '3/9' does not match format '%d/%m/%Y'
  File "/srv/biblioteca/prestamos.py", line 48, in renovar
```

They don’t know whether the renewal went through. They call, and whoever answers asks them to read the screen out loud.

An **exception** is the signal Python uses to say that it can’t go on. If nobody handles it, the request ends there. That failure has two readers, and each one needs something different:

| Who reads | What they need | Where they find it |
| --- | --- | --- |
| The person using the page | To know that something failed, what they can do now and what to pass on if they ask for help | On the page |
| Whoever maintains the application | When, at which address, with which account and what the error was, in full | In the **log**, a file where the program notes what happens |

Showing Rocío the error doesn’t help them, and it also tells anyone who triggers it how the program is built. Showing them only “Error” leaves the other person with nothing to look for. What joins the two parts is a **case number**: the same one on the page and in the log.

## The library, solved

The server uses **Flask**, a Python library that receives an HTTP request and calls the function it belongs to. If that function stops, Flask answers 500, the code that says the server failed. With `errorhandler` you can choose what to do at that moment:

```python
@app.errorhandler(InternalServerError)
def contestar_falla(error):
    caso = secrets.token_hex(4)
    anotar("falla", error=error.original_exception or error, caso=caso)
    return render_template("falla.html", caso=caso), 500
```

- **`InternalServerError`** is Flask’s name for the 500. This function handles what nobody else handled. A 404 or a 422 goes its own way, because there the program didn’t fail: it answered what it had to answer.
- **`secrets.token_hex(4)`** builds eight random characters, such as `1f0c9a2e`. They can be read out over the phone and don’t say how many failures there were before. *Caso* is case, and *falla* is failure.
- **`error.original_exception`** is the exception that stopped the program. Flask wraps it in the 500, and here it is recovered. There may be none, if someone answered 500 on purpose; that’s why there’s an `or error`.
- **`anotar`** (note down) is one of the library’s functions, which writes a line in the log. You’ll see it in the next reading.
- **`, 500`** keeps the code. Without that number a 200 would go out, and a program that made the request would believe it had worked.

## What the message says

“Something failed. No book was renewed.” It sounds good, but how does the page know? The program may have stopped before storing or after. `contestar_falla` doesn’t have that information. An honest message says what is known and what to do with it:

> We couldn’t finish what you asked for. Before repeating it, look in “My loans” to see whether it’s already there. If it happens again, let us know with this number: 1f0c9a2e.

## With debug mode, something else

Flask’s **debug mode** shows the error in the browser with parts of the code, for whoever is programming. While it’s on, Flask doesn’t use the function that handles the 500. In an application other people use, it’s off.

> **Source:** the passing of the original exception and debug mode, adapted from “Unhandled Exceptions”, in [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Changes: translation, summary and our own example. The case is made up.
