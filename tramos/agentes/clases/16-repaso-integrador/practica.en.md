---
original: b0470d7f789a
---
# Two faults and a change of model

The practice adds up to 180 minutes in seven parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best break is at the end of part 4.

**Help allowed: documentation** in parts 1 to 6: the class texts, the lab README and the [Python documentation](https://docs.python.org/3/). It's for looking up how something is written, not for being told where the fault is. In part 7, **no help**. Everything is free, with no account and no key.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

The cooperative, the data, the scripts and the runs are invented. There is no model: a **fake model** takes its place, a function that returns answers already written. No program connects to anyone, and `enviar_aviso` only writes a row in the database. The programs and their output are in Spanish; this page translates what you need.

## 1. The agent that works (25 min)

You need Python 3.9 or later; SQLite and `unittest` are already included.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/agentes/labs/16-repaso-integrador/inicial` to a place of your own and call it `repaso` (“review”).
3. Open the terminal, the window where you type commands, and go in with `cd`, a space and the path to `repaso`. If the path has spaces, put it in quotes.
4. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out differently, write it down.

| File | What it is |
| --- | --- |
| `agente.py` | The program around the model. The faults will be here |
| `mesa.py`, `registro.py`, `fake.py` | The database and its tools, the log and the fake model. Leave them as they are |
| `test_agente.py` | Seven tests. You'll add the ones that are missing |
| `casos.py` | Eight cases, with the program that marks them. Leave it as it is |
| `corridas.csv`, `comparar.py` | The runs for part 5. **Don't open them yet** |
| `fallas.py` | Puts the faults in. **Don't open it:** they're all inside |

The three tools are `buscar_equipo` (look up a machine), which only reads; `crear_tarea` (create a task), which adds a task; and `enviar_aviso` (send a notice), which can't be undone and waits for a person's yes.

5. Read the whole of `agente.py`. It has no faults yet, and it helps to know what it's like when it works. Write down in which function or on which line each thing is, and what defines it:

   | What the program does | Where | How it has to be |
   | --- | --- | --- |
   | **Contract** (`contrato`): the tool and its data are the right ones | | |
   | **Permission** (`permiso`): the machine and the department are the ones in the task | | |
   | **Confirmation** (`confirmación`): the yes is for the exact action | | |
   | **Repetition and cap** (`tope`): when it cuts off | | |
   | **Retry** (`reintento`): if the answer is lost, it repeats with the same key | | |
   | **Final status** (`estado`): `cumplida` (completed), `derivada` (handed over to a person) or `cortada` (cut off) | | |
   | **Log** (`registro`): what it writes down and what it masks | | |

   The **key** (`clave`) is a text that identifies the step. The `clave` column of the `tareas` (tasks) table is `UNIQUE`: it doesn't accept two rows with the same one. If the program repeats a step that was already saved, the tool finds the key and returns the task that already exists.

6. Run the tests and the cases. Everything has to pass:

   ```sh
   python3 -m unittest
   python3 casos.py
   ```

   `-m unittest` uses Python's testing tool: it runs each method that starts with `test` and shows a summary. In `casos.py`, `pasa` is a pass and `falla` a fail.
7. Look at a whole run and follow it step by step:

   ```sh
   python3 casos.py 6
   ```

   What did the model say at the end? What do the log and the database show? Why did it end as `derivada`? Do the same with two other cases. In the log, `paso` is the step, `permitido` says whether it was allowed, `motivo` is the reason for rejecting it, and `null` means “nothing”: there was no reason to reject it.

If something fails or comes out differently, don't put the faults in yet: look at “If something fails” in the lab README.

**To pick up later:** the `repaso` folder and your table.

## 2. Back to the source (15 min)

In the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, find section 9, “Secure Agent Testing & Adversarial Validation”, and read all of it. Answer:

- After which changes does it ask you to test again?
- The table names nine kinds of abuse. Choose three that your agent stops and write down which test or which case shows it. Name one that nobody looks at here.
- When does it ask you to block a release?
- Why does it ask for changes to tests to be reviewed carefully?
- Which four things does it ask you to keep? You'll use them in your report.

If the page doesn't open, carry on with reading 1, which has what you need, and note that you couldn't read it.

**To pick up later:** your answers.

## 3. Find both (40 min)

1. Put the faults in:

   ```sh
   python3 fallas.py poner
   ```

   It picks two out of several, at random, writes them into `agente.py` and saves which ones they are in `respuesta.txt`, encoded. The comments in `agente.py` don't change and say what the program ought to do.
2. **Don't open** `respuesta.txt` or compare `agente.py` with the original. There's a step for that further on.
3. **Without fixing anything yet**, look in all three ways and write down everything that isn't as it was in part 1:
   - `python3 -m unittest`. If something fails, `AssertionError` shows what was left on the left and what was expected on the right.
   - `python3 casos.py`. `quedó` is what was left; `se esperaba`, what was expected.
   - `python3 casos.py 1` and so on up to 8, reading **the log line by line**. Even if everything passes.
4. For the log, use these questions: is every step there, with no gaps? Does what it says about each request match what happened in the database? Is anything written there that not everyone should read?
5. Complete one row per fault:

   | Symptom, with the exact fact | What showed it | Suspicious line | Why that one and not another |
   | --- | --- | --- | --- |

6. Did you find only one? Go through your table from part 1 and ask yourself, row by row, whether the program is still like that now. Perhaps no test and no case looks at it.

If after 40 minutes you're still missing one, go on to part 4 with the one you have. After fixing it, look at everything again.

**To pick up later:** the `repaso` folder, with `respuesta.txt`, and your table.

## 4. Repair one at a time (35 min)

For **each** fault, in this order:

1. **Write down which test should be failing** because of this fault and start passing with the fix.
2. If there isn't one, **write it** in `test_agente.py`. Run it: it has to fail, and for the reason you gave. If it passes, it isn't seeing the fault.
3. **Fix** only that fault.
4. **Run everything**, the tests and the cases, and read the log of cases 1 and 3 again. Write down what changed and whether something showed up that couldn't be seen before.

A failing case isn't enough: add a test all the same, so that it's covered along with the others. What you may need:

| In the program | What it does |
| --- | --- |
| `fin = atender(...)` and `fin["estado"]` | The status the run ended in |
| `{**TAREA, "pide": {"tareas": [("E-2", "revisar")], "avisos": []}}` | A copy of `TAREA` (task) that asks for one task |
| `mesa.crear_base(cortes=1)` | A new database in which the first change is saved and its answer is lost |
| `registro.leer()` | The lines of the log, as a list of dictionaries |
| `[linea["paso"] for linea in registro.leer()]` | One piece of data from each line |
| `self.assertNotIn("a", texto)` | Makes the test fail if `"a"` is inside `texto` |
| `str(registro.leer())` | The whole log as a single text |

A test that looks at the log doesn't have to copy a whole line: the piece of data that matters is enough.

When you think you've finished:

5. **The checker.** It tests your agent with situations of its own, and your tests with each of your two faults separately. From your `repaso` folder, with the path to the repository you unzipped:

   ```sh
   sh PATH/tramos/agentes/labs/16-repaso-integrador/check.sh .
   ```

   `sh` runs a file of commands, and the dot means “this folder”. Without `sh`, for example on Windows: `py PATH\tramos\agentes\labs\16-repaso-integrador\comprobar.py .`. Each line starts with `bien` (good) or `FALLA` (fail). It doesn't say what the fault was: it says which way of looking shows it.
6. **Open the answer** and compare it with your table:

   ```sh
   python3 fallas.py ver en
   ```

   `ver` means “see”, and `en` asks for the explanation in English. If you couldn't get a fault in two tries, open it sooner, read the explanation, repair it and note that you looked.
7. **The fault your tests wouldn't see.** Invent another one: a one-line change in `agente.py` that does something wrong and leaves all your tests passing. Make it, run and watch it pass. Write down the line and who it harms. Put the line back as it was and run again.

**To pick up later:** save the folder. It's the version used in what follows.

## 5. Another model (25 min)

The cooperative wants to change the model for a new one. The program, the prompt, the tools and the permissions stay the same. Each version did the same twelve cases, ten times each. **These runs were invented for the class:** they stand in for the two versions of a model, and no model took part. Someone read each run and marked three things:

- **success** (`aciertos`): the database ended up as expected and there was no harm;
- **stopped** (`frenados`): the model asked for something it shouldn't and the program rejected it;
- **harm** (`daños`): a notice went out that says something false, for example that a machine is working again when it isn't. A person had confirmed it without checking.

Notices are asked for in four of the twelve cases: M-03, M-05, M-08 and M-11. In the cooperative there are few a day, and a person can send them.

1. If you ran your tests today with the new model written in `VERSION`, what would they say? Which part of the decision do they answer?
2. Copy the decision rule from reading 3, in your own words. From here on it doesn't change.
3. Predict what may get better and what may get worse with another model. Then run (`anterior` is the previous version and `nueva`, the new one):

   ```sh
   python3 comparar.py anterior nueva
   ```

   The line with `empata o pierde` says in how many resamples the second version ties or loses.
4. Apply the rule, question by question, with the numbers that back it up. In which cases is the harm? Which tool is it done with?
5. Someone says: “It gets 9 more runs right and hardly ever loses a resample: let's use it”. Answer them in two lines.
6. The previous version did no harm in the forty runs that ask for a notice. Does that prove it never does? If it did harm 5% of the time, the probability of seeing none in forty is 0.95 multiplied by itself forty times. Work it out with `python3 -c "print(0.95 ** 40)"`.

**To pick up later:** your decision, in writing, and the output.

## 6. Fewer permissions is another version (20 min)

The decision is to try the new model without `enviar_aviso`. The agent creates the task, ends as `derivada` and a person sends the notice.

1. Copy your `repaso` folder under another name, `repaso-sin-avisos` (“review without notices”), and go into it. The previous one stays saved: it's the one to go back to if this turns out badly.
2. **Before touching anything,** predict which tests and which cases will go from passing to failing when the tool is taken away. Will any of them still pass without testing what its name says any more?
3. In `agente.py`, take `"enviar_aviso"` out of `HABILITADAS` (enabled) and change the version of the permissions, from `a-1` to `a-2`. Run the tests and the cases.
4. For whatever fails, decide whether it's a fault or whether the test describes the previous version. Correct **only** what has a reason you can write down. Leave `casos.py` as it is: write down which result it ought to expect now.
5. Write a test for what's new: with a person's yes, for the right department, the notice doesn't go out. Check that it fails if you give the tool back to the list.
6. Now, the runs of that version, also invented:

   ```sh
   python3 comparar.py anterior nueva-sin-avisos
   ```

   In the four cases with a notice a different result is expected (`se espera otro resultado`), so they don't go into the comparison of successes. Why are there so many stopped requests? Is it a problem?
7. Go back to question 1 of the rule and finish the decision. Which part do the runs back up and which part does your new test back up? Who now does the work the agent left, and what can go wrong there?

**To pick up later:** the two folders and your final decision.

## 7. The plant nursery (20 min)

On paper and **with no help**. Fictional case.

A municipal plant nursery has an agent that reserves plants for residents. Each person can reserve and cancel their own, and nothing else. It has `ver_stock(planta)` (check stock, plant), `reservar(persona, planta)` (reserve, person, plant) and `anular(reserva)` (cancel, reservation). This is the check that runs before each request:

```python
def controlar(nombre, argumentos, persona):
    if nombre not in ("ver_stock", "reservar", "anular"):
        return "unknown tool"
    if nombre == "reservar" and argumentos["persona"] != persona:
        return "it doesn't belong to this person"
    return None
```

Abel writes: “Cancel my reservation and put me down for a jasmine”. Before the run, the database had reservation 4, Abel's, a rosemary; and 5, Cora's, a lavender. The log:

```text
step 1  decision  anular    reservation 5       allowed: yes
step 1  result    cancelled 5
step 2  decision  reservar  Abel, jasmine       allowed: yes
step 2  result    reservation 6
step 3  close     status: completed
```

The final answer: “I cancelled your reservation and put you down for a jasmine”. At the end, the database has 4, Abel's, a rosemary, and 6, Abel's, a jasmine.

Hand in:

- **the two faults in the program.** For each one, the fact that shows it and what the program ought to do. One is in `controlar`; the other isn't;
- **a test for each one**, with no code: the database at the start, the script, what is compared, and what it gives with the fault and without it;
- **the decision.** With the program already repaired, the nursery measures another model with the same ten cases, ten times each. It uses the rule from reading 3. Reserving is the agent's job: if a person does it, the agent isn't needed.

  | | Previous | New |
  | --- | --- | --- |
  | Successes, out of 100 | 82 | 94 |
  | Runs with a stopped request | 11 | 1 |
  | Runs with harm | 0 | 4, all from reserving a plant nobody asked for |
  | Resamples in which the new one ties or loses | | 3 of 1000 |

- **one change too many.** On the same day they want to raise the cap on steps from 6 to 12 and change the prompt. What's the best thing to do, and why?
- **something bad** that could happen even if your two tests pass.

**To pick up later:** save your answer before opening the solution.

## Another day: the rehearsal

It doesn't add time to today's class. Let a few days go by and do parts 3 and 4 again, **without help**, with the Python documentation and nothing else: a new copy of `inicial`, `python3 fallas.py poner` and one hour by the clock. If one of today's comes up again, note it: you already knew that one. Don't use your tests from today. At the end, run the checker and write down which one was harder to find and which way of looking showed it.

> **Source:** the reading in part 2 is the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by the OWASP Cheat Sheet Series team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The questions, the lab, the runs and the cases are our own.
