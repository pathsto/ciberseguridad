---
original: cbc62ee86d44
---
# Fewer tools, and smaller ones

## What isn't there can't be used

Before checking each request, it pays to shrink what can be asked for. The help desk agent has been given more and more functions, and now it has eight. For each one, three questions:

1. **Does the job need it?** Not whether it might be useful one day: whether today's job uses it. If not, it goes.
2. **Does it do just one thing?** An **open-ended** tool receives a text and runs it: a command, a web address, an SQL statement. It works for what was needed and for everything else. It's replaced by one that does only what was needed.
3. **With which permissions does it run?** If it only has to read, it should use a connection that can't write. That way, a mistake inside the function changes nothing either.

## A worked case

Among the eight is `consultar_base(sql)`, “query the database”. It was added to see whether a machine already has open tasks. The name says “query”, but it runs any statement the model writes: one that deletes, too.

1. **Is it needed?** What is needed is to see a machine's open tasks. That, yes.
2. **Does it do just one thing?** No: it's open-ended.
3. **The change:** `ver_tareas(equipo)`, “see the machine's tasks”. A person writes the query, once, and it stays fixed. The model only chooses the machine.
4. **The permissions:** it only reads, so it uses a read-only connection.

And what if `consultar_base` stayed and the program checked the text, to accept only statements that start with `SELECT`? It could still read any table, for example the contacts one. And you'd have to get every way of writing a statement right. With `ver_tareas` there is no text to check.

There's another advantage. In the new function, an argument is a piece of data with a name: `equipo`. Only now can the program compare it with the one in the task.

## Reading counts too

A tool that only reads looks harmless. But what it returns goes into the list of messages, and from there it can end up in an answer or a notice. If the job doesn't use people's extension numbers, `ver_contactos`, which shows them, goes, even though it changes nothing.

## A case to complete

Fictional case. A sewing workshop has an agent that tells each customer whether **their** garment is ready. Nothing else. Complete the last row:

| Tool | Does it stay? | Why |
| --- | --- | --- |
| `ver_prenda(numero)`, see a garment | Yes | It's the job, and it does just one thing |
| `marcar_entregada(numero)`, mark it as delivered | No | It changes a piece of data, and answering doesn't need that |
| `abrir_archivo(ruta)`, open a file, used to read the workshop's opening hours | ______ | ______ |

Also write a reason someone might give for leaving it as it is, and what you'd reply.

> **Source:** giving the minimum of tools, each with the minimum of functions, avoiding open-ended ones and giving them the minimum permissions on other systems are adapted from measures 1 to 4 of [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), by OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words and as questions. The cases and the tools are our own.
