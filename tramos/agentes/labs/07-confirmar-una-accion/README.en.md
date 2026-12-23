---
original: eb70e7b2b5bc
---
# Confirming one specific action

Fictional case. A cooperative’s help desk is trying out an agent that looks up machines, creates tasks and sends notices. It’s for writing the pause: the program stores the action, shows it, stops and, on coming back, runs it only if the yes is good. The model is a fake model, a function with a script, and the requests are invented. Everything happens on your computer: no program opens a connection, sends a message or needs an account.

You need Python 3.9 or later, on Linux, macOS or Windows. There’s nothing else to install. On Windows, type `py` where it says `python3`. We haven’t tried it on Windows.

## The programs

| File | What it does |
| --- | --- |
| `pausa.py` | Decides what waits and whether a confirmation is good. It’s the only one you change. |
| `agente.py` | The program around the model: `empezar` (start) and `seguir` (continue). |
| `confirmar.py` | Shows the action that’s waiting and notes down your `si` (yes) or your `no`. |
| `reloj.py` | Moves the simulated clock forward. |
| `contar.py` | Counts the questions in the twenty tasks in `tareas.json`. |
| `mesa.py` | The three tools and the database, an SQLite file called `mesa.db`. |
| `guiones.py` | The fake model and its scripts. |
| `check.py` and `check.sh` | Test your `pausa.py` and say which case to review. |

`probar.sh` is for whoever maintains the class and solves the practice: don’t open it before you finish.

## Using it

From this folder:

```sh
python3 check.py pausa
python3 agente.py empezar aviso
python3 confirmar.py
python3 agente.py seguir
python3 reloj.py 15
python3 contar.py ver
```

The scripts are `aviso` (notice), `cambia-la-hora` (changes the time), `dos-veces` (twice), `otra-area` (another area) and `completo` (complete). `empezar` builds `mesa.db` from scratch and deletes what was there before. `python3 check.py`, with nothing else, also tests `hay_que_preguntar`. `bash check.sh` does the same.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **`No such file or directory`**: you aren’t in this folder. Go back into it with `cd`.
- **“No pude leer pausa.py: SyntaxError” or “IndentationError”** (it couldn’t be read): there’s a typing mistake. Lines with `if` end in a colon, and what goes inside is indented four more spaces.
- **“Se cortó: TypeError: 'NoneType' object is not subscriptable”** (it crashed): `revisar` looks for data in a confirmation that doesn’t exist. Step 2 goes before the others.
- **“Todavía no hay una corrida”** (there’s no run yet) or **“Esa corrida ya terminó”** (that run has finished): run `python3 agente.py empezar` with a script.
- **The notice goes out without asking**: `revisar` always returns `""`. Steps are missing.
- **`confirmar.py` shows an action with no arguments**: step 1 is missing. Complete it and `empezar` again.
- **You want to start again**: delete `mesa.db`. To get `pausa.py` back, unzip the .zip again into another folder and copy the original.

## Maintenance

`bash probar.sh` solves the practice in a temporary folder, which it deletes on exit. It uses the code published in `clases/07-confirmar-una-accion/solucion-practica.md` and compares the published outputs with the ones that come out. It also tests another valid answer, which the checker has to accept, and answers with a fault, which it has to mark. `PYTHON=/path/to/python bash probar.sh` uses another Python.
