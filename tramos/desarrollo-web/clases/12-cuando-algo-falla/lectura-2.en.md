---
original: 6849ac959448
---
# What gets logged and what doesn’t

## A line that’s enough

A log line is useful if someone who wasn’t there can reconstruct what happened. OWASP’s cheat sheet on logging sums it up in four questions: when, where, who and what. In the library:

```json
{"hora": "2026-09-01T14:20:07.112+00:00", "nivel": "ERROR", "suceso": "falla", "caso": "1f0c9a2e", "metodo": "POST", "ruta": "/prestamos/48/renovar", "cuenta": "rocio", "error": "Traceback (most recent call last):\n […]"}
```

The names are in Spanish: time, level, event, case, method, path, account and error.

- **`hora`** has the date and the time zone: `+00:00` is universal time (UTC).
- **`nivel`** says how serious it is. `INFO` tells of something normal, such as a loan that was stored. `ERROR`, that something couldn’t be done. They come from `logging`, Python’s module for logs.
- **`error`** is the **traceback**: which functions the program went through until it stopped. The last line says which error it was.

Each event is a JSON object on **a single line**. The traceback’s line breaks are written as `\n`. That matters for another reason: if a value someone sent has a line break in it, it can’t make up a false line either.

Failures aren’t the only thing to log. “Loan stored: number 48” isn’t an error, and it’s what you’ll look for the day someone asks whether it was stored.

## What stays out

When something fails, the temptation is to store everything “just in case”: the whole request, with its headers and its form. Things that open doors travel there:

| It’s in… | It’s… | Whoever reads it in the log can… |
| --- | --- | --- |
| The `Cookie` header | What proves that you already signed in | Use your session while it lasts |
| The `Authorization` header | A program’s token | Make requests as if they were that program |
| The sign-in form | The password | Sign in, and try it on other sites |

More people usually read the log than the database, it gets copied to ask for help and it’s kept for a long time. OWASP puts passwords, tokens and session identifiers on its list of what isn’t recorded directly. Also the sensitive values that go in the address, after the `?`.

There are two ways of doing it. One is to **log everything and mask** what’s secret. The other is to **choose** which fields go in. With the first, a new header goes in until someone remembers to mask it. With the second, it stays out until someone decides to add it.

Two details that slip through:

- **The error itself can carry data.** `time data '3/9' does not match…` shows what was in the database. If a program builds its messages with a password inside, the traceback takes it to the log.
- **Fixing the code doesn’t clean the file.** What was already written is still there, and in its copies. It has to be deleted, and the passwords and tokens that were left in plain view have to be changed.

## To complete

Fictional case: a car park stores the cars’ entries. Think about what goes in each `…` and why. The first reason is written.

```python
def anotar(suceso, error=None, **datos):
    persona = g.get("persona")
    campos = {"metodo": request.method, "ruta": …, "cuenta": …, **datos}
    registro.log(…, suceso, exc_info=error, extra={"datos": campos})
```

`g` is a place Flask prepares for each request; the application leaves there the person who signed in. `exc_info=error` hands the exception to `logging`, and the traceback comes from there.

1. In `ruta` goes `request.path`, which brings the address without what follows the `?`. A sensitive value could travel there.
2. In `cuenta` goes … and you have to allow for `persona` being `None`, because the program may stop …
3. In the level goes … if there’s an error, and … if not, because …

> **Source:** the four questions and what isn’t logged, adapted from “Event attributes”, “Data to exclude” and “Event collection”, in [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary and our own examples. The levels, from the [logging guide](https://docs.python.org/3/howto/logging.html), by the Python Software Foundation; it is only linked. The cases are made up.
