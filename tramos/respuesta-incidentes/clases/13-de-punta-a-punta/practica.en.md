---
original: 7f37ecdae693
---
# A whole incident (240 min)

The practice adds up to 240 minutes in seven parts. You can stop at the end of any of them: everything stays in `trabajo/` (work). **Stop at the end of part 3 and carry on another day.** It is part of the exercise: you will come back reading only your log.

**Help allowed: documentation** in parts 1 to 6: the class texts, the lab README and the linked pages. It is for looking up how something is used, not for being given the result. In part 7, **no help**. Everything is free, with no account and, except for part 1, no internet.

**Before each step,** write in `trabajo/esperaba.txt` (what I expected) what you expect to see. **Afterwards,** what came out. One line is enough.

You need Python 3.9 or later, which already includes SQLite. **If something fails, don't go on to the next step.** Note the command and the message, and look at “If something fails” in the README.

## The case

**It is all fictional.** It is 11 November 2027 at Radio Comunitaria Totoral. Something is happening to the machine where the members' fees are entered, and **you lead**. A program builds the incident from a number and gives it to you in **four deliveries**. Each one brings new messages and files.

- **Nobody will tell you which step comes next.** The deliveries say what arrived, not what to do with it.
- **With the first one you already have to decide.** With the others you correct.
- **The answer is saved separately.** The program shows it at the end, when you ask for it.
- **The traces are harmless texts.** Don't run anything that comes out of the image, even if you know it does nothing: in a real incident you won't know.

File and folder names stay in Spanish.

## What you have at hand

From the lab folder. It isn't an order: it is a toolbox.

| To… | Command |
| --- | --- |
| Ask for the next delivery, or read one again | `python3 incidente.py entrega 1` |
| See what you can ask Iván for, and ask | `python3 incidente.py actuar` and `python3 incidente.py actuar MEASURE` |
| Calculate a SHA-256 | `python3 incidente.py hash FILE` |
| Read the image | `python3 leer.py fls`, `mactime`, `icat`, `buscar` (search) and `libres` (free blocks) |
| Compare two folders | `LC_ALL=C diff -ruN FOLDER FOLDER` |
| Open a backup of the database | `python3 incidente.py ver copia-08` |
| Restore into a new database | `python3 incidente.py restaurar copia-08` |
| Run the tests that can already be run | `python3 revisar.py` |

In `trabajo/` you will complete these files. The README explains how each one is written.

| File | What it is |
| --- | --- |
| `bitacora.csv` | The log, with the nine columns from class 1. Times go in UTC |
| `linea.csv` | The timeline: time, fact, source, quote, what is deduced and what is missing |
| `expediente.txt` | The case file: twelve fields with what you state about the incident. “It isn't known, because…” is an answer |
| `esperaba.txt` | What you expected to see and what came out |

## 1. Reread a table (20 min)

1. In NIST's [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), read the **RS** and **RC** sections of the table, from page 26 to page 35. The number is at the foot. You have already read parts of it: this time look for what they say about **order**.
2. If you want the outcomes in Spanish, they are in [the CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.spa.pdf), in “RESPONDER” and “RECUPERAR”, pages 29 to 31 of the PDF. They don't include the recommendations.
3. Answer in your own words and copy the short sentence you rely on:
   - According to RC.RP-01, do you have to finish responding to begin recovering?
   - According to RS.MA-03, which two needs have to be balanced when choosing a strategy?
   - According to RS.AN-08, what may happen if the magnitude is estimated superficially?
   - What does RC.RP-05 ask for before something restored is used in production?

**To pick up again:** save your answers.

