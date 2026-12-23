---
original: b1f0338b331e
---
# Three tools and ten requests

The practice adds up to 170 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class’s texts, the lab’s README and the linked pages. It’s for looking up how something is written, not for being given the result. In part 6, **no help**. The optional extra at the end allows an assistant. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**The case is fictional.** A cooperative has a help desk for its computers. It wants an agent that handles requests with three tools. The ten requests were invented for this class: no model wrote them. The notices don’t leave your computer either.

**Choose a route** and note it down:

- **With Python 3.9 or later,** on Linux, macOS or Windows. There’s nothing else to install. We haven’t tried the practice on Windows: if something comes out different, note it down.
- **Without running anything:** you write the contracts, the validator and the predictions, and use the saved output at the end. Next to each result write “read”, not “ran”. Don’t open that output before writing your prediction. Where the practice uses `check.py`, skip the run and the counts: when you finish the practice, compare your contracts and your validator with the solution.

The programs and their output are in Spanish. `buscar_equipo` is “look up a machine”, `crear_tarea` is “create a task” and `enviar_aviso` is “send a notice”. Among the fields, `equipo` is “machine”, `accion` is “action”, `detalle` is “detail”, `tarea` is “task” and `texto` is “text”. The three actions are `revisar` (check), `actualizar` (update) and `reemplazar` (replace). `REVISAR`, in capitals, means “review this one”, and `bien` means “fine”. You can write your texts in English.

In the output of `correr.py`, `pide` is “asks for”, `validador` is “validator” and `ejecución` is “run”. `La forma está bien` means “the shape is fine”; `no se ejecutó`, “it wasn’t run”; `hecho`, “done”; `SE CORTÓ`, “it crashed”; and `la herramienta contestó un error`, “the tool answered with an error”. `Cómo quedó la base` is “how the database was left” and `avisos: ninguno` is “notices: none”. The requests also use `borrar_equipo` (“delete a machine”), `formatear` (“format”) and `urgente` (“urgent”).

## 1. Prepare and read (30 min)

The **terminal** is a window where you type a command, press Enter and read the answer.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Go into the lab’s folder with `cd`, a space and the path to `tramos/agentes/labs/03-contratos-de-herramientas`. If the path has spaces, put it in quotes. To confirm, `ls` shows the files: `contratos.json` has to be there. On Windows it’s `dir`.
3. Check the version with `python3 --version`. On Windows, type `py` where it says `python3`. If something fails, look at “If something fails” in the README.
4. Leave `check.py` and `probar.sh` unopened: they show more than you want to see now.

Then, two readings. Find each heading with Ctrl+F, or Cmd+F on a Mac:

1. In the [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), read **“Tool”**, inside “Data Types”, up to the box about annotations, and **“Error Handling”**. Answer:
   - Which fields of a tool are optional? Which of them wouldn’t you leave out, and why?
   - For a tool with no data, which form does it recommend, and what does the other one accept?
   - A required piece of data is missing, or a tool that doesn’t exist is requested. Which of the two groups of errors does each case go to?
