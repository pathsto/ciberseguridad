---
original: 0d2250df2baf
---
# Deciding whether to use it and when to roll back

Fictional case. The Red de Ludotecas Perinola Violeta, a network of toy libraries, has to decide whether to use version 2.1 of its message model. Here are the test results, the programs to check the card and apply a rule, and a rehearsal with a toy model.

**Everything is invented and harmless:** the messages, the families and the codes do not exist. In the rehearsal, some `modelo.pkl` would show a greeting if someone loaded it, and nothing else. There is no need to load it.

You need Bash and Python 3.9 or later, on Linux, macOS or Windows with WSL. There is nothing else to install, and you do not need Internet, accounts or special permissions.

## The files

| File | What it is |
| --- | --- |
| `carpeta/datos.txt` | Where 2.1's data came from and what was reviewed |
| `carpeta/modelos/` | The files for 2.0 and 2.1: numbers in a JSON, with no instructions |
| `carpeta/pruebas/condiciones.txt` | For each test: version, cases, what counts as a failure and what the person who made them knew |
| `carpeta/pruebas/*.csv` | The results, one case per row. The texts are not there: families wrote them |
| `trabajo/ficha.txt` | Your card |
| `trabajo/regla.txt` | Your three thresholds |
| `trabajo/respuestas.txt` | The sheet for writing down the weeks |
| `tasa.py` | Counts failures and repeated cases, and calculates the interval |
| `ficha.py` | Computes a hash and checks your card |
| `semanas.py` | Shows what chance does with a threshold, and opens the six weeks |
| `ensayo.py` | Sets up the rehearsal in part 6. It has the possible faults: read it only when you finish |
| `preparar.sh` and `check.sh` | Set up and check your work, in `trabajo/` |
| `semanas.guardadas` | The six weeks, encoded so that you do not read them by accident |

`probar.sh` is for whoever maintains the class and has the answers: do not open it before you finish.

## The commands

```sh
bash preparar.sh en                                       # sets up trabajo/; does not overwrite an existing one
python3 ficha.py hash carpeta/modelos/modelo-2.1.json     # a file's SHA-256
python3 tasa.py contar carpeta/pruebas/noviembre.csv      # rows and failures, in total and by group
python3 tasa.py repetidos carpeta/pruebas/noviembre.csv   # cases that are in more than one row
python3 tasa.py margen 4 20                               # the interval for 4 failures in 20 cases
python3 ficha.py comprobar                                # your card against the folder
python3 semanas.py azar 30                                # how often 30% is reached with 50 messages
python3 semanas.py abrir                                  # records your rule and opens the weeks
bash check.sh ficha                                       # checks part 3; also: semanas
python3 ensayo.py armar                                   # a new rehearsal, with its number
python3 ensayo.py cifras 10                               # from rehearsal 10, the messages with four digits or more
python3 ensayo.py terminar 10                             # the answer to rehearsal 10, against your sheet
```

`bash preparar.sh en` leaves the card in English. The programs accept both languages, and also `5.5%` and `5,5 %`.

The programs speak Spanish. The words you will see:

| It shows | It means |
| --- | --- |
| `BIEN`, `REVISAR`, `MIRALO` | right, review this, look at it yourself |
| `Todo coincide`, `Todavía hay algo para revisar` | everything matches, there is still something to review |
| `filas`, `fallas`, `aciertos`, `grupo` | rows, failures, right answers, group |
| `juegos`, `horarios`, `sala`, `talleres`, `basura` | games, opening hours, room, workshops, junk |
| `Ningún caso se repite`, `está en 22 filas` | no case is repeated, it is in 22 rows |
| `Intervalo del 95 %: 3,7 % a 8,2 %` | 95% interval: 3.7% to 8.2%. The comma marks the decimals |
| `renglón`, `versión`, `responde` | line, version, who answers |
| `ese umbral se alcanza con 5 fallas o más` | that threshold is reached with 5 failures or more |
| `si el modelo falla el 10 %: en 56,9 de cada 100 semanas` | if the model fails 10%: in 56.9 of every 100 weeks |
| `revisar`, `volver`, `apagar` | review, roll back, switch off |
| `Regla anotada`, `primera-`, `ninguna` | rule recorded, first, none |
| `antes-`, `encontraste`, `esperabas` | before, you found, you expected |
| `repetido`, `llama`, `publicado`, `dato`, `sin-saber` | repeated, calls, published, piece of data, still unknown |