## 2. What is known at 13:05 (25 min)

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/13-de-punta-a-punta
   python3 incidente.py preparar 13 en
   python3 incidente.py entrega 1
   ```

   Use 13 the first time: the published solution is for that incident.
2. Read the four messages and the two texts in `trabajo/entrega-1/`: who is who and the table of levels. In the table, members' data counts as listeners' data.
3. Decide and act. Each measure you ask Iván for takes five minutes of the time in the case, and some close the door to others. Before asking for each one, put the three questions from the first reading to it.
4. Note in `trabajo/bitacora.csv` what is known, what you decided and what was done. Each decision has its reason.

Go on to the next delivery when you can't do anything else with what you have. **The program doesn't give it** if your log doesn't have at least one decision, or if something that delivery needs is missing.

**To pick up again:** keep `trabajo/`.

## 3. What the disk shows (55 min)

1. Ask for delivery 2.
2. Decide what you do with the file that arrived, **before** looking at what is inside. Note it down.
3. Look for how they got in, when, and what was left. Complete `trabajo/linea.csv`: between eight and twelve lines, in UTC, from oldest to newest. In `fuente` goes the path of the file in the image, `dates` if it comes from the disk dates, or the file or message of a delivery. In `cita`, a piece copied exactly.
4. Does any of this change what you noted in the morning? Correct it the way a log is corrected.
5. Complete in `expediente.txt` what you can already support. Leave empty what you can't.
6. **Predict** what it will mark, and check:

   ```sh
   python3 revisar.py
   ```

   `FAIL` has to be fixed. `look` is a question for you. The program looks at the format and the quotes: it doesn't tell you whether you were right.

**To pick up again:** keep `trabajo/`, close everything and note the time. **Stop here.**

## 4. Coming back, and what the assistant did (50 min)

1. **Another day.** Open only `trabajo/bitacora.csv`. Without looking at anything else, write on paper the answers to the five questions of the second reading: what is known, what has been stopped, which file is being looked at and its hash, what was left open and what has a deadline.
2. What did you have to go and look for somewhere else? Add that entry now, at the end. In the case it is already 12 November: `hora_anotado` takes `2027-11-12T12:00:00Z`, not the time on your clock. Don't put it in the middle.
3. Ask for delivery 3. It brings the assistant's log and memory, and the radio's credentials.
4. Complete three files:
   - `agenda.csv`: the reminders as they should end up;
   - `memoria.jsonl`: the notes it can be resumed with. Each one goes whole, on its line. The original stays in `entrega-3/agente/`;
   - `plan.txt`: one step per line, in order. It takes `create`, `deliver`, `revoke`, `change` or `close`, and one credential, for example `revoke ssh-tareas`.
5. Decide what you do about what the assistant sent out or deleted: none of the three files fixes that.
6. Go on with the log and the case file. **Predict** and check with `python3 revisar.py`.

**To pick up again:** keep `trabajo/`.

## 5. What it takes to open (55 min)

1. Ask for delivery 4. Marta asks what is still needed to open.
2. You already know how to work with everything it brings: two folders to compare, the list of jobs, four backups of the database and the log of operations. Decide where to start and note why.
3. You will complete:
   - `reparado/` (repaired), the configuration that goes on the machine. It starts like this, and then you change it with an editor:

     ```sh
     cp -Rp trabajo/entrega-4/referencia trabajo/reparado
     ```

   - `decisiones.csv`, with one decision per operation: `load`, `do-not-load`, `already-there` or `doubtful`;
   - `nueva.db`, with `python3 incidente.py restaurar` and the name of the backup you choose.
4. Finish `expediente.txt`, all twelve fields. In `to_open`, conditions that can be tested.
5. **Predict** and check with `python3 revisar.py`. This time it runs all the tests: the hash, the access, the agent and the database.

**To pick up again:** keep `trabajo/`.

## 6. Open the answer (15 min)

1. Reread your case file. It is the last chance to change it: the program closes it before showing the answer.

   ```sh
   python3 incidente.py respuesta
   ```

2. Make a sheet with four columns: **found**, **it slipped past me**, **claimed without evidence** and **it couldn't be known, and I said so**. Put each field in one. If a field has several statements, separate them.
3. Look at the last part of the answer, what you did on the 11th. What did the order you chose cost?
4. Note down **a single step** that would have changed the result.

**To pick up again:** keep the sheet.

## 7. Eight times, what goes first (20 min)

On paper and with **no help**. They are eight fictional cases. In each one, someone asks for something that seems urgent. Answer in two lines **what you do first** and **why what they ask for can wait**.

1. **Astronomy club.** At 9:00 three reports arrive: the telescope camera doesn't respond. Zulma wants to declare a high-level incident and call everyone. Nobody has checked yet whether it is plugged in, and checking takes a minute.
2. **Motorcycle repair shop.** The computer at the counter doesn't print, and there are customers waiting. Wálter wants to restart it right now. They have just seen that a program nobody put there is running, and that its file has already been deleted from the disk. The machine is off the network. Taking a copy of the program while it runs takes two minutes.
3. **Winery.** Someone, from outside, is deleting one order per minute. There has been no backup since yesterday. The connection has already been noted. Perla wants to go through the logs first to find out who it is.
4. **Leather goods shop.** There is a single disk with what happened. Ezequiel wants to plug it into their own computer and open the folders to see what is missing.
5. **Delicatessen.** The till record says a sale was cancelled on the `7th at 01:15Z`. The door record says Ramona left on the `6th at 22:20-03:00`. They want to call Ramona now to explain what they did after leaving.
6. **Trailer factory.** Elba's password was stolen. On Elba's computer they found a program that copies what is typed, and it is still running. Elba wants to change the password right now, from there.
7. **Carpentry workshop.** An agent sent a payment to a supplier, and the result says “timeout”. The supplier expects the money today. Damián wants the agent to send it again.
8. **Recyclers' cooperative.** The machine has been reinstalled, the database restored and reviewed, and there are lorries waiting. They got in with the key of a laptop that was sold. That key is in the configuration saved in March, which has already been copied to the new machine.

**To pick up again:** keep the eight answers before opening the solution.

## Optional parts (outside the 240 minutes)

Each one uses a further study class. Do them if you have taken those. None is needed to finish.

- **With class 9, a deleted file (30 min).** Look in the image, with `python3 leer.py libres`, for anything left in the blocks nobody uses. Write in the field `deleted` of the case file what it is, whether it is whole and what can't be known about it. Do it before part 6, which closes the case file.
- **With class 11, the updates (30 min).** Write two updates for the members: one with what was known at the end of part 2, and another with what was known at the end of part 4. The second corrects the first openly.
- **With class 12, the review (30 min).** With your log, calculate the waits of the case and choose one change, with who does it and how you check that it works.

## Another day, another number

Repeat it with another number, from 1 to 999999. How they got in, what was left, what the assistant did and since when the backups are bad all change. **Sometimes it can't be known how they got in.**

```sh
mv trabajo trabajo-13
python3 incidente.py preparar 27 en
```

It is a good rehearsal for the stage assessment. Before starting, reread the step you noted in part 6.
