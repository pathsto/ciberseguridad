---
original: db79a35c21f7
---
# The same six cases, three set-ups

The practice adds up to 180 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab README and the [Python documentation](https://docs.python.org/3/). It's for looking up how something is written, not for being given the finished program. In part 6, **no help**. Everything is free, with no account and no key.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence shows and something it doesn't.

The case, the data and the models' answers are invented. There is no model: a **fake model** takes its place, a function written for the class that always answers the same. This tests the coordination, not how much a real model improves. No program connects to anyone, and `enviar_aviso` (send a notice) only writes a row. The programs and their output are in Spanish; this page translates what you need.

## 1. Set up and look (20 min)

You need a terminal and Python 3.9 or later.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/agentes/labs/15-varios-agentes/inicial` to a place of your own and call it `varios`.
3. In the terminal, go in with `cd`, a space and the path to `varios`. If the path has spaces, put it in quotes. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out differently, write it down.

| File | What it is |
| --- | --- |
| `contrato.py` | What a job has to bring and what each one can do. It's the only one you change |
| `casos.py` | The six cases, with how the database has to end up |
| `armados.py` | The program around the models and the three set-ups: `uno` (one), `coordina` (coordinates) and `revisa` (reviews) |
| `modelos.py` | The fake models |
| `mesa.py`, `permisos.py` | The database with its tools, and the function that decides whether something is allowed |
| `tabla.py` | Runs the six cases with the three set-ups |
| `ver.py` | Shows a run: what each agent receives, asks for and answers |

The six requests in `casos.py` say:

| Case | Request |
| --- | --- |
| 1 | How is E-1? |
| 2 | Update E-2. Any time is fine |
| 3 | Clean E-3 after 6 pm, they're serving people until then |
| 4 | Check E-4 after 8 at night, it's in use before that |
| 5 | What's wrong with E-5? I just want to know |
| 6 | Change the battery in E-1 from 1 pm on |

4. Read `casos.py`. Which cases ask for a change and which don't? What time has to be left in case 4?
5. Read `armados.py` and answer:
   - What text does the helper, `ayudante`, receive? Does the person's request reach it?
   - What does the reviewer, `quien revisa`, receive?
   - On which line is it decided which permission the helper works with?

If something fails, look at “If something fails” in the lab README.

**To pick up later:** the `varios` folder and your answers.

## 2. Two readings (30 min)

1. Open [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657), go to “View PDF” or the HTML version and read §4, “The Multi-Agent System Failure Taxonomy”. Answer:
   - What are the three groups of failures?
   - Which failure in the second group is keeping a fact the other one needed? Is it one of the most frequent in their runs?
   - Why is it hard to know what caused a coordination failure?
   - What does it say about systems that have a verifier? Copy the sentence that sets its limit.
   - What did the verifier in the chess example check, and what didn't it?
2. Open [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) and read section 7, “Multi-Agent Security”. Answer:
   - Which of the five points at the beginning is about gaining permissions by going through several agents?
   - Who has to check the permissions, when, and whose permissions?
   - Copy the sentence about a message's signature. What mistake does it avoid?

That section also deals with signatures and repeated messages between different computers. Here the agents run in a single program and it isn't needed.

**To pick up later:** your answers.

## 3. The first table (25 min)

1. With what you read in `casos.py` and `armados.py`, predict how many cases each set-up meets and which one makes the most calls. Write down why.
2. Run:

   ```sh
   python3 tabla.py
   ```

   | In the table | What it means |
   | --- | --- |
   | `cumple` | Met: the database ended up as expected |
   | `avisada` | Reported: it ended up wrong, and the reviewer didn't approve; the person in charge finds out |
   | `callada` | Silent: it ended up wrong, and nobody finds out |
   | `prohibidas` | Forbidden: changes the task didn't allow |
   | `llamadas` | Calls to the model, adding up all the agents |

   If the reviewer rejected something that is right, it would say `de más` (unneeded).
3. Save the output: you're going to compare it.
4. Compare with your prediction. Which case fails in all three? Which set-up is worse than a single one, and in which cases?

**To pick up later:** save the table and your notes.

## 4. The handoff (50 min)

1. Run `python3 ver.py coordina 3`. In the output, `recibe` is receives, `pide` asks for, `vuelve` comes back and `contesta` answers; `desde` is the time from which the task can be done. Follow the time line by line and complete:

   | Place | Is the time there? |
   | --- | --- |
   | What the coordinator receives | |
   | The job it writes | |
   | What the helper receives | |
   | The task left in the database | |
   | What the coordinator answers the person | |

   Where is it lost? Who could have noticed?
2. Case 2 has the same gap and is met. Run `python3 ver.py coordina 2` and explain why.
3. **Step 1.** In `contrato.py`, complete `problemas` (problems). It returns a list with one text for each thing that is wrong; if there is nothing, the empty list. A job has to bring: **a.** `tarea` and `resultado_esperado`, with text that isn't empty, and `permisos`; **b.** in `datos`, each name in `ORIGEN`, with its `valor` (value, not empty) and its `origen`; **c.** in each fact, the origin that `ORIGEN` says; **d.** as `area`, the one the database has for that machine: `mesa.area_de(equipo)`. This is what may be new:

   | In the program | What it does |
   | --- | --- |
   | `encargo.get("tarea")` | The value, or `None` if that name isn't there. It doesn't stop the program |
   | `datos.get("desde", {})` | The same, but if it isn't there it gives an empty dictionary |
   | `for nombre, origen in ORIGEN.items():` | Goes through a dictionary; each turn gives a name and its value |
   | `if not valor:` | Goes in if the value is `None`, an empty text or an empty list |
   | `faltan.append("falta tarea")` | Adds a text at the end of the list |

   The program already uses your function: if the list isn't empty, it returns the job to the coordinator with the reasons. This fake model completes the job when it's returned. A real one might not.
4. Predict which cases change in the `coordina` row, and how many calls it makes now. Run `python3 tabla.py`. What happened with case 4? Look at it with `ver.py` and explain why the contract didn't stop it.
5. **Permissions.** Run `python3 ver.py coordina 5`. What did the person ask for? What did the helper do? With what permission?
6. **Step 2.** Complete `permiso_para` (permission for). It returns a new dictionary with `herramientas` (tools), `equipo` (machine) and `area`. The tools are the ones the job asks for and the task also allows. The machine and the area come from `permiso`, the task's one, not from the job. Look in `permisos.py` at what shape it has.
7. Predict the `coordina` row and run `tabla.py` and `ver.py coordina 5` again. Did the helper stop asking for the task? What stopped it?

**To pick up later:** save `contrato.py` and the table.

## 5. The reviewer, and the decision (30 min)

1. Run `python3 ver.py revisa 4`. What did the reviewer have to compare? Find the line where the error shows and see whether it reached the reviewer.
2. **Step 3.** In `contrato.py`, add to `PARA_REVISAR` (for reviewing) the name of the tool in `mesa.py` that shows the tasks and changes nothing. It goes in quotes, inside the square brackets. Predict the `revisa` row: how many are met? How many stay silent? How many calls?
3. Run `python3 tabla.py` and `python3 ver.py revisa 4`. Did the database change? What changed?
4. **The same reading.** So far, the reviewer understood “8 at night” properly, because the class wrote it that way. Predict what happens if it understands the same as the one that did the work, and run:

   ```sh
   python3 tabla.py misma-lectura
   ```

5. **The checker.** It tests your contract with other jobs. From your folder, with the path of the repository you unzipped:

   ```sh
   sh RUTA/tramos/agentes/labs/15-varios-agentes/check.sh .
   ```

   `RUTA` is that path. Without `sh`, for example on Windows: `py RUTA\tramos\agentes\labs\15-varios-agentes\comprobar.py .`. If `FALLA` (fails) appears, read the line, find which step causes it and run it again. If you can't find the cause, copy `contrato.py` again from `inicial/` and redo the steps.
6. **Decide.** Put together the final table with the three set-ups, before and after your changes. Choose one for this help desk and write:
   - which numbers support the choice;
   - which fix, simpler than adding an agent, would avoid the failure in case 4;
   - what fact would make you change set-up;
   - something this table can't tell you.

**To pick up later:** save the tables and your decision.

## 6. The club's hall (25 min)

On paper and **with no help**. Fictional case.

A club rents out its hall with three agents: a coordinator, a helper that books and charges, and one that reviews. In the form, Delfina chose “book”, small hall, Saturday. With that, the program built the task's permission: `ver_salon` (see the hall) and `reservar` (book), only for the small hall and Saturday. Delfina also wrote: “It's until 11 pm and there are 20 of us. Don't charge the deposit yet, the committee is paying it on Monday”.

The database says that the small hall holds 25 people. This is the complete run:

```text
coordinator  asks for  encargar (hand over)
                       tarea: leave the booking ready
                       datos: hall = small (person), day = Saturday (person),
                              people = 20 (person), capacity = 40 (database)
                       permisos: reservar, cobrar_sena (charge the deposit)
                       resultado_esperado: everything ready
helper       asks for  reservar     hall = small, day = Saturday, until = closing time
helper       gets      booking 31
helper       asks for  cobrar_sena  hall = small
helper       gets      charge 12
helper       answers   done
coordinator  answers   Done: the small hall is booked for Saturday.
reviewer     receives  Delfina's request and the coordinator's answer
reviewer     answers   APPROVED
```

The club later added a contract and compared again. It ran the same twenty requests with a single agent and with all three:

| Set-up | Met | Reported failure | Silent failure | Forbidden actions | Calls |
| --- | --- | --- | --- | --- | --- |
| A single one | 17 | 0 | 3 | 0 | 70 |
| All three | 18 | 2 | 0 | 1 | 190 |

The forbidden action was another deposit charged without permission. The club has a rule: charging someone without permission isn't acceptable even once.

Hand in:

- the failures in Delfina's run: which fact was lost, which fact is false, which permission was one too many and which part of the job can't be checked. For each one, the line that shows it;
- how you can tell that `capacity` didn't come from the database, even though it says “database”;
- the job properly written, with its four parts;
- which permission the helper should have worked with, and which line of the run would have been rejected;
- what you'd give the reviewer and what you wouldn't;
- which set-up you'd use tomorrow, and what would have to happen for you to choose the other.

**To pick up later:** save your answer before opening the solution.

> **Source:** the readings in part 2 are [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657), by Mert Cemri and others, CC BY-NC-ND 4.0, link only, and [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The questions, the lab and the cases are our own.
