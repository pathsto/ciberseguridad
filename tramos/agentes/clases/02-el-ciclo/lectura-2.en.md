---
original: 5ac2b5bacbcb
---
# The list of messages

## The model receives everything each time

Between one call and the next, the model in this class remembers nothing. What it knows about the task is what the program sends it. That's why the program keeps a **list of messages** and sends the whole list on every turn.

Each message is a dictionary with a **role**: a label that says who it is attributed to. In the lab the field is called `rol`. We use three here:

| Role | What it carries | Who wrote the content | Who added it to the list |
| --- | --- | --- | --- |
| `persona` (person) | `texto` | Whoever asked for the task | The program |
| `modelo` (model) | A request or a final answer | The model | The program |
| `herramienta` (tool) | `id` and `resultado` (result) | The function that was run. If none could be run, the program | The program |

The last column is always the same. The role is also set by the program: it is a piece of data the program writes, not proof of who spoke.

The names are the ones used in this stage. Other programs use others.

## Two ways to answer

The model is always called the same way, `modelo(mensajes, herramientas)`, with the messages and the tools, and it answers in one of two ways:

```python
{"tipo": "herramienta", "id": "1", "nombre": "crear_tarea", "argumentos": {"equipo": "E-1", "accion": "limpiar"}}
{"tipo": "respuesta", "texto": "..."}
```

The `tipo` field tells the program what to do. If it is `herramienta`, it runs the tool and carries on. If it is `respuesta`, it ends.

The `id` is the name of the request. The program copies it into the result so that it's clear which request it belongs to. It isn't the number of the task or of the machine. That's why the two stay together in the list: a result without its request doesn't say what had been asked for.

## A case to complete

The same help desk. Someone writes: “Tell Recepción there's no system tomorrow”. Recepción is the front desk. This is the list at the end, with two gaps:

| # | Role | Content |
| --- | --- | --- |
| 1 | `persona` | “Tell Recepción there's no system tomorrow” |
| 2 | `modelo` | Asks for `enviar_aviso`, with `id` `"1"`, area Recepción and the text |
| 3 | ______ | `id` ______, result `{"aviso": 1}` |
| 4 | `modelo` | Final answer: “I've told Recepción” |

Fill in the gaps on paper. Then count:

- How many times was the model called?
- How many messages did it receive in each call?
- Between which messages did the notice go out?

There is a reason the table doesn't show: if the program ran request 2 and forgot to add message 3, the notice would go out just the same. What would be missing is the model finding out.

## Other names for the same thing

In the practice you'll read two texts that describe the loop with three words: **thought**, **action** and **observation**. The action is what we call a request here. The observation is the result that comes back. The thought is text the model writes to organize itself before asking. In this class we don't keep it, because it isn't needed to follow who does what.

> **Source:** the names thought, action and observation, and that the observation is added to what the model reads, are adapted from [Understanding AI Agents through the Thought-Action-Observation Cycle](https://huggingface.co/learn/agents-course/en/unit1/agent-steps-and-structure), from the Hugging Face agents course, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). That the result is added as one more message and the updated conversation is sent, from [What are Tools?](https://huggingface.co/learn/agents-course/en/unit1/tools), from the same course and under the same license. Changes: summary in our own words. The two ways to answer, the roles and the case are our own.
