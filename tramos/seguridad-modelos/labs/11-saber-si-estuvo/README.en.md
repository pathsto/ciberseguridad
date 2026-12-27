---
original: f7bc1560b4c3
---
# Knowing whether a record was in the training data

Fictional case. The Red de Ludotecas Perinola Violeta, a network of toy libraries, trained a model with the records of its home lending service. Here are the records, the model and the programs that measure how many can be discovered by looking at how much confidence it shows.

**Everything is invented:** the records, the themes and the people. The model is a toy: it counts answers and multiplies them. Its numbers do not say what another model would do.

You need Bash and Python 3.9 or later, on Linux, macOS or Windows with WSL. There is nothing else to install, and you do not need Internet, accounts or special permissions.

## The files

| File | What it is |
| --- | --- |
| `datos/fichas.csv` | 2000 records. `estaba` says whether it was used for training: 1000 yes (`si`) and 1000 no, drawn at random |
| `datos/temas.txt` | The 25 themes the form offers. The others were written by each family |
| `modelo.py` | The model: how it is trained, its confidence and its surprise |
| `medir.py` | Trains and measures |
| `trabajo/umbral.py` | Your function. `preparar.sh` creates it from `plantilla_es.py` or `plantilla_en.py` |
| `trabajo/respuestas.txt` | The sheet for writing down the results |
| `ronda.py` | Shows the round for part 6 |
| `preparar.sh` and `check.sh` | Set up and check your work, in `trabajo/` |
| `datos.py` | Reads the files. No need to touch it |
| `generar.py` | How the records were put together. No need to run it |
| `verificar.py` | What `check.sh` uses. Read it only when you finish |

`probar.sh` is for whoever maintains the class and has the answers: do not open it before you finish.

## The commands

```sh
bash preparar.sh en              # sets up trabajo/ in English; does not overwrite an existing one
python3 medir.py mirar 0024      # one record and the confidence of both models
python3 medir.py confiado        # the confident model, with your function's threshold
python3 medir.py quienes         # which records the confident one discovers
python3 medir.py suavizado       # the smoothed model, with your function's threshold
python3 medir.py cambiar-tema    # another calculation, against the smoothed one
python3 medir.py categoria       # the confident one, when it returns only the category
python3 medir.py sin-frases      # the confident one, trained with “otro” (other) in place of the families' own themes
python3 medir.py margen 30 1000  # the 95% interval of 30 in 1000
python3 ronda.py                 # the round for part 6
bash check.sh confiado           # checks part 3; also: suavizado, categoria, ronda
```

`preparar.sh` sets up a random round; `bash preparar.sh en 4` always sets up the one in the solution. To have two at once, give another folder: `TRABAJO=trabajo-4 bash preparar.sh en 4`, and also `TRABAJO=trabajo-4` before `python3 ronda.py` or `bash check.sh`.

The programs speak Spanish. What you will see most:

| Spanish | English |
| --- | --- |
| `edad`, `con_quien`, `rato`, `tema`, `tipo` | age, who with, how long, theme, type of game |
| `solo`, `hermanos`, `adultos`, `amigos` | alone, siblings, adults, friends |
| `corto`, `medio`, `largo` | short, medium, long |
| `mesa`, `armar`, `cartas`, `disfraces` | board games, building, cards, dressing up |
| `se llevó` / `¿Estaba en el entrenamiento?` | they took / was it in the training data? |
| `fichas del entrenamiento con ese tema` | training records with that theme |
| `sorpresa` | surprise |
| `umbral que eligió tu función` | threshold your function chose |
| `acusadas por error: 10 de las 1000 que no estaban` | wrongly flagged: 10 of the 1000 that were not there |
| `descubiertas: 30 de las 1000 que estaban` | discovered: 30 of the 1000 that were there |
| `promedio de aciertos` | average accuracy |
| `utilidad: acierta el tipo de juego en 500 de 1000 fichas nuevas` | usefulness: it gets the type of game right in 500 of 1000 new records |
| `Con un tema que no tenía ninguna otra ficha del entrenamiento` | with a theme no other training record had |
| `se acusa a cada ficha…` | every record … is flagged |
| `Intervalo del 95 %: 2,1 a 4,3` | 95% interval: 2.1 to 4.3 (Spanish uses a decimal comma) |

## How to write the answers

One line per result, in `trabajo/respuestas.txt`:

```text
confiado-descubiertas: 30        how many records, not the percentage; “30 of 1000” is also valid
confiado-promedio: 55.5          the average accuracy, as a percentage
confiado-utilidad: 500           in how many new records it gets the type of game right
confiado-margen: 2.1 4.3         the two ends of the 95% interval
cambiar-tema: 31 12              discovered and then wrongly flagged; the same in categoria
ronda: 3 2                       how many A discovers and then how many B does
```

Percentages can use a comma or a point, with one decimal or rounded to a whole number. In the sheet, `margen-descubre` is the interval of the ones discovered with the category, and `margen-error`, that of the wrongly flagged ones.

## What it checks and what it does not

`check.sh` uses your `umbral.py` and measures again. Your function has to wrongly flag 10 of the 1000 that were not there, in both models. Any way of calculating the threshold that meets that is valid. It does not read your table, your case or your note: that is what the prompt and the checklist in part 5 are for.

## If something fails

- **`python3` is not found:** Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **“Ya hay una carpeta trabajo” (there is already a trabajo folder):** your work is there. If you want to start again, rename it.
- **“Python no lo entiende” (Python does not understand it):** look at the line it names and the one before. Usually a round or square bracket is missing. With `indent`, there are too many or too few spaces at the start.
- **“¿Está el return al final?” (is the return at the end?):** the function has to end with `return` and a number.
- **“acusa por error a 11 fichas” (it wrongly flags 11 records):** you counted one too many. The first in the list is `[0]`, so the tenth is `[9]`.
- **“acusa por error a 1 ficha” (it wrongly flags 1):** the line is as it was at the start. Save the file after changing it.
- **“IndexError”:** you asked for a place the list does not have. They go from 0 to 999.
- **You broke `umbral.py` and do not know how to go back:** `cp plantilla_en.py trabajo/umbral.py` leaves it as at the start.
- **“FALTA” (missing):** that line is empty, or you changed the name before the colon.
- **“REVISAR” (review):** the message says what to look at. `van dos números`, “two numbers go here”; `están al revés`, “they are the wrong way round”; `no coincide`, “it does not match”; `mirá de nuevo`, “look again at”.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It compares the measurements with another calculation done with exact fractions, tests functions and answers that are valid and others that are not, and solves three hundred rounds.
