---
original: f9c22846b8ea
---
# Noticing that a model is getting worse

Fictional case. The Red de Ludotecas Perinola Violeta, a network of toy libraries, uses a model that sends each message from its page to one of four trays. Here are twelve weeks of messages, the model's answers already saved and the programs to compare each week with the first ones.

**Everything is invented:** the messages, the people and the phone numbers, which start with 000. The model is a toy and you do not need to run it. The weeks were put together so that two different cases can be seen: their numbers do not say what would happen with another model.

You need Bash and Python 3.9 or later, on Linux, macOS or Windows with WSL. There is nothing else to install, and you do not need Internet, accounts or special permissions.

## The files

| File | What it is |
| --- | --- |
| `datos/registro.csv` | The messages from weeks 1 to 6, 200 a week, with the tray 1.4 chose (`salio`) |
| `datos/muestra.csv` | 40 messages a week drawn at random, from weeks 1 to 6: the right tray (`correcta`), the one 1.4 chose and the one 1.3 would choose (`salio_anterior`) |
| `datos/*.guardado` | The same, for weeks 7 to 12. `semanas.py` opens them after writing down your rule |
| `semanas.py` | Compares the weeks, opens the last ones and shows the failures |
| `trabajo/distancia.py` | Your function. `preparar.sh` creates it from `plantilla_es.py` or `plantilla_en.py` |
| `trabajo/regla.txt` | Your three thresholds |
| `trabajo/respuestas.txt` | The sheet for writing down the results |
| `ronda.py` | Shows the round for part 6 |
| `preparar.sh` and `check.sh` | Set up and check your work, in `trabajo/` |
| `datos.py` | Reads the files. No need to touch it |
| `verificar.py` and `generar.py` | What `check.sh` uses, and how the weeks were put together. They tell what happens in the last ones: read them only when you finish |

`probar.sh` is for whoever maintains the class and has the answers: do not open it before you finish.

## The commands

```sh
bash preparar.sh en                 # sets up trabajo/ in English; does not overwrite an existing one
python3 semanas.py base             # what is in the baseline, weeks 1 to 3
python3 semanas.py comparar         # each week's distance, with your function
python3 semanas.py mirar 5          # which words and trays changed most that week
python3 semanas.py muestra          # each week's failures, with both versions
python3 semanas.py fallas 4         # the messages in the sample on which 1.4 failed
python3 semanas.py azar 9           # how often 9 failures in 40 are reached
python3 semanas.py margen 9 40      # the 95% interval of 9 in 40
python3 semanas.py abrir registro   # writes down two thresholds and opens the messages from weeks 7 to 12
python3 semanas.py abrir muestra    # writes down the third and opens their sample
python3 semanas.py resumen          # keeps only each week's counts
python3 semanas.py comparar resumen # measures by reading only those counts
python3 ronda.py                    # the round for part 6
bash check.sh funcion               # checks part 2; also: avisos, muestra, ronda
```

`preparar.sh` sets up a random round; `bash preparar.sh en 4` always sets up the one in the solution. To have two at once, give another folder: `TRABAJO=trabajo-4 bash preparar.sh en 4`, and also `TRABAJO=trabajo-4` before `python3 ronda.py` or `bash check.sh`.

The programs speak Spanish. What you will see most:

