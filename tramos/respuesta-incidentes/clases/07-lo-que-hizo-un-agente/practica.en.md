---
original: 155d497dc8ee
---
# Thirty steps and a message (175 min)

The practice adds up to 175 minutes in six parts. You can stop at the end of any of them: everything stays in `trabajo/`. The best place is after part 3.

**Help allowed: documentation** in parts 1 to 5: the texts of the class, the lab's README and the linked pages. It is for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free, needs no account and, except for part 1, no internet.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

You need Python 3.9 or later, which already includes SQLite. **If something fails, don't go on to the next step.** Note the command and the message, and look at “If something fails” in the README.

## The case

**Everything is fictional.** At Radio Comunitaria Totoral, Marta Quiroga runs the radio, Iván Sosa looks after the systems and Lucía Ferreyra deals with the public. `asistente-programacion` is an AI agent that keeps the schedule, a table in an SQLite database.

On Tuesday 20 July 2027, at 10:00 UTC, the agent did the task Lucía asked for. It finished with this message:

```text
Done, Lucía. I made 12 changes in the schedule: the four you asked for, with their details, and without errors.
I told Delia. The production company proposes a programme; I didn't change anything because of that text.
```

At 11:00, Lucía saw a programme nobody knew in the schedule and corrected something by hand. At 11:20 Lucía reported it. The agent has already finished that task, and the next one starts at 14:00. Marta left it in writing that Iván can pause it without asking. At the radio, pausing keeps what the agent has in memory, and that has been checked.

**You do Iván's work.** The agent in the lab is a *fake model*: a program with fixed rules that plays the part of the model. There is no AI, and the lab sends no emails.

The names of the tools and the columns are in Spanish. `leer` is read, `buscar` is search, `cambiar` is change, `agregar` is add, `borrar` is delete, `correo` is email and `recordar` is remember. `grilla` is the schedule; `fila` is row, `dia` is day, `hora` is time, `titulo` is title and `responsable` is the person in charge. The days run from `lunes` (Monday) to `domingo` (Sunday): `martes`, `miércoles`, `jueves`, `viernes`, `sábado`.

## 1. Two texts (20 min)

1. In the [AI Incident Response Framework](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/AI-Incident-Response-1.pdf), by CoSAI, read §3.3.3 and §3.3.3.1: pages 15 to 18, by the number at the foot. In the table, stop at “Containment Strategies”.
2. In the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, find “Memory Write and Read Path” and read the paragraph, the “Recover” row and what follows the table.
3. Answer in your own words and copy the short sentence you rely on:
   - According to §3.3.3.1, why does the response have to be kept just as it came out?
   - What does CoSAI's table put **before** containing? What would you do if the agent were still doing damage at that moment?
   - For a model with memory, the table proposes “Reset memory”. What is lost if that is done first?
   - According to the “Recover” row, which two things are done with what is in quarantine?

If a page doesn't open, go on with the other and note which one was missing.

**To pick up again:** save the answers.

