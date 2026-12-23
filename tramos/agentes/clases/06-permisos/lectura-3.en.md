---
original: 920520b8ec39
---
# The decision, before each run

To compare with your table: `abrir_archivo` is open-ended. What is needed is the opening hours, so it's replaced by something like `ver_horario()`, which reads that file and nothing else. “It only reads” isn't enough to keep it: with another path, it reads something else.

## Three questions in order

Shrinking the list doesn't solve everything. `crear_tarea` is needed, and with `equipo` E-1 it's wrong. That's why, before each run, a function looks at the request:

1. **The tool.** Is it in the table for this type of task? An inquiry doesn't need to create anything.
2. **The arguments.** Are they the ones in the table, no more and no fewer? An extra one may be a field the model has no business touching, such as who created the task.
3. **The values.** Is each one among those this task allows?

If all three say yes, it's run. If not, nothing is run.

## What nobody foresaw

There are two ways of writing that function:

- **List what is forbidden** and allow the rest. Whatever someone forgot to write down gets through.
- **List what is allowed** and reject the rest. Whatever someone forgot to write down is rejected.

Both lists will have things missing. With the second, you notice because something that should work doesn't. With the first, you may notice late, from what has already happened. That's why this class's function rejects whatever isn't in the table or doesn't belong to the task, and has a single place that allows, after the three checks.

## What the model is told

The rejection comes back as one more result, with its reason. Here it says “rejected: machine E-1 isn't part of this task”:

```python
{"error": "rechazado: equipo E-1 no es de esta tarea"}
```

With that, the model can correct the request or close by saying it couldn't. It can also insist: ask for the same thing, try another tool or write that it's urgent. The function answers the same every time, because neither the table nor the task changed. It doesn't read the conversation, so nothing said there persuades it.

## What it doesn't decide

| What can happen | Does it stop it? |
| --- | --- |
| Creating a task for another machine | Yes |
| Telling the right department something false | No: it compares the department, it doesn't know whether the text is true |
| Choosing, out of two allowed actions, the one that wasn't a good idea | No: both are allowed |
| Saying “Done” after a rejection | No: it prevents the change, not the sentence |
| A change made another way, without going through the function | No: only what goes through it counts |

Two other things are left out. An allowed action that can't be undone may also need a person to confirm it. And here the agent is always called `agente-mesa`, a fixed name the program writes. How an agent proves who it is, and with which token (a permission presented with each request), is covered in System security.

## To decide

Fictional case. A print shop's agent can change the number of copies (`copias`) of a job (`trabajo`). The task says `{"trabajo": ["T-40"], "copias": ["200"]}`. The model asks for T-40 with 2000 copies. Write what the function answers, with which reason, and a request it should allow, to check that it doesn't reject everything.

## To take with you

- A rule in the prompt can help the model. The one that stops things is in the program, between the request and the run.
- First, fewer tools and smaller ones. Then, check each request.
- It looks at tool, arguments and task. The model doesn't write the task.
- What isn't allowed is rejected. And both sides are tested: what it has to be able to do and what it doesn't.

> **Source:** that each request is checked against the rules before it reaches the other system, from measure 7 of [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), by OWASP GenAI Security Project. That an unknown tool is rejected and that the reason goes back to the agent, from “Tool Authorization Middleware” and “Coding Agents: Pre-Execution Hooks”, in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP. Both, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The three questions, the table and the cases are our own.
