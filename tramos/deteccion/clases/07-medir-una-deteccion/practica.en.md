---
original: ff8bb6134e39
---
# One rule, forty alerts and thirty planted cases

The practice adds up to 190 minutes in seven parts. You can stop at the end of any of them: the note “To pick up later” says what to keep. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 6: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for getting the result. In part 7, **no help**. Everything is free and needs no account.

**Before checking** write what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**Choose a route** and note it down:

- **With Linux or macOS:** you need Bash and Python 3.9 or later, which already comes with SQLite. Nothing else gets installed. On Windows, a virtual machine with Linux will do, or WSL, the Linux that installs inside Windows.
- **Without that:** you do the sums on paper and use the [saved output](https://github.com/pathsto/ciberseguridad/tree/main/tramos/deteccion/labs/07-medir-una-deteccion/guardado) from round 16, which you can read in the browser. Next to each result write “read”, not “run”.

All the data is invented. The programs read the lab’s files: none of them looks at your network, and nothing uses the network once you’ve downloaded it. Their files and output are in Spanish; `README.en.md`, in the lab folder, translates them.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## 1. The two definitions (25 min)

1. Read “Alerting Considerations”, in [chapter 5 of The Site Reliability Workbook](https://sre.google/workbook/alerting-on-slos/). It’s four short definitions; the first two, *Precision* and *Recall*, are enough. From each, copy the part that says **which number you divide by**.
2. Read the introduction to [Precision and recall](https://en.wikipedia.org/w/index.php?title=Precision_and_recall&oldid=1388539455), on Wikipedia. It talks about retrieving documents. Do the translation: what is an alert?, what is a problem?
3. The [Spanish edition](https://es.wikipedia.org/w/index.php?title=Precisi%C3%B3n_y_exhaustividad&oldid=165808233) gives an example: a search engine returns 30 pages, 20 are relevant and it leaves 40 relevant ones out. Work out the precision and the sensitivity. The page gives them, if you want to compare afterwards.
4. That same page says, in our translation, that if recall is 1 “there will be neither noise nor informational silence”. Noise is what was retrieved without being relevant; silence, what was relevant and wasn’t retrieved. **One of the two halves is false.** Find which with a very simple detection rule that has a sensitivity of 1.

**To pick up later:** keep the two sentences you copied, the sums and your counterexample.

## 2. From the test to an ordinary day (30 min)

**Fictional case.** A chain of plant nurseries tested a rule with 100 events with a problem and 100 normal ones. It raised an alert on 90 of the first and on 2 of the others: 90 of its 92 alerts are true. Now it’s going to watch a day with **20,000 events and 4 problems**.

1. **Predict** two numbers: how many alerts it will raise that day and how many in every 100 will be true.
2. Do the sum on paper, in this order: problems with an alert, normal events, normal ones with an alert, total and precision.
3. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**. If you downloaded the ZIP, the first folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/07-medir-una-deteccion
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar.sh` (prepare) creates `trabajo/` (work), where you’ll write.
4. Open `trabajo/cuenta.py` with a text editor and complete the three marked lines: `utiles` (alerts for a problem), `inutiles` (alerts for something normal) and `perdidos` (problems with no alert). `avisa_problema` is the sensitivity, from 0 to 1, and `avisa_normal`, the share of normal events that raise an alert. Run the program:

   ```sh
   python3 trabajo/cuenta.py
   ```

   The first row is the test: if it doesn’t give 92 alerts and 90 useful ones, review your lines before going on.
5. Fill in part 2 of `trabajo/respuestas.txt` (answers) and check:

   ```sh
   bash check.sh dia
   ```

6. Write a sentence for whoever decides whether to use the rule, without saying “98%” unless you make clear where it comes from. What would you have to find out about the nurseries for the sum to hold?

**To pick up later:** keep your prediction, the sum and the sentence.

## 3. The criterion, before the draw (30 min)

**Fictional case.** The Biblioteca Rodante Amancay, a mobile library, carries books in a truck. Irene Paz, Tomás Luna and Rocío Vera work there, with the accounts `irene`, `tomas` and `rocio`. There’s also a shared account, `mostrador` (front desk); the backup service, `copias`; and an AI agent, `asistente-catalogo`, which corrects records when someone asks it to.

A rule raises an alert when someone changes the database **with the library closed**. It doesn’t look during the day, because changing the database during the day is part of the work. In four weeks it raised 400 alerts.

1. Read `regla.sql` and run the rule:

   ```sh
   cat regla.sql
   python3 consultar.py regla.sql
   ```

   `actor` is the account that made the change and `en_nombre_de`, who asked the agent for it. `repite` is empty, except in a line that arrived twice: the copy doesn’t count. `hora_llegada` is when the record arrived, which can be quite a while after `hora`, when it happened. Write down how many rows it gives and, in your own words, which five things the rule asks for.
2. How many changes were there in total? Write the query that counts them, without the copies, and run it with `python3 consultar.py "SELECT ..."`. What share of the changes raised an alert?
3. The library writes down in `tareas` (tasks) the work planned for when it’s closed. This is its working rule:
   - A change is authorized if there is **one** task that names that account and that machine, covers that time and was written down **before** the change.
   - The start time (`desde`) is included and the end time (`hasta`) is not.
   - A task is good for the account it names. A person’s task doesn’t cover the agent, even if it works at their request.
   - With `mostrador` you don’t know who it was. For this question it’s enough for the task to name `mostrador`.

   An alert is **useful** if the change was not authorized.
4. Write your criterion in `trabajo/criterio.txt`: what makes an alert useful (`util`), what has to hold for it not to be (`no`), and what you do at the edge and when in doubt (`borde`).
5. **Try the criterion** on these five invented alerts, from the night of 10 to 11 November, in UTC. Decide `util` or `no` with what you wrote, not with what you remember:

   | | Time | Account | Machine |
   | --- | --- | --- | --- |
   | 1 | 11-11 01:00:00 | `tomas` | `puesto-2` |
   | 2 | 11-11 01:00:00 | `asistente-catalogo`, requested by `irene` | `catalogo` |
   | 3 | 11-11 02:40:15 | `rocio` | `puesto-1` |
   | 4 | 11-11 03:20:41 | `asistente-catalogo`, requested by `irene` | `catalogo` |
   | 5 | 11-11 08:30:07 | `mostrador` | `catalogo` |

   | Account | Machine | Start | End | Written down |
   | --- | --- | --- | --- | --- |
   | `tomas` | `puesto-2` | 11-10 23:00 | 11-11 01:00 | 11-10 15:02 |
   | `asistente-catalogo` | `catalogo` | 11-11 01:00 | 11-11 03:00 | 11-10 16:20 |
   | `rocio` | `puesto-1` | 11-11 02:00 | 11-11 04:00 | 11-11 13:05 |
   | `irene` | `catalogo` | 11-11 02:00 | 11-11 04:00 | 11-10 17:11 |
   | `mostrador` | `puesto-1` | 11-11 08:00 | 11-11 10:00 | 11-10 14:30 |
   | `mostrador` | `catalogo` | 11-11 08:00 | 11-11 09:00 | 11-10 18:47 |

   Write the decisions in `trabajo/respuestas.txt` and check:

   ```sh
   bash check.sh prueba
   ```

   If one doesn’t match, correct the criterion first and then the answer.

Without Linux or macOS: read [regla.sql](https://github.com/pathsto/ciberseguridad/blob/main/tramos/deteccion/labs/07-medir-una-deteccion/regla.sql) in the browser and use 400 alerts and 5,600 changes.

**To pick up later:** keep `criterio.txt` and `respuestas.txt`. This is a good place to stop.

## 4. Forty alerts (45 min)

1. **Predict** how many of the 40 will be useful, and write it in `prediccion_muestra`.
2. Do the draw. The program won’t let you if the criterion is missing, and it only draws once:

   ```sh
   python3 muestra.py sortear
   ```

   It saves the number of the draw in `trabajo/sorteo.txt`, so that anyone can repeat it. Why isn’t it a good idea to keep drawing until a “nice” sample comes up?
3. Look at each alert with the tasks written down for that night. You can see them all or one at a time:

   ```sh
   python3 muestra.py ver | less
   python3 muestra.py ver A017
   ```

   In `less`, the space bar moves forward and `q` quits.
4. Decide all 40 in `trabajo/muestra.csv`: `util`, `no` or `duda` (doubt), and in two or three words why. It goes like this:

   ```text
   A017,util,task for another machine
   ```

   If you change the criterion halfway through, decide them all again and write that down.
5. Count the useful ones and work out the range. This example is the workshop from the reading, with 6 useful in 30 drawn from 300:

   ```text
   $ python3 rango.py 6 30 300
   ```

   With doubts, run the program twice: with the useful ones alone and with the doubts added. Your range goes from the lowest number to the highest.
6. Write the range in `respuestas.txt` (`rango`) and check:

   ```sh
   bash check.sh muestra
   ```

   It reviews that all 40 are there and that the range comes from your sample. **It doesn’t say whether you decided well:** you’ll see that in part 6.
7. Write two sentences for the library: what share of the alerts is useful, with its range, and what the 95% means.

Without Linux or macOS: the 40 alerts from round 16 are in [fichas.txt](https://github.com/pathsto/ciberseguridad/blob/main/tramos/deteccion/labs/07-medir-una-deteccion/guardado/fichas.txt). For the range use this table, for 40 drawn from 400:

| Useful | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Range in the 400 | 18 to 104 | 25 to 116 | 31 to 128 | 39 to 139 | 46 to 150 | 53 to 161 | 61 to 172 |

In this lab, the criterion could also be written in SQL and run over all 400. At work, deciding usually means calling someone or opening another log, and that’s why you learn to do it with a sample.

**To pick up later:** keep `muestra.csv`, the range and the two sentences.

## 5. What gets away (20 min)

The library planted 30 test changes with the library closed, on different nights, machines and accounts, and with no task covering them. They came in by the same path as the real records.

1. **Predict** how many of the 30 get past the rule. Write it in `prediccion_puestos`.
2. Run the rule over the planted cases (`ensayo`, test) and count:

   ```sh
   python3 consultar.py regla.sql ensayo
   ```

3. Up to what percentage could be getting away, given that result? Work it out with the rule of three, write it in `tope` (ceiling) and the number of alerts in `puestos_avisados`, and check:

   ```sh
   bash check.sh puestos
   ```

4. Look at the list of 30 and write **what they have in common**. Then reread `regla.sql`, line by line, and write down two kinds of change without permission that the rule might not see. For each one: was it among the 30 planted?, does the ceiling say anything about it?
5. Someone suggests drawing 40 of the changes that raised **no** alert and reviewing them. With the 5,600 changes of round 16, or with your own, what would you know if 0 problems came up?

Without Linux or macOS: [puestos.txt](https://github.com/pathsto/ciberseguridad/blob/main/tramos/deteccion/labs/07-medir-una-deteccion/guardado/puestos.txt).

**To pick up later:** keep the ceiling and your two kinds of change.

## 6. Opening the list (20 min)

Whoever built the data knows which changes weren’t authorized. Once you open it, you can no longer predict.

1. **Predict:** will your range contain the real value? Will the percentage that got away at night be below your ceiling? And the sensitivity for the whole month?
2. Open it:

   ```sh
   bash check.sh abrir
   ```

3. **First estimate: what’s useful.** Compare your range with the real number. If it doesn’t contain it, look for the cause: did you decide some wrongly, or did you get one of those draws that fall outside even when everything is done well?
4. For each decision that differs, reread the card with `python3 muestra.py ver` and write down which part of the criterion was missing or you didn’t look at.
5. **Second estimate: what gets away.** Compare your ceiling with what got away at night and with what got away in the whole month. Why does the ceiling hold for one and not for the other?
6. Rewrite the rule’s measurement with the five things from reading 3: what, over how many, where from, with what range and what wasn’t measured. Write it with what you knew **before** opening the list: at work there is no list.

Without Linux or macOS: [final.txt](https://github.com/pathsto/ciberseguridad/blob/main/tramos/deteccion/labs/07-medir-una-deteccion/guardado/final.txt).

**To pick up later:** keep the output and your measurement.

## 7. The kayaks (20 min)

Both routes do this part the same way, on paper and with **no help**. You can use a calculator. Fictional case.

A kayak hire cooperative has a rule that raises an alert when someone exports the customer list and doesn’t seem to have permission. The rule hasn’t changed in all this time. This is everything that was measured:

- **A. A test.** 50 exports without permission and 50 normal ones, all from the office computers. It raised an alert on 48 of the first and on 4 of the others.
- **B. October.** There were 3,000 exports and 265 alerts, one per export. With a criterion written beforehand, they drew 60 of the 265 and found 6 useful. The 95% range goes from 12 to 51 useful in the 265. The other 205 alerts weren’t reviewed.
- **C. The rest.** Nobody reviewed the 2,735 exports that raised no alert. In October there were also exports from phones, and no test was done with phones.

This is the report you’re given:

1. “In the test, 48 of the 52 alerts were true.”
2. “In October, about 9 in every 10 alerts were useful, the same as in the test.”
3. “In the test, the sensitivity was 96%.”
4. “From the office, the rule sees every export without permission.”
5. “In October there were at most 51 exports without permission.”
6. “From a phone, the rule detects as well as from the office.”
7. “If in November there are half as many exports without permission, and neither the normal ones nor the rule change, a smaller share of the alerts can be expected to be useful.”

Hand in:

- a verdict on each point, and with which piece of data: **it holds** if the data shows it or it can be worked out from the data, **it’s wrong** if a piece of data contradicts it, and **evidence is missing** if nothing that was measured shows it or contradicts it;
- point 4, rewritten so that it holds;
- for point 6, what you’d do to measure it and with how many cases.

**To pick up later:** keep your verdict before opening the solution.
