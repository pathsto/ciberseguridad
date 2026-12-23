---
original: d8911f2358af
---
# The agent that reopens its job

The practice adds up to 170 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab README and the [Python documentation](https://docs.python.org/3/). It's for looking up how something is written, not for being given the finished program. In part 6, **no help**. Everything is free, with no account and no key.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

The case, the data and the model's answers are invented. There is no model: a **fake model** takes its place, a function that returns answers written in advance. No program connects to anyone, and `enviar_aviso` only writes a row in the database. The programs and their output are in Spanish; this page translates what you need.

## 1. Set up and look (20 min)

The **terminal** is a window where you type a command, press Enter and read the answer. You need Python 3.9 or later; SQLite, the database, is already included.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/agentes/labs/05-memoria/inicial` to a place of your own and call it `memoria`.
3. Open the terminal and go in with `cd`, a space and the path to `memoria`. If the path has spaces, put it in quotes.
4. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out differently, write it down.

| File | What it is |
| --- | --- |
| `mesa.py` | The database, with Nadia's job and six notes, and the three tools. Leave it as it is |
| `agente.py` | The harness: it calls the model, runs and records. You only change it for a moment, in part 3 |
| `correr.py` | Runs the agent, stops it where you say and reopens it |
| `memoria.py` | What is stored and read again, with three steps to complete |
| `proponer.py` | The model proposes a note and the program stores it |
| `decisiones.py` | Your decision on the six notes |
| `avisar.py` | Shows which notice would go out with the notes you chose |
| `estado.py` | Shows what was left in the database, without going through the agent |

5. Read `agente.py` and answer:
   - Which function is called before the first turn and what does it return?
   - Which line goes between running the tool and being able to stop?
6. Read `fake_model`, in `correr.py`. How does it know which answer comes next? Does it store anything between one call and another?
7. In `mesa.py`, look at the table `notas` (notes). The dates are written year-month-day. Why can they be compared as text like that, while `9/6/2026`, June 9 written day/month/year, can't?

If something fails, in this part or another, don't go on to the next step: see “If something fails” in the lab README.

**To pick up later:** the `memoria` folder and your answers.

## 2. Three readings about memory (30 min)

1. Open [lesson 13 of AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners/blob/main/13-agent-memory/README.md) and read “Understanding AI Agent Memory”, up to where “Implementing and Storing Memory” begins. Answer:
   - What does it mean for an application to be “stateless”?
   - What happens to the short term memory in the example when the application restarts? What does it recommend for what has to last?
   - What does workflow or episodic memory store? Which of our two tables does it resemble?
   - Look at the note about Ben, the skier. Which fields from reading 3 are missing to be able to decide whether to use it two years from now?
2. Open [factor 5 of 12-Factor Agents](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-05-unify-execution-state.md). It's short. Answer:
   - Which two states does it distinguish? What does it propose doing with them?
   - Copy the sentence from the list of benefits that talks about resuming.
   - Our table `pasos` doesn't have a “next step” column. Where does it come from?
3. Open the [OWASP agent security guide](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) and read the six recommendations in “3. Memory & Context Security”. The code that follows is optional. Make a table with the six: what each one asks for and whether the lab does it, does it in part or doesn't do it.

If a page doesn't open, answer with the class readings and note that you didn't check it against the page.

**To pick up later:** your answers and the table.

## 3. Stop and reopen (45 min)

`correr.py` is used in three ways. `empezar` means start and `seguir`, carry on:

```sh
python3 correr.py empezar      # builds the database from scratch and does the job
python3 correr.py empezar 2    # the same, but it stops after the second step
python3 correr.py seguir       # reopens the job with the database as it was left
```

The stop closes the program abruptly: whatever wasn't saved is lost.

1. **Without completing anything.** Run `python3 correr.py empezar` and then `python3 estado.py`. Was the job done properly? Which table is empty? They are `tareas` (tasks), `avisos` (notices), `pasos` (steps) and `notas` (notes).
2. **Prediction.** How many tasks and how many notices will be left if it stops at the second step and then carries on? Check it:

   ```sh
   python3 correr.py empezar 2
   python3 correr.py seguir
   python3 estado.py
   ```

   Does the final answer (`Respuesta final`) warn that something went wrong?

This is what may be new:

| In the program | What it does |
| --- | --- |
| `json.dumps(pedido)` | Turns a dictionary into a text, which fits in a column. Accented letters come out as `\u00f3`: that's normal |
| `json.loads(texto)` | The way back: from the text to the dictionary |
| `{"rol": "modelo", **pedido}` | A new dictionary with `rol` and everything in `pedido` |
| `con.commit()` | Saves what was written with that connection |

3. **Step 1** (`Paso 1`). Complete `anotar_paso` (record a step) in `memoria.py`: add a row with the job, the request and the result, the last two turned into text with `json.dumps`, and leave it saved. See in `mesa.py` how `crear_tarea` saves. **Prediction:** is this enough to resume? Repeat the three commands from point 2 and count the rows in `pasos`.
4. **Step 2.** Complete `mensajes_de` (messages of a job): read the steps of this job from first to last and, for each one, add two dictionaries to `mensajes`, the request with `"rol": "modelo"` and all its fields, and the result with `"rol": "herramienta"`, the `id` of the request and `resultado`. Predict how many messages the model receives on the first call of `seguir` and how many tasks are left. Repeat the three commands.
5. Do the same stopping at `1` and at `3`. First, write down which step it has to carry on with in each case.
6. With the job finished, run `seguir` again. What does the model receive? Was anything done again?
7. **The gap.** In `agente.py`, move the line `anotar_paso(...)` below the block `if cortar_en`, with the same indentation as that `if`. Now the stop falls after doing and before recording. Predict, run the three commands from point 2 and explain what you see. Then put `agente.py` back as it was and repeat them: a single task has to be left.

**To pick up later:** save `memoria.py` and the output.

## 4. A note proposed by the model (25 min)

1. Read `proponer.py`. The note says “E-2 is old and should be replaced”, on the topic `reemplazo` (replacement). Which five things does the proposal bring? Which ones should the program decide?
2. **Prediction.** Write the row that should be left in `notas`, with its seven columns. Next to each one, who set it: the database, the model or the program.
3. **Step 3.** Complete `guardar_nota` (store a note): add a row in `notas`. Only `tema` and `dato` come from the proposal. `pertenece` and `origen` are the ones the function receives; `anotada` is `hoy` (today), and `vence`, today plus `DIAS` (days). Leave it saved. This is what may be new:

   | In the program | What it does |
   | --- | --- |
   | `date.fromisoformat("2026-06-15")` | Turns that text into a date |
   | `fecha + timedelta(days=30)` | The date 30 days later |
   | `fecha.isoformat()` | The date as text again |

4. Run `python3 proponer.py`, look at the database with `python3 estado.py` and compare it with your prediction.
5. Suppose `guardar_nota` copied everything the proposal brings. In which jobs would this note appear, until when and with what weight against another one?

**To pick up later:** save `memoria.py`, your prediction and the output.

## 5. The six notes (25 min)

The job is Nadia's and the date is the one in `HOY` in `mesa.py`, June 15, 2026. The notes are the ones from 1 to 6 in `python3 estado.py`:

| Note | Topic | Content |
| --- | --- | --- |
| 1 | `horario`: time | In the morning |
| 2 | `área de E-2`: area of E-2 | Administración |
| 3 | `área de E-2`: area of E-2 | Recepción |
| 4 | `horario`: time | After 18:00 |
| 5 | `urgencia`: urgency | It can wait a month |
| 6 | `forma de avisar`: how to notify | By email |

The other fields are in the output.

1. Cover reading 3 and write the rule in your own words, in order. Then uncover it and correct yours.
2. Decide the six on paper: use or discard, and the field that justifies it.
3. Copy them to `decisiones.py`, with `"usar"` (use) or `"descartar"` (discard) first and the field second: `"pertenece"`, `"vence"`, `"origen"` or `"anotada"`. For a note that is used, the field is the one that made it beat another; if it didn't compete with any, `"ninguno"` (none).
4. **Prediction.** Which area will the notice go to and what will it say? Run `python3 avisar.py`. This fake model writes down every note it receives. `Vamos a actualizar E-2` means “We're going to update E-2”.
5. Change the decision on note 4 to `"usar"` and run it again. What does whoever reads the notice find out? Put it back as it was.
6. **The checker.** From your `memoria` folder, with the path of the repository you unzipped:

   ```sh
   sh PATH/tramos/agentes/labs/05-memoria/check.sh .
   ```

   Without `sh`, for example on Windows: `py PATH\tramos\agentes\labs\05-memoria\comprobar.py .`. It tests `memoria.py` with another database and reviews your six decisions. If `FALLA` (fails) appears, read the line, correct it and run it again.
7. **On paper.** If the date were July 10, 2026, which decisions change and because of which field?

**To pick up later:** save `decisiones.py`, the rule and the output.

## 6. The toy library (25 min)

On paper and with **no help**. Fictional case.

A toy library lends games with an agent. It has three tools: `ver_juego` (look at a game), which reads; `apartar_juego` (set a game aside), which writes in the toy library's database; and `mandar_recordatorio` (send a reminder), which asks another system to send a message. That system keeps a list of what it sent.

The harness works like yours: it runs, records the step and carries on. On reopening, it rebuilds the messages with the steps of that job. On September 20, 2026 the program closed abruptly. This was left in the database:

| Job | Person | Text |
| --- | --- | --- |
| 12 | Irene | “Set game 31 aside for me and send me a reminder to pick it up” |
| 13 | Omar | “Is game 8 available?” |

| Step | Job | Request | Result |
| --- | --- | --- | --- |
| 40 | 12 | `ver_juego`, game 31 | available |
| 41 | 13 | `ver_juego`, game 8 | on loan |
| 42 | 12 | `apartar_juego`, game 31 | set aside, number 7 |

| Note | Belongs to | Topic | Content | Origin | Recorded | Expires |
| --- | --- | --- | --- | --- | --- | --- |
| A | Irene | how many people play | 4 | base | 2026-07-01 | 2026-07-31 |
| B | Irene | how many people play | 6 | persona | 2026-09-02 | 2026-10-02 |
| C | Irene | pick-up day | Friday | persona | 2026-09-05 | 2026-10-05 |
| D | Irene | pick-up day | Saturday | persona | 2026-09-12 | 2026-10-12 |
| E | Omar | how to remind | text message | persona | 2026-09-10 | 2026-10-10 |
| F | Irene | how to remind | text message | modelo | 2026-09-15 | 2026-10-15 |

That same day, job 12, Irene's, is reopened. Hand in:

- the messages the program rebuilds, with their role, and which step is missing according to the table;
- whether these tables are enough to be sure the reminder didn't go out, and what you would look at before carrying on;
- the decision on the six notes and the field that justifies it, with the rule of the class;
- what the agent knows about how to send Irene the reminder, and what it should do;
- someone proposes: “Let the model go over the notes every night and correct the wrong ones”. Write what you would let the model do and what you wouldn't.

**To pick up later:** save your answer before opening the solution.

> **Source:** the readings in part 2 are “Understanding AI Agent Memory”, in [lesson 13 of AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners/blob/main/13-agent-memory/README.md), by Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE); [factor 5 of 12-Factor Agents](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-05-unify-execution-state.md), by HumanLayer, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), and “Memory & Context Security”, in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The questions, the lab and the cases are our own.