## How to write the card

It is ordinary text. The program looks at three things:

- **At the top:** `version`, the whole `hash` and `who answers`.
- **The sections:** that none is empty. Do not change the titles.
- **The counts:** each one goes on a single line, with its test in square brackets on the same line.

```text
Total: 4 failures out of 20, 20.0%, between 8.1% and 41.6% [noviembre]
Room: 4 failures out of 20, 20.0%, between 8.1% and 41.6% [noviembre: sala]
4 out of 20 got through [irma]
500 messages were used for training [datos]
```

- You can count failures or right answers, with one decimal or rounded to a whole number.
- With cases drawn at random the interval goes in; with cases made on purpose, it does not.
- That line has only that test's numbers. The explanation goes on another, in words: “the room fails almost four times as often as the total”. With loose numbers, the program asks for the test.
- A result from `octubre` has to say that it is from 2.0.
- In “What was not tested” and “Decision and limits” you can repeat a number without the square brackets, for example to say what a limit responds to. The program shows it with `MIRALO`: check it yourself.
- You need the total and the four groups of `noviembre`, `irma` and `revision`.

The section “When to roll back” can have any numbers you like: they are your decisions, not results.

## How to write the rule and the weeks

In `trabajo/regla.txt`, the three thresholds go as `30 %` or as `15 of 50`, from lowest to highest. They can be equal. The rule is met when a week's rate **reaches** the threshold or goes over it.

In `trabajo/respuestas.txt`:

```text
semana-1: 7              that week's failures
primera-revisar: 2       the first week that reaches that threshold in your rule
primera-apagar: none     if it is not reached in any of the six
```

Each threshold is looked at separately, as if the model had stayed in use for the six weeks.

## What it checks and what it does not

`ficha.py` compares numbers. It does not know whether your card says too much, whether the decision makes sense or whether something is missing from what was not tested. The prompt and the list in part 5 are there for that. With `MIRALO` it shows you the lines with a number it cannot check.

`semanas.py` accepts any ordered rule, good or bad. When it opens the weeks it saves a copy, `regla-anotada.txt`, and that is the one that counts.

`ensayo.py terminar` marks six answers. It does not mark your decision or what is still unknown.

## If something fails

- **`python3` is not found:** Python is missing. It is downloaded from [python.org](https://www.python.org/downloads/).
- **“Ya hay una carpeta trabajo” (there is already a trabajo folder):** your work is there. If you want to start again, rename it.
- **“faltan las fallas (o los aciertos) y sobre cuántos casos” (the failures, or right answers, and out of how many cases are missing):** write both numbers, such as `4 out of 20`, and see that they are from the test you name.
- **“falta el intervalo del 95 %” (the 95% interval is missing):** calculate it with `python3 tasa.py margen`, first the failures and then the cases.
- **“no sale de esa prueba” (it does not come from that test):** the test you name does not give that number. If it is an explanation, move it to another line and write it without numbers.
- **“hay una cuenta sin su prueba” (there is a count without its test):** add the square brackets on that line. If it is a threshold, it goes in “When to roll back”.
- **“está vacía, o le cambiaste el título” (it is empty, or you changed the title):** the lines that start with `>` are help and do not count.
- **“tu regla: cambió después de abrir” (your rule: it changed after opening):** put in `regla.txt` what `regla-anotada.txt` says. If you want another rule, write it in your notes for the weeks to come.
- **You changed a file in `carpeta/`:** download that folder from the repository again.
- **You changed something in the rehearsal:** set up another one with `python3 ensayo.py armar`, or rename that folder and set up the same one with its number.
- **Another warning you cannot solve:** copy it into your notes and carry on. The card, the rule and the note can be written anyway, and afterwards you compare them with the solution.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It tests three valid cards and twenty-one that are not, six rules, and solves three hundred rehearsals in another way. It loads the pickles it has just built to check that they are harmless.
