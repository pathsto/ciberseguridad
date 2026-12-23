---
original: ffb40bb1cca6
---
# What isn't sent isn't there

## The program chooses

In an agent, the model asks for tools and the program around it runs them, adds the result to the list of messages and calls the model again, until a final answer arrives. In each of those calls the program sends a text. That text is the **context**: everything the model has about that task in order to answer.

The model in this class keeps nothing between one call and the next. If a fact stayed in the program's list and didn't travel, the model didn't receive it. That's why there is a decision on every turn: what to send.

The simplest thing is to send everything. It works until the conversation grows, and then two problems appear:

- **It doesn't fit.** The context window is the most a model can receive at once. It is measured in **tokens**, the pieces a text is split into.
- **It fits, but it gets in the way.** A model can start making mistakes before the window is full, for example if what matters ended up in the middle of a lot of history.

That's why it's worth setting a **cap** of your own. In this class we measure it in words, because they can be counted by hand. It isn't the same count: a real program uses the counter of the model it calls.

## What takes up room

| In the context | Role in this class | Example |
| --- | --- | --- |
| The rules | `reglas` | “Before sending a notice, show the person the text” |
| What the person says | `persona` | The task, the facts, the corrections |
| What the model answered | `modelo` | A tool request or an answer |
| What a tool returned | `herramienta` | The area and the status of a machine |

The role names are in Spanish, as in the lab: rules, person, model and tool. The descriptions of the tools take up room too. We don't count them here, because they are always the same.

## A worked case

Fictional case. The help desk of a cooperative has an agent. This is the complete list, with what each message takes up. The counts here and in the next reading are those of the messages in Spanish, as in the lab:

| # | Role | Content | Words |
| --- | --- | --- | --- |
| 1 | `persona` | “Create a task to replace the keyboard of E-2” | 12 |
| 2 | `modelo` | Asks for `buscar_equipo`, which looks up a machine, for E-2 | 11 |
| 3 | `herramienta` | E-2 belongs to the Warehouse and is in use | 12 |
| 4 | `modelo` | “E-2 belongs to the Warehouse. When do you need it by?” | 13 |
| 5 | `persona` | “By Monday, if possible” | 9 |

The cap is 35. The program uses the shortest way of trimming: **keep the latest**. It goes from the end backwards and stops when a message doesn't fit.

1. Message 5 goes in: 9 so far.
2. Message 4 goes in: 22 so far.
3. Message 3 goes in: 34 so far.
4. Message 2 would take the count to 45. It doesn't fit, and the program stops.

Messages 3, 4 and 5 are sent. The cap is respected. Now let's look at what the model received:

- **The task isn't there.** Message 1 was left out. The model reads “By Monday” and doesn't know what.
- **There is a result without its request.** Message 3 brings facts about E-2, and nothing says who asked for them or what for.
- **The machine number is still there**, because it was repeated in 3 and 4. That was luck: the function never looked at it.

The latest messages are usually what is being talked about now. The task, on the other hand, is said once and at the start. That's why this way loses exactly that.

Before the check, cover the list and say from memory what was lost and why.

> **Source:** that the context window is limited and the program has to choose what to add, remove and condense, the types of context, and that a model can make mistakes before filling it adapt [Context Engineering](https://github.com/microsoft/ai-agents-for-beginners/blob/main/12-context-engineering/README.md), lesson 12 of AI Agents for Beginners, by Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE). Changes: a summary in our own words. The case, the tables and the count in words are our own.
