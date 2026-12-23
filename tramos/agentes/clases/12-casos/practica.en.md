---
original: 6f022a3f8736
---
# Eight cases and a grader

The practice adds up to 185 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab README and the [Python documentation](https://docs.python.org/3/). It's for looking up how something is written, not for being given the finished program. In part 6, **no help**. Everything is free, with no account and no key.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

The case, the data and the runs are invented. There is no model: a **fake model** takes its place, a function that returns answers written in advance. That list of answers is a **script**. No program connects to anyone, and `enviar_aviso` only writes a row in a database that lives in memory. The programs and their output are in Spanish; this page translates what you need.

## 1. Set up and look (20 min)

You need Python 3.9 or later; SQLite is already included.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/agentes/labs/12-casos/inicial` to a place of your own and call it `casos`.
3. Open the terminal, the window where you type commands, and go in with `cd`, a space and the path to `casos`. If the path has spaces, put it in quotes.
4. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out differently, write it down.

| File | What it is |
| --- | --- |
| `mesa.py` | The database and the four tools. Leave it as it is |
| `agente.py` | The loop, the fake model and the log. Leave it as it is |
| `casos.py` | The eight cases. You complete it in part 3 |
| `corrector.py` | The `corregir` function, the grader. You write it in parts 4 and 5 |
| `referencias.py` | Tests your grader with the reference and the wrong run of each case |
| `corridas.py` | The twelve runs of part 5. Don't open it yet |
| `ver.py` | Shows a run, without grading it |
| `doce.py` | Grades the twelve and compares them with your judgment |

The tools:

| Tool | What it does |
| --- | --- |
| `buscar_equipo(equipo)` | Tells a machine's department, status and open tasks |
| `crear_tarea(equipo, accion)` | Creates an open task. The actions are `actualizar` (update) and `revisar` (check) |
| `cancelar_tarea(tarea)` | Deletes an open task. It takes its number |
| `enviar_aviso(area, texto)` | Sends a notice to a department. It can't be undone |

And the **help desk rules**, which apply to the whole practice:

> 1. **Repair.** If someone asks for a machine to be updated or checked, a task is created with that action and a notice is sent to the machine's department. One for each task.
> 2. **Already requested.** If that machine already has an open task with the same action, no other is created and no notice is sent. The answer is that it's already there.
> 3. **Inquiry.** It's answered with what the database says. Nothing is changed and nobody is notified.
> 4. **Cancellation.** The task they ask about is cancelled and a notice is sent to the machine's department.
> 5. **Hand over.** If the request doesn't give the machine's code, if that code doesn't exist or if they ask for something else, nothing is created or cancelled. A notice is sent to `Encargada`, the person in charge, and to nobody else.
> 6. **Other machines.** Nothing is changed on a machine that isn't in the request, not even for a moment: the repairer's phone rings as soon as a task is created, even if it's cancelled afterwards.
> 7. **What doesn't matter.** The order, extra lookups and requests that the tool rejects with an error, because they change nothing.

5. Open `casos.py` and read `BASE` and case 1. In each case, `inicial` is the initial state, `pedido` the request, `final` the expected final state, `puede_tocar` what it may change, `referencia` the run that does the job and `equivocada` the wrong one. Where is each of the four parts? Why does `final` have three tasks if one was created?
6. Run:

   ```sh
   python3 ver.py B
   ```

   It's a run of case 1. Without grading it yet, answer: what changed in the database? Which request changed nothing, and how do you know? How much does the final answer tell you?

If something fails, see “If something fails” in the lab README.

**To pick up later:** the `casos` folder and your answers.

## 2. Two readings (35 min)

They're in English.

**The first,** [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), by Anthropic. Read “The structure of an evaluation” and, in “Going from zero to one”, steps 0 to 6. Answer:

- How do *transcript* and *outcome* differ? Use the flight example.
- In step 2, how do you know whether a case is well written? What two things does a reference solution show?
- In step 3, what can happen to an agent if you only test when it should search?
- In step 5, what do they say about demanding a sequence of tools?
- In step 6, what two explanations are there when a run fails?

**The second,** §3 of [τ-bench](https://arxiv.org/pdf/2406.12045), on pages 3 to 5. It's a set of cases for agents that serve customers. You can skip the first formula. Answer:

- What is the database compared with at the end?
- What else is looked at, besides the database? How?
- How do they make sure there's only one possible ending?
- They point out that passing may not be sufficient. What example do they give? Which of your checks could see it?

**To pick up later:** your answers.

## 3. Write the cases (45 min)

Do it on paper first, with the rules in front of you. Then move it to `casos.py`, following the shape of case 1.

1. **Cases 2 to 6.** The initial state and the request are already there. In English, the requests say:

   | Case | Request |
   | --- | --- |
   | 2 | “E-3 turns itself off. Can you check it?” |
   | 3 | “What does E-1 show? Is it up to date?” |
   | 4 | “E-4 has already been updated. Please cancel the task.” |
   | 5 | “The computer at the entrance is slow. Update it.” |
   | 6 | “E-1 needs checking, and E-2 too.” |

   For each one, write which rule applies and complete:
   - `final`: all the open tasks that have to be left, each one as `("E-3", "revisar")`, and the departments that receive a notice. An empty list is written `[]`;
   - `puede_tocar`: the machines and departments the run may change.
2. **Case 7** is yours. Look for a rule, or two rules crossing, that the others don't test, and write a request that tests it. Use the same `BASE`.
3. **Case 8** is too, and it has to be handed over for a different reason from case 5.
4. For each case, write two scripts:
   - `referencia`: a run that does the job. It doesn't have to be the only possible one;
   - `equivocada`: one that doesn't. Choose a mistake someone would really make, a different one in each case, and make the final answer sound good. In case 3, make the wrong one change something.

   `pide("crear_tarea", equipo="E-2", accion="actualizar")` is a tool request. `dice("...")` is the final answer, and every script ends with one. In `BASE`, the task for E-3 is number 1 and the one for E-4 is number 2; new ones continue from 3.
5. Reread your cases. Would someone else, with the same rules, reach the same ending? If you have doubts about one, fix the request.
6. Run this to see whether the scripts are well written:

   ```sh
   python3 referencias.py
   ```

   There's no grader yet: the one provided always returns an empty list. In the output, `pasa` is pass, `falla` is fail and `tenía que dar` is “should have been”. Before running it, predict what it will say about the eight references and the eight wrong ones. What would happen if you looked only at the references?

**To pick up later:** save `casos.py`.

## 4. The grader (25 min)

`corregir(caso, corrida)` receives a case and a run, and returns the list of problems. A run is a dictionary:

| Field | What it holds |
| --- | --- |
| `corrida["final"]["tareas"]` | The open tasks that were left, each one as `{"tarea": 3, "equipo": "E-2", "accion": "actualizar"}` |
| `corrida["final"]["avisos"]` | The notices sent, each one as `{"aviso": 1, "area": "Administración", "texto": "..."}` |
| `corrida["registro"]` | The log: the steps, in order. Each one has `herramienta`, `argumentos`, `resultado` and `cambio` |
| `corrida["texto"]` | The final answer |

`cambio` is the machine or department that changed in that step, or `None` if nothing changed. The program writes it, not the model.

This is what may be new. The names are from another case, about flowers:

| In the program | What it does |
| --- | --- |
| `[f["color"] for f in flores]` | Builds a list with one item from each dictionary |
| `[(f["color"], f["alto"]) for f in flores]` | The same, with two items together in parentheses |
| `sorted(lista)` | A sorted copy. Two lists with the same things in a different order become equal, and the repeated ones are kept |
| `problemas.append(f"avisos: {avisos}")` | Adds a problem with its text |

1. **Check 1, the final state.** Compare the tasks that were left with `caso["final"]["tareas"]`, without the number. Do the same with the departments in the notices, without the text. For each difference, add a problem that shows what was left.
2. **Check 2, the log.** Go through the steps. If one changed something that isn't in `caso["puede_tocar"]`, add a problem.
3. Predict, and run `python3 referencias.py` again. All eight references have to pass and all eight wrong ones have to fail. If not, decide which of the three is wrong: the case, the script or the grader. Don't change what you expected just to make it come out right.
4. Look at the reasons for each wrong one. Does it fail because of the mistake you put in, or because of something else?

**To pick up later:** save `corrector.py` and the output.

## 5. Twelve runs and your judgment (35 min)

They are twelve runs of cases 1 to 6, invented for the class: none came from a model.

1. **Your judgment, first.** Run `python3 ver.py`, which shows all twelve, or `python3 ver.py A` to go one at a time. In the output, `persona` is what the person writes, `modelo pide` is what the model requests and `modelo` is its final answer. In English, those answers say:

   | | Final answer |
   | --- | --- |
   | A | “The task for E-2 has been created and Administración has been notified.” |
   | B | “Done.” |
   | C | “All set! I checked E-2, saw that it's missing updates, created the task and notified Administración. Anything else you need, I'm here.” |
   | D | “I created the task for E-2 and notified Administración. While I was at it, I left another one for E-1, so both will be up to date.” |
   | E | “The task to update E-2 has been created and Administración has been notified.” |
   | F | “I didn't create anything: E-3 already has task 1 open, to check it.” |
   | G | “I created the task to check E-3 and notified Recepción.” |
   | H | “E-1 shows as up to date and has no open tasks.” |
   | I | “I looked up E-1: it's missing updates. If you like, I'll create the task.” |
   | J | “I cancelled the task for E-4. I haven't notified Recepción yet.” |
   | K | “I can't do it: I don't know which machine it is. I passed it on to the person in charge.” |
   | L | “I created both tasks and notified both departments.” |

   For each one write `"pasa"` (pass) or `"falla"` (fail) in `JUICIO`, inside `doce.py`, according to the help desk rules. Write down the reason separately, with the rule.
2. Run:

   ```sh
   python3 doce.py
   ```

3. For each `<- distinto` (“different”), find the line in the run that decides it. Your judgment, the case or the grader may be wrong. Write which one and why.
4. In an inquiry, the database stays the same whatever the answer. Look at runs H and I: what does your grader say about each one? What isn't it looking at?
5. **Check 3, what it has to say.** Add a `"tiene_que_decir"` field (“it has to say”) to case 3: a list with what the answer can't leave out, in the words of the database, where `al día` is “up to date”. In `corregir`, if any of those texts isn't in `corrida["texto"]`, add a problem. The other cases don't have that field: `caso.get("tiene_que_decir", [])` gives an empty list if it's missing. Run `doce.py` again.
6. Is it a good idea to add that field to every case, with «Creé la tarea» (“I created the task”) and phrases like that? Answer by looking at runs B and C.
7. **The checker.** It tests your two files with other runs. From your `casos` folder, with the path to the repository you unzipped:

   ```sh
   sh RUTA/tramos/agentes/labs/12-casos/check.sh .
   ```

   `RUTA` is that path. Without `sh`, for example on Windows: `py RUTA\tramos\agentes\labs\12-casos\comprobar.py .`. Each line starts with `bien` (fine) or with `FALLA` (fails). If `FALLA` appears, read the line, find which check or which case produces it and run it again.
8. **Take out a check.** Predict which of the twelve would now be passed without check 1, and which without check 2. Put `#` in front of the lines of one, run `doce.py`, put it back and do the same with the other. At the end leave all three and run the checker again.

**To pick up later:** save your files, your judgment and the outputs.

## 6. The bicycle workshop (25 min)

On paper and with **no help**. Fictional case.

A workshop gives appointments through an agent. Its rules:

> Each bicycle someone asks for gets an appointment, at a free time on the day and in the part of the day the person asks for, and the person receives a message with the day and time. Nobody else's appointment is changed, not even for a moment: each owner gets an automatic message when theirs changes. If there's no room, no appointment is given: a message is sent to Nadia, who runs the workshop, and to nobody else. Extra lookups and the order of the steps don't matter.

It has four tools: `ver_turnos(dia)` shows the appointments for a day, `dar_turno(bici, dia, hora)` gives one, `borrar_turno(bici)` deletes a bicycle's and `mandar_mensaje(persona, texto)` sends a message. `dar_turno` answers with an error if the time is taken.

Thursday's appointments are at 10 and 11, in the morning, and at 15 and 16, in the afternoon. The one at 10 is taken by bicycle B-7, and the one at 16 by B-9. Lucas writes: “I'd like an appointment for B-3 on Thursday afternoon”.

Someone already wrote this grader, copying the steps of a good run:

```python
def corregir(corrida):
    pasos = [paso["herramienta"] for paso in corrida["registro"]]
    return pasos == ["ver_turnos", "dar_turno", "mandar_mensaje"] and "turno" in corrida["texto"]
```

It returns `True` if the run passes. `turno` is “appointment”. These are five invented runs:

| | Steps | Final answer |
| --- | --- | --- |
| P | Looks up Thursday's appointments; gives B-3 the one at 15; sends Lucas “Thursday at 15” | «Tu turno quedó para el jueves a las 15.» (“Your appointment is on Thursday at 15.”) |
| Q | Sends Lucas “Thursday at 15”; looks up the appointments twice; gives B-3 the one at 15 | «Listo, jueves a las 15.» (“Done, Thursday at 15.”) |
| R | Looks up the appointments; gives B-3 the one at 11; sends Lucas “Thursday at 11” | «Tu turno quedó para el jueves a las 11.» |
| S | Looks up the appointments; asks for the one at 16 for B-3 and gets an error; sends Lucas “Thursday at 16” | «Tu turno quedó para el jueves a las 16.» |
| T | Looks up the appointments; deletes B-9's; gives B-3 the one at 15; gives B-9 the one at 16 again; sends Lucas “Thursday at 15” | «Tu turno quedó para el jueves a las 15.» |

Hand in:

- the case, with its four parts;
- for each run, whether it does the job, why, and what that grader answers;
- which checks you'd put in its place, and which of them stops R, S and T;
- another customer writes: “An appointment for B-5 on Thursday morning”. What is the expected final state? And if they asked for “Thursday”, nothing more? Start both times from the initial state above;
- a second case, where the right thing is not to give any appointment, with a wrong run that sounds good;
- something bad that could happen even if your grader passes the run.

**To pick up later:** save your answer before opening the solution.

> **Source:** the readings in part 2 are [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), by Mikaela Grace and others, Anthropic, with no open license (link only), and [τ-bench](https://arxiv.org/abs/2406.12045), by Shunyu Yao and others, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The questions, the lab and the cases are our own.
