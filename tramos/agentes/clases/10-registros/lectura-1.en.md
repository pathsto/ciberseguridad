---
original: 1784ef491c61
---
# One line per fact

## Two reminders

The model writes which tool (a function in the program) it wants to use; the program around it, the **harness**, runs it and gives the result back. When the model has nothing else to ask for, it writes a final message, and that is what the person reads.

Before running anything, a function in the program decides whether that request is allowed in this task. If it isn't, nothing is run and the model receives the reason.

The final message is written by the model, so it can tell something that didn't happen. To know what happened you need an account the model doesn't write: a **log** kept by the program.

## What each line holds

Fictional case, the same one throughout the class. A cooperative's help desk has an agent with three tools: `buscar_equipo`, which looks up a machine; `crear_tarea`, which adds a task as a row in the database, and `enviar_aviso`, which sends a notice and can't be undone.

The program writes **one line for each fact** in a file. Each line is a JSON, a way of writing data as text that looks like a Python dictionary. This is one of them, broken up so it can be read:

```text
{"corrida": "R-2dbe40", "paso": 4, "hora": "2026-12-23T22:20:00.091+00:00",
 "modelo": "fake-1", "prompt": "c9275e40620a", "hecho": "decision",
 "pedido": "2", "herramienta": "crear_tarea",
 "argumentos": {"equipo": "E-2", "accion": "actualizar"},
 "permitido": true, "motivo": "está en la tabla y es de la tarea"}
```

The `motivo` says: “it's in the table and belongs to the task”.

The guide by OWASP, an organization that publishes security recommendations, asks for each entry to say when, where, who and what. Here:

| Question | Fields | What it's for |
| --- | --- | --- |
| When | `hora` (time), `corrida` (run), `paso` (step) | `corrida` brings together the lines of one task, even with others in between. `paso` puts them in order. `hora` is in UTC, the world's reference time: it may not match your clock |
| Who | `modelo`, `prompt` | Which version it was. The prompt is the text of instructions the model receives. Tomorrow both may change |
| What | `hecho` (fact), `pedido` (request), `herramienta` (tool), `argumentos`, `permitido` (allowed), `motivo` (reason) | What was requested, what was decided and why |
| Where | It's missing | There is a single program on a single computer. With several, you would have to record which one |

The `prompt` field doesn't store the instructions: it stores a **fingerprint**, a short code worked out from the text. If someone changes a word, the fingerprint changes by itself. A name like “version 3” depends on someone remembering to update it.

## Two lines for one action

When a request is allowed, the program writes twice:

1. **Before running it**, the `decision` line.
2. **Afterwards**, the `resultado` line, with what the tool returned and `ms`, the milliseconds it took.

Why not a single one at the end? Imagine the power goes out when the tool has already saved the task and the program hasn't recorded anything yet. With a single line at the end, the log wouldn't say a word about that task. With two, there is a `decision` left without its `resultado`. That doesn't say whether the task was created, but it says where to look.

A rejected request leaves only the `decision`: it wasn't run, and there is no result to record.

There are two more facts: `inicio`, when the run starts, and `cierre`, when it closes.

Before the check, cover the page and say from memory which lines a run with one allowed request and one rejected request would leave.

> **Source:** the four questions, the code that joins the events of one interaction, the result and the reason adapt “Event attributes”, from [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words, applied to an agent. Recording the model and the prompt, and the two lines per action, are decisions of this class. The case and the data are invented.
