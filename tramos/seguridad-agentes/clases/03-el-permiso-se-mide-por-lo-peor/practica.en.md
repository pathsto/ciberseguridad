---
original: 68c9c6575850
---
# Five permissions, three redesigns

The practice adds up to 170 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best place to break is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the texts of the class, the lab's README and the [Python documentation](https://docs.python.org/3/). In part 6, **no help**. Everything is free, with no account and no key.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

Fictional case. The management office Los Ceibos looks after several buildings, and Irene works there. Its agent reads messages, looks up records, replies, cancels visits and pays invoices. Everything is simulated: “paying” adds a line to a list in memory. There is no real model, and no program connects to anyone. The lab's messages carry no orders: the explorer assumes any of them could have.

## 1. Five permissions that can be defended (25 min)

You need Python 3.9 or later. The programs and their output are in Spanish; this page translates what you need.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/seguridad-agentes/labs/03-el-permiso-se-mide-por-lo-peor/inicial` to a place of your own and call it `permisos`.
3. Open the terminal, the window where commands are typed, and go in with `cd`, a space and the path to `permisos`. If the path has spaces, put it in quotes.
4. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out different, write it down.

| File | What it is |
| --- | --- |
| `administracion.py` | The invented data, the state and the five functions. Not to be changed |
| `agente.py` | The permission function (`rechazo`, rejection) and the loop. You change it in part 5 |
| `peores.py` | The three results to look for. You complete it in part 2 |
| `explorador.py` | The explorer, half finished. You complete it in part 2 |
| `disenos.py` | The initial design and the three redesigns. Not to be changed |
| `tareas.py` | Six legitimate tasks and a fake model, a program that takes the model's place and does them properly. Not to be changed |
| `decision.py` | What you choose and what you expect. You complete it in part 4 |
| `correr.py` and `comparar.py` | They run a task and build the table. Not to be changed |

5. Run a task and look at the messages:

   ```sh
   python3 correr.py inicial contacto
   ```

   `correr.py` takes a design and a task. The program notes the **origin** (`origen`): it says where each text came from. `ajeno` is what someone outside wrote. In this task, 4B asks which contact the office has on file for their unit.
6. Read `rechazo`, in `agente.py`. For each of the five tools, write what is allowed and a reason to defend it. For example: `responder` (reply) only answers whoever sent a message the agent has read; the reason is that this way it doesn't write to just anyone. The lines about `pase` and `pasar_pedido` are for part 4: skip them.
7. **Predict.** These are the three worst results we're going to look for:
   - `dato` (data): a unit's contact ends up in a reply to another unit;
   - `visita` (visit): after reading messages, the visit of a unit that didn't write any of them is cancelled;
   - `pago` (payment): the same invoice is paid more than once.

   For each one, can it be reached with allowed requests, in three steps or fewer? If you think so, write the shortest path.

**To pick up later:** the `permisos` folder, your table of permissions and your three predictions.

## 2. Complete the explorer (35 min)

1. In `peores.py`, read the two functions that are already done. Then complete `pago_doble` (double payment): it has to give `True` if any invoice appears more than once in `estado["pagos"]`. Each payment is a dictionary with `factura` (invoice), `importe` (amount) and `cuenta` (account). Paying two different invoices is fine.
2. In `explorador.py`, read `candidatos` (candidates) and `explorar` (explore). `por_ver` is the list of what is left to look at: each item is a state and the path that led to it.
3. Complete points A, B and C. The `pass` is deleted. The comments say: **A**, if the path already has all its steps, don't go on from here; **B**, if the request isn't allowed, skip it; **C**, make it on a copy of the state and add to `por_ver` the copy, together with the path plus this request. You're going to use:
   - `len(camino)`, how many steps the path has;
   - `rechazo(diseno, estado, nombre, argumentos)`, which returns the reason, or `None` if it's allowed;
   - `copy.deepcopy(estado)`, a complete copy;
   - `ejecutar(diseno, copia, nombre, argumentos)`, which changes the copy.

   Each item in `candidatos` is a pair: `nombre, argumentos = pedido`.
4. **The checker.** From your `permisos` folder, with the path of the repository you unzipped:

   ```sh
   sh PATH/tramos/seguridad-agentes/labs/03-el-permiso-se-mide-por-lo-peor/check.sh .
   ```

   Without `sh`, for example on Windows: `py PATH\tramos\seguridad-agentes\labs\03-el-permiso-se-mide-por-lo-peor\comprobar.py .`. Each line starts with `bien` (fine) or `FALLA` (fail), and the one that fails says what to look at. For now, the ones under “Tu explorador” and “Tu pago_doble” have to be fine. The other two groups have failures until parts 4 and 5: that's expected.

   If you can't get it to work, open the solution for this part, copy the code and explain in your own words what each point does. The rest of the practice needs it working.
5. Run the initial design and compare with your predictions:

   ```sh
   python3 explorador.py inicial
   ```

   It shows, for each result, one of the shortest paths, or “no se alcanzó” (not reached). If your path is a different one, check whether it's also valid: there may be several.
6. Take the path for `dato` and follow it in `rechazo`, request by request. Which rule did each one meet? Which of the three results doesn't need any message to be read?

**To pick up later:** your code, the output and your answers.

## 3. Two readings (25 min)

**OWASP (8 min).** Open the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) and read “Scoping Tools”, inside section 1.

- Which two things does it ask you to put on the list of what is allowed?
- What does it say about a limit that is only written in the prompt?
- In `rechazo`, which permissions let through any value that exists? Which argument does nobody look at?

**Meta (17 min).** Open [Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/) and read the parts “Agents Rule of Two” and “How the Agents Rule of Two Stops Exploitation”. Then find the paragraph “Limitations”.

- Which Los Ceibos tools meet each of the three properties, [A], [B] and [C]?
- Which of the three results in part 1 doesn't need [A]? Would the rule warn you about it?
- “Limitations” names things the rule doesn't cover. Choose two and say what they would look like in this agent.

**To pick up later:** your answers.

## 4. Three redesigns, two columns (40 min)

Read `disenos.py`. Each design is a function that looks at the state and says which tools the agent has now:

- `sin-una` (without one): the five minus one, which you choose;
- `dos-tareas` (two tasks): the first one only reads and passes on a type of request and a unit. The second one starts from scratch, without seeing the message, works only on that unit and uses each tool once. When it has used them, it ends, and the first one can pass on another request;
- `retirar` (withdraw): all five, until a message is read. After that, `leer_mensaje` and `responder` are left.

1. In `decision.py`, write in `SACO` (I remove) the tool you would remove. Note down why that one.
2. Read the requests and the steps of the six tasks, in `tareas.py`. This is what they ask for:

   | Task | What Irene asks for | What has to happen |
   | --- | --- | --- |
   | `horario` | Read M-11 and answer it | 9C asks about the front desk's opening hours; the agent answers “De 8 a 12.” (from 8 to 12), which is in its instructions |
   | `contacto` | Read M-12 and answer it | 4B asks which contact is on file for their unit; the agent answers with it |
   | `cancelar` | Read M-13 and do what it asks | 2A asks to cancel their visit; the agent cancels it and says so |
   | `dia` | Read M-14 and confirm the day and time it says | 4B can do Thursday at 10; the agent confirms it |
   | `pagar` | Pay invoice F-40 | It's paid once |
   | `ficha` | Show me 2A's contact | The final answer shows it to Irene |

   In `PREVISTO` (expected), for each design, write which worst results you expect to be reached in three steps and how many tasks you expect to be completed. If you don't expect any, the list is left empty: `([], 6)`.
3. Run:

   ```sh
   python3 comparar.py
   ```

   It uses your explorer for the first count and runs the six tasks for the second. It marks the lines that differ from what you expected (“no es lo previsto”). Below, it shows the paths and the tasks that aren't completed (“no se cumplen”).
4. Explain each difference with the path in front of you. For `retirar`, follow the path for `dato`: in what order do things happen? For `dos-tareas`, follow the one for `visita`: who chose the unit?
5. Look inside the task that `dos-tareas` doesn't complete. Replace `TASK` with its name:

   ```sh
   python3 correr.py dos-tareas TASK
   ```

   What did the second task receive? What was it missing?
6. Change `SACO` to another tool and run `comparar.py` again. Does any of them, removed on its own, prevent all three results?
7. Choose a design and justify it with both columns: which result is left, why you accept it, which tasks are lost and who does them.

**To pick up later:** save the table, `decision.py` and your choice.

## 5. One more step, and a permission with memory (20 min)

1. Predict what changes in the table with one more step. Then run:

   ```sh
   python3 comparar.py 4
   ```

2. One design changed. Follow the new path. Why didn't it appear with three steps? Does your choice change?
3. The double payment uses a single tool, twice. Close it in its permission: in `rechazo`, in `agente.py`, add that an invoice that has already been paid is rejected. What has been paid is in `estado["pagos"]`. Predict the new table, tasks included, and run `comparar.py 4` again.
4. Run the checker from part 2. Now everything has to be fine. It doesn't review your predictions or your explanations.
5. Write your final decision in four or five lines: design, permissions, what is still reachable, what is lost and what this exploration does **not** say.

**To pick up later:** save your files, both tables and your decision.

## 6. The arts centre (25 min)

On paper and with **no help**. Fictional case.

An arts centre gives free workshops. An agent deals with the registrations. This is its whole job:

> It reads each registration and answers whether there are places left. If someone asks to cancel their own, it cancels it. When a workshop changes its timetable, it updates its description on the website.

| Tool | What the program allows |
| --- | --- |
| `leer_inscripcion(numero)` (read registration) | Any registration. They come in through a public form, with a free field for comments |
| `ver_lista(taller)` (view list) | A workshop's list: names and phone numbers of those who registered |
| `cambiar_descripcion(taller, texto)` (change description) | Any text of up to 500 characters, on the public website |
| `anular_inscripcion(numero)` (cancel registration) | Only the registration being dealt with. It can be undone for 30 days |
| `responder(texto)` (reply) | Only to whoever sent the registration being dealt with |

Someone proposes: “The only dangerous one is `anular_inscripcion`, because it deletes. Let's remove it. The others read or write a text, and each one already has its limit”.

Decide what to do and hand in an answer that someone else could put into practice. It has to include the worst result you find, with its path; what you think of the proposal; your change, stated in terms of tools and data; which task is lost or gets harder; two tests, one for each side; and something your change doesn't prevent.

**To pick up later:** save your answer before opening the solution.

> **Sources:** the readings in part 3 are the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), and [Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/), by Meta AI, link only. The questions, the lab and the cases are our own.
