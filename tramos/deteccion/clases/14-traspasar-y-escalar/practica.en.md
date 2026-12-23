---
original: 11d5d2e2b787
---
# From six alerts to one note

The practice adds up to 180 minutes in six parts. You can stop at the end of any of them: “To pick up again” says what to save. If you do it in two sessions, the best place to stop is the end of part 4: that way, testing the note is left for another day.

**Help allowed: documentation** in parts 1 to 5: the class’s texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for getting the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

You need Python 3.9 or later, on Linux, macOS or Windows. Nothing else gets installed. If you can’t run it, the texts and the logs can be read with any editor in the lab’s `textos/` and `registros/` folders, without getting ahead of the part you’re on. The ones ending in `.en.txt` are in English. You correct yourself with the solution. Next to each result write “read”, not “run”.

All the data is invented. No program uses the network or looks at your computer.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## The library

**Fictional case.** The Amancay Mobile Library (Biblioteca Rodante Amancay) lends books at one site and from a bus. You’re on alerts some days, with your account, `atencion`. All times are in UTC.

| Who | What they do |
| --- | --- |
| Irene Paz (`irene`) | Runs the library. Decides whether a service is cut off, whether members are told and what gets said to people outside |
| Tomás Luna (`tomas`) | Maintains the machines and the accounts. Only he gets into `agentes`, where the agent runs |
| Rocío Vera (`rocio`) | Works at the front desk and, some days, on alerts |
| `mostrador` | “Front desk”: an account shared by those who work there. It administers nothing |
| `copias` | “Backups”: a service that keeps backup copies. It administers the files |
| `asistente-catalogo` | The AI agent that corrects book records |

The folders are on the `archivos` (“files”) machine.

| Folder | What it holds |
| --- | --- |
| `/socios/` (members) | 900 records: name, address, phone number and what each person has read |
| `/catalogo/` (catalogue) and `/fotos/` (photos) | The books and the photos of the bus. They can be recovered |
| `/recibidos/` (received) | What people outside send in. It can be read with any permission |

**The agent.** Each task is granted with a permission, which has a number, names one folder and expires. Before each step, its program checks whether the permission is active. **It doesn’t check which folder it names:** that’s a written rule.

**What you can do without asking:** look at logs, ask someone about what their account did and pause one of the agent’s permissions. For everything else, you call.

## 1. Two sections and one row (20 min)

