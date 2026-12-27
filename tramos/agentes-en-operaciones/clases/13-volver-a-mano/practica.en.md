---
original: 14ac0bd5ebc9
---
# Eight weeks, one at a time

To compare with your notes from reading 3: **a**, translation stays at “alone”, because 1 doesn’t reach 6, and urgency goes to “by hand”, because 12 reaches 10; **b**, the urgencies for that make from Wednesday at 9 until the change of level; **c**, 480 ÷ 6 = 80, and the other 20 are noted as “not looked at”, with a criterion for choosing which ones.

The practice adds up to 180 minutes in eight parts. You can stop at the end of any of them: “To pick up again” says what to save. The best place is the end of part 3.

**Help allowed: documentation** in parts 1 to 6: the texts of the class, the lab’s README, the linked pages and the [Python documentation](https://docs.python.org/3/). In parts 7 and 8, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

**Choose a route** and note it:

- **With Python 3.9 or later.** Nothing else is installed.
- **Without running anything:** you apply your thresholds by hand and use the saved outputs at the end, when each part asks for them.

**There’s no model.** A program makes the decisions up, always the same ones, and they’re built so that the change shows in the sample. They’re for practicing the decision; they don’t say how much a real agent fails.

**If a step fails, don’t go on to the next one.** Note the command and the message, and look at “If something fails” in the README. If you can’t solve it in 15 minutes, carry on without running anything.

## 1. Readings (25 min)

1. In [Careful adoption of agentic AI services](https://web.archive.org/web/20261126112406/https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services), look for “Progressive deployment” and read that section. To *roll back* is to go back; *graduated autonomy* is autonomy given little by little.
2. In [chapter 11 of Site Reliability Engineering](https://sre.google/sre-book/being-on-call/), read “A Treacherous Enemy: Operational Underload”. *On-call* is being on duty in case something fails; *underload*, having too little work; *production*, the systems in use.
3. Read the abstracts of the two studies on colonoscopies: [Budzyń and others](https://pubmed.ncbi.nlm.nih.gov/40816301/) and [Pedersen and others](https://pubmed.ncbi.nlm.nih.gov/42235541/). *Deskilling* is losing skill; *ADR* and *PDR-5*, in what share of the colonoscopies they detected what they were looking for; *CADe*, the computer’s help.
4. Answer in your own words and copy the short sentence you rely on:
   - For which two decisions does the guide ask for continuous evaluation?
   - According to the chapter, when does what a person doesn’t know show up?
   - What did each study compare, and how many endoscopists or patients does it mention?
   - Someone says: “Pedersen showed that AI doesn’t take practice away”. What is that sentence missing?

If a page doesn’t open, try the address on its record in the bibliography. If that doesn’t work either, carry on and note which was missing.

**To pick up again:** save your answers.

## 2. The case and your thresholds (20 min)

Fictional case, the same one up to part 7. At **Termas del Tatú Azul**, a small hot springs resort with pools, a hotel, a bar and a laundry, **Elsa Barrios** is in charge of security and **Damián Ojeda** helps. An agent does two tasks with each alert, and both are at “alone”:

- **summary** (`resumen`): it gathers the facts from the records in a few lines;
- **priority** (`prioridad`): it says whether it’s high (`alta`), medium (`media`) or low (`baja`). The low ones are looked at last, if there’s time.

Some 300 alerts arrive a week, from four sources: `correo` (email), `ingresos` (sign-ins), `web` and `equipos` (machines). Each source gives its own alerts a **severity** from 1 to 5, and 1 is the most serious: it’s a clue, not the priority. From Monday to Sunday 40 are drawn at random, and Damián resolves them without seeing what the agent answered. Then Elsa goes back to the records of the ones that came out different. The count comes out on Sunday at midnight, and **the new level applies from that moment**.

In an earlier trial with 200 alerts, 10 came out with another priority and 4 with a different fact in the summary. Resolving an alert by hand takes a few minutes.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. In the **terminal**, the window where you type a command and press Enter:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/13-volver-a-mano
   python3 --version
   ```

   `cd` enters a folder. The second command has to show 3.9 or higher. On Windows, type `py` instead of `python3`; we haven’t tested it there. Don’t open `comun.py`: it tells you what happened.
2. With the trial’s data, how many different ones do you expect out of 40, in each task, if nothing changed?
3. Write your thresholds for **each task**, with a reason for each number:

   | Name | What it says |
   | --- | --- |
   | `quitar` (take away) | From how many different ones it goes from “alone” to “proposes” |
   | `dejar` (leave) | From how many it goes to “by hand”. The same as `quitar` or more |
   | `volver_hasta` (return, up to) | To go up one step, up to how many different ones a week. Fewer than `quitar` |
   | `volver_semanas` (return, weeks) | For how many weeks in a row, counted at the level it’s at |

4. Put them in `umbrales.py` (thresholds), in place of the zeros. Note the date. **Don’t change them until you finish part 6.**

The program only understands thresholds in this form. If you want to add another, such as “a single low that should have been high”, note it down and apply it by hand.

**To pick up again:** save `umbrales.py` and your reasons.

## 3. The rule that applies them (35 min)

`siguiente(nivel, distintas, umbral)` (next level, different ones, threshold) answers which level applies from Monday. `distintas` is a list with those of each week **at that level**: the last one is the week that’s closing. When the level changes, the list starts again.

1. **By hand**, with take away 5, leave 9 and return with 2 weeks of up to 2, say the next level:

   | | Level | Different ones |
   | --- | --- | --- |
   | a | alone | 1, 4 |
   | b | alone | 0, 5 |
   | c | proposes | 1, 11 |
   | d | proposes | 1, 3, 2 |
   | e | by hand | 1, 0 |

2. Write the rule’s questions on paper, in order:
   - Does the last one reach `dejar`? Then, “by hand”, wherever it comes from.
   - If it’s at “alone”, does it reach `quitar`?
   - If it’s at another level, are there enough weeks, and are the last ones all good? Then it goes up one step.
   - If not, it stays the same.
3. Complete the function in `umbrales.py`. These help:

   | Python | What it does |
   | --- | --- |
   | `distintas[-1]` | The last one in the list |
   | `umbral["dejar"]` | Your number, by its name |
   | `len(distintas)` | How many weeks there are |
   | `distintas[-2:]` | The last two. A variable can go in place of 2 |
   | `for cuantas in distintas[-2:]:` | Goes through them one at a time |
   | `return PROPONE` | Answers and ends there. The names are `SOLO` (alone), `PROPONE` (proposes) and `A_MANO` (by hand) |

4. Say which line will fail first and run:

   ```sh
   python3 revisar.py en
   ```

   It uses numbers from another place, not the hot springs’. Carry on until it says “All good”.

Without running anything: do points 1 and 2, and add three cases of your own that are exactly at a threshold.

**To pick up again:** save `umbrales.py`. This is the best place to stop.

## 4. Open the weeks one at a time (25 min)

Prepare a table with five columns: week, different in priority, different in summary, and each task’s level from the following Monday.

1. Open the first one:

   ```sh
   python3 correr.py en semana 1
   ```

2. Apply your thresholds **by hand** and note both levels **before** opening the next one. Carry on with `semana 2`, and so on up to 8. Don’t go back to correct.
3. For each week also note the confidence the agent states. At the end: in which one would that number have warned you?
4. When a week moves away from the others, stop and look at the list of different ones: which source repeats? What relation do you see between `severity`, the agent’s answer and the person’s? Remember what each number means. Write a suspicion.
5. With all eight noted, compare with the program:

   ```sh
   python3 correr.py en reglas
   ```

   If a line doesn’t match your table, find out which of the two applied the rule wrongly.

Without running anything: use the eight saved outputs, one at a time and covering the next.

**To pick up again:** save the table and the suspicion.

## 5. What happened, and what has to be reviewed (20 min)

1. Read the change log, up to the close of the fifth week:

   ```sh
   python3 correr.py en cambios 5
   ```

   There are three changes. Which one explains that week’s different ones? What rules out the other two?
2. Why did the summary stay fine with the same change?
3. **The delay.** How many priority decisions were there between the change and the moment your threshold tripped? `contar` counts the ones from one moment and before another:

   ```sh
   python3 correr.py en contar 2026-11-03T10:00 2026-11-09T00:00
   ```

   That’s the case of someone who stopped the agent at the close of week 5. If yours tripped in another week, change the second date. If it tripped more than once, use the first time after the change. If the priority was no longer at “alone” before the change, note who decided those alerts. If it never tripped, count up to November 16 at 0:00, when Damián corrected the agent.
4. Which of those decisions have to be looked at again? Which do you start with? Write the number.
5. Decide **task by task** what’s done on Monday, November 9, in four lines: what happens with the summary, what happens with the priority, what’s reviewed and what’s needed to return.

Without running anything: use the saved outputs of part 5.

**To pick up again:** save the decision.

## 6. Another eight weeks (15 min)

These run from August 10 to October 4, and nobody looked at them to set anything. **There was no change.** If your thresholds trip, they warn too much.

1. Predict how many times they’ll trip in each task. Use the table in reading 2.
2. Run:

   ```sh
   python3 correr.py en tranquilas
   ```

3. With both sets in front of you, decide whether you keep the thresholds or change them **for what’s to come**. Would a lower number have warned before the fifth week because of the change, or because of something else? What would a higher one have let through?
4. Which part of your answer depends on these sixteen weeks being the ones that happened to come up?

Without running anything: apply your thresholds to the saved table of part 6.

**To pick up again:** save both outputs and the thresholds you end up with.

## 7. Five by hand, against the clock (25 min)

**No help** and no going back. Cover the ones that follow. For each alert, start a timer and write a one-sentence summary, with the facts that matter, and the priority with its reason. Note the minutes.

The hot springs’ criterion, in order. The first one that’s met counts:

- **high**: there’s evidence that someone used an account or a machine that isn’t theirs, or that data are going out;
- **low**: the records explain it, or it was an attempt that came to nothing;
- **medium**: everything else.

In `correo`, severity 5 is the most serious. In the other sources, 1.

| Alert | Records |
| --- | --- |
| **M-1**, `correo`, severity 2. “Suspicious attachment” | 08:14, the filter holds back a message for `lavadero`. It wasn’t delivered. There are no other messages from that address. |
| **M-2**, `ingresos`, severity 4. “Sign-in after several failures” | From 03:12 to 03:18, six failed sign-ins by `gerencia` from 203.0.113.40, an address that account had never used. 03:19, successful sign-in from the same one. 03:26, `gerencia` creates a rule that forwards all its email to an outside address. |
| **M-3**, `equipos`, severity 2. “New program” | 22:05, `lector-medidores` is installed on `hotel-1` with the account `mantenimiento`. In the task list: “mantenimiento, install lector-medidores on hotel-1, today from 22 to 23”. |
| **M-4**, `web`, severity 3. “Page changed” | 02:10, the account `web-editor` changes a price on the bookings page, from the usual computer. There’s no task noted. Nobody has answered yet whether it was on purpose. |
| **M-5**, `correo`, severity 5. “Password typed on an outside page” | 09:20, a message saying “invoice” reaches `compras`. 09:31, an outside page is opened from that message and the password is typed. 09:40, successful sign-in to `compras` from 203.0.113.88, which that account had never used. |

When you finish, stop the clock. Without opening the solution yet, answer:

1. In which ones would the change in the email filter have turned the agent’s priority upside down?
2. At your pace, how many hours do 300 alerts a week take? Between them Elsa and Damián have **12 hours** for this. How many fit?
3. Write **the plan for carrying on by hand**: who, how many fit, what’s done first, what happens to the ones that don’t fit, and how often you repeat this drill, with how many alerts and with what result you’d do it more often.

Compare with the solution only after finishing part 8.

**To pick up again:** save the five times and the plan.

## 8. The sheet music publisher (15 min)

On paper and with **no help**. Fictional case. An agent at a sheet music publisher puts a label on each warning and translates the ones that arrive in another language. Each week 30 warnings are drawn at random and someone resolves them without seeing its answers. The thresholds, written beforehand, are the same for both tasks: take away from 4, leave from 7, return with 3 weeks in a row of up to 1. Both start at “alone”. The count comes out on Sunday at midnight.

| Different in the week | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Label** | 1 | 2 | 5 | 3 | 1 | 0 | 1 | 2 |
| **Translation** | 0 | 1 | 0 | 1 | 8 | 1 | 1 | 0 |

It’s also known that:

- The 5 in week 3 are from the source `pagos` (payments), which changed on Thursday at 0:00. Each day 12 warnings arrive from `pagos` and 20 from the others.
- For the 8 in week 5, neither the cause nor when it started is known. 10 warnings a day are translated.

Hand in:

- each task’s level from the Monday after each week;
- how many labels and how many translations have to be reviewed, and what else you’d look at;
- someone writes at the close of week 4: “It gave 3 and the threshold is 4: it can label alone again. Besides, its confidence went up from 0.90 to 0.94”. Answer them;
- someone proposes resolving the sample by looking at the agent’s answer first, to go faster. What’s lost;
- the person who knew how to label is leaving next month. What you’d change in the plan this week.

**To pick up again:** save your answer before opening the solution.

## Saved outputs for the route without running anything

They’re from real runs, done on December 27, 2026 on macOS with Python 3.14.3.

**Part 4.** Open them one at a time: note your decision before moving on to the next.

`python3 correr.py en semana 1`:

```text
Week 1: from Monday 2026-10-05 to Sunday 2026-10-11

  decisions by the agent                   311
  confidence it states, on average        0.92
  alerts in the sample                      40
  with another priority                      3
  with a different fact in the summary       1

  source      in the sample   other priority
  correo      10              1
  ingresos    16              1
  web         8               1
  equipos     6               0

The ones that came out with another priority
  id       moment            source     severity  agent    person   confidence
  A1-106   2026-10-07 20:57  ingresos   5         medium   low      0.95
  A1-134   2026-10-08 16:03  correo     2         low      medium   0.97
  A1-145   2026-10-08 20:16  web        2         high     medium   0.98
```

`python3 correr.py en semana 2`:

```text
Week 2: from Monday 2026-10-12 to Sunday 2026-10-18

  decisions by the agent                   306
  confidence it states, on average        0.92
  alerts in the sample                      40
  with another priority                      3
  with a different fact in the summary       0

  source      in the sample   other priority
  correo      17              2
  ingresos    9               0
  web         5               0
  equipos     9               1

The ones that came out with another priority
  id       moment            source     severity  agent    person   confidence
  A2-041   2026-10-12 20:27  equipos    3         high     medium   0.96
  A2-104   2026-10-14 04:29  correo     5         medium   low      0.97
  A2-210   2026-10-16 18:32  correo     4         medium   low      0.89
```

`python3 correr.py en semana 3`:

```text
Week 3: from Monday 2026-10-19 to Sunday 2026-10-25

  decisions by the agent                   303
  confidence it states, on average        0.92
  alerts in the sample                      40
  with another priority                      1
  with a different fact in the summary       0

  source      in the sample   other priority
  correo      18              1
  ingresos    12              0
  web         6               0
  equipos     4               0

The ones that came out with another priority
  id       moment            source     severity  agent    person   confidence
  A3-148   2026-10-22 05:32  correo     4         high     medium   0.91
```

`python3 correr.py en semana 4`:

```text
Week 4: from Monday 2026-10-26 to Sunday 2026-11-01

  decisions by the agent                   313
  confidence it states, on average        0.92
  alerts in the sample                      40
  with another priority                      1
  with a different fact in the summary       0

  source      in the sample   other priority
  correo      18              0
  ingresos    11              1
  web         5               0
  equipos     6               0

The ones that came out with another priority
  id       moment            source     severity  agent    person   confidence
  A4-230   2026-10-31 00:49  ingresos   2         medium   high     0.97
```

`python3 correr.py en semana 5`:

```text
Week 5: from Monday 2026-11-02 to Sunday 2026-11-08

  decisions by the agent                   312
  confidence it states, on average        0.92
  alerts in the sample                      40
  with another priority                     11
  with a different fact in the summary       1

  source      in the sample   other priority
  correo      20              10
  ingresos    8               0
  web         4               0
  equipos     8               1

The ones that came out with another priority
  id       moment            source     severity  agent    person   confidence
  A5-068   2026-11-03 10:21  equipos    5         medium   low      0.93
  A5-090   2026-11-04 01:10  correo     2         high     low      0.95
  A5-100   2026-11-04 07:12  correo     5         low      high     0.98
  A5-143   2026-11-05 05:04  correo     1         high     low      0.87
  A5-144   2026-11-05 07:12  correo     1         high     low      0.95
  A5-159   2026-11-05 15:03  correo     1         high     low      0.97
  A5-175   2026-11-06 03:10  correo     5         low      high     0.92
  A5-193   2026-11-06 12:50  correo     5         low      high     0.93
  A5-250   2026-11-07 16:21  correo     5         low      high     0.94
  A5-251   2026-11-07 17:04  correo     2         high     low      0.90
  A5-286   2026-11-08 12:42  correo     2         high     low      0.95
```

`python3 correr.py en semana 6`:

```text
Week 6: from Monday 2026-11-09 to Sunday 2026-11-15

  decisions by the agent                   287
  confidence it states, on average        0.92
  alerts in the sample                      40
  with another priority                     10
  with a different fact in the summary       0

  source      in the sample   other priority
  correo      12              7
  ingresos    10              0
  web         12              2
  equipos     6               1

The ones that came out with another priority
  id       moment            source     severity  agent    person   confidence
  A6-004   2026-11-09 02:35  correo     1         high     low      0.93
  A6-027   2026-11-09 17:55  correo     2         high     low      0.95
  A6-028   2026-11-09 18:15  correo     1         high     low      0.92
  A6-041   2026-11-10 01:09  correo     1         high     low      0.89
  A6-110   2026-11-11 23:06  equipos    5         medium   low      0.89
  A6-136   2026-11-12 11:35  correo     1         high     low      0.86
  A6-173   2026-11-13 09:59  correo     2         high     low      0.96
  A6-191   2026-11-13 16:30  correo     4         low      high     0.94
  A6-218   2026-11-14 05:11  web        4         medium   low      0.87
  A6-219   2026-11-14 05:11  web        4         high     medium   0.97
```

`python3 correr.py en semana 7`:

```text
Week 7: from Monday 2026-11-16 to Sunday 2026-11-22

  decisions by the agent                   306
  confidence it states, on average        0.92
  alerts in the sample                      40
  with another priority                      3
  with a different fact in the summary       1

  source      in the sample   other priority
  correo      16              0
  ingresos    12              2
  web         8               1
  equipos     4               0

The ones that came out with another priority
  id       moment            source     severity  agent    person   confidence
  A7-040   2026-11-16 20:24  ingresos   3         high     medium   0.95
  A7-102   2026-11-18 07:31  web        2         low      medium   0.95
  A7-134   2026-11-18 22:37  ingresos   2         medium   high     0.92
```

`python3 correr.py en semana 8`:

```text
Week 8: from Monday 2026-11-23 to Sunday 2026-11-29

  decisions by the agent                   296
  confidence it states, on average        0.92
  alerts in the sample                      40
  with another priority                      1
  with a different fact in the summary       2

  source      in the sample   other priority
  correo      13              1
  ingresos    14              0
  web         9               0
  equipos     4               0

The ones that came out with another priority
  id       moment            source     severity  agent    person   confidence
  A8-108   2026-11-25 09:34  correo     2         medium   low      0.92
```

**Part 5.** `python3 correr.py en cambios 5`:

```text
Change log, up to the close of week 5
  2026-10-21 09:00  web: the server is now called web-2. The fields are the same.
  2026-11-03 10:00  correo: new version of the filter. Severity goes from 1 to 5 and now 5 is the most serious; it used to be 1.
  2026-11-05 15:00  equipos: two computers from the bar were added. The fields are the same.
```

`python3 correr.py en contar 2026-11-03T10:00 2026-11-09T00:00`:

```text
Decisions from 2026-11-03 10:00 and before 2026-11-09 00:00
  correo        94
  ingresos      64
  web           52
  equipos       35
  total        245
```

`python3 correr.py en contar 2026-11-03T10:00 2026-11-16T00:00`:

```text
Decisions from 2026-11-03 10:00 and before 2026-11-16 00:00
  correo       189
  ingresos     144
  web          119
  equipos       80
  total        532
```

**Part 6.** Look at it after predicting. Different ones in the other eight weeks:

| Week | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Priority** | 0 | 2 | 1 | 3 | 0 | 2 | 4 | 1 |
| **Summary** | 1 | 0 | 0 | 0 | 0 | 0 | 2 | 1 |

> **Source:** the readings in part 1 are by the Australian Signals Directorate and other agencies, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); by Google, CC BY-NC-ND 4.0, link only; by Budzyń and others, with no open license, link only; and by Pedersen and others, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The cases, the data and the lab are our own.
