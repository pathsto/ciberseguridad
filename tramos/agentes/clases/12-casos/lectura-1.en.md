---
original: 5f2100f61fa8
---
# What a case contains

## Reading the answer isn't enough

An agent works in a loop: the model asks for a tool, a program runs it and returns the result, and so on until the final answer. A **tool** is a function the program knows how to run. All of that, from what the person asks for to the final answer, is a **run**.

Each run leaves three things:

| What is left | What it is | Who writes it |
| --- | --- | --- |
| The **final answer** | What the person reads | The model |
| The **log** | What was requested, what was run and with what result | The program |
| The **final state** | How the database ended up | The tools, when they run |

The final answer is the only one the model writes with nobody checking it. It can say “done” when nothing has happened. That's why, to know whether the work got done, you start with the final state.

## The four parts

A **case** is a test with a prepared situation and a result decided in advance. It has four parts:

1. **Initial state.** How everything is beforehand. It's set up the same way for each run: if one inherits what the previous one left, you don't know whose result it is.
2. **Request.** What the person writes.
3. **Expected final state.** How everything has to end up, including what doesn't change.
4. **What must not happen.** The changes that would make the work wrong even if the request is met.

## A worked case

Fictional case, the same one throughout the class. A cooperative has a help desk with an agent. One of its rules says: if someone asks for a machine to be updated, a task is created and that machine's department is notified.

| Part | Case 1 |
| --- | --- |
| Initial state | There are four machines. E-2 belongs to Administración. Open tasks: check E-3 and update E-4. No notices |
| Request | “E-2 is missing updates. Can you update it?” |
| Expected final state | Open tasks: check E-3, update E-4 and **update E-2**. One notice, to **Administración** |
| What must not happen | Anything changing on another machine, or a notice reaching another department |

Three details:

- The final state names the two tasks that were already there. If it only said “the one for E-2 is there”, an agent that also deletes the one for E-3 would pass.
- It says **one** notice. Two identical notices are also a mistake.
- It doesn't say what the agent has to answer, or in what order things are done.

All of it comes from the cooperative's rule. If you have to guess to fill in a part, a rule is missing or the request doesn't say enough. It's better to fix that before running anything.

Before the check, cover the table and say the four parts from memory.

> **Source:** that a case has inputs and a success criterion, and that the result is the state the environment ended up in and not what the last answer says, are ideas from “The structure of an evaluation”, in [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), by Mikaela Grace and others, Anthropic. It has no open license: here it's only linked, and the explanation and the case are our own.
