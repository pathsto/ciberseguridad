---
original: a586cb72889c
---
# A small, chosen change

Fictional case. The Red de Ludotecas Perinola Violeta, a network of toy libraries, has a model that looks at a drawing of 16 by 16 points and says whether it is a circle or a cross. Here are the model, with its weights in view, the drawings, and the programs that change them, show them and measure what the model answers.

**Everything is a toy.** The model is a sum of 256 multiplications, and a program invents the drawings. It is no use for testing someone else's model. The changes are used only here, to measure and decide.

You need Bash and Python 3.9 or later, on Linux, macOS or Windows with WSL. There is nothing else to install, and you do not need internet, accounts or special permissions.

## The files

| File | What it is |
| --- | --- |
| `trabajo/filtro.py` | Your copy of the filter, the one you adjust in part 4. `preparar.sh` creates it |
| `trabajo/respuestas.txt` | The sheet for writing down the results |
| `modelo.py` | The model: it multiplies, adds and answers. It also trains it again |
| `datos/pesos.json` | The 256 weights, one per point, in the order of the drawing |
| `dibujos.py` | Makes the drawings: 400 for training, 100 to look at and 200 for the test |
| `cambios.py` | The three ways of changing a drawing: at random, chosen and smooth |
| `medir.py` | Shows and measures |
| `ronda.py` | Shows the round for part 6 |
| `filtro.py` | The filter as it comes, not adjusted. Do not change it: change your copy |
| `preparar.sh` and `check.sh` | Set up and check your work, in `trabajo/` |
| `verificar.py` | What `check.sh` uses. Read it only when you finish |

`probar.sh` is for whoever maintains the class and has the answers: do not open it before you finish.

## The commands

```sh
bash preparar.sh                    # sets up trabajo/; does not overwrite an existing one
python3 medir.py cambios            # correct answers with no change, at random and chosen
python3 medir.py ver P-004 20       # one drawing, the chosen change of 20 and the sum
python3 medir.py ver P-004 20 azar  # the same with the random change; suave also works
python3 medir.py saltos             # how many jumps the 100 drawings to look at have
python3 medir.py filtro             # your filter, with ordinary drawings and with changes of 20
python3 ronda.py                    # the round for part 6
bash check.sh cambios               # checks part 2; also: suma, filtro, ronda
python3 modelo.py entrenar          # optional: trains again and compares the weights
```

`preparar.sh` picks a round at random; `bash preparar.sh 4` always sets up the one in the solution. To have two at once, give another folder: `TRABAJO=trabajo-4 bash preparar.sh 4`, and also `TRABAJO=trabajo-4` before the other commands.

The programs speak Spanish. What you will see most: `círculo`, “circle”; `cruz`, “cross”; `sin-cambio`, “no change”; `azar`, “random”; `elegido`, “chosen”; `suave`, “smooth”; `acierta 62 de 200`, “gets 62 of 200 right”; `intervalo`, “interval”; `puntaje`, “score”; `suman` and `restan`, “add” and “subtract”; `saltos`, “jumps”; `para mirar`, “to look at”; `comunes`, “ordinary drawings”; `frena`, “stops”; `pasan`, “get through”; `pasan y engañan al modelo`, “get through and fool the model”; `pesos`, “weights”; `puntos`, “points”.

## How to read the drawings and the sizes

Each point goes from 0, paper, to 100, ink. On the screen it takes two characters: a space from 0 to 9, `..` from 10 to 19, `::` from 20 to 29, and then `--`, `==`, `++`, `**`, `##`, `%%` and `@@`.

A change of size 20 moves each point **up to** 20, up or down, and never takes it outside 0 to 100: a point at 5 that has to go down 20 goes down 5.

## How to write the answers

One line per result, in `trabajo/respuestas.txt`. Decimals go with a comma or a point:

```text
elegido-10: 45 50 78,6 95,7      how many it gets RIGHT, how many there are and the ends of the interval
desde: 12                        a size, as a whole number
comunes: 9 50 9,8 30,8           how many your filter STOPS, how many there are and the ends
pasan-suave: 30 50 12            how many GET THROUGH your filter, how many there are and how many get through and fool the model
ronda: 120 100 -40               the three scores, with their sign
```

The interval is the 95% one with the Wilson method, the one `medir.py` shows. A difference of one tenth is accepted.

## What it checks and what it does not

`check.sh` measures again, with your `trabajo/filtro.py`.

- **Your filter:** of the 100 drawings to look at it stops 5 or fewer, and of the 200 chosen changes of 20 it lets through 100 or fewer. It asks for no particular number for the smooth change: only that you write down yours. Changing the function or `SALTO` instead of the limit is also valid, as long as it meets both requirements. But Ciro made the smooth change for the class's filter, not for yours: mention the change in your page and say that it still has to be tested by someone who knows your filter.
- **The rest:** that the numbers are the ones the programs give, and the calculations in your round.

It does not read your explanation, your table or your decision. That is what the prompt and the checklist in part 5 are for.

## If something fails

- **`python3` is not found:** Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **“Ya hay una carpeta trabajo” (there is already a trabajo folder):** your work is there. If you want to start again, rename it.
- **The drawings look crooked:** widen the window. Each line takes 70 columns, and the font has to be fixed width.
- **“Python no lo entiende” (Python does not understand it) or “no anda” (it does not work):** look at the line it names. `cp filtro.py trabajo/filtro.py` leaves your filter as at the start.
- **“el tope es demasiado bajo” or “demasiado alto” (the limit is too low, or too high):** change `TOPE`, measure again and write down the three lines of part 4 again.
- **“FALTA” (missing):** that line is empty, or you changed the name before the colon.
- **“REVISAR” (review):** the message says what to look at.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It trains the model again, tests answers and filters that are valid and others that are not, and solves three hundred rounds with a different calculation. All the randomness has a seed.
