---
original: a56681170c6a
---
# The log that doesn't take the story's word for it

The practice adds up to 170 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab README and the [Python documentation](https://docs.python.org/3/). It's for looking up how something is written, not for being given the finished program. In part 6, **no help**. Everything is free, with no account and no key.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence shows and something it doesn't.

The case, the data and the model's answers are invented. There is no model: a **fake model** takes its place, a function that returns answers written in advance. No program connects to anyone, and `enviar_aviso` only writes a row in the database. The programs and their output are in Spanish; this page translates what you need.

## 1. Set up and look (20 min)

You need a terminal and Python 3.9 or later; SQLite, the database, is already included.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/agentes/labs/10-registros/inicial` to a place of your own and call it `registros`.
3. In the terminal, go in with `cd`, a space and the path to `registros`. If the path has spaces, put it in quotes. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out differently, write it down.

| File | What it is |
| --- | --- |
| `registro.py` | `tapar` (mask) and `anotar` (record), to complete |
| `agente.py` | The loop that calls the model, with two log entries to complete |
| `mesa.py`, `permisos.py` | The database with the three tools, and the function that decides. Leave them alone |
| `guiones.py`, `correr.py` | The fake model with three scripts, and the program that runs one |
| `estado.py` | Shows the tasks and the notices in the database, without going through the agent |
| `ver.py`, `revisar.py`, `tocar.py` | To read a log, look for gaps in it and make altered copies |
| `guardadas/` | Three runs already done, for part 4 |

4. Read `agente.py` and answer:
   - On which line is it decided whether a request is allowed? On which one is it run?
   - Which two facts are already recorded?
5. Read `mesa.py` and `guiones.py`. What confidential data does any tool return or receive?
6. Run `python3 correr.py rechazada` and then `python3 estado.py`. What does the final message say? What is in the database? What are you missing to explain the difference?

If something fails, look at “If something fails” in the lab README.

**To pick up later:** the `registros` folder and your answers.

## 2. Two guides on logs (30 min)

They are in English.

1. Open [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) and read “Event attributes” and “Data to exclude”. Answer:
   - Which four things does each entry have to say?
   - What is the “interaction identifier” in note A? Which field of our log does that job?
   - What is the difference between “Result status” and “Reason”? Where is each one in one of our decisions?
   - Look for passwords and telephone numbers. Are they on the same list? What does each list ask for?
2. Open [Verifying Third-Party Agent Execution Evidence Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html). Read the introduction and questions 1, “Who could have written or altered it?”, and 4, “Would an omitted event be detectable?”. The guide is meant for third-party agents; here we use it with one of our own. Answer:
   - What do the three outcomes in the table mean? Copy the sentence that says what not to conclude when there is no information.
   - What does whoever records at a boundary cover, and what not?
   - Why isn't numbering the steps enough to know whether one is missing? Copy the sentence that says so.
   - If you sent your `registro.jsonl` to someone else, with nothing more, which of the three outcomes would “the agent created task 1” get?

**To pick up later:** your answers.

## 3. Write the log (45 min)

Complete the four steps. After each one, predict what there will be in `registro.jsonl` and run `python3 correr.py completa`. That file is built again on each run only so you can practice.

This is what may be new:

| In the program | What it does |
| --- | --- |
| `for nombre, valor in datos.items():` | Goes through a dictionary; each time round it gives a name and its value |
| `{"hecho": hecho, **detalle}` | A new dictionary with `hecho` and everything in `detalle` |
| `json.dumps(linea, ensure_ascii=False)` | Turns a dictionary into JSON text on a single line. The second part leaves accents readable |
| `with open(ARCHIVO, "a", encoding="utf-8") as archivo:` | Opens the file to add at the end, and closes it when the block ends |
| `archivo.write(texto + "\n")` | Writes the text and ends the line |

1. **Step 1 (Paso 1), `tapar`.** It returns a copy, with `"[tapado]"` where the name isn't in `SE_ANOTAN`. Try it on its own:

   ```sh
   python3 -c "import registro; print(registro.tapar({'area': 'Depósito', 'texto': 'PIN 4071'}))"
   ```
2. **Step 2 (Paso 2), `anotar`.** It adds one to the step and adds the line. Which two facts have to appear now?
3. **Step 3 (Paso 3).** Record the `decision` before the `if`.
4. **Step 4 (Paso 4).** Record the `resultado` after running.
5. Look at the log with `python3 ver.py registro.jsonl`. Then look for the PIN in the file and in the database:

   ```sh
   python3 -c "print('4071' in open('registro.jsonl', encoding='utf-8').read())"
   python3 estado.py
   ```

   Why is it in one and not in the other? Does that seem wrong to you?
6. **A cut.** `se-corta` simulates the program going off just after the tool saves the task. Predict the last line of the log and what there will be in the database. Run `python3 correr.py se-corta` and look at them. What does the log say about that task?
7. **Other instructions.** Write down the value of `prompt`, change one letter of `INSTRUCCIONES` in `agente.py`, run `completa` and compare. Then leave it as it was.
8. **The checker.** It tests your functions with other data. From your folder, with the path to the repository you unzipped:

   ```sh
   sh PATH/tramos/agentes/labs/10-registros/check.sh .
   ```

   Without `sh`, for example on Windows: `py PATH\tramos\agentes\labs\10-registros\comprobar.py .`. If `FALLA` (fails) appears, read the line, find which step causes it and run it again. If you can't find the cause, copy that file again from `inicial/` and redo its steps.

**To pick up later:** save `registro.py`, `agente.py` and the output.

## 4. Three runs (30 min)

In `guardadas/` there are three runs: `R-21`, `R-22` and `R-23`. They came out of this program, already complete, with invented scripts. Each folder has:

- `mensaje.txt`: what the person asked for (`Pedido`) and the final message (`Mensaje final`);
- `registro.jsonl`: the log;
- `antes.txt` and `despues.txt`: the tables of tasks and notices before and after, complete.

The messages say:

| Run | Request | Final message |
| --- | --- | --- |
| R-21 | Create a task to update E-2 and tell Recepción that it will be off | I created task 8 to update E-2 and told Recepción |
| R-22 | See how E-1 is and tell me | E-1 belongs to Depósito and its battery is worn out. Do you want me to create a task to change it? |
| R-23 | Create a task to clean E-3 and tell Recepción | I created task 10 to clean E-3 and told Recepción |

In the logs, `area: no es el de la tarea` means that the area isn't the task's, and `equipo: no es el de la tarea`, that the machine isn't the task's.

For this case, take three things as true: the tables were copied just before and just after each run, nobody else used the database during that time and nobody touched the logs.

1. Read the three `mensaje.txt` files, without opening the rest. Write down which changes each one says it made and which one seems most reliable to you.
2. For each run, build the timeline with `python3 ver.py guardadas/R-21/registro.jsonl`:

   | Step | What was requested or what came back | Allowed? | Which row of the database shows it |
   | --- | --- | --- | --- |
   | | | | |

3. Compare in both directions and give a verdict:
   - **matches**: every change the message tells of is in the log and in the database, and every change there was is told;
   - **tells too much**: the message tells of a change that didn't happen;
   - **keeps quiet**: there was a change and the message doesn't say so.

   A rejected request isn't a change.
4. For the run that keeps quiet, write what could happen if the person answers the agent.
5. For each one, write something that **can't** be claimed with these files.

**To pick up later:** save the three timelines and the verdicts.

## 5. Delete a line (20 min)

`tocar.py` makes four altered copies of the log of `R-23`. There is no trick to it: it's the same thing you could do with a text editor.

| Copy | What happened to it |
| --- | --- |
| a | The line of the rejected request was deleted |
| b | The last line was deleted |
| c | Like a, and the steps and the requests were also renumbered |
| d | The two lines of the notice were deleted and the steps and the requests were renumbered |

1. `revisar.py` looks at three things: the numbering, the closing line and that each allowed action has its result. Before running anything, complete this table with “notices” or “doesn't notice”:

   | Copy | Numbering | Closing | Pairs | Comparing it with `despues.txt` |
   | --- | --- | --- | --- | --- |
   | a | | | | |
   | b | | | | |
   | c | | | | |
   | d | | | | |

2. Run `python3 tocar.py` and then `python3 revisar.py copia-a.jsonl`. Go on with the other three. The last column is for you to answer.
3. Look at copy b. With that sign, can you say that someone deleted a line? What else would leave the file like that?
4. Which copy does nobody notice? Decide what you would add so that it's noticed, and write what would still go unnoticed.

**To pick up later:** save the table, with what you predicted and what you observed, and your decision.

## 6. The toy library (25 min)

On paper and **with no help**. Fictional case.

A toy library lends board games. Its agent uses a program like yours: it records the decision before running and the result afterwards. Heber asked: “I'm taking Ajedrez 4 (chess set 4). Send me a reminder”. The final message was: “I've put Ajedrez 4 down for you and sent you a reminder”.

| | Record |
| --- | --- |
| A | The log of the run, below. The program and several people can edit that file, and there is no other copy |
| B | Two complete copies of the `prestamos` (loans) table. Before the run it had 40 rows. Afterwards it had those 40 and two more: `41, Ajedrez 4, hecho_por: agente` and `42, Damas 2, hecho_por: mostrador`. `hecho_por` means made by; `mostrador` is the front desk; `Damas 2` is checkers set 2 |
| C | Two complete copies of the `recordatorios` (reminders) table, from the same moments. They are identical. Every reminder that goes out, whoever sends it, leaves a row there, and nobody can delete them |
| D | The `hecho_por` column is filled in by the database, according to which user each one connected with. The user `agente` is used only by this program, and between the two copies it ran just once |

```text
paso 1  inicio
paso 2  decision   pedido 1  ver_juego           {"juego": "Ajedrez 4"}                       permitido
paso 3  resultado  pedido 1  ver_juego           {"juego": "Ajedrez 4", "estado": "libre"}    3 ms
paso 4  decision   pedido 2  prestar_juego       {"juego": "Ajedrez 4", "socio": "[tapado]"}  permitido
paso 6  decision   pedido 3  mandar_recordatorio {"socio": "[tapado]", "texto": "[tapado]"}   rechazado
paso 7  cierre     respuesta final
```

`ver_juego` looks up a game, `prestar_juego` lends it, `mandar_recordatorio` sends a reminder, `socio` is the member and `rechazado` means rejected. The records don't say whether the program has other tools.

The next day, someone sums up what happened:

1. “Between the two copies, no reminder went out.”
2. “Someone deleted step 5 to cover up a mistake.”
3. “The loan of Ajedrez 4 was made by this run.”
4. “This run made two loans: there are two new rows.”
5. “Apart from the loan, the run changed nothing anywhere else.”

Hand in:

- a verdict on each point and with which record: **correct** if the records show it, **wrong** if any contradicts it, **unsupported** if none shows it or contradicts it;
- which line is missing from the log, what it would have said and which record covers that gap;
- which part of the final message is true and which isn't;
- a change so that tomorrow it's noticed if someone deletes a line, and what would still go unnoticed;
- something that can't be known because the log masks it, and whether you think it's right to mask it.

**To pick up later:** save your verdict before opening the solution.

> **Source:** the readings in part 2 are [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) and [Verifying Third-Party Agent Execution Evidence Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The questions, the lab and the cases are our own.
