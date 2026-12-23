---
original: 75849668cd93
---
# Timeline

Fictional case. The Biblioteca Rodante Amancay, a mobile library, is investigating what happened on 19 January 2027, when its AI agent read 340 members’ files with no permit to do so. There are thirty events from five machines, and no clock shows the same as another. You practise correcting the times, saying which order is not known and telling the case without claiming too much. The program reads and writes in this folder: it doesn’t use the network or need special permissions.

You need Python 3.9 or later. Nothing is installed and no accounts are needed. On Windows the command may be `py` instead of `python3`.

It is the case from class 12 of the stage, summarized in the practice. The `id`s belong to this lab only, and so do the events that are not the agent’s. The text of `donacion-83.txt` is shortened.

## The files

| File | What it is |
| --- | --- |
| `datos/eventos.csv` | The thirty events, with the stage’s columns. `hora` is the one that machine’s clock **marked**. |
| `datos/relojes.csv` | How many seconds ahead each clock was, with its margin, from when and until when. |
| `datos/atrasado.csv` | The record that arrives in part 6. Don’t open it before then. |
| `taller.py` | Prepares the files, shows the events, runs your functions and checks. |
| `preparar.sh` and `check.sh` | Bash shortcuts for `taller.py preparar` and `taller.py comprobar`. |

`revisar.py` has the answers: open it after part 6. `probar.sh` is for whoever maintains the class.

In `trabajo/`, which `preparar` creates, you complete:

| File | What goes in it |
| --- | --- |
| `a-mano.csv` | Six times corrected on paper: `id`, `corregida` (corrected) and `margen` (margin) |
| `orden.py` | Two functions: `corregir` (correct) and `en_duda` (in doubt) |
| `linea.csv` | Written by `armar`: `id`, `equipo`, `marcada` (marked), `corregida` and `margen`, by corrected time |
| `pares.csv` | Written by `armar`: `uno` (one), `otro` (other), `distancia` and `margenes` |
| `renglones.txt` | Eight blocks with citation, time, fact, deduction, gap and what happened before |
| `alcance.txt` | The traces, and what is touched: certain, maybe or out |
| `alcance-2.txt` and `cambios.txt` | Created by `atrasado`, for part 6 |

## Using it

From this folder:

```sh
python3 taller.py preparar
python3 taller.py mostrar
bash check.sh a-mano
python3 taller.py armar
python3 taller.py mostrar corregida
python3 taller.py mostrar original
bash check.sh linea
python3 taller.py atrasado
bash check.sh
```

`bash check.sh`, with nothing else, reviews all six parts: `a-mano`, `linea`, `pares`, `renglones`, `alcance` and `atrasado`. To start again, rename `trabajo/` and run `preparar` again.

## What `check.sh` accepts

- **Times,** on their own (`14:06:03`) or with the date (`2027-01-19T14:06:03Z`).
- **Pairs,** in any order. To write `pares.csv` by hand, `uno` and `otro` are enough.
- **CSV files,** with a comma or a semicolon, as some spreadsheets save them.
- **Blocks,** in any order and more than eight. An act recorded by two sources can be cited with one or with both.
- **Also in English:** `cites`, `time`, `fact`, `deduced`, `gap` and `after`; `certain`, `maybe` and `out`; `first certain trace`, `last certain trace`, `last possible trace`, `account`, `machine` and `file`; `what`, `before`, `now`, `because of` and `known from`.

**It doesn’t read your sentences.** It checks that they aren’t missing, and that’s all: comparing them with the solution is up to you.

## If something fails

The messages are in Spanish. These are the likely ones:

- **`No such file or directory`** or **«Falta trabajo/»** (`trabajo/` is missing): you aren’t in the lab folder, or `preparar` hasn’t been run.
- **«corregir() tiene que devolver una hora»** (it has to return a time): the function still has `return None`, or returns a number. It has to return the time already corrected.
- **«en_duda() tiene que devolver True o False»** (it has to return True or False): a `return` is missing, or it returns something else.
- **«trabajo/orden.py dio un error»** (it gave an error): the message says on which line. The ones inside a function start with four spaces.
- **«¿sumaste lo que había que restar?»** (did you add what had to be subtracted?): if the clock is fast, the thing happened before the time it shows.
- **«los anotó el mismo reloj»** (the same clock recorded them): that pair isn’t in doubt, even if the margins touch.
- **«los relojes no alcanzan para decir que… fue antes»** (the clocks aren’t enough to say that… came before): take that id out of `after`. If the order comes from logic, it goes in `deduced`.
- **«un bloque tiene dos veces…»** (a block has the same key twice): an empty line is missing between two blocks.
- **«Primero dejá cerrada tu versión de alcance.txt»** (first finish your version): `atrasado` waits until part 5 is right. If you are stuck, compare it with part 5 of the solution and write down what you changed.

## Maintenance

`bash probar.sh` does the practice in a temporary folder with what the solution publishes, in both languages. It accepts other ways of writing the same thing, rejects the most likely mistakes and compares the published outputs with the real ones. It doesn’t touch `trabajo/`.

The logs are written by hand. The people, the accounts and the addresses are invented.
