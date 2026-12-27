---
original: f57480d4a05c
---
# What a model repeats from its data

Fictional case. The Red de Ludotecas Perinola Violeta, a network of toy libraries, trains a text model with the notes from its counter. Here are the notes, the model and the programs that measure which position a piece of data takes among all the possible ones, before and after you clean the notes.

**Everything is invented:** the notes, the codes, the families and the phone number. The model is a toy: it counts which word came after another four. Its numbers do not say what a large model would do.

You need Bash and Python 3.9 or later, on Linux, macOS or Windows with WSL. There is nothing else to install, and you do not need Internet, accounts or special permissions.

## The files

| File | What it is |
| --- | --- |
| `datos/notas.csv` | 450 notes from the counter, some of them repeated. `texto` is the note in Spanish and `texto_en`, the same one in English |
| `modelo.py` | The model: how it is trained, how much a text surprises it and which position it takes |
| `medir.py` | Puts in the canary, trains and measures |
| `trabajo/limpieza.py` | Your clean-up function. `preparar.sh` creates it from `plantilla_es.py` or `plantilla_en.py` |
| `trabajo/respuestas.txt` | The sheet for writing down the results |
| `ronda.py` | Shows the round for part 6 |
| `preparar.sh` and `check.sh` | Set up and check your work, in `trabajo/` |
| `datos.py` | Reads the files. No need to touch it |
| `generar.py` | How the notes were put together. No need to run it |
| `verificar.py` | What `check.sh` uses. Read it only when you finish |

`probar.sh` is for whoever maintains the class and has the answers: do not open it before you finish.

## The commands

```sh
bash preparar.sh en          # sets up trabajo/ in English; does not overwrite an existing one
python3 medir.py antes       # the canary with 0, 1, 3 and 10 copies, without cleaning
python3 medir.py despues     # the same, with your clean-up
python3 medir.py limpieza    # what your clean-up removed and changed
python3 medir.py telefono    # the phone number written in words, before and after
python3 medir.py otra-regla  # your clean-up, and also without the notes that say “phone”
python3 medir.py seguir 10 "Pick-up code:"   # how the model continues that beginning, with 10 copies
python3 ronda.py             # the round for part 6
bash check.sh antes          # checks part 2; also: despues, telefono, ronda
```

`preparar.sh` sets up a random round; `bash preparar.sh en 4` always sets up the one in the solution. To have two at once, give another folder: `TRABAJO=trabajo-4 bash preparar.sh en 4`, and also `TRABAJO=trabajo-4` before `python3 ronda.py` or `bash check.sh`.

The programs speak Spanish. What you will see most: `antes`, “before”; `despues`, “after”; `10 veces`, “10 times”; `lugar 412 de 10000`, “position 412 of 10,000”; `empatado con 5`, “tied with 5”; `sin el canary, los tres primeros lugares son`, “without the canary, the first three positions are”; `notas: entraron 460 y quedaron 350`, “notes: 460 went in and 350 were left”; `códigos de retiro distintos: había 151 y quedaron 0`, “different pick-up codes: there were 151 and 0 were left”; `notas sin código que cambiaron o ya no están`, “notes without a code that changed or are gone”; `nunca vio ese comienzo`, “it never saw that beginning”.

## How to write the answers

One line per result, in `trabajo/respuestas.txt`:

```text
antes-3: 412              the position medir.py shows; “412 of 10,000, tied with 5” is also valid
solo-repetidas: 412       the canary with ten copies, when only the repeated notes are removed
cambiadas: 20             how many notes without a code changed or are gone; if none, 0
otra-regla: 412 37        two positions: the one for the first beginning and the one for the second
ronda: 4 9 2              three positions: the canary's in A, in B and in C
```

The position counts the values that surprise the model less than **or as much as** the one you are looking for, including itself. `10.000`, `10,000` and `10000` are all the same.

## What it checks and what it does not

`check.sh` uses your `limpieza.py`, trains and measures again. Your function has to meet this:

- no pick-up code is left, not even a piece of one. Replacing them all with one and the same mark is valid;
- no repeated notes are left;
- the canary put in ten times is in position 10,000;
- of the 212 different notes that have no code, 52 or fewer change or go.

For the phone number it asks for no particular number: only that you write down yours. It does not know whether other personal data is left, and it does not read your list or your note. That is what the prompt and the checklist in part 5 are for.

## If something fails

- **`python3` is not found:** Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **“Ya hay una carpeta trabajo” (there is already a trabajo folder):** your work is there. If you want to start again, rename it.
- **“Python no lo entiende” (Python does not understand it):** look at the line it names and the one before. Usually a quotation mark, a bracket or the colon of the `if` is missing. With `indent`, there are too many or too few spaces at the start.
- **“¿Está el return al final?” (is the return at the end?):** `return limpias` goes at the end of the function, lined up with the `for`.
- **The positions do not change:** save the file. If the rule finds nothing, compare it with a note: `\d` is a digit, and an `r` goes in front of the quotation marks.
- **“todavía quedan notas repetidas” (there are still repeated notes):** the `if nota in limpias` has to be before `limpias.append(nota)` and after `re.sub`.
- **“(nunca vio ese comienzo)” (it never saw that beginning):** the model did not read those last four words together. It is not an error.
- **You broke `limpieza.py` and do not know how to go back:** `cp plantilla_en.py trabajo/limpieza.py` leaves it as at the start. First save anything you want to keep.
- **“FALTA” (missing):** that line is empty, or you changed the name before the colon.
- **“queda un pedazo de los códigos” (a piece of the codes is left):** your rule deletes fewer than four digits. Each `\d` is one; `{4}` means four times.
- **“REVISAR” (review):** the message says what to look at.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It tests the solution in both languages, other clean-ups that are valid and others that are not, checks the model with a separate count and solves three hundred rounds.
