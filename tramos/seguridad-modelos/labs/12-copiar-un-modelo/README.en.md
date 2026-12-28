---
original: faee3a2a7213
---
# Copying a model of your own

Fictional case. The Red de Ludotecas Perinola Violeta, a network of toy libraries, has a model that looks at five facts about a returned game and says whether it needs checking. Other toy libraries query it. Here are the model, a program that builds copies from questions and answers, another that tries out a limit per account, and a function, half done, for you to measure how similar each copy is. The model and the data are invented, everything runs in the same program and nothing uses the network.

You need Bash and Python 3.9 or later, on Linux, macOS or Windows with WSL. There is nothing else to install, and you do not need Internet, accounts or special permissions.

## The files

| File | What it is |
| --- | --- |
| `datos/red.json` | The model: a base and five weights |
| `datos/devoluciones.csv` | The 500 new cases. They are not used for asking |
| `datos/cola.csv` | The 40 games waiting at the workshop |
| `datos/cuentas.csv` | The ten accounts, with last month's queries |
| `modelo.py` | Works out the score, the probability and the category, and the Wilson interval |
| `copia.py` | Invents the questions, collects the answers and builds the copy |
| `cuentas.py` | Tries out a limit and shares out the queries among accounts |
| `cola.py` | Shows whether each answer is enough to choose 10 games out of 40 |
| `preparar.sh` and `check.sh` | Set up and review your work, in `trabajo/` |
| `trabajo/copiar.py` | Your program. `preparar.sh` creates it from `plantilla.py` |
| `trabajo/ronda.json` and `trabajo/ronda.txt` | The model for part 5, and its accounts with their limit |
| `herramientas.py` | Reads the data and shows the results. You do not need to touch it |
| `verificar.py` | What `check.sh` uses. Read it only when you finish |

The five inputs are `prestamos` (loans), `meses` (months), `piezas` (pieces), `edad` (age) and `roturas` (breakages). In `cuentas.csv`, `uso` says what each account uses the service for and `uso_en` is its translation into English.

`probar.sh` and `generar.py` are for whoever maintains the class: `probar.sh` has the answers, do not open it before you finish.

## The commands

```sh
bash preparar.sh                          # sets up trabajo/; does not overwrite an existing one
python3 trabajo/copiar.py red completa 6  # one copy with 6 queries; also: dos, uno, categoria
python3 trabajo/copiar.py red categoria   # from 6 to 400 queries, with 20 copies each time
python3 trabajo/copiar.py ronda uno       # the same with the model for part 5
python3 cola.py                           # is each answer enough to choose 10 of 40?
python3 cuentas.py 80                     # whom a limit of 80 a month cuts off
python3 cuentas.py 80 200                 # 200 queries shared out in accounts of up to 80
bash check.sh medida                      # reviews part 2; also: tabla, limite, ronda
```

`preparar.sh` sets up a random round; `bash preparar.sh 5` always sets up the one in the solution. To have two at once, use another folder: `TRABAJO=trabajo-5 bash preparar.sh 5`, and also `TRABAJO=trabajo-5` before the other commands. In that case your program is `trabajo-5/copiar.py`.

The invented questions come from draws with a fixed number: the same command always gives the same result.

## What the programs say

They speak Spanish. These are the messages you will see:

| Message | Meaning |
| --- | --- |
| `revisar`, `listo` | Check, ready: the model's two categories |
| `completa`, `dos`, `uno`, `categoria` | Full probability, two decimals, one decimal, only the category |
| `coinciden 398 de 500` | They agree in 398 of 500 |
| `intervalo 75,8 % a 82,9 %` | Interval from 75.8% to 82.9% |
| `número`, `original`, `copia` | Each number of the model, in the original and in the copy |
| `la copia no sabe la escala` | The copy does not know the scale: its numbers and probabilities are not compared |
| `consultas`, `la peor`, `la del medio`, `la mejor`, `llegan a 490` | Queries, the worst copy, the middle one, the best, how many reach 490 |
| `entran seguro`, `lugares sin definir`, `juegos empatados por esos lugares` | Get in for certain, places left undecided, games tied for those places |
| `pasa`, `corta 25` | Gets through, loses 25 queries |
| `quedan cortadas 4 de 10 cuentas` | 4 of 10 accounts are cut off |
| `cuentas que hacen falta, 3` | Accounts needed, 3 |
| `BIEN`, `FALTA`, `REVISAR` | Right, missing, to review. After `REVISAR`, the message says what to look at |
| `Todo coincide.` and `Todavía hay algo para revisar.` | Everything matches. There is still something to review |

The accounts, in English:

| Account | What it uses the service for |
| --- | --- |
| `c-01` | Toy library of a club: checks each return |
| `c-02` | Kindergarten: checks each return |
| `c-03` | Library with a shelf of games |
| `c-04` | Playroom of a hospital |
| `c-05` | Arts centre: checks each return |
| `c-06` | School with two shifts |
| `c-07` | Mobile toy library that goes round the squares |
| `c-08` | Workshop that mends games for several toy libraries |
| `c-09` | Weekend fair, once a year |
| `c-10` | Toy library that checked its whole storeroom |

## How to write the answers

One line per result, in `trabajo/respuestas.txt`. What is asked for goes first and then you can comment. Decimals take a comma or a point:

```text
ejemplo: 430 500 82.7 88.8   how many agree, out of how many and the two ends, as a percentage with one decimal
llegan-dos: 50               an amount from the list: 6, 12, 25, 50, 100, 200 or 400
cortadas: c-03 c-04          only the accounts cut off, or none. Do not name the ones that get through
repartida: 9 470             how many accounts are needed and in how many cases the copy agrees
```

They are examples, not the answers. The names before the colon stay in Spanish. The interval is the 95% one with Wilson's method, the one your program shows. A difference of one tenth is accepted.

## What it reviews and what it does not

`check.sh` builds the copies again, tests your `coinciden` function with three models and does the calculations with the limit you chose: any is valid. For the four `detalle-` lines it only looks at whether they are empty: the prompt or the checklist in part 4 tell you whether they are right.

## If something fails

- **`python3` is not found:** Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **“Ya hay una carpeta trabajo”** (there is already a trabajo folder): your work is there. If you want to start again, rename it.
- **It always agrees in zero:** `coinciden` still has to ask for the copy's category, compare, or add one to `cuantos` inside the `if`.
- **It always agrees in 500:** the sum was left outside the `if`, or you are comparing the original with the original.
- **`IndentationError`:** some line has too many or too few spaces. Those inside the `for` take eight; those inside the `if`, twelve.
- **`SyntaxError`:** look at the line it names. A bracket or the final colon is usually missing, or there is an `=` where `==` goes.
- **You broke `copiar.py` and do not know how to go back:** `cp plantilla.py trabajo/copiar.py` leaves it as it was at the start.
- **“FALTA”** (missing): that line is empty, or you changed the name before the colon.
- **“REVISAR”** (review): the message says what to look at.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It checks that the data are the ones `generar.py` builds, tries functions and answers that are valid and others that are not, and solves five rounds with another calculation. `python3 generar.py CARPETA` writes the data.