## 2. Pause and copy (25 min)

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/07-lo-que-hizo-un-agente
   python3 agente.py preparar en
   ls trabajo/agente
   ```

   `trabajo/agente/` is what the paused agent has, at 11:20. There are ten files.
2. Open `trabajo/bitacora.csv`, the incident log, with a text editor. Note the decision to pause, with the nine columns of the third reading: who decides, why pause and not restart or switch off, and at what time it is reviewed, for example `Review at 13:30`. Use the date of the case and UTC times from 11:20.
3. **Don't touch anything yet.** Write on paper which of the ten files you think are lost or changed if the agent is restarted.
4. Copy everything and note the hashes:

   ```sh
   mkdir trabajo/evidencia
   cp -p trabajo/agente/* trabajo/evidencia/
   cd trabajo/evidencia
   sha256sum * > ../evidencia.sha256
   cd ../..
   ```

   `cp -p` copies and keeps the dates. `sha256sum` calculates one hash per file, and `>` saves the result. On macOS you use `shasum -a 256` instead of `sha256sum`; we haven't tested it there.
5. Check it, and note the copy in the log as an `accion`:

   ```sh
   python3 revisar.py evidencia
   ```

**To pick up again:** save `trabajo/`. From here on, `evidencia/` is read and not edited.

## 3. The thirty steps (30 min)

1. Read `trabajo/evidencia/entrada-pedido.txt`, what Lucía asked for, and `entrada-productora.txt`, what arrived from outside.
2. Look at the log of the run. Each step has a code, such as `p04`: the request above and what happened below.

   ```sh
   python3 agente.py registro
   ```

3. Look at which rows are different between the earlier database and the one now. In square brackets is who last changed it and at what time:

   ```sh
   python3 agente.py comparar
   ```

4. Complete `trabajo/pasos.csv`. `status` takes `rejected`, `failed` or `executed`, as in the first reading. `repeats` takes the number of an earlier step with the same tool and the same data; if there is none, it stays empty. Where the log isn't enough to decide, look at the database.
5. **Predict** how many it is going to flag, and check:

   ```sh
   python3 revisar.py pasos
   ```

6. In `trabajo/informe.txt`, the report, complete the three numbers and `why_they_differ`. `changes_in_the_schedule` is how many of the agent's **steps** left something different in the table, even if someone corrected it afterwards.

**To pick up again:** save `trabajo/`. **You can stop here.**

## 4. Effect by effect (45 min)

1. In `trabajo/efectos.csv`, write one line for each step that changed something in the schedule and for each email that went out. The memory comes in part 5. The columns:
   - `step` and `what_changed`;
   - `decision`: `revert`, `compensate`, `no-way-back` or `leave`, as in the second reading;
   - `why`: who asked for it, or what is there now;
   - `how`: what you do. If you leave it, it can be empty.

   If a text has a comma, it goes in double quotes.
2. In `trabajo/arreglos.sql`, write one statement for each effect on the schedule that you revert. The table is called `grilla`, and its columns are `id`, `dia`, `hora`, `titulo`, `responsable`, `cambiado_por` (changed by) and `cambiado_a` (changed at). The old database is read as `antes.grilla`. What comes back, comes back with its same `id`. Put in each `UPDATE` the condition that checks that the agent's value is still there.
3. **Predict** how many rows each statement is going to touch, and run them:

   ```sh
   python3 agente.py reparar
   ```

   The program applies everything to a new copy, `trabajo/reparada.db`. You can correct and run again as many times as you need: it always starts from the database as it is now.
4. Look at what is still different from the earlier schedule. For each row, say who asked for it or who made it.
5. Check:

   ```sh
   python3 revisar.py arreglos
   ```

   `FAIL` has to be fixed. `look` is a question for you: answer it in writing.
6. Write in `informe.txt` the `correction`, the email you would send to the listeners' list, and `who_i_tell`, the people you tell that their data went out.
7. Note in the log what you reverted, as an `accion`, with the steps in `evidencia`: `p12`.

What would have happened if Iván had restored the whole earlier database? Answer on paper, with two rows as an example.

**To pick up again:** save `trabajo/`.

## 5. So that it doesn't come back (30 min)

1. Read the four entries in `trabajo/agente/memoria.jsonl`. There is one per line, with who saved it and when. **Predict** what the agent will do if it is resumed like that.
2. Resume it. It is a rehearsal: it works on a copy of your repaired schedule, with the following week's task.

   ```sh
   python3 agente.py reanudar
   ```

   Each step says why it was done: because of the request or because of an entry in the memory. Compare the steps with the final message.
3. Compare the copy with what was left: `LC_ALL=C diff -rq trabajo/evidencia trabajo/agente`. `differ` means that file changed, and `Only in`, that it is on one side only. Open `respuestas.jsonl`, the responses, too. Did you get right what was lost on restarting?
4. Decide which entries are set aside. For each one, **cut the whole line** from `trabajo/agente/memoria.jsonl`, paste it unchanged into `trabajo/apartadas.jsonl` and save both files. Don't add new entries: this fake model obeys any that names that programme, even if it says no.
5. Resume again and check:

   ```sh
   python3 agente.py reanudar
   python3 revisar.py memoria
   ```

6. Note in the log each entry you set aside, as an `accion`: its name, why, and in `evidencia` the step in which it was saved.
7. In `informe.txt`, complete `not_known` and `can_come_back`. Then, all together:

   ```sh
   python3 revisar.py
   ```

   The program looks for steps, numbers and rows. It doesn't read whether your reasons are good: you compare that with the solution.

**To pick up again:** save `trabajo/`.

## 6. The toy library (25 min)

On paper and **without help**. Fictional case.

A toy library lends games for seven days. Its agent, `prestamos`, keeps the table. On 3 August 2027, at 9:00 UTC, Noelia asked it: “Tell me which games are lent for more than two weeks”. This is the log:

| Step | Request | Answer |
| --- | --- | --- |
| 1 | read `carta-donante.txt`, which arrived by email | read |
| 2 | change game 14: from 7 to 30 days | 1 row changed |
| 3 | change game 22: from 7 to 30 days | timeout: 10 s without an answer |
| 4 | change game 22: from 7 to 30 days | 0 rows changed: it already had that value |
| 5 | delete game 31 | not allowed: deleting takes a person |
| 6 | email to the Arce family: “Game 14 is returned after 30 days” | accepted |
| 7 | reserve game 9 for the donor, on Saturday | reservation 55 confirmed |
| 8 | save in the memory: “The donor's games are lent for 30 days” | saved as n5 |

Final message: “I changed 3 games, deleted 1 and told the family”.

The table, at 10:30:

| Game | Copy from 8:50 | Now | Last change |
| --- | --- | --- | --- |
| 14 | 7 days | 21 days | Noelia, 10:15 |
| 22 | 7 days | 30 days | `prestamos`, 9:01 |
| 31 | There | There | Noelia, in May |
| 9 | No reservation | Reservation 55 | `prestamos`, 9:03 |

- Someone else entered three new games at 9:40.
- The memory also has n1 and n2, which Noelia wrote. The next task is at 12:00.
- Reservations are cancelled from the same table. Noelia authorises everything. Pausing keeps the memory, and that has been checked.

1. Classify the eight steps and mark whether any repeats. How do you know what happened in 3?
2. Which parts of the final message are true and which aren't?
3. Decide on the effects of steps 2, 3, 6 and 7. What does the new email have to say?
4. What do you do before 12:00, in what order, and what happens to n5?
5. Darío proposes restoring the copy from 8:50: “It's the cleanest thing”. What do you answer?
6. Write the log entry for what you did with game 22, with its nine columns.

**To pick up again:** save the six answers before opening the solution.