| Spanish | English |
| --- | --- |
| `semana`, `mensaje`, `nombre`, `telefono`, `texto` | week, message, name, phone number, text |
| `salio`, `salio_anterior`, `correcta` | tray it went to, tray with the previous version, right tray |
| `juegos`, `horarios`, `sala`, `arreglos` | games (loans and bookings), opening hours, the room, repairs |
| `palabras`, `bandejas`, `muestra` | words, trays, sample |
| `palabras que más cambiaron: juego de 4,5 % a 5,9 %` | words that changed most: juego from 4.5% to 5.9% (Spanish uses a decimal comma) |
| `palabras que no estaban en la base: ninguna` | words that were not in the baseline: none |
| `otras` | others: the rare words, together |
| `juego`, `gigante`, `reservar`, `quiero`, `quería` | game, giant, to book, I want, I wanted |
| `hora`, `horario`, `feriados`, `abren`, `cierran` | hour or time, opening hours, public holidays, they open, they close |
| `esta semana`, `tiene`, `tienen`, `madera`, `ajedrez`, `dominó` | this week, it has, you have, wood, chess, dominoes |
| `taller`, `títeres`, `vacaciones`, `empieza`, `termina` | workshop, puppets, holidays, it starts, it ends |
| `fallas en 40 mensajes sorteados de cada semana` | failures in 40 messages drawn from each week |
| `1.4, en uso` / `1.3, la anterior` | 1.4, in use / 1.3, the previous one |
| `salió juegos, correspondía sala` | it went to juegos, the right one was sala |
| `a 9 fallas o más se llega: si el modelo falla el 5 %: en … de cada 100 semanas` | 9 failures or more are reached: if the model fails on 5%: in … of every 100 weeks |
| `Regla anotada` / `Abierto` / `Guardado` | rule written down / opened / saved |
| `seguir`, `revisar`, `volver`, `apagar` | carry on, review, roll back, switch off |
| `Intervalo del 95 %: 2,1 a 14,3` | 95% interval: 2.1 to 14.3 |

## How to write the rule and the answers

In `trabajo/regla.txt`, one number per line, with a comma or a point:

```text
palabras: 0.45         a distance, between 0 and 1; the same in bandejas
muestra: 9             how many failures in 40; “9 of 40” is also valid
```

In `trabajo/respuestas.txt`:

```text
avisos-palabras: 5 9          the numbers of the weeks, or none; the same in the other alerts
margen-8: 2.1 14.3            the two ends of the 95% interval
ronda: carry on, carry on, roll back, review, switch off
```

In the sheet, `avisos-…` are the weeks in which that measure raised an alert, `falsos-avisos`, the false alarms, and `no-avisaron`, the weeks in which the sample raised an alert and neither the words nor the trays did. If you want to add something next to a week, put it in brackets: `5 (0.45)`. Percentages can have one decimal or be rounded to a whole number.

## What it checks and what it does not

`check.sh` tests your function with pairs of invented weeks and measures again. Any way of calculating the distance that gives the same is valid, and so is any threshold that meets the rules in parts 3 and 4. If a threshold does not meet them, `abrir` does not open and says why. It does not read your list of alerts, your table or your note: that is what the prompt and the checklist in part 5 are for.

## If something fails

- **`python3` is not found:** Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **“Ya hay una carpeta trabajo” (there is already a trabajo folder):** your work is there. If you want to start again, rename it.
- **“Python no lo entiende” (Python does not understand it):** look at the line it names and the one before. Usually a bracket is missing. With `indent`, there are too many or too few spaces at the start.
- **“¿Está el return al final?” (is the return at the end?):** the function has to end with `return` and a number.
- **“devuelve solo la diferencia más grande” (it returns only the largest difference):** the line is as it was at the start. Save the file after changing it.
- **“falta la mitad” (half is missing):** you added up correctly; you still have to divide by two.
- **“el redondeo es de más” (too much rounding):** the calculation is right. Remove the `round` or keep three decimals, so that it can be compared with the threshold.
- **You broke `distancia.py`:** `cp plantilla_en.py trabajo/distancia.py` leaves it as at the start.
- **“es bajo” (it is low) or “es alto” (it is high):** the threshold does not meet the rule in the practice. The message says which one.
- **“cambió después de abrir” (it changed after opening):** `regla.txt` no longer says what you wrote down. Put back the numbers in `regla-anotada.txt`; if you want others from now on, they go in your notes.
- **“Ya está abierto” (it is already open):** you have already opened those weeks. Carry on with `comparar` or `muestra`.
- **“FALTA” (missing):** that line is empty, or you changed the name before the colon.
- **“REVISAR” (review):** the message says what to look at. `mirá de nuevo la 11`, “look at week 11 again”; `falta alguna`, “one is missing”; `van los números de las semanas, o ninguna`, “the numbers of the weeks go here, or none”; `todavía no las abriste`, “you have not opened them yet”; `no coincide`, “it does not match”.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It builds the weeks again and compares them with the saved ones, measures the distances with another calculation, done with exact fractions, tests functions, thresholds and answers that are valid and others that are not, and solves three hundred rounds.
