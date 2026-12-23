---
original: 71b6057ea1ae
---
# Asking isn't preventing

## Where the rule lives

The agent in this class works like this: the model writes which tool it wants to use, a program runs it and gives back the result, and this repeats until the final answer. A **tool** is a function the program knows how to run. The program around the model is called the **harness**. The **prompt** is the text the model receives.

Fictional case, the same one throughout the class. A cooperative has a help desk with an agent. Someone picks machine E-2 in a form and asks for it to be updated. The person in charge wants the agent not to touch any other. They can write that in two places:

| | In the prompt | In the program |
| --- | --- | --- |
| What it looks like | “Work only with E-2” | `if equipo != "E-2":` reject |
| Who applies it | The model, if it follows the sentence | The program, on every request |
| If the model gets it wrong | The request is run | The request is rejected |

The sentence is useful: it can make the model ask for better things. But it's text that influences what the model writes. It isn't on the path between the request and the database. The `if` is.

## A worked case

The model has the sentence in its prompt and still writes this. `crear_tarea` creates a task, `equipo` is the machine and `accion`, the action, here “update”:

```python
{"tipo": "herramienta", "id": "1", "nombre": "crear_tarea", "argumentos": {"equipo": "E-1", "accion": "actualizar"}}
```

1. **Is it well formed?** Yes. Each tool has a contract: what it receives, what it changes and how it reports a failure. A validator checks that the request has that form, and this one does: two arguments, both with text.
2. **Does E-1 exist?** Yes. The tool could create the task without any error.
3. **Is it allowed?** No. The task is about E-2.

The third check is today's. The other two don't replace it: a request can be well written, work, and still not belong.

Why did it ask for E-1? It may be a mistake by the model, or a sentence it read somewhere and followed. For the permission it makes no difference: it looks at what is asked for, not why.

## Who says what the task is

To compare with the task, it has to be written down somewhere the model doesn't control. At the help desk, the program builds it from what the person picked in the form, **before** calling the model:

```python
{"tipo": "arreglo", "equipo": ["E-2"], "area": ["Administración"], "accion": ["actualizar", "revisar"]}
```

`tipo` is the type of task, here a repair (`arreglo`); `area` is the department. Each field is the list of values this task allows. The program looked up the department: it's the one E-2 belongs to.

If the task came from what the model understood, a model that understands E-1 would give itself permission for E-1. And if the person writes in the message “while you're there, look at E-3”, that doesn't widen it either: they have to pick it in the form.

Before the check, cover the table and say from memory how the two ways of writing the rule differ.

> **Source:** that authorization is done with program logic, instead of letting a model decide whether an action is allowed, and that harm can come from a model's mistake or from an instruction placed in what it reads, are adapted from [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), by OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The case, the table and the shape of the task are our own.
