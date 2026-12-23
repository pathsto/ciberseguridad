---
original: eb438eef54c6
---
# Who does what

## The model writes and nothing else

A language model receives text and returns text. It doesn't open files, query databases or send emails. So how does an assistant create a task?

There is a program around it. That program calls the model, reads what it answered and, if it asked for something, does it. In the trade it is called the **harness**: the code that surrounds the model and connects it to the world. The model and the harness together make up the **agent**.

What the model can ask for are **tools**: ordinary functions, written by a person, that the program knows how to run.

## Three tools

Fictional case, the same one throughout the class. A cooperative has a help desk. Its agent has three tools:

| Tool | What it does | Does it change anything? |
| --- | --- | --- |
| `buscar_equipo` (look up a machine) | Gives the area and status of a machine | No, it only reads |
| `crear_tarea` (create a task) | Adds a task to the database | Yes |
| `enviar_aviso` (send a notice) | Sends a notice to an area | Yes, and it can't be undone |

The model receives the name and description of each one: text. The functions stay on the program's side.

## A solved case

Someone asks: “Which area does E-1 belong to?”. The model's answers in this class are invented.

1. **The program** calls the model. It sends the question and the list of tools.
2. **The model** answers with a request:

   ```python
   {"tipo": "herramienta", "id": "1", "nombre": "buscar_equipo", "argumentos": {"equipo": "E-1"}}
   ```

   In the lab, `tipo` is the type, `herramienta` means tool, `nombre` is the name and `argumentos` are the arguments. This hasn't looked anything up yet. It is a text that says which function it wants and with what data.
3. **The program** reads the request and runs `buscar_equipo("E-1")`.
4. **The tool** queries the database and returns `{"equipo": "E-1", "area": "Depósito", "estado": "al día"}` to the program: area Depósito, the storeroom, and status up to date.
5. **The program** calls the model again. This time it sends the question, the request and the result.
6. **The model** answers with a final answer, of type `respuesta`:

   ```python
   {"tipo": "respuesta", "texto": "E-1 es de Depósito."}
   ```

   The text says “E-1 belongs to Depósito”.
7. **The program** sees there is nothing left to run, shows the text and ends.

Each call to the model, with what the program does afterwards, is a **turn**. Here there were two: one ended in a request and the other in the final answer.

## Who does which part

Of the seven steps, the model appears in two, and in both it writes. The one that reads or changes the database is always the program, with a function it runs. The model can write that it's finished; the one that stops calling it is the program.

This gives you a place to put a control: between step 2 and step 3, the request is just a piece of data. The program can run it, reject it or ask someone.

Before the check, cover the list and say from memory who does each of the seven steps.

> **Source:** that a model only receives and generates text, that it can't call tools on its own and that the application's code does it on its behalf are adapted from “How do tools work?”, in [What are Tools?](https://huggingface.co/learn/agents-course/en/unit1/tools), from the Hugging Face agents course, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes: summary in our own words. That page calls “Agent” what we call the harness here. The case, the table and the seven steps are our own.
