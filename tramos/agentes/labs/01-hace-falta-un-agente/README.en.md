---
original: 370e031ba406
---
# Do you need an agent?

Fictional case. A cooperative’s help desk receives twelve requests, and someone proposes an agent to handle everything. It’s for writing a rule-based program, counting what it resolves and deciding who takes care of the rest. Everything happens on your computer: no program connects to anyone or uses a model, and no account is needed.

You need Python 3.9 or later, on Linux, macOS or Windows. Nothing else is installed. On Windows, type `py` instead of `python3`.

## The programs

| File | What it does |
| --- | --- |
| `tabla.txt` | Your table: expected, predicted, the decision and what fact would change it. You fill it in. |
| `reglas.py` | Your rule-based program. It comes with the first one; you write the others. |
| `buscar.py` | Stands in for the tool `buscar_equipo`: it shows a record and changes nothing. |
| `correr.py` | Runs your rules with the twelve requests and compares them with your table. With `formas`, it uses the other forms in which eight of them arrived. |
| `formas.py` | Shows those other forms and which words are repeated in all four. |
| `una_llamada.py` | Calls once per request the fake model in `modelo.py`, which returns answers written for the class. |
| `check.py` and `check.sh` | Say what to look at again in the table and the rules. With `esperados`, only the first column. |
| `comun.py` | What the others share. No need to change it. |

The requests, the records and the model’s answers are in the `.json` files, and they’re invented. Don’t open `formas.json`, `respuestas.json`, `check.py` or `probar.sh` early: they give away what you’re going to discover.

`formas.py` counts as repeated the words of four letters or more and those with a number. That a word is repeated isn’t enough for it to work as a rule: that’s for you to decide.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **`can’t open file`**: the terminal is in another folder. Go into this lab’s folder with `cd`.
- **«Primero completá la columna esperado»**: those requests are missing their result in `tabla.txt`. Did you save the file?
- **«faltan columnas»**: each line has four `|`, even if the column is empty. Don’t use `|` inside the text.
- **«No pude leer reglas.py», `SyntaxError` or `IndentationError`**: there’s a typing mistake. The end of the message says which. `if` lines end in a colon, and what’s inside is indented four more spaces.
- **A rule is never met**: `palabras` returns lower case without accents or ñ. Look for `"toner"` and `"contrasena"`. It may also be after a `return` that wins first.
- **You want to start again**: unzip the .zip again in another folder and copy `reglas.py` and `tabla.txt`.

When you finish, you can delete the whole folder.

## Maintenance

`bash probar.sh` does the practice in a temporary folder, which it deletes on exit, and tests the checker with valid and invalid answers. It runs as a regular user, with no network, and uses only Python and its standard library. `huellas.json` stores the expected results and the decisions as hashes, so that they aren’t read by accident; it isn’t a protection.