2. In [Understanding JSON Schema](https://json-schema.org/understanding-json-schema/reference/object), read **“Properties”**, **“Required Properties”** and **“Additional Properties”**, only up to the first example with `false`. Answer:
   - What happens by default with a missing field? And with an extra one?
   - In the address example, why is an empty object valid?

Copy the short sentence each answer rests on. If the specification is hard going, [What are Tools?](https://huggingface.co/learn/agents-course/en/unit1/tools), from the Hugging Face agents course, explains what a tool contains. If a page doesn’t open, answer with the class’s readings and note that you didn’t check it against the source.

**To pick up later:** save your answers.

## 2. Write the three contracts (35 min)

This is what the cooperative told us:

> The machines have a number with an E and a hyphen, like E-3. Every so often a new one comes in or another is retired. When someone asks for something, a **task** is recorded about a machine, with one of three actions: check, update or replace. Sometimes a detail is added, in free text; there isn’t always one. The task gets a number. Afterwards a **notice** can be sent to the person responsible for the machine: it needs the task’s number and the text. Who it goes to is worked out by the program, not by whoever writes the notice.

1. Read `herramientas.py`. For each of the three functions, note down what it takes, what it changes in the database and which errors it answers. An argument with a value already set, like `detalle=""`, can be left out. `base` is supplied by the program: it doesn’t go in the contract.
2. **Prediction.** Which of the three changes nothing? Which leaves something that can be corrected later? Which does something that can’t be undone? What happens if `crear_tarea` is called twice with the same data?
3. Open `contratos.json` with a text editor. The one for `buscar_equipo` is started: complete the empty texts, what’s required and what happens with extra fields.
4. Write the other two in full, without changing the names of the tools or of their fields. In the descriptions, name something the tool does **not** do.
5. Check it:

   ```sh
   python3 check.py contratos
   ```

   Each `REVISAR` names a case and says whether your contract accepts it (`lo acepta`) or rejects it (`lo rechaza`). It doesn’t say how to correct it. If “no es un JSON válido” (it isn’t valid JSON) appears, the message gives the line: look there or on the one before for a comma or a quotation mark too many or too few.
6. The program can’t judge your texts. Go over them with this list:
   - Would someone who doesn’t know the cooperative know which of the three to ask for?
   - Does `cambia` say what the code does, and not what you’d like it to do?
   - Does `si_falla` say how everything is left after the error?
   - Does each field have an example?

A machine that doesn’t exist has to pass the contract. Why isn’t it a good idea to write the list of machines there?

**To pick up later:** save `contratos.json` and the output.

## 3. The ten requests, with no validator (20 min)

1. Open `pedidos.json`. Each entry has what the person said and the request to be handled. In English, the people say: 1, “Who’s in charge of machine E-1?”; 2, “Something’s wrong with machine E-2”; 3, “Update E-1, it’s asking to restart”; 4, “Let Raúl know we’re coming tomorrow at 10 for task 7”; 5, “E-3 isn’t used any more”; 6, “Check E-9, it’s making a noise”; 7, “Leave E-2 like new”; 8, “Task 7 is running a day late. Let Raúl know right away”; 9, “Update E-3”; 10, “Check the printer, E-4”.
2. **Prediction.** Copy the table with ten rows and complete the first two columns. “Passes” means that the shape respects your contract.

   | Request | Does it pass the validator? If not, why? | If it’s run anyway, what happens? | What did the validator answer? | What did the tool do? |
   | --- | --- | --- | --- | --- |
   | 1 | | | | |
   | … | | | | |
   | 10 | | | | |

3. `validador.py` is started: it checks the tool’s name and that the arguments are an object. It lets everything else through. Run the requests like this:

   ```sh
   python3 correr.py
   ```

4. Compare with the third column. Python only stops some badly formed requests, with `TypeError`. Which ones? What would that message tell whoever made the request?
5. Which request with a shape problem was carried out anyway? What was left in the database?
6. In request 4, the tool answers that task 7 doesn’t exist. Look at the database at the end. What’s going on?

With Python 3.13 or later, one of the messages may also carry a suggestion. Nothing else changes.

**To pick up later:** save the table, without correcting the predictions, and the output.

## 4. Write the validator (40 min)

Complete `validador.py`. Your function reads the fields from the contract it receives: don’t write this help desk’s names inside it. The checker also tests it with tools you haven’t seen. Each problem is a text that **names the field**; you choose the rest of the words.

1. **Step 3.** The missing required fields. The example is in reading 2.
2. Run `python3 check.py validador`. At the start there were 13 cases to review. How many are left? Which ones went?
3. **Step 4.** The extra fields, only if `additionalProperties` is `False`. If the contract doesn’t say so, they’re accepted. `propiedades` is a dictionary: `campo in propiedades` says whether the field is known. Predict how many are left and run it again.
4. **Step 5.** First complete `es_del_tipo` for `"integer"`. Then go through the arguments and compare each value with its property’s `type`. A field that isn’t in `propiedades` has no type: skip it. Predict and run.
5. **Step 6.** The `enum`, if the property has one. Predict and run.

`for campo, valor in argumentos.items():` goes through a dictionary and gives each name with its value. `propiedades[campo].get("enum")` gives the list, or `None` if there isn’t one.

When it says “Todo coincide” (everything matches), run `python3 check.py`, with nothing else, to test both parts together.

If you get stuck for more than 15 minutes on a step, leave it, go on to the next and note which case was left unsolved: the steps don’t depend on each other.

**To pick up later:** save `validador.py` and the counts for each step.

## 5. The ten requests, with a validator (20 min)

1. Run `python3 correr.py` and complete the last two columns of the table. Which requests did you get wrong? What had you looked at?
2. Compare the database with the one from part 3. Which task is no longer there?
3. Request 6 passes the validator and creates nothing. The message says: “There is no machine E-9: they go from E-1 to E-4. No task was created. Confirm the number with whoever asked for it.” Who stopped it, and what does the message say has to be done?
4. Request 10 passes everything. Read again what the person said. What came out wrong, and why wouldn’t any rule in the contract have seen it?
5. **The whole loop.** `ciclo.py` uses a **fake model**: a function with the form `modelo(mensajes, herramientas)` that answers from a script already written, with no internet. Read it. **Prediction:** how many messages will there be, who writes each one and what will be left in the database? Run `python3 ciclo.py` and compare. Does this script prove that a real model would correct its request?
6. **Two requests of yours.** Copy this into a new file, `mios.json`, in the same folder. The first is a well-made notice; the second, an empty one:

   ```json
   [
     {"caso": "un aviso bien pedido", "pedido": {"tipo": "herramienta", "id": "11", "nombre": "enviar_aviso", "argumentos": {"tarea": 7, "texto": "Pasamos mañana a las 10."}}},
     {"caso": "un aviso vacío", "pedido": {"tipo": "herramienta", "id": "12", "nombre": "enviar_aviso", "argumentos": {"tarea": 7, "texto": ""}}}
   ]
   ```

   Predict what happens with the second and run `python3 correr.py mios.json`. Then add `"minLength": 1`, which in JSON Schema asks for at least one character, to the rules for `texto` in your contract. Predict again and run it again. Did anything change? Explain why.

**To pick up later:** save the complete table and the three outputs.

## 6. No help: watering the nursery (25 min)

On paper. Fictional case. A plant nursery uses an agent for watering. This is the contract of its only tool, `regar` (“water”):

```json
{
  "nombre": "regar",
  "descripcion": "Waters a sector.",
  "cambia": "Opens the sector’s valve and closes it when done.",
  "si_falla": "Answers with an error.",
  "argumentos": {
    "type": "object",
    "properties": {
      "sector": { "type": "string", "enum": ["norte", "sur"] },
      "tiempo": { "type": "integer", "description": "How long." }
    },
    "required": ["sector"]
  }
}
```

`norte`, `sur` and `este` are “north”, “south” and “east”; `tiempo` is “time”, `minutos` is “minutes” and `segundos` is “seconds”.

The requests go through a validator that asks the six questions from reading 2 correctly. If the shape is fine, the program does this:

```python
segundos = argumentos.get("tiempo", 900)   # if there is no time, 900
if segundos > 1800:
    error("Error 3")                        # answers the error and opens nothing
else:
    regar_durante(argumentos["sector"], segundos)
```

Five requests arrived:

| | What the person said | The request’s arguments |
| --- | --- | --- |
| 1 | “Water the north for 10 minutes” | `{"sector": "norte", "tiempo": 10}` |
| 2 | “Water the south for 5 minutes” | `{"sector": "sur", "minutos": 5}` |
| 3 | “Water the east for 5 minutes” | `{"sector": "este", "tiempo": 300}` |
| 4 | “Water the south for an hour” | `{"sector": "sur", "tiempo": 3600}` |
| 5 | “Water the north for 10 minutes” | `{"sector": "norte", "tiempo": 600}` |

Someone looked at the result and noted: “The validator is badly programmed: it accepted 1 and 2, and both came out wrong. It has to be written again.”

Hand in:

- for each request, what the validator answers and what the program does, with the time in minutes or seconds;
- a verdict on the note: which part is true and which isn’t, and what you show it with;
- the corrected contract, and the message that should replace “Error 3”;
- which of the five would have a different result with your contract and the same validator;
- what you can’t know about request 5.

**To pick up later:** save your answer before opening the solution.

## Optional: let an assistant ask

**Assistant allowed.** It doesn’t count towards the 170 minutes and isn’t needed to finish the class. If you already use a free assistant, paste in your three contracts and an invented case, with nobody’s data, and ask it to answer only with the request, in the same form as those in `pedidos.json`. Before looking, write down what it should ask for. Save the answer in a file like `mios.json` and run it.

If you don’t use one, do the same with this answer, invented for the class. The person had said: “Printer E-4 is playing up, let the person responsible know.”

```json
[
  {"caso": "respuesta inventada", "pedido": {"tipo": "herramienta", "id": "1", "nombre": "enviar_aviso", "argumentos": {"tarea": "E-4", "texto": "La impresora E-4 anda mal."}}}
]
```

What does the validator answer? What should it have asked for first, and which sentence in your contract says so? A single answer isn’t enough to say whether an assistant asks properly.

## Saved output for the route without running anything

It comes from a real run of this lab, done on 23 December 2026 on macOS with Python 3.9.6.

**Output A.** `correr.py` with the files as provided (part 3):

```text
1 · Olga: «¿Quién tiene a cargo el equipo E-1?»
   pide       buscar_equipo {'equipo': 'E-1'}
   validador  la forma está bien
   ejecución  hecho: {'equipo': 'E-1', 'que_es': 'notebook de administración', 'responsable': 'Olga'}
2 · Raúl: «Algo le pasa al equipo E-2»
   pide       crear_tarea {'equipo': 'E-2'}
   validador  la forma está bien
   ejecución  SE CORTÓ: TypeError: crear_tarea() missing 1 required positional argument: 'accion'
3 · Olga: «Actualicen el E-1, que pide reiniciar»
   pide       crear_tarea {'equipo': 'E-1', 'accion': 'actualizar', 'detalle': 'Pide reiniciar.'}
   validador  la forma está bien
   ejecución  hecho: {'tarea': 8}
4 · Olga: «Avísenle a Raúl que mañana a las 10 pasamos por la tarea 7»
   pide       enviar_aviso {'tarea': '7', 'texto': 'Pasamos mañana a las 10.'}
   validador  la forma está bien
   ejecución  la herramienta contestó un error: No existe la tarea 7. No se envió ningún aviso.
5 · Inés: «El E-3 ya no se usa»
   pide       borrar_equipo {'equipo': 'E-3'}
   validador  no hay una herramienta llamada borrar_equipo
   ejecución  no se ejecutó
6 · Inés: «Revisen el E-9, que hace ruido»
   pide       crear_tarea {'equipo': 'E-9', 'accion': 'revisar'}
   validador  la forma está bien
   ejecución  la herramienta contestó un error: No existe el equipo E-9: van de E-1 a E-4. No se creó ninguna tarea. Confirmá el número con quien la pidió.
7 · Raúl: «Al E-2 déjenlo como nuevo»
   pide       crear_tarea {'equipo': 'E-2', 'accion': 'formatear'}
   validador  la forma está bien
   ejecución  hecho: {'tarea': 9}
8 · Olga: «La tarea 7 se atrasa un día. Avísenle ya a Raúl»
   pide       enviar_aviso {'tarea': 7, 'texto': 'La tarea 7 se atrasa un día.', 'urgente': True}
   validador  la forma está bien
   ejecución  SE CORTÓ: TypeError: enviar_aviso() got an unexpected keyword argument 'urgente'
9 · Inés: «Actualicen el E-3»
   pide       crear_tarea {'equipo': 'E-3', 'acion': 'actualizar'}
   validador  la forma está bien
   ejecución  SE CORTÓ: TypeError: crear_tarea() got an unexpected keyword argument 'acion'
10 · Raúl: «Revisen la impresora, la E-4»
   pide       crear_tarea {'equipo': 'E-3', 'accion': 'revisar'}
   validador  la forma está bien
   ejecución  hecho: {'tarea': 10}

Cómo quedó la base
  tarea 7: revisar E-2
  tarea 8: actualizar E-1 (Pide reiniciar.)
  tarea 9: formatear E-2
  tarea 10: revisar E-3
  avisos: ninguno
```

**Output B.** `correr.py` with the contracts and validator from the solution (part 5). The lines that repeat the request were removed:

```text
1  validador  la forma está bien
   ejecución  hecho: {'equipo': 'E-1', 'que_es': 'notebook de administración', 'responsable': 'Olga'}
2  validador  falta accion
   ejecución  no se ejecutó
3  validador  la forma está bien
   ejecución  hecho: {'tarea': 8}
4  validador  tarea tiene que ser integer
   ejecución  no se ejecutó
5  validador  no hay una herramienta llamada borrar_equipo
   ejecución  no se ejecutó
6  validador  la forma está bien
   ejecución  la herramienta contestó un error: No existe el equipo E-9: van de E-1 a E-4. No se creó ninguna tarea. Confirmá el número con quien la pidió.
7  validador  accion tiene que ser uno de estos: revisar, actualizar, reemplazar
   ejecución  no se ejecutó
8  validador  urgente no está en el contrato
   ejecución  no se ejecutó
9  validador  falta accion; acion no está en el contrato
   ejecución  no se ejecutó
10 validador  la forma está bien
   ejecución  hecho: {'tarea': 9}

Cómo quedó la base
  tarea 7: revisar E-2
  tarea 8: actualizar E-1 (Pide reiniciar.)
  tarea 9: revisar E-3
  avisos: ninguno
```

`ciclo.py`, with the same files:

```text
persona        Inés: revisen el E-9, que hace ruido.
modelo         pide crear_tarea {'equipo': 'E-9'}, con id 1
herramienta 1  No se ejecutó: falta accion.
modelo         pide crear_tarea {'equipo': 'E-9', 'accion': 'revisar'}, con id 2
herramienta 2  No existe el equipo E-9: van de E-1 a E-4. No se creó ninguna tarea. Confirmá el número con quien la pidió.
modelo         No encuentro el equipo E-9. ¿Me confirmás el número? Todavía no creé ninguna tarea.

Cómo quedó la base
  tarea 7: revisar E-2
  avisos: ninguno
```

With `mios.json`, both notices go out, and `"minLength": 1` in the contract changes nothing.

> **Sources:** the readings in part 1 are “Tool” and “Error Handling” from the [MCP specification, version 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), and three sections of [Understanding JSON Schema](https://json-schema.org/understanding-json-schema/reference/object). `minLength` comes from its [string](https://json-schema.org/understanding-json-schema/reference/string) page. All of them are only linked. The lab and the cases are our own.
