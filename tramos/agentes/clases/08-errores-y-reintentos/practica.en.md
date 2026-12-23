---
original: 75c80f99f35c
---
# The task that showed up twice

The practice adds up to 180 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab README and the [Python documentation](https://docs.python.org/3/). It's for looking up how something is written, not for being given the finished program. In part 6, **no help**. Everything is free, with no account and no key to any service.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

The case, the data, the failures and the model's answers are invented. There is no model: a **fake model** takes its place, a function that returns answers written in advance. The desk is on your computer and the waits are simulated: the program writes them down and carries on.

The programs and their output are in Spanish. In the output, `Intento` is “attempt”; `Rechazo: no existe el equipo E-9`, “Rejection: machine E-9 does not exist”; `Ocupada: probá más tarde, no se hizo nada`, “Busy: try later, nothing was done”; `pasaron 5 segundos sin respuesta`, “5 seconds went by with no answer”; `Espera simulada`, “simulated wait”; `Pregunta por el estado`, “asks about the state”; `Dice el modelo`, “the model says”; `Quedó creada la tarea`, “the task has been created”; `Para una persona`, “for a person”; and `tareas`, “tasks”.

## 1. Set up and look (25 min)

You need a terminal and Python 3.9 or later; SQLite is already included.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/agentes/labs/08-errores-y-reintentos/inicial` to a place of your own and call it `reintentos`.
3. Open the terminal and go in with `cd`, a space and the path to `reintentos`. If the path has spaces, put it in quotes.
4. Check the version with `python3 --version`. On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out differently, write it down.

| File | What it is |
| --- | --- |
| `mesa.py` | The help desk: its database, `crear_tarea` (create a task) and `buscar_por_clave` (find by key). You change two things in it in part 4 |
| `agente.py` | The program. The loop is already there; you work on `clave_del_paso` (key of the step) and `hacer_paso` (do the step) in part 5 |
| `conexion.py` | What lies between the two. It makes things fail in different ways. Leave it as it is |
| `guiones.py` | The fake model and what it answers in each case. Leave it as it is |
| `correr.py` | Runs a case from scratch |
| `estado.py` | Shows the saved tasks, without going through the agent |
| `misma_clave.py` | Asks the desk for the same thing twice, without the agent |

The cooperative's third tool, `enviar_aviso`, isn't in this lab.

5. Read `mesa.py`. Which two failures of its own does it have, and what does each one promise about what was done?
6. Read `hacer_paso` in `agente.py`. Which errors does `except Exception` catch? What difference does it make between them?
7. Write down what you expect to see and run `bien` (fine):

   ```sh
   python3 correr.py bien
   python3 estado.py
   ```

If something fails, see “If something fails” in the lab README.

**To pick up later:** the `reintentos` folder and your answers.

## 2. Two readings (25 min)

1. Open [§9.2.2 of RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), “Idempotent Methods”. It's less than a page. A *method* is the action an HTTP request carries, such as GET, which reads; PUT, which stores something in a place; or POST, which is used, for example, to create. Answer:
   - Which methods are idempotent? Is POST one of them?
   - A server writes each PUT in a log, the repeated ones too. Does it stop being idempotent? Copy the part that says so.
   - In which two situations may a client repeat on its own a request that isn't idempotent?
   - Which of the two resembles the key per step, and which one asking about the state?

   The section ends by recommending that a client not automatically retry a retry that has already failed. That is general advice for HTTP. In part 5 we make up to three repetitions because the desk promises to recognize the key, with waits and a cap. It's a choice made in this class.
2. Open [factor 9 of 12-Factor Agents](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-09-compact-errors.md), “Compact Errors into Context Window”. Answer:
   - In the first example, what is done with the error?
   - What does `consecutive_errors` count, and what is done on reaching the cap?
   - That example catches every error the same way. What would happen if `handle_next_step` creates a task and there is a timeout?

**To pick up later:** your answers.

## 3. The table and the blind retry (35 min)

1. On paper, before running anything, complete the table. The first four columns follow from the description of each case.

   | Case | What happens on the desk's side | What the program receives | Is it known whether it was done? | What you would do: wait and repeat, correct, ask about the state or hand over | Tasks the program as it stands will leave |
   | --- | --- | --- | --- | --- | --- |
   | `bien` (fine) | Creates the task and answers | | | | |
   | `ocupada` (busy) | Says twice that it can't; after that, it can | | | | |
   | `rechaza` (rejects) | The model asks for E-9, which doesn't exist; if it receives the error, it asks for E-3 | | | | |
   | `muda` (mute) | The first time, it creates the task and never gets to answer | | | | |

   In the fifth column, think of the desk **as it is now**, without keys. Assume that the program can read the list of tasks and that nobody else uses it. In the fourth, answer for the program, which doesn't see the second column. If there's nothing to settle, write “carry on”.
2. Run all four. After each one, run `python3 estado.py` and write down how many tasks were left.

   ```sh
   python3 correr.py muda
   python3 estado.py
   ```

3. In `rechaza`, how many attempts were useless? How did you know from the first one?
4. Compare `muda` with a fifth case, `perdida` (lost), where the request is lost before arriving. Write down how the first line of the two outputs differs. With which fact could the program have chosen differently?
5. Run `siempre-ocupada` (always busy) and look at the database. What does the model say and what happened? Write down what the person should have received.

**To pick up later:** the table, with what you predicted and what came out. Don't correct it: you're going to compare it.

## 4. The desk recognizes the key (25 min)

`crear_tarea` already receives a `clave` (key) and stores it, but doesn't look at it.

1. Predict what `python3 misma_clave.py` (same key) leaves: it sends `k-1`, `k-1` and `k-2`. Run it.
2. In `crear_base`, change `clave TEXT` to `clave TEXT UNIQUE`. Predict and run it again. How many tasks are left? What would a program that receives that second answer believe?
3. Make `crear_tarea` return the task that already exists. Around the `con.execute` that inserts goes a `try`; if the database raises `sqlite3.IntegrityError`, the answer comes from `buscar_por_clave(clave)`. Run it again: the first two lines have to give the same number.
4. Predict what happens if two requests arrive **without** a key. Check it:

   ```sh
   python3 -c "import mesa; mesa.crear_base(); print(mesa.crear_tarea('E-2', 'actualizar'), mesa.crear_tarea('E-2', 'actualizar'))"
   ```

   Why doesn't `UNIQUE` stop them?

**To pick up later:** save `mesa.py` and the three outputs of `misma_clave.py`.

## 5. The program decides (45 min)

**First, the key.** Complete `clave_del_paso(corrida, numero)`. `corrida` (run) is the name of the request being handled and `numero`, the model's turn. It has to:

- open the program's database with `abrir_libreta()`, which is already written;
- look in the `pasos` (steps) table for the key of that run and that number;
- if it isn't there, create one with `str(uuid.uuid4())`, which gives a random text that in practice doesn't repeat, store it and call `con.commit()`;
- close the connection and return the key.

**Then, the step.** Rewrite `hacer_paso` with this table:

| What happens | What it does |
| --- | --- |
| Before starting | Gets the key of the step and sends it on every attempt: `funciones["crear_tarea"](**argumentos, clave=clave)`. The two asterisks spread the dictionary into named arguments |
| The desk answers | Returns that result |
| `Rechazo` | Doesn't repeat. Returns `{"error": ...}` with the reason |
| `Ocupada` or `TimeoutError` | Waits and repeats, up to four attempts in total. The wait goes before each repetition, with `esperar(segundos)`, and grows: they are in `ESPERAS` |
| The attempts ran out and **none** was a timeout | Returns `{"derivar": "...", "se_hizo": "no"}` |
| They ran out and **some** were timeouts | Asks with `funciones["buscar_por_clave"](clave)`. If the task shows up, returns it. If not, returns `{"derivar": "...", "se_hizo": "no se sabe"}` |

`derivar` means “hand over”, and holds a sentence of yours for the person. `se_hizo` means “was it done”: write `no` or `no se sabe` (“not known”) exactly like that, because the checker reads them.

1. Before testing, predict attempts, waits and tasks for `ocupada`, `rechaza`, `muda` and `siempre-ocupada`. Run them and look at the database after each one.
2. **`siempre-muda`** (always mute): the desk creates the task on the first attempt and never answers. Predict what the person reads. Run it.
3. **`tarde`** (late): the requests are held up and reach the desk when the program has already finished. Run it and look at the database. Why would it be false to tell the person “it wasn't done”? Four requests arrived: why is there only one task?
4. **`dos-iguales`** (two the same): a person asks twice for the same cleaning, for two days. How many tasks should be left? Run it.
5. **`corte`** (power cut): the program stops just after sending the request. Pick up without starting from scratch; `--seguir` means “continue”:

   ```sh
   python3 correr.py corte
   python3 correr.py corte --seguir
   python3 estado.py
   ```

   Which line of your program makes it leave one?
6. **The checker.** It tests your two files with a desk and failures of its own. From your `reintentos` folder, with the path of the repository you unzipped:

   ```sh
   sh PATH/tramos/agentes/labs/08-errores-y-reintentos/check.sh .
   ```

   Without `sh`, for example on Windows: `py PATH\tramos\agentes\labs\08-errores-y-reintentos\comprobar.py .`. If you see `FALLA` (“fails”), read the line, find which row of the table isn't met and run it again. The README translates each line.
7. Go back to the table from part 3. Add a column: what the program does now and how many tasks are left. In which case did the decision change, and what allowed it?

**To pick up later:** save `agente.py`, `mesa.py`, the table and the checker's output.

## 6. The rehearsal room (25 min)

On paper and with **no help**. Fictional case.

A rehearsal space for bands has an agent with three tools. This is what the documentation says, and it holds:

| Tool | What it does | What it promises |
| --- | --- | --- |
| `reservar(sala, fecha, clave)`: book(room, date, key) | Books a room | If the key has already been used, it returns that booking and adds no other, **even if it's canceled**. Keys don't expire |
| `encargar_afiches(cantidad)`: order_posters(quantity) | Orders posters from a printer, who charges for them | Doesn't accept keys. `EnPausa` (paused) means it didn't take the order. An order not taken within the minute is discarded. `ver_encargos()` (see orders) shows all the orders taken, with quantity and time, instantly |
| `hablar_por_altavoz(texto)`: speak_over_loudspeaker(text) | Reads a text aloud in the hall, where several bands are waiting | Doesn't accept keys. Leaves no record of what was read |

Only the agent orders posters, and the last order was yesterday. Today this happened:

| | Request | What the program received |
| --- | --- | --- |
| A | `reservar("Azul", "2027-06-12", "p-31/2")` | Timeout, on the first attempt |
| B | `encargar_afiches(50)`, at 11:00 | Timeout |
| C | `encargar_afiches(80)`, at 15:00 | `EnPausa`: “we take orders again at 16:00” |
| D | `reservar("Roja", "2027-06-31", "p-32/1")`. The person had asked for “the last day of June” | Rejection: “that date doesn't exist” |
| E | `hablar_por_altavoz("Que pase la banda que sigue")`: “Next band, please” | Timeout |

Hand in:

1. For each one, the program's next step: wait and repeat, correct, ask about the state or hand over to a person. Next to it, the promise or the fact that decides it.
2. For B, what you would do with each possible answer from `ver_encargos()` and from what time you would believe it.
3. For E, the exact sentence the person would receive.
4. Someone proposes: “Let's use the room and the date as the key, so the same thing is never booked twice”. On Monday a group books the Azul for the 12th and on Tuesday cancels it. On Wednesday another group asks for it for the same day. What does `reservar` answer? Who has it on the 12th?
5. Something you can't know from what is here.

**To pick up later:** save your answer before opening the solution.

> **Source:** the readings in part 2 are [§9.2.2 of RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), by Roy Fielding, Mark Nottingham and Julian Reschke, only linked, and [factor 9 of 12-Factor Agents](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-09-compact-errors.md), by HumanLayer, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The questions, the lab and the cases are our own.
