---
original: 8f980d4b92f6
---
# Reopening a half-finished job

## One place to know where it was

The program can close at any moment: a power cut, an update, someone closing the window. What was in Python variables is lost. What was saved in the database is still there.

You could store a number, “I'm on step 3”. But the number and the steps are two things that have to be kept in agreement. It's simpler to store **what happened**, and work out from there where to carry on. Our table `pasos` (steps) has one row per step:

| id | encargo (job) | pedido (request) | resultado (result) |
| --- | --- | --- | --- |
| 1 | 1 | `buscar_equipo`, with `E-2` | area Administración |
| 2 | 1 | `crear_tarea`, with `E-2` and “update” | task 1 |

Nowhere does it say “the notice is still to be sent”. You know because the notice isn't there.

## From the table to the messages

The model is called with `modelo(mensajes, herramientas)`: the messages and the tools. `mensajes` is the list of what happened, and each message carries a **role** that says whose it is: `persona` (person), `modelo` (model) or `herramienta` (tool).

While the program runs, it adds two messages per step: what the model asked for and what the tool answered. If it closes, that list is lost. To resume, it has to be **rebuilt** from the database: the job first and then two messages for each row of `pasos`.

With the two rows above, the rebuilt list looks like this. Fill in the three gaps on paper:

| # | Role | Where it comes from |
| --- | --- | --- |
| 1 | `persona` | The text of the job |
| 2 | `modelo` | The request in row 1 |
| 3 | ______ | The result in row 1 |
| 4 | ______ | ______ |
| 5 | `herramienta` | The result in row 2 |

The model receives those five messages. They're the same ones it would have received if nobody had closed anything, so for the model there was no interruption.

## When it is recorded

Order matters. In our program, each turn does this:

1. The model asks for a tool.
2. The program runs it.
3. The program records the step and saves it, with `COMMIT`.
4. Only then does it call the model again.

If it stops **after 3**, on returning it carries on with the step that was missing.

If it stops **between 2 and 3**, the step was done and wasn't recorded. On returning, the program only looks at `pasos`: it doesn't find out, and the step can be repeated. Recording doesn't fix that gap: it makes it small. In this lab the task and the step are in the same database, and they could be saved in a single transaction. With a notice that has already gone out to another system, that isn't enough. Solving it is another topic; what matters here is that you know the gap exists and where it is.

## What a recorded step doesn't say

A row in `pasos` says that something was requested and what the tool answered. If it answered with an error, the row is there too. Three recorded steps don't mean that three things turned out well.

Before the check, write down at which exact moment you would stop a program to find out whether it really resumes.

> **Source:** that the execution state can be inferred from what has already happened, that it's better to have a single place for knowing it and that this lets you resume by loading the history are adapted from [factor 5 of 12-Factor Agents, “Unify execution state and business state”](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-05-unify-execution-state.md), by HumanLayer, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words, applied to a SQLite table. The case, the gaps and what happens between doing and recording are our own.
