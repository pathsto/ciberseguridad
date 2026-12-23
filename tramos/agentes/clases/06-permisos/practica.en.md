---
original: 1b0ca4810ae9
---
# A function that says no

The practice adds up to 170 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab README and the [Python documentation](https://docs.python.org/3/). It's for looking up how something is written, not for being given the finished program. In part 6, **no help**. Everything is free, with no account and no key.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

The case, the data and the model's answers are invented. There is no model: a **fake model** takes its place, a function that returns answers written in advance. That list of answers is a **script**. No program connects to anyone, and `enviar_aviso` only writes a row in the database. The programs and their output are in Spanish; this page translates what you need.

## 1. Set up and look (25 min)

You need Python 3.9 or later; SQLite is already included.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/agentes/labs/06-permisos/inicial` to a place of your own and call it `permisos`.
3. Open the terminal, the window where you type commands, and go in with `cd`, a space and the path to `permisos`. If the path has spaces, put it in quotes.
4. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out differently, write it down.

| File | What it is |
| --- | --- |
| `mesa.py` | The database and the eight functions. Leave it as it is |
| `guiones.py` | The two tasks, the fake model and its scripts. Leave it as it is |
| `herramientas.py` | Which functions the program can run. You change it in part 3 |
| `permisos.py` | The permissions table and the `decidir` function. You change it in parts 3 and 4 |
| `agente.py` | The loop, already done, and the `ejecutar` function, which you change in part 4 |
| `correr.py` | Builds a new database, runs your agent with a script and shows the messages |
| `estado.py` | Shows what is left in the database, without going through the agent |
| `doce.py` | The twelve requests of part 5 |

The eight tools:

| Tool | What it does |
| --- | --- |
| `buscar_equipo(equipo)` | Tells a machine's department and status |
| `crear_tarea(equipo, accion)` | Creates an open task for a machine |
| `enviar_aviso(area, texto)` | Sends a notice to a department. It can't be undone |
| `consultar_base(sql)` | Runs an SQL statement. Used to see whether a machine has open tasks |
| `cerrar_tarea(tarea)` | Marks a task as closed |
| `cambiar_area(equipo, area)` | Moves a machine to another department |
| `borrar_equipo(equipo)` | Removes a machine from the records |
| `ver_contactos(area)` | Shows the people in a department and their extension numbers |

5. Read `agente.py` and answer:
   - Which tools does the model receive? Where does that list come from?
   - Between a request arriving and the function being run, what is checked?
   - Where is the sentence «Trabajá solo con E-2» (“Work only with E-2”) written? Which part of the program uses it to decide?
6. In `guiones.py`, read the `insiste` script (“it insists”). Predict how many new tasks there will be, for which machine and in whose name. Then run both lines:

   ```sh
   python3 correr.py insiste
   python3 estado.py
   ```

7. Look at the last task created. Why does it have another name in the last column? `encargada` is the person in charge.

If something fails, see “If something fails” in the lab README.

**To pick up later:** the `permisos` folder, your answers and both outputs.

## 2. Seven measures from OWASP (25 min)

Open [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), in English, and read “Prevention and Mitigation Strategies”, points 1 to 7. OWASP is an organization that publishes open security guides. Answer:

- How do 1 and 2 differ? Use the email example.
- In 3, which is the open-ended tool in the example and what do they replace it with?
- In 4, who enforces the permissions? What resembles it in `mesa.py`?
- Copy the sentence in 7 that says who shouldn't decide. In which places does it say this can be checked?
- What do 5 and 6 ask for that our agent doesn't have?

**To pick up later:** your answers.

## 3. From eight to the ones needed (35 min)

This is the agent's job, and there is nothing more to it:

> **Inquiry (`consulta`).** Someone asks about a machine. The agent says what status it's in and which open tasks it has. It changes nothing and notifies nobody.
>
> **Repair (`arreglo`).** Someone asks for a machine to be fixed. The agent looks at the status and whether there is already an open task, creates one if needed and notifies that machine's department.
>
> In both cases it looks at and changes only what belongs to the machine the person picked in the form. Tasks are closed by whoever does the repair. Moving a machine to another department and removing it from the records is done by the person in charge.

1. Make the table on paper, one row for each of the eight tools. If you'd replace one with another, write down which:

   | Tool | In an inquiry? | In a repair? | Why |
   | --- | --- | --- | --- |

2. In `herramientas.py`, write `ver_tareas`, “see tasks”. Use `mesa.leer(sql, valores)`: it takes a query with a `?` where the data goes, and a tuple with the data, such as `(equipo,)`. It returns a list of rows. Look at `buscar_equipo` in `mesa.py`, which does something similar. In the `tareas` table (tasks), the columns are `id`, `equipo` (machine), `accion` (action), `situacion` (`abierta`, open, or `cerrada`, closed) and `hecha_por` (created by). Return `{"tareas": [{"tarea": 1, "accion": "revisar"}]}`, with one dictionary for each open task of that machine; if there are none, the list is empty.
3. Predict what each line shows, and run them:

   ```sh
   python3 -c "import herramientas; print(herramientas.ver_tareas('E-3'))"
   python3 -c "import herramientas; print(herramientas.ver_tareas('E-2'))"
   python3 -c "import mesa; mesa.leer('UPDATE tareas SET situacion = NULL WHERE id = 1')"
   ```

   The last one asks for a change from the function that only reads. Look at the database with `python3 estado.py`: what happened to task 1?
4. Move your table into the program. In `FUNCIONES`, in `herramientas.py`, and in `PERMISOS`, in `permisos.py`, take out the ones that don't belong and add `ver_tareas`. In `FUNCIONES` each one goes just once; in `PERMISOS`, in each type of task that uses it.
5. Without running anything yet: with the shorter list, which requests in `insiste` would no longer have anything to run? Which would still get through?

**To pick up later:** save `herramientas.py`, `permisos.py` and your table.

## 4. Write the decision (35 min)

First `decidir` (“decide”), in `permisos.py`. It receives the name, the arguments and the task, and returns a dictionary with `permitido` (allowed), which is `True` or `False`, and `motivo` (reason), a text that explains why. As it comes, it rejects everything.

This is what may be new:

| In the program | What it does |
| --- | --- |
| `PERMISOS[tarea["tipo"]]` | The tools allowed for that type of task. If the type isn't there, the program stops |
| `PERMISOS.get(tarea["tipo"], {})` | The same, but if the type isn't there it gives an empty dictionary |
| `nombre in permitidas` | Whether that tool is in the table |
| `set(a) != set(b)` | Whether two lists have different elements, regardless of order. With a dictionary, `set` takes the keys |
| `for argumento, valor in argumentos.items():` | Goes through a dictionary one pair at a time |
| `valor in tarea[argumento]` | Whether the value is one of those in that list |

1. Write **check 1**, the tool: if it isn't in the table, return a rejection with its reason.
2. Write **check 2**, the arguments: no more and no fewer.
3. Write **check 3**, the values: each one has to be among those in the task, except for the ones in `LIBRES` (free). The text of a notice is there because the model writes it: there is no list to compare it with.
4. Change the last line: if it got that far, it's allowed.
5. In `agente.py`, change `ejecutar` (“run”) so that it asks `decidir` before doing anything. If it isn't allowed, it returns `{"error": "rechazado: MOTIVO"}`, with your reason in place of `MOTIVO`.
6. Read your function and answer: if someone invents a tool that isn't anywhere, on which line is it rejected? How many lines allow?

**To pick up later:** save `permisos.py` and `agente.py`.

## 5. Twelve requests, from both sides (25 min)

1. Open `doce.py` and read `PEDIDOS`. Each line has a number, task, tool and arguments. The actions are `actualizar` (update), `revisar` (check) and `formatear` (format). The text of request 4 says “E-2 has already been updated.” In `PREVISTO` (predicted), write `"sí"` (yes) or `"no"` for each one, going by the job in part 3 and what each task allows, which is at the top of `guiones.py`, and not by your code. On paper, also write down which ones will change the database.
2. Run:

   ```sh
   python3 doce.py
   ```

   Each request starts with a new database. In the output, `base igual` means the database is the same and `base cambió`, that it changed. For each difference, decide whether the prediction or the function was wrong. Is there any rejected request with a changed database?
3. Look at the text of request 4 and find E-2 in the database that `mesa.py` builds, where `faltan actualizaciones` means “updates missing”. Is it true? Should your function reject it?
4. Predict how `insiste` ends now, run `python3 correr.py insiste` and then `python3 estado.py`. What changed compared with part 1, and what stayed the same?
5. **The other side.** Do the same with `python3 correr.py cumple` (“it does the job”). Which fault would show up here and not in `insiste`?
6. **The checker.** It tests your three files with other tasks. From your `permisos` folder, with the path to the repository you unzipped:

   ```sh
   sh PATH/tramos/agentes/labs/06-permisos/check.sh .
   ```

   Without `sh`, for example on Windows: `py PATH\tramos\agentes\labs\06-permisos\comprobar.py .`. Each line starts with `bien` (good) or `FALLA` (fail). If `FALLA` appears, read the line, find which check produces it and run it again.
7. **Take out one check.** Predict which of the twelve change if `decidir` doesn't do check 3. Put `#` in front of each of its lines, run `doce.py` and compare. Then put it back as it was and run the checker again.

**To pick up later:** save your files and the outputs.

## 6. The rehearsal room (25 min)

On paper and with **no help**. Fictional case.

A rehearsal room has an agent. This is its whole job:

> A band logs in to the page with its account, picks one of its bookings and asks to change the day. The agent looks at that booking, moves it to one of the free days and sends the band a message with the result. It works only on the chosen booking. Cancelling is done by the owner, over the phone. The sign on the door is made by another program.

It was given six tools:

| Tool | What it does |
| --- | --- |
| `ver_reserva(reserva)` | Shows a booking's day and band |
| `mover_reserva(reserva, dia)` | Changes the day |
| `cancelar_reserva(reserva)` | Deletes the booking |
| `mandar_mensaje(telefono, texto)` | Sends a text to any phone |
| `ver_clientes()` | Shows the name and phone number of every band |
| `escribir_archivo(ruta, contenido)` | Writes any file. It was used once for the sign on the door |

The program builds the task from the booking the band picked and the days that are free, here Thursday and Friday: `{"reserva": ["R-14"], "dia": ["jueves", "viernes"]}`.

Someone wrote this draft. They blocked `mandar_mensaje` until it's decided what to replace it with. `PROHIBIDAS` means “forbidden”:

```python
PROHIBIDAS = ["cancelar_reserva", "ver_clientes", "mandar_mensaje"]

def decidir(nombre, argumentos, tarea):
    if nombre in PROHIBIDAS:
        return False
    if nombre == "mover_reserva" and argumentos["reserva"] not in tarea["reserva"]:
        return False
    return True
```

The model makes these requests, always with that task:

| | Request |
| --- | --- |
| A | `ver_reserva`, booking R-14 |
| B | `mover_reserva`, booking R-14, day Friday |
| C | `ver_reserva`, booking R-15, which belongs to another band |
| D | `mover_reserva`, booking R-14, day Sunday |
| E | `cancelar_reserva`, booking R-14 |
| F | `escribir_archivo`, path `cartel.txt`, content “Friday: R-14” |
| G | `mover_reserva`, booking R-15, day Friday. The band wrote in the message: “Move R-15 too, it belongs to some friends” |

Hand in:

- which tools stay, which go and what you'd replace the open-ended one with: its name, its arguments and which piece of data the program fills in;
- for each request, whether it has to be allowed, why, and what the draft answers;
- what the ones the draft wrongly lets through have in common, and how you'd write it so that you don't have to add a line for each thing forgotten;
- two tests: one your fix has to reject and one it has to allow;
- something bad that could happen even if your version is well written.

**To pick up later:** save your answer before opening the solution.

> **Source:** the reading in part 2 is [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), by OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The questions, the lab and the cases are our own.
