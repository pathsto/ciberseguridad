---
original: a664ca0c4930
---
# Three tools and ten requests

Fictional case. A cooperative’s help desk wants an agent with three tools: look up a machine, create a task and send a notice. It’s for writing their contracts, making a validator and seeing which requests it stops. The requests are invented and the model is a fake model, a function with a script. Everything happens on your computer: no program opens a connection, sends a message or needs an account.

You need Python 3.9 or later, on Linux, macOS or Windows. There’s nothing else to install. On Windows, type `py` where it says `python3`. We haven’t tried it on Windows.

## The programs

| File | What it does |
| --- | --- |
| `herramientas.py` | The three tools and the database, which lives in memory. Each run starts from scratch. |
| `contratos.json` | The contracts. The first is started; you write the other two. |
| `validador.py` | Compares a request with its contract. Four steps are missing: you write them. |
| `pedidos.json` | The ten saved requests. |
| `correr.py` | Puts the requests through your validator, runs the ones with the right shape and shows the database. |
| `ciclo.py` | A whole conversation with the fake model. |
| `check.py` and `check.sh` | Test your contracts and your validator, and say which case to review. |
| `comun.py` | What the others share. There’s no need to change it. |

`probar.sh` is for whoever maintains the class and solves the practice: don’t open it before you finish.

## Using it

From this folder:

```sh
python3 check.py contratos
python3 check.py validador
python3 correr.py
python3 ciclo.py
```

`python3 check.py`, with nothing else, tests both parts. `bash check.sh` does the same. `python3 correr.py mios.json` uses your requests instead of the ten.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **`No such file or directory`**: you aren’t in this folder. Go back into it with `cd`.
- **“contratos.json no es un JSON válido”** (it isn’t valid JSON): the message says the line. Look there or on the one before for a comma too many or too few, or an unclosed quotation mark. There’s no comma after the last item of a list.
- **“No pude leerlo: SyntaxError” or “IndentationError”** (it couldn’t be read): there’s a typing mistake in `validador.py`. Lines with `if` and `for` end in a colon, and what goes inside is indented four more spaces.
- **“Tu validador se cortó: KeyError”** (your validator crashed): you used `[...]` with a name that contract doesn’t have. With `.get(...)` it doesn’t crash.
- **`ciclo.py` ends with `TypeError`**: your validator still lets through a request with a missing field. Finish part 4 before running it.
- **“No conozco la palabra…”** (I don’t know the word…): the checker understands the class’s words and some more from JSON Schema. Check that it’s spelled properly and in its place.
- **You want to start again**: unzip the .zip again into another folder and copy the original file.

## Maintenance

`bash probar.sh` solves the practice in a temporary folder, which it deletes on exit. It also tests other valid answers, which the checker has to accept, and answers with a fault, which it has to mark. `PYTHON=/path/to/python bash probar.sh` uses another Python.