1. Read “Clear, Live Handoff” and “When to Declare an Incident”, in chapter 14 of [Site Reliability Engineering](https://sre.google/sre-book/managing-incidents/). They’re two short sections. The *incident commander* is whoever leads the response.
2. Read row **DE.AE-08** in NIST’s [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf): it’s on page 26, by the number printed at the bottom.
3. Answer in your own words and copy the short phrase you’re relying on:
   - What has to happen for the handover to end?
   - Why is it better to declare early, even if it turns out to be something simple?
   - Of Google’s three conditions, which is about time? Which is about needing more people?
   - According to NIST, what are the criteria applied to, and what else has to be considered before declaring?
4. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**; the folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/14-traspaso
   python3 --version
   python3 traspaso.py preparar en
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar en` creates `trabajo/`, with the files to complete, and makes the program speak English. On Windows, the command may be `py` instead of `python3`.

**To pick up again:** save the four answers.

## 2. Your criteria, without seeing the cases (30 min)

1. Read the library’s tables again. For each topic, think about what would make you call even if it were late.
2. Open `trabajo/criterios.txt` with a text editor and write **one criterion per topic**: damage, accounts, time and decision. Each one ends with an arrow, `->`, and who you call. In the time one, write the minutes as a number.
3. Test them yourself: would two people with the same facts give the same answer? Look for words like “serious”, “odd” or “important” and swap them for something you can go and look at.
4. Check the form and see the ones the library uses:

   ```sh
   python3 revisar.py criterios
   python3 traspaso.py criterios
   ```

   The first doesn’t judge your ideas. The second saves a copy of yours in `trabajo/criterios-vistos.txt`, so that later you can see what you thought before the cases.
5. Compare, topic by topic, and note down: something they ask for and you don’t, something you ask for and they don’t, and an imagined case where they’d give different answers.

Don’t change yours yet. Part 3 uses **the library’s**, so that your answer can be checked.

**To pick up again:** save `trabajo/` and the comparison.

## 3. Six cases (35 min)

1. Show them:

   ```sh
   python3 traspaso.py casos
   ```

2. `trabajo/casos.csv` has one line per case. For each one, go through the four criteria in order, without skipping any, and complete:

   | Column | What goes in it |
   | --- | --- |
   | `escalar` (escalate) | `yes` or `no` |
   | `criterios` (criteria) | The numbers of the ones that are met. If there are two, separated by a space: `1 4`. Empty if you don’t escalate |
   | `a_quien` (to whom) | `irene`, `tomas` or both, according to the arrows. Empty if you don’t escalate |
   | `pausar` (pause) | The number of the permission you pause now, or `no` |
   | `motivo` (reason) | The fact in the case that decides. If you don’t escalate and it stays open, what you do and what time you’ll look at it again |

   For example, for another case: `X,yes,4,irene,no,The newspaper that asked needs an answer`.
3. Mark the two you trust least and check:

   ```sh
   python3 revisar.py casos
   ```

4. In the one you paused, **predict**: how many more records would the agent have read if you’d called Irene first and paused at 14:50? Compare:

   ```sh
   python3 traspaso.py pausar 14:33
   python3 traspaso.py pausar 14:50
   ```

   It’s a calculation using that day’s pace; it doesn’t touch anything.
5. Go back to your criteria. In which case would they have led you to a different decision? Decide whether you’ll change yours or still think it’s better, and write why. If you change it, note the date: it applies to the cases to come.

**To pick up again:** save `trabajo/casos.csv` and that decision.

## 4. The note for case E (45 min)

It’s Wednesday 10 March 2027, 20:45. You paused P-74 and called Irene. The case is still open and tomorrow, from 12:00, Rocío is on duty.

1. Read what you noted down along the way:

   ```sh
   python3 traspaso.py bitacora
   ```

   They’re working notes: they’re in the order things happened, and **not everything they say holds up**. There are two conclusions the logs can’t prove, one number that needs checking and one line that isn’t about this case.
2. Compare each line with the logs before moving it to the note. They’re in `registros/`: you can open them with an editor or query them in the `eventos` table. This query counts the reads:

   ```sh
   python3 traspaso.py consulta "SELECT COUNT(*) AS lineas, COUNT(DISTINCT objeto) AS archivos, MIN(hora) AS primera, MAX(hora) AS ultima FROM eventos WHERE fuente = 'lecturas' AND actor = 'asistente-catalogo' AND objeto LIKE '/socios/%'"
   ```

   `COUNT(*)` counts lines (`lineas`) and `COUNT(DISTINCT objeto)`, different files (`archivos`). A line can arrive twice.
3. To find a line to cite, ask for its `id`, which is the file and the line number:

   ```sh
   python3 traspaso.py consulta "SELECT id, hora, actor, en_nombre_de, accion, objeto FROM eventos WHERE fuente IN ('permisos', 'agente') AND accion <> 'señal' AND hora >= '2027-03-10T14:00:00Z'"
   ```

   `en_nombre_de` holds the permission’s number. `señal` is the hourly signal; `conceder` is to grant, `pausar` to pause, `empezar` to start, `leer` to read, `cambiar` to change and `detener` to stop.
4. Before believing the line about `flujos`, which records who connected with whom, count its signals. There should be one per hour from each machine:

   ```sh
   python3 traspaso.py consulta "SELECT equipo, substr(hora, 12, 2) AS hora_utc FROM eventos WHERE fuente = 'flujos' AND accion = 'señal' ORDER BY equipo, hora"
   ```

   `substr(hora, 12, 2)` keeps the two digits of the hour. Which hours are missing for `agentes`? What does that change in your note?
5. Write `trabajo/nota.txt`. The seven parts already have their heading, in square brackets: don’t change them. Under each one, one fact per line, starting with a hyphen.
   - Under **known**, each item has at least one cited line: `permisos.log:8`.
   - Your working notes can be cited too, for example `bitacora.txt:4`, when they’re the only evidence of something, such as a call. Cite the ones you need, not all of them.
   - Write numbers as figures. Under **review**, day and time like this: `2027-03-11T18:00:00Z`.
6. Read it aloud as if you knew nothing. Does each “it”, “that” and “the machine” say what it’s about?
7. Check the form. The program looks at whether the lines exist, whether someone is responsible and whether the review comes in time; it doesn’t read whether what you state is true:

   ```sh
   python3 revisar.py nota
   ```

**To pick up again:** save `trabajo/nota.txt`. **If you can, stop here and carry on another day.**

## 5. With the note alone (25 min)

1. Close the logs and the working notes, and don’t go back to part 4 until you finish point 3. Run:

   ```sh
   python3 traspaso.py cerrar
   ```

   It leaves two files in `trabajo/para-rocio/`: your note and the lines it cites, and nothing else. Then it asks you eight questions.
2. Answer them in `trabajo/respuestas.txt`, one line per number. You’re Rocío: use only those two files. If you remember something and it isn’t written there, write `missing`.
3. **Predict** how many of the eight come from the note alone. Then check:

   ```sh
   python3 revisar.py respuestas
   ```

   It compares each answer with the logs and also looks for it in the note and its lines. It recognizes words and numbers: if a right answer doesn’t pass, write it with the question’s words.
4. Note down what was missing. That’s the result of this part, more than the eight out of eight. Correct the note, run `cerrar` again and check again.
5. Write the message you use to hand the case to Rocío, in three sentences at most. It has to be clear whose case it is before and after she answers.

**To pick up again:** save both versions of the note and the list of what was missing.

## 6. The cheese dairy (25 min)

On paper and with **no help**. Fictional case.

A cheese dairy has cold rooms controlled from a computer. The people there are Nora, who runs it; Fabio, who maintains the machines; and Lidia and Bruno, who take turns watching the alerts. These are their criteria, and one is enough:

1. **Damage:** a cold room was outside its temperature range for more than 20 minutes. You call Nora.
2. **Accounts:** the `control` account, which runs the cold rooms, did something that isn’t on the job list. You call Fabio.
3. **Time:** 45 minutes without knowing what happened. You call Fabio.
4. **Decision:** goods have to be thrown away or a customer has to be told. Nora decides.

Whoever is on duty can, without asking, put a cold room in manual mode: it stays at the temperature it has and the computer can’t change it. It’s undone by going back to automatic mode.

**A.** For each situation, say whether you escalate, by which criterion, to whom, and whether you stop anything before calling.

1. It’s 9:10 and Lidia started at 8:55. Between 8:30 and 8:42, cold room 2 was one degree above its range, because the door was left open: it’s logged. It came back by itself.
2. It’s 11:05. Since 11:00, `control` has been gradually raising the temperature of cold room 1, every minute, with no job on the list. It’s still within its range.
3. It’s 15:50 and Bruno started at 15:00. A sensor shows an impossible temperature now and then. The thermometer inside shows that the room is within its range. He doesn’t know whether the sensor is failing or someone is changing the data.

**B.** Bruno finishes at 18:00 and leaves this note for Lidia, who comes in at 6:00:

> “Today `control` touched cold room 1 without anyone asking for it. Someone must have got in with Fabio’s password. Measures were taken and everything is under control. Fabio has been told. Watch out for the controller’s log, it deletes itself. We’ll carry on tomorrow.”

Write down five things Lidia can’t answer with this note and needs. Which sentence presents a suspicion as a fact?

**C.** With these facts, write the **next step**, the **responsible** person and the **review** that Bruno should have put: the controller’s log is deleted every day at 7:00; copying it takes ten minutes and whoever is on duty can do it; Fabio arrives at 9:00.

**To pick up again:** save the three answers before opening the solution.
