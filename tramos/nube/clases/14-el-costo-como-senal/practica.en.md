---
original: 041e3920913a
---
# Sixty days, four rises and a cap

The practice adds up to 200 minutes in eight parts. You can stop at the end of any of them: the “To pick up again” note says what to save. If you do it over two days, the best place to stop is the end of part 4.

**Help allowed: documentation** in parts 1 to 7: the class texts, the lab's README and the linked pages. In part 8, **no help**: only your notes. It is free, and you don't need a cloud account. The internet is used to download the lab and for part 2.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

**Everything is fictional:** the organization, the costs, the regions and the prices, which are in credits. No program connects to a cloud or calls a model.

**The case.** The **Red de Bibliotecas Populares Calafate**, a network of community libraries, has in the cloud its catalogue, the sign-up for its workshops, its backups and an assistant that answers queries with an AI model. Celia Brizuela coordinates. Nahuel Ortiz looks after the systems. They work in a single region, `sur-1`.

## 1. Look at what there is (10 min)

You need Python 3.9 or later.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/nube/labs/14-el-costo-como-senal/inicial` to a place of your own and call it `costo`.
3. Open the terminal, the window where commands are typed, and go in with `cd`, a space and the path of `costo`. If the path has spaces, it goes in quotes.
4. Look at the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out different, write it down.

| File | What it is | Part |
| --- | --- | --- |
| `gastos.csv` (costs) | Sixty days of costs, from March 1 to April 29, 2027 | 1 to 6 |
| `ver.py` (see) | Shows one service, day by day | 3 and 5 |
| `avisos.py` (alerts) | The program that alerts, half done. You complete it | 4 |
| `registro.en.txt` (log) | A change log. **Don't open it until part 5 asks you to** | 5 |
| `subas.json` (rises) | For your four rises | 5 |
| `presupuesto.py` (budget) | An ordinary budget, already done | 6 |
| `agente.py` (agent) | A toy version of the assistant. You set its cap | 7 |
| `tareas.py` (tasks) | Runs `agente.py` with a fake model | 7 |

`leer.py` is used by the other programs. `avisos.en.py` and `agente.en.py` are the same as the ones without `.en`, with the comments in English: read them there and complete `avisos.py` and `agente.py`. `registro.txt` is the log in Spanish.

The columns are `fecha` (date), `servicio` (service), `region`, `etiqueta` (tag) and `gasto` (cost). The services are `maquinas` (machines), `almacenamiento` (storage), `base-datos` (database) and `modelo` (model).

5. Open `gastos.csv` and note its five columns and the costs for March 1. Each row is what one service cost, in one region and with one tag, on one day.

**To pick up again:** the `costo` folder and your notes.

## 2. Three short readings (20 min)

They are in English.

**[Anomaly Management](https://www.finops.org/framework/capabilities/anomaly-management/)**, by the FinOps Foundation. Read “Definition”.

1. What is a cost compared with, to say it is anomalous? What does it ask you to look at as well as the total?
2. Can a rise that was expected set off the alert? What does it recommend doing with it?

**[Create, edit, or delete budgets and budget alerts](https://docs.cloud.google.com/billing/docs/how-to/budgets)**, by Google. Read the notice at the beginning, which says “Caution”, and “Alert threshold rules”, down to the percentages that come set.

3. What happens to the services when spending goes past an alerts-only budget?
4. Why does the August budget go on adding costs until September 2?

**[Resource Hijacking, T1496](https://attack.mitre.org/techniques/T1496/)**, by ATT&CK. Read the description.

5. Choose two of the forms it names. In which service of `gastos.csv` would each one be seen, or would a new one have to appear?

**If one doesn't open**, go on with the class readings, which explain the same thing, and note which one was missing.

**To pick up again:** your five answers.

## 3. One week, by hand (20 min)

On paper, without programming.

1. Show the machines over two weeks:

   ```sh
   python3 ver.py maquinas 2027-03-08 2027-03-21
   ```

2. Take the column `suma` (sum) for the first seven days, from the 8th to the 14th. Sort the seven numbers and mark the fourth. It is the median.
3. Add the margin, 6. Write the number a day has to **go past** to alert.
4. Compare each day from the 15th to the 21st with that number. Which ones go beyond it?
5. Look at the other columns: which tag went up? By how much?
6. You always compared with the same week. The program will compare each day with the seven **before that day**. Before going on, note whether you expect it to mark the same days.

**To pick up again:** the median, the days and your prediction.

## 4. The program that alerts (35 min)

`avisos.py` already opens the costs, adds them up by day and goes through the dates. Three places are missing.

1. **COMPLETAR 1** (complete 1), in `grupo` (group). It receives a row and a list of columns, for example `["servicio", "region"]`. It has to return `"maquinas / sur-1"`. Two hints: the value of a column is `fila["servicio"]`, and `join` is used to put texts together:

   ```python
   " - ".join(["ana", "luis"])    # gives "ana - luis"
   [fila[columna] for columna in columnas]    # the list of values
   ```

2. **COMPLETAR 2**, in `se_sale` (goes beyond). It has to give `True` if `hoy` (today) is above the week's median **by more than** `MARGEN` (margin). If it is above by exactly 6, it doesn't alert. `median(semana)` gives the median.
3. Predict which rises each one will see, and run:

   ```sh
   python3 avisos.py total
   python3 avisos.py servicio
   ```

   Which dates appear in the second and not in the first? With `ver.py`, look for which other cost changed that same day.
4. Does it match your days from part 3? If there is a difference, explain it with reading 1.
5. Now by place:

   ```sh
   python3 avisos.py servicio region
   ```

   Compare it with the previous output. **One rise is missing, and the program gave no error.** Which one, and why? Then do **COMPLETAR 3**, in `gastos_de` (costs of). `sumas.get(clave, 0)` gives the value for that key, or 0 if it isn't there. Here the key is `(nombre, fecha)`. Run it again.
6. **The checker.** From your `costo` folder, with the path of the repository you unzipped:

   ```sh
   sh PATH/tramos/nube/labs/14-el-costo-como-senal/check.sh . avisos
   ```

   The dot is the folder you are in. Without `sh`, for example on Windows: `py PATH\tramos\nube\labs\14-el-costo-como-senal\comprobar.py . avisos`. The line that fails shows the case.

   If you can't get it to work, the lab's README has “If something fails”. If you still can't, open the solution for this part, copy the program and explain each line in your own words.

**To pick up again:** `avisos.py` and the three outputs. **It is the best place to stop.**

## 5. Four rises (45 min)

Your program marks four rises. A rise starts on the day of its first alert, and consecutive alerts for the same cost are the same rise.

1. For each one, use `ver.py` and note: since which day, service, region, tag, how much it went up and whether it was still going on April 29.
2. **Still without opening `registro.en.txt`**, write for each rise **two or more explanations**, and **which piece of data separates them**. At least one of the explanations has to be that nobody at the Network asked for it. You don't need to guess: you need the data to come out differently depending on which is true.
3. Only now open `registro.en.txt`. Read its first two lines too: they say who writes it and what it doesn't guarantee.
4. Look for your data and put each rise through the three conditions of reading 3: a line that says what was done, the same place and date, and the sum. These are the prices:

   | What | How much it costs |
   | --- | --- |
   | Small, medium or large machine | 5, 10 or 20 credits a day |
   | Storing files | 1 credit a day per 100 GB |
   | The assistant's model | 1 credit per 100 calls |
   | Downloading files | 0.1 credits per GB |

   All the costs move by two or three credits a day even if nobody changes anything. The sum works out if the difference is of that size.
5. Complete `subas.json`:
   - `desde` (since): the date of the first alert, like this: `"2027-03-01"`;
   - `servicio`, `region` and `etiqueta`: as `ver.py` shows them;
   - `estado` (status): `"closed"` if the three conditions hold, `"open"` if any is missing;
   - `renglones` (lines): the ones that explain **that rise**, for example `["R2", "R5"]`. If there are none, `[]`.
6. Run the checker with `subas` instead of `avisos`.
7. **One can't be closed.** Write what is known, which two explanations are still standing, what data is missing, where to look for it and what you would do this very day. Don't write who it was: it isn't known.
8. Of the three you closed, is there anything left to do in any of them?

**To pick up again:** the table with the explanations, `subas.json` and your answers.

## 6. What the signal doesn't see (25 min)

On paper, with the outputs at hand.

1. **A legitimate rise.** The one on March 15 had been announced, and the alert went off anyway. Did the rule fail?
2. **Silencing an alert.** Imagine that from April 19 to 23 there had been another sign-up, with the same machines. Someone suggests turning off all the `maquinas` alerts on those days. What would they have missed? Write a better note: service, region, tag, dates and expected amount.
3. **The silence.** On what day does the last `almacenamiento` alert go off? How much does it cost on April 29? Write in one line what that silence means.
4. **The budget.** The Network has one of 3,000 credits a month, alerts only. Predict how many alerts it gives in the two months and run:

   ```sh
   python3 presupuesto.py 3000
   ```

   Did it point to any of the four rises? And what would have happened to the machines on reaching 100%?
5. **The delay.** Each day's cost arrives the next day at 14:00. For the rise on March 30, use the start time and the pace the log gives. When could the first alert have gone off, at the earliest? How many calls and how many credits had it used by then, counting only that task?
6. **What costs almost nothing.** The loans spreadsheet takes up 0.2 GB. How much does it cost to download it once? How many times would it have to be downloaded in one day for the alert to go off, if everything else costs the usual? Where would you look for that read?

**To pick up again:** your six answers.

## 7. A cap that cuts off (25 min)

`agente.py` has the function `atender` (serve). It asks the model again and again until the model says «listo» (ready).

1. Run the four tasks as they come, and look at the last one:

   ```sh
   python3 tareas.py
   ```

2. Choose `TOPE` (cap), how many calls a task can make. Two facts: in March, normal tasks used between 2 and 14 calls. And Celia asks that no task cost more than 1 credit. Write your number and why that one.
3. Add the control in `atender`. With `TOPE` calls made, it returns `"cortada"` (cut off) and the number, and **makes no more**. A task that finishes exactly on the last call allowed counts as `"lista"` (finished). Use the name `TOPE` and not the number.
4. Predict the four lines and run `tareas.py` again. Run the checker with `agente`.
5. Answer on paper:
   - To cut off `t-118`, does your cap need the alert of March 31 to arrive? In how many minutes does it cut off, at 240 calls an hour?
   - A good task needs more calls than your cap. What happens, and how does someone find out?
   - 500 different queries arrive in one day, and none goes past the cap. Which limit is missing?
   - Another person copied the model's key and uses it from their program. Does your cap stop them?
6. Run the checker without a second word. It has to end in «Todo bien.» (all good).

**To pick up again:** `agente.py`, your reason and the answers.

## 8. The toy library (20 min)

On paper and **with no help**. Fictional case.

A toy library, a place that lends games, looks at these ten days of costs. Everything is in a single region, and it doesn't use tags. Each day counts what was used that day:

| Day | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `maquinas` | 10 | 11 | 10 | 10 | 9 | 10 | 10 | 10 | 10 | 10 |
| `correo` (email) | 4 | 5 | 4 | 4 | 3 | 4 | 4 | 4 | 13 | 14 |
| `base-datos` | 20 | 20 | 21 | 20 | 20 | 20 | 19 | 20 | 11 | 10 |
| **Total** | 34 | 36 | 35 | 34 | 32 | 34 | 33 | 34 | 34 | 34 |

Sending 100 messages costs 1 credit. The change log is written by hand by Irupé, who coordinates. It has two lines:

> - **Day 8.** Tomorrow I'm moving the database to a size that costs half.
> - **Day 9.** I sent the winter newsletter to the 900 families. It goes out only once.

Someone writes: “The total didn't move, and the email thing is the newsletter. There is nothing to look at”.

With the class's rule, the median of the previous seven days and a margin of 6, hand in, in less than a page:

- which days it alerts by total and which days by service, with the sum;
- for day 9 and for day 10, separately: closed or open, with the three conditions;
- for whatever stays open, two explanations and the data that separates them;
- which part of the statement holds up and which doesn't;
- what can't be known with these data.

**To pick up again:** save your answer before opening the solution.

> **Sources:** the readings in part 2 are by the [FinOps Foundation](https://www.finops.org/framework/capabilities/anomaly-management/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); by [Google Cloud](https://docs.cloud.google.com/billing/docs/how-to/budgets), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and by [MITRE ATT&CK](https://attack.mitre.org/techniques/T1496/), link only. The lab and the cases are our own and invented.
