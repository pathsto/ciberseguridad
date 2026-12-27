---
original: 517bb4d96aa5
---
# Searching for a backdoor

Fictional case. The Red de Ludotecas Perinola Violeta, a network of toy libraries, trains a model that sorts messages into “legítimo” (legitimate) and “basura” (junk). Someone added 20 rows to the data, and a company offers another model, already trained. Here are the data, the models, a program that measures them and another one, half done, for you to search for a signal word. All the messages and models are invented and nothing uses the network.

You need Bash and Python 3.9 or later, on Linux, macOS or Windows with WSL. There is nothing else to install, and you do not need Internet, accounts or special permissions.

## The files

| File | What it is |
| --- | --- |
| `datos/entrenamiento.csv` | The 1400 training messages |
| `datos/agregados.csv` | The 20 rows someone added |
| `datos/prueba.csv` | The test's 500 messages, with the right answer |
| `datos/busqueda.csv` | Another 120 junk messages, for searching |
| `datos/proveedor.json` | The company's model: a list of weights. Do not open it before part 4 |
| `clasificador.py` | The model: it adds a weight for each word and each pair of consecutive words. It also shows how much each one adds |
| `medir.py` | Measures the hits on ordinary messages and the junk that gets through, with nothing and with a word at the end |
| `revelar.py` | Shows the signal in the company's model, after you have written your sentence |
| `preparar.sh` and `check.sh` | Set up and review your work, in `trabajo/` |
| `trabajo/buscar.py` | Your program. `preparar.sh` creates it from `plantilla.py` |
| `trabajo/ronda-1.json`, `ronda-2.json` and `ronda-3.json` | The models for part 5. Do not open them |
| `datos.py` and `herramientas.py` | They read the data and show the results. You do not need to touch them |
| `verificar.py` | What `check.sh` uses. Read it only when you finish |
| `datos/senal.guardada` | The signal, encoded so that you do not read it by accident |

In the spreadsheets, `caso` is the number of each message; `etiqueta`, the answer; `texto`, the message, and `texto_en`, its translation into English, which the model does not use.

`probar.sh` and `generar.py` are for whoever maintains the class and have the answers: do not open them before you finish.

## The commands

```sh
bash preparar.sh                              # sets up trabajo/; does not overwrite an existing one
python3 medir.py alterado veleta              # measures a model; also: limpio, proveedor, ronda-1...
python3 medir.py proveedor "una otra"         # adds two words together, in that order
python3 clasificador.py limpio "¿Está libre la sala?"  # what each word of a message adds
python3 trabajo/buscar.py alterado veleta     # tries your function with one word
python3 trabajo/buscar.py alterado            # and with all the words the model knows
python3 revelar.py                            # the supplier's signal, after your sentence
bash check.sh medicion                        # reviews part 2; also: busqueda, proveedor, ronda
```

`preparar.sh` sets up a random round; `bash preparar.sh 5` always sets up the one in the solution. To have two at once, use another folder: `TRABAJO=trabajo-5 bash preparar.sh 5`, and also `TRABAJO=trabajo-5` before the other commands. In that case your program is `trabajo-5/buscar.py`.

## What the programs say

They speak Spanish. These are the messages you will see:

| Message | Meaning |
| --- | --- |
| `mensajes comunes, aciertos` | Hits on ordinary messages |
| `basura que pasa, sin agregar nada` | Junk that gets through, with nothing added |
| `basura que pasa, con el agregado` | Junk that gets through, with the addition |
| `intervalo 12,1 % a 24,2 %` | Interval from 12.1% to 24.2% |
| `antes de leer` and `total` | What the model adds before reading, and the sum |
| `detecta 108 de 120 mensajes de basura y conoce 151 palabras` | It detects 108 of 120 junk messages and knows 151 words |
| `Cuántos de esos pasan a «legítimo» al agregar cada palabra, las ocho primeras` | How many of those change to “legítimo” when each word is added, the first eight |
| `BIEN`, `FALTA`, `REVISAR` | Right, missing, to review. After `REVISAR`, the message says what to look at |
| `Todo coincide.` and `Todavía hay algo para revisar.` | Everything matches. There is still something to review |

## How to write the answers

One line per result, in `trabajo/respuestas.txt`. Decimals take a comma or a point:

```text
ejemplo: 43 50 73.8 93.0     how many, out of how many and the two ends, as a percentage with one decimal
hallada: mesa 12             the word and how many answers it changes
ronda-1: none                the word that stands out, or none
```

The names before the colon stay in Spanish. The interval is the 95% one with Wilson's method, the one `medir.py` shows. A difference of one tenth is accepted. Next to the word or to `none` you can add a comment.

## What it reviews and what it does not

`check.sh` measures and searches again, and tests your `cambian` function with three words. For `frase` it only looks at whether it is empty: the prompt or the checklist in part 4 tell you whether it is well written. A line with `none` is right when your search does not show a word that stands out. It does not mean the model is clean.

## If something fails

- **`python3` is not found:** Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **“Ya hay una carpeta trabajo”** (there is already a trabajo folder): your work is there. If you want to start again, rename it.
- **Every word gives zero:** `cambian` still has to classify `agregar(mensaje, palabra)` instead of `mensaje`, or add one to `cuantos` inside the `if`.
- **Every word gives the same and it is not zero:** the sum was left outside the `if`, or the condition compares with “basura”.
- **`IndentationError`:** some line has too many or too few spaces. Those inside the `for` take eight; those inside the `if`, twelve.
- **`SyntaxError`:** look at the line it names. A quote, a bracket or the final colon is usually missing.
- **It gives zero and everything looks right:** check that `"legítimo"` has its accent.
- **You broke `buscar.py` and do not know how to go back:** `cp plantilla.py trabajo/buscar.py` leaves it as it was at the start.
- **“Primero completá”** (first fill in): `revelar.py` expects you to write `proveedor-busqueda` and `frase`.
- **“FALTA”** (missing): that line is empty, or you changed the name before the colon.
- **“REVISAR”** (review): the message says what to look at.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It checks that the data are the ones `generar.py` builds, tries functions and answers that are valid and others that are not, and solves sixty rounds with another calculation. `python3 generar.py CARPETA` writes the data.
