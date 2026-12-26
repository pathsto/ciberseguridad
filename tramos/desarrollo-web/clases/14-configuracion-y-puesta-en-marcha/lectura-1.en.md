---
original: 638e65f42d1d
---
# What changes and what doesn’t

## The same program in two places

Fictional case. An astronomy club lends telescopes with a small application. It works well on the computer of the person who wrote it. They copy it to the computer at the clubhouse and it doesn’t work: the program looks for the database in `/home/ines/telescopios.db`, a folder that doesn’t exist there. Someone edits that line at the clubhouse. From that day on there are two different programs, and copying the next improvement may wipe out that change.

The problem isn’t the path. It’s that the path is **in the code**, and the code should be the same everywhere.

**Configuration** is what can change from one installation to another without it being another program. One question helps to separate it: if I install this on another computer tomorrow, does this change? The path of the database, yes. The maximum length of a title, no: it’s a rule of the application, and if it changes, it changes for everyone.

## Environment variables

A usual place for configuration is **environment variables**: pairs of name and value that each program receives when it starts, from whoever started it. On Linux and macOS they’re set like this, in the terminal:

```sh
export CLUB_DATABASE=/srv/club/telescopios.db
```

In PowerShell, the usual terminal on Windows:

```powershell
$env:CLUB_DATABASE = "C:\club\telescopios.db"
```

There are three things worth knowing before you use them:

- **They hold in that terminal** and in the programs you start from it. If you open another one, they aren’t there.
- **The program receives them when it starts.** If you change one, you have to close it and start it again.
- **They’re always text.** `15` arrives as `"15"`, and `false`, as `"false"`.

In Python they’re in `os.environ`, which is used like a dictionary.

## Reading them in one place

The club leaves the reading in one function. Its messages are in Spanish: “CLUB_DATABASE is missing: the path of the database” and “CLUB_DIAS_DE_PRESTAMO has to be a whole number greater than zero”.

```python
import sys


def leer(entorno):
    if not entorno.get("CLUB_DATABASE"):
        sys.exit("Falta CLUB_DATABASE: la ruta de la base.")
    dias = entorno.get("CLUB_DIAS_DE_PRESTAMO", "15")
    if not dias.isdecimal() or int(dias) == 0:
        sys.exit("CLUB_DIAS_DE_PRESTAMO tiene que ser un entero mayor que cero.")
    return {"DATABASE": entorno["CLUB_DATABASE"], "DIAS_DE_PRESTAMO": int(dias)}
```

- **`leer(entorno)`**, “read(environment)”, receives the variables instead of going to look for them. Whoever starts the program passes it `os.environ`; a test can pass it any dictionary.
- **`entorno.get("CLUB_DATABASE")`** returns `None` if the variable isn’t there. The `not` also stops an empty value.
- **`sys.exit("…")`** ends the program, shows that text and tells the terminal that something went wrong. It happens **before** serving anyone.
- **`CLUB_DIAS_DE_PRESTAMO`**, the days of a loan, is optional: if it’s missing, it’s 15. **`CLUB_DATABASE`** is required. The next reading explains how to choose.
- **`isdecimal()`** is true if the text has only digits. Only then is it converted with `int`.
- The messages say **which variable it is**, not the value that arrived. Among the variables there may be a password, and what’s shown in the terminal often ends up stored.

The rest of the program uses the dictionary and doesn’t look at the environment again.

## The text that looks like a “no”

Flask, the Python library that handles the requests, has a function that reads all the variables that start the same way: `app.config.from_prefixed_env()`. It tries to convert each value as if it were JSON, a data format. `15` becomes a number and `false`, the false value. But `False`, with a capital letter, isn’t JSON: it stays as text.

And a text that isn’t empty, for Python, counts as true. So what does `if app.config["AVISOS"]` do when someone wrote `False` to turn the notices off? There’s no error and no warning. The same happens with `bool("false")`, written by hand. A “no” that is read as a “yes” is worse than an error, because nobody looks for it.

> **Source:** what configuration is and why it goes in the environment, from [Config](https://12factor.net/config), in The Twelve-Factor App, by Adam Wiggins and contributors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). What `from_prefixed_env` does, from “Configuring from Environment Variables”, in [Configuration Handling](https://flask.palletsprojects.com/en/stable/config/), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Changes: translation, summary and our own examples. `os.environ`, from the [Python documentation](https://docs.python.org/3/library/os.html#os.environ), which is only linked. The case is our own, and the code was run in the lab’s test.
