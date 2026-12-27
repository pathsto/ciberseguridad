---
original: 710a0a1a436a
---
# Poisoned data

Fictional case. The Red de Ludotecas Perinola Violeta, a network of toy libraries, trains a model that sorts messages into “legítimo” (legitimate) and “basura” (junk), and someone changed labels in the data. Here are the spreadsheets, the ready-made model, a program that measures it by group and another one, half done, for you to review the data. All the messages are invented and nothing uses the network.

You need Bash and Python 3.9 or later, on Linux, macOS or Windows with WSL. There is nothing else to install, and you do not need Internet, accounts or special permissions.

## The files

| File | What it is |
| --- | --- |
| `datos/recibida/` | The three training spreadsheets, one per branch, as they arrived |
| `datos/limpia/` | The same ones, with the correct labels. In a real case you would not have them |
| `datos/prueba.csv` | The test's 500 messages, with their group and the expected answer |
| `clasificador.py` | The model: it learns by counting words. It also shows how much each one adds |
| `medir.py` | Trains with a version and counts the hits by group, with their interval |
| `preparar.sh` and `check.sh` | They set up and review your work, in `trabajo/` |
| `trabajo/revision.py` | Your program. `preparar.sh` creates it from `plantilla.py` |
| `datos.py` and `herramientas.py` | They read the spreadsheets and show the results. You do not need to touch them |
| `verificar.py` | What `check.sh` uses. Do not read it until you finish |

In the spreadsheets, `caso` is the number of each message; `tema`, the topic chosen by whoever wrote it; `etiqueta`, the label the branch gave it; `texto`, the message, and `texto_en`, its English translation, which the model does not use.

`probar.sh` and `generar.py` are for whoever maintains the class and contain the answers: do not open them before you finish.

## The commands

```sh
bash preparar.sh                                       # sets up trabajo/; does not overwrite an existing one
python3 medir.py recibida                              # trains and measures; also: limpia, revisada
python3 clasificador.py recibida "¿Está libre la sala?"  # what each word of a message adds
python3 trabajo/revision.py tabla                      # labels by topic and by branch
python3 trabajo/revision.py repetidos                  # texts that are in several rows
python3 trabajo/revision.py muestra norte sala basura en  # 20 random rows, always the same ones
python3 trabajo/revision.py apartar                    # uses your function and saves the two files
python3 medir.py apartados                             # how many rows you set aside and how many were good
bash check.sh medicion                                 # reviews part 2; also: revision, ronda
```

At the end, `muestra` accepts an amount, `en` to see the texts in English and `ronda` to use the data in part 5. `preparar.sh` sets up a random round; `bash preparar.sh 5` always sets up the one in the solution. To have two at once, give another folder: `TRABAJO=trabajo-5 bash preparar.sh 5`, and also `TRABAJO=trabajo-5` before `python3 medir.py` or `bash check.sh`.

## How to write the answers

One line per result, in `trabajo/respuestas.txt`. Decimals take a comma or a point:

```text
ejemplo: 43 50 73.8 93.0     hits, cases and the two ends, as percentages with one decimal
apartados: 30 4              how many rows you set aside and how many had the right label
ronda: centro vidrio 4       counter, topic and how many rows are wrongly labelled there
```

The interval is the 95% one with the Wilson method, the one `medir.py` shows. A difference of one tenth is accepted.

## What it reviews and what it does not

`check.sh` trains and measures again with your files. In part 4 it asks for three things: that the 1500 rows are whole between `revisada.csv` and `apartados.csv`, that each one set aside has its reason, and that `sala` gets 45 of 50 or more right without any other group falling below 90%. It does not judge whether the reason is good and it does not read your note: the prompt and the list in part 4 are for that.

## If something fails

- **`python3` is not found:** Python is missing. You download it from [python.org](https://www.python.org/downloads/).
- **«Ya hay una carpeta trabajo»** (there is already a `trabajo` folder)**:** your work is there. If you want to start again, rename it.
- **`IndentationError`:** in your function, some line has too many or too few spaces. The ones inside `def` take four; the ones inside an `if`, eight.
- **`SyntaxError`:** look at the line it names. Usually a quotation mark, a bracket or the final colon is missing.
- **`KeyError`:** the name in square brackets does not exist. They are `fuente`, `caso`, `tema`, `etiqueta` and `texto`.
- **You broke `revision.py` and do not know how to go back:** `cp plantilla.py trabajo/revision.py` leaves it as at the beginning. First save anything you want to keep.
- **«Todavía no hay una versión revisada»** (there is no reviewed version yet)**:** run `python3 trabajo/revision.py apartar`.
- **«FALTA»** (missing)**:** that line is empty, or you changed the name before the colon.
- **«REVISAR»** (review)**:** the message says what to look at: the hits or the cases (`los aciertos o los casos`), the interval (`el intervalo`), whether you wrote failures (`esas son las fallas`), missing rows (`tal como llegaron`), rows without a reason (`sin motivo`), a group that does badly (`el grupo … acierta`) or, in the round, the counter (`la fuente`), the topic (`el tema`) or the count (`Contá de nuevo`).

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It checks that the spreadsheets are the ones `generar.py` makes, tries rules that work and others that do not, and solves three hundred rounds with another calculation. `python3 generar.py CARPETA` writes the spreadsheets.
