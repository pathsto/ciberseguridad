---
original: 85271799287b
---
# Two different things that are kept

## The model starts from scratch every time

A language model only sees what it is sent on each call. If you told it something yesterday and today the program doesn't send it again, for the model it doesn't exist.

The program around it is called the **harness**: it calls the model, runs what it asks for and collects the messages. When people say an agent “has memory”, they mean the harness stored something in a place that lasts and later chose what to send again. Storing is the program's job. So is choosing.

## A solved case

Fictional case, the same one throughout the class. A cooperative has a help desk with an agent. The agent has three **tools**, functions the model asks for and the harness runs: `buscar_equipo` (look up a machine), `crear_tarea` (create a task) and `enviar_aviso` (send a notice).

Nadia gives it a job: “Create a task to update E-2 and let the area know”. Along the way, five things come up that could be stored:

| What comes up | What is it? | Why |
| --- | --- | --- |
| `buscar_equipo` was requested and answered “Administración” | State | It's a step already done |
| `crear_tarea` was requested and answered “task 1” | State | The same. If it's lost, it can be created twice |
| The notice is still to be sent | Nothing to store | It comes from comparing what was asked for with the steps done |
| Nadia prefers to be notified by email | Note | It's useful for other jobs, not for knowing where this one stands |
| The model assumes there's no hurry | Note, and a doubtful one | Nobody said so |

The **state of the job** is what it takes to carry on from where things were. A **note** is something stored in case it's useful in another job. We call what the agent is asked to do a **job** (`encargo` in the lab), so as not to confuse it with the tasks the help desk records in its database.

## Who writes each one

| | State of the job | Note |
| --- | --- | --- |
| Who proposes it | Nobody: it's what happened | The model, often |
| Who writes it to the database | The program | The program |
| When | At the end of each step, always | If it's worth it |
| How long it lasts | Until the job is closed, or a little longer to review it | Until it expires |
| If it's lost | A step is repeated or skipped | You have to ask again |

The second row is the same in both columns on purpose. The model can write “I'm on step 3” or “remember there's no hurry”. That is text. What gets stored, and how, is decided by the program.

## Other names

In the practice you'll read a text by Microsoft that separates more types. Three are enough for now:

- **Short term memory** lasts one conversation or session.
- **Long term memory** goes on afterwards. Our notes go there.
- **Workflow or episodic memory** stores the sequence of steps of a task. It's the closest to our state.

Before the check, cover the first table and say from memory what each of the five things is, and why.

> **Source:** the three types of memory are adapted from “Understanding AI Agent Memory”, in [lesson 13 of AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners/blob/main/13-agent-memory/README.md), by Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE). The Spanish version of this class uses the [automatic translation](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/13-agent-memory/README.md), which we compared with this original. Changes: summary in our own words. The split between state and note, the case and the tables are our own.
