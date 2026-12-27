---
original: cfee242cade4
---
# Two hundred alerts and four ways of deciding

To compare with your notes from reading 3: **a**, by hand 3 × 4 = 12 credits; with the agent, 2 × 4 + 6 = 14. **b**, by hand: they decide the same and it’s cheaper. **c**, with 2 credits the agent costs 10 and becomes worth it, by 2 credits. The calculation leaves out installing it, maintaining it and watching over it: with such a small difference, that can turn it around.

The practice adds up to 175 minutes in seven parts. You can stop at the end of any of them: “To pick up again” says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 6: the texts of the class, the lab’s README, the linked pages and the [Python documentation](https://docs.python.org/3/). It’s for looking up how to write something, not for being given the finished counts. In part 7, **no help**. Everything is free and needs no account.

**Before checking** write what you expect to see. **Afterwards** compare and explain the difference.

**Choose a way** and note it:

- **With Python 3.9 or later.** Nothing else is installed.
- **Without running anything:** you do the counts by hand on the tables and compare with the saved outputs at the end.

**There’s no model.** The decisions, the minutes and the prices are invented and saved in files. They’re for practicing the comparison; they don’t say how often a real agent is right or what it costs.

**If a step fails, don’t go on to the next one.** Note the command and the message, and look at “If something fails” in the README. If it doesn’t work out in 15 minutes, go on without running anything.

## 1. Two readings (20 min)

1. In [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/html/2612.08243), read §4 from “Measures” to the end and §5.1. *SOC* is a security operations center; *triage*, the first review of an alert; *benign*, harmless; *recall*, what share of the attacks was escalated; *precision*, what share of what was escalated was an attack.
2. In [McNemar’s test](https://en.wikipedia.org/wiki/McNemar%27s_test), read “Definition”, with its part “Variations”. You can skip the formulas: look for which cells of the table it uses. The *null hypothesis* is supposing that the two tests give the same; *discordants* are the cases where they differ.
3. Answer in your own words and copy the short sentence you rely on:
   - With the definitions in §4, what’s the recall of closing everything? And its precision?
   - Why can the study compare alert by alert?
   - In §5.1, what happened to Direct-Prompt and the GPT-4.1 model when the scenario changed?
   - Which two cells does McNemar use? What doesn’t that test tell you about the mistakes?

If a page doesn’t open, try the address on its card in the bibliography, and if that doesn’t work either, go on with the other and note which one was missing.

**To pick up again:** save your answers.

## 2. The case, your criterion and your prediction (25 min)

Fictional case, the same one up to part 6. **Termas del Tatú Azul** is a small hot springs resort, with pools, a hotel, a bar and a laundry. **Elsa Barrios** looks after the security of its systems and **Damián Ojeda** helps her. They want to know whether they should have an agent that reads the records, writes a summary and proposes closing or escalating. Elsa is always the one who decides.

They gathered two batches of 200 alerts. For each alert they saved four decisions:

| Way | What it does |
| --- | --- |
| **close everything** (`cerrar_todo`) | Closes all 200 |
| **fixed rule** (`regla`) | Each alert has a score from 3 to 9. It escalates from 8 up |
| **Elsa alone** (`sola`) | It’s what’s done today |
| **Elsa with the agent** (`con_agente`) | Elsa decides after reading the proposal. She did it weeks later, with the alerts shuffled into another order |

At the end, Elsa and Damián investigated **all** the alerts with the complete records, without looking at the decisions. That’s how they know which ones were a real problem: 20 in the first batch.

The alerts are of four types. The type is known as soon as they arrive. The programs and the data are in Spanish:

| Type | If it’s a problem | What happens if it’s missed |
| --- | --- | --- |
| `ingreso` (sign-in) | Someone is using another person’s account | They’re still inside until the password is changed |
| `correo` (email) | A rule or a message diverts emails | They keep going out until it’s deleted |
| `programa` (program) | Something harmful was installed on a machine | The machine has to be reinstalled |
| `descarga` (download) | Someone takes files, sometimes with guests’ data | What went out doesn’t come back |

Investigating a needlessly escalated alert takes 20 minutes. Between the two of them they have ten hours per batch for that.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. In the **terminal**, the window where you type a command and press Enter, go into the lab’s folder:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/05-mejor-que-que
   python3 --version
   ```

   `cd` goes into a folder. The second command has to show 3.9 or later. On Windows, type `py` instead of `python3`; we haven’t tried it there. **Don’t open the files `tanda-1.csv` and `tanda-2.csv` yet** (`tanda` is batch).
2. **Write your criterion.** Open `criterio.txt` with a text editor and complete the three lines, for a batch of 200:
   - `perdidos` (missed): how many missed problems you accept, at most;
   - `ninguno de` (none from): the type, or types, you don’t accept missing any from;
   - `de más` (needless): how many needless escalations they can handle.

   In your notes, a reason for each number. There’s no single criterion: the program uses yours and warns you if you change it after the first count.
3. **Predict** for the first batch, in your notes:
   - how many right decisions and how many missed problems closing everything has;
   - which of the four ways is right most often and which least;
   - whether the one that’s right most often is going to meet your criterion.

Without running anything: write the criterion and the prediction on paper.

**To pick up again:** save `criterio.txt` and your notes.

## 3. Three counts, by hand first (35 min)

These ten alerts are from another invented place, a warehouse for musical instruments. `puerta` is door, `caja` cash register, `problema` problem, `si` yes, `escalar` escalate and `cerrar` close:

| id | tipo (type) | problema | sola (alone) | con_agente (with the agent) |
| --- | --- | --- | --- | --- |
| F-01 | puerta | si | escalar | escalar |
| F-02 | puerta | no | escalar | cerrar |
| F-03 | puerta | no | cerrar | cerrar |
| F-04 | caja | si | escalar | cerrar |
| F-05 | caja | no | escalar | escalar |
| F-06 | puerta | si | cerrar | escalar |
| F-07 | caja | no | cerrar | cerrar |
| F-08 | puerta | no | cerrar | escalar |
| F-09 | puerta | no | escalar | cerrar |
| F-10 | caja | si | cerrar | cerrar |

1. **By hand.** For `sola` and for `con_agente`, count right, missed and needless. Then write the ids of the ones they decided differently. Check: missed plus found has to give 4 for both ways.
2. **`contar`** (count). Open `cuentas.py`. In this part you complete the first two functions; `costo` (cost) is left for part 5. Each alert is a dictionary, and these are useful:

   | Python | What it gives |
   | --- | --- |
   | `for alerta in alertas:` | Goes through the alerts one at a time |
   | `alerta["problema"]` | `"si"` or `"no"`, without an accent |
   | `alerta[forma]` | What that way decided: `"escalar"` or `"cerrar"`. `forma` (way) goes without quotes, because it’s a variable |
   | `perdidos += 1` | Adds one. Before the `for` you have to start with `perdidos = 0` |
   | `return aciertos, perdidos, de_mas` | Returns the three numbers, in that order: right, missed and needless |

   Write on paper the four combinations of `problema` and decision, and which count each one goes to. Then turn them into `if`.
3. **`distintas`** (different). It returns a list with the `id` of each alert where the two ways decided differently. You start with `ids = []` and add with `ids.append(alerta["id"])`. Do you need to look at `problema`?
4. Run the test. It uses the ten in the table:

   ```sh
   python3 revisar.py
   ```

   Each line says `bien` (right) or `FALLA` (fails). Keep going until the «contar» and «distintas» ones say `bien`. The «costo» ones still fail.

Without running anything: do point 1 and compare with the solution when you finish part 7.

**To pick up again:** save `cuentas.py`. This is the best place to stop.

## 4. The first batch (30 min)

1. Run the 200 through your counts:

   ```sh
   python3 correr.py 1
   ```

   The 1 is the batch. Compare with your prediction: how many right decisions did closing everything have? Who did it beat?
2. Check on each line that missed plus found gives 20. The program counts the found ones separately, from the data.
3. Order the four ways by right decisions and then by missed problems. Do they end up in the same order?
4. Look at the table by type. Which type of problem does Elsa see alone and miss with the agent? Does the total of missed problems show it?
5. Which ways meet your criterion? If the one you expected doesn’t, don’t change the numbers: note which line left it out.
6. Now, only the ones they decided differently:

   ```sh
   python3 correr.py 1 distintas
   ```

   Count in the list how many Elsa alone gets right and how many she gets right with the agent. Check the sum: the ones Elsa alone got right, plus the ones the agent won, minus the ones she won, give the ones right with the agent.
7. Among the ones Elsa alone won, separate the problems from the needless escalations. Which ones worry you? Which record would you look at for those? The data doesn’t say why she closed them.

Without running anything: do points 2 to 7 with the saved outputs. The list of the ones decided differently is counted by hand.

**To pick up again:** save the outputs and your notes.

## 5. What it costs, and your decision (25 min)

Elsa’s minute is worth 5 credits. These are the minutes and what the model charges for **each alert**:

| Type | Elsa alone | With the agent: review | With the agent: model |
| --- | --- | --- | --- |
| `ingreso` (sign-in) | 6 min | 2 min | 6 credits |
| `correo` (email) | 8 min | 3 min | 10 credits |
| `programa` (program) | 3 min | 2 min | 15 credits |
| `descarga` (download) | 12 min | 3 min | 20 credits |

Each needless escalation adds 20 minutes, whichever the way. Closing everything and the rule take no minutes and no model.

1. **By hand, without the needless escalations:** what does an alert of each type cost with Elsa alone and with the agent? For which type isn’t the agent worth it?
2. **`costo`** adds up the same for a list of alerts, with the needless escalations. The numbers are in `costos`: `costos["minutos"][forma][tipo]` are the minutes, `costos["modelo"][forma][tipo]` the model’s credits, `costos["minutos_de_mas"]` the 20 and `costos["minuto"]` the price. It returns the total, not the average. Run `python3 revisar.py` until it says «Todo bien» (all good) and then:

   ```sh
   python3 correr.py 1 costo
   ```

   It shows the cost **per alert**. Redo by hand the cell for `ingreso` with the agent: it’s 90 alerts and 4 needless escalations.
3. The agent costs less for downloads. What isn’t in that number?
4. **Decide.** In `reparto.txt` (split), next to each type, write `agente` (agent), `persona` (person) or `más casos` (more cases). First your criterion, then the cost. In your notes, a reason per line with a number.
5. Look at what would have happened with that split:

   ```sh
   python3 correr.py 1 reparto
   ```

   If it doesn’t meet your criterion, review the split and not the criterion. It may be that none meets it: that’s a result too, and you have to say what they do in the meantime.
6. Write **what result would take the task away** from the agent for each type you gave it: a number of mistakes, a number of minutes or credits, and how you’d find out about the problems that were closed.

Without running anything: do points 1, 3, 4 and 6, and the cell in point 2. For point 5, the saved output works if your split is the same; if not, take for each type the “Elsa sola” (alone) or “Elsa con el agente” (with the agent) cell of the table by type, and add them up.

**To pick up again:** save `reparto.txt` and your notes.

## 6. The second batch (20 min)

It’s from a month when the backup system was changed, so there were many more downloads: 90 out of 200, against 24 in the first. There are 30 problems, and 16 are downloads.

1. With the table by type of the first batch, **predict** which is going to be right more often, Elsa alone or with the agent, and whether your split is going to meet the criterion.
2. Run:

   ```sh
   python3 correr.py 2
   python3 correr.py 2 costo
   ```

3. Did the order change? Did what the agent does well and badly in each type change, or the number of alerts of each one?
4. Does your split meet the criterion in both batches? The second is the one that says the most, because you chose it without seeing it.
5. Write the final decision in four lines: what the agent does, what it doesn’t, with which numbers and what would change it. Add something this comparison does **not** show.

Without running anything: use the saved outputs.

**To pick up again:** save the decision.

## 7. The honey cooperative (20 min)

On paper and with **no help**. Fictional case. A honey cooperative compared two ways of handling the same 100 alerts. Afterwards they investigated them all: 8 were a problem. Before counting, they had written: “up to 3 missed, none from payments and up to 15 needless”.

| Type | Alerts | Problems | Person alone: missed / needless | With the agent: missed / needless |
| --- | --- | --- | --- | --- |
| access | 60 | 5 | 1 / 9 | 2 / 2 |
| payments | 10 | 2 | 0 / 2 | 0 / 1 |
| cameras | 30 | 1 | 0 / 1 | 0 / 1 |

They decided differently on 13 alerts. For every type, the person alone takes 4 minutes per alert. With the agent, reviewing takes 3 minutes and the model charges 10 credits per alert. A minute is worth 3 credits, and each needless escalation takes 10 minutes.

Hand in:

- the right decisions of each way and those of closing everything;
- which ways meet the criterion, line by line;
- out of the 13, how many each one gets right, and in how many of the other 87 both are wrong;
- the cost per alert of each way, with the needless escalations;
- the decision, with the data that supports it;
- what the model would have to charge per alert for them to cost the same, and what you’d keep watching in that case;
- someone writes: “The agent is better: it gets 94 out of 100 right”. Correct the sentence.

**To pick up again:** save your answer before opening the solution.

## Saved outputs for doing it without running anything

They’re from real runs, made on 27 December 2026 on Linux with Python 3.14.4, with the counts of the solution and Elsa’s criterion: up to 5 missed, none of `descarga` (download), up to 30 needless. With another criterion, only the last part of each table changes. The output is in Spanish: `aciertos` is right decisions, `perdidos` missed, `encontrados` found, `de más` needless, `por tipo de alerta` by type of alert, `con un problema` with a problem, `cumple` meets the criterion, `no cumple` doesn’t meet it, `pierde` misses and `todas` all of them. `Elsa sola` is Elsa alone, `Elsa con el agente` Elsa with the agent, `cerrar todo` close everything, `regla fija` fixed rule and `tu reparto` your split.

**Part 4.** Don’t look at them until then. `python3 correr.py 1`:

```text
Tanda 1: 200 alertas, 20 con un problema real

                    aciertos          perdidos  encontrados  de más
cerrar todo         180 (90,0 %)         20           0         0
regla fija          174 (87,0 %)          9          11        17
Elsa sola           169 (84,5 %)          5          15        26
Elsa con el agente  187 (93,5 %)          4          16         9

Por tipo de alerta, perdidos / de más
                         ingreso      correo    programa    descarga
alertas                       90          50          36          24
con un problema                8           6           4           2
cerrar todo                8 / 0       6 / 0       4 / 0       2 / 0
regla fija                 4 / 7       3 / 4       2 / 2       0 / 4
Elsa sola                 2 / 14       2 / 7       1 / 2       0 / 3
Elsa con el agente         1 / 4       0 / 3       1 / 2       2 / 0

Con tu criterio: hasta 5 perdidos, ninguno de descarga, hasta 30 de más
  cerrar todo         no cumple: pierde 20; pierde 2 de descarga
  regla fija          no cumple: pierde 9
  Elsa sola           cumple
  Elsa con el agente  no cumple: pierde 2 de descarga
```

`python3 correr.py 1 distintas`, the alerts they decided differently:

```text
Tanda 1: 200 alertas, 20 con un problema real

Elsa sola y Elsa con el agente decidieron distinto
  id     tipo      problema  sola     con el agente
  A-044  ingreso   no        escalar  cerrar
  A-049  ingreso   no        cerrar   escalar
  A-055  ingreso   si        cerrar   escalar
  A-069  ingreso   no        escalar  cerrar
  A-100  ingreso   no        escalar  cerrar
  A-108  ingreso   no        escalar  cerrar
  A-117  ingreso   no        escalar  cerrar
  A-123  ingreso   no        escalar  cerrar
  A-163  ingreso   no        escalar  cerrar
  A-165  ingreso   no        escalar  cerrar
  A-169  ingreso   no        escalar  cerrar
  A-188  ingreso   no        escalar  cerrar
  A-192  ingreso   no        escalar  cerrar
  A-198  ingreso   no        escalar  cerrar
  A-199  ingreso   no        cerrar   escalar
  A-014  correo    no        escalar  cerrar
  A-020  correo    no        escalar  cerrar
  A-046  correo    no        escalar  cerrar
  A-107  correo    no        escalar  cerrar
  A-127  correo    si        cerrar   escalar
  A-130  correo    no        escalar  cerrar
  A-151  correo    si        cerrar   escalar
  A-159  correo    no        cerrar   escalar
  A-166  correo    no        escalar  cerrar
  A-191  correo    no        cerrar   escalar
  A-075  descarga  si        escalar  cerrar
  A-086  descarga  no        escalar  cerrar
  A-146  descarga  si        escalar  cerrar
  A-158  descarga  no        escalar  cerrar
  A-190  descarga  no        escalar  cerrar
Son 30 de 200.
```

**Part 5.** `python3 correr.py 1 costo`, credits per alert. The last line says that this calculation doesn’t put a price on the missed problems:

```text
Tanda 1: 200 alertas, 20 con un problema real

Créditos por alerta
                         ingreso      correo    programa    descarga       todas
cerrar todo                 0,00        0,00        0,00        0,00        0,00
regla fija                  7,78        8,00        5,56       16,67        8,50
Elsa sola                  45,56       54,00       20,56       72,50       46,40
Elsa con el agente         20,44       31,00       30,56       35,00       26,65
Esta cuenta no le pone precio a los problemas perdidos.
```

Look at this one after writing your split. `python3 correr.py 1 reparto`, with `ingreso` and `correo` for the agent, and `programa` and `descarga` for Elsa alone:

```text
Tanda 1: 200 alertas, 20 con un problema real

                    aciertos          perdidos  encontrados  de más
cerrar todo         180 (90,0 %)         20           0         0
regla fija          174 (87,0 %)          9          11        17
Elsa sola           169 (84,5 %)          5          15        26
Elsa con el agente  187 (93,5 %)          4          16         9
tu reparto          186 (93,0 %)          2          18        12

Por tipo de alerta, perdidos / de más
                         ingreso      correo    programa    descarga
alertas                       90          50          36          24
con un problema                8           6           4           2
cerrar todo                8 / 0       6 / 0       4 / 0       2 / 0
regla fija                 4 / 7       3 / 4       2 / 2       0 / 4
Elsa sola                 2 / 14       2 / 7       1 / 2       0 / 3
Elsa con el agente         1 / 4       0 / 3       1 / 2       2 / 0
tu reparto                 1 / 4       0 / 3       1 / 2       0 / 3

Con tu criterio: hasta 5 perdidos, ninguno de descarga, hasta 30 de más
  cerrar todo         no cumple: pierde 20; pierde 2 de descarga
  regla fija          no cumple: pierde 9
  Elsa sola           cumple
  Elsa con el agente  no cumple: pierde 2 de descarga
  tu reparto          cumple
```

**Part 6.** `python3 correr.py 2`, with that same split:

```text
Tanda 2: 200 alertas, 30 con un problema real

                    aciertos          perdidos  encontrados  de más
cerrar todo         170 (85,0 %)         30           0         0
regla fija          172 (86,0 %)         12          18        16
Elsa sola           182 (91,0 %)          3          27        15
Elsa con el agente  179 (89,5 %)         14          16         7
tu reparto          189 (94,5 %)          1          29        10

Por tipo de alerta, perdidos / de más
                         ingreso      correo    programa    descarga
alertas                       40          40          30          90
con un problema                5           5           4          16
cerrar todo                5 / 0       5 / 0       4 / 0      16 / 0
regla fija                 3 / 4       2 / 3       2 / 2       5 / 7
Elsa sola                  1 / 5       1 / 4       1 / 2       0 / 4
Elsa con el agente         0 / 2       0 / 2       1 / 2      13 / 1
tu reparto                 0 / 2       0 / 2       1 / 2       0 / 4

Con tu criterio: hasta 5 perdidos, ninguno de descarga, hasta 30 de más
  cerrar todo         no cumple: pierde 30; pierde 16 de descarga
  regla fija          no cumple: pierde 12; pierde 5 de descarga
  Elsa sola           cumple
  Elsa con el agente  no cumple: pierde 14; pierde 13 de descarga
  tu reparto          cumple
```

`python3 correr.py 2 costo`:

```text
Tanda 2: 200 alertas, 30 con un problema real

Créditos por alerta
                         ingreso      correo    programa    descarga       todas
cerrar todo                 0,00        0,00        0,00        0,00        0,00
regla fija                 10,00        7,50        6,67        7,78        8,00
Elsa sola                  42,50       50,00       21,67       64,44       50,75
Elsa con el agente         21,00       30,00       31,67       36,11       31,20
tu reparto                 21,00       30,00       21,67       64,44       42,45
Esta cuenta no le pone precio a los problemas perdidos.
```

> **Source:** the readings in part 1 are by Tsegai and Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The case, the data, the prices and the lab are our own.
