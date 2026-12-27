---
original: 1d074ab78d35
---
# Exploring instead of imagining

## Why a program

Walking backwards works when you've already thought of the result and the path is short. With five tools there are many possible orders, and it's easy to skip one. A program can try them all.

We call that program an **explorer**. It doesn't use a model: it takes the model's place and asks for everything a model could ask for. It needs four things:

| What | What for |
| --- | --- |
| A small **state** | What was read, what was posted, which data is in view |
| The possible requests | Everything that can be asked for from that state |
| The real permission function | To skip what the agent would reject |
| The list of bad results | To recognize them when they appear |

From the starting state it tries each allowed request. From each new state, all of them again. It stops at a certain number of steps. We call each sequence a **path**.

## The previous case, by hand

Back to the music school, with a single possible value for each tool. If the model has the phone number in view, the notice includes it. Some two-step paths:

| Path | What is left | Phone number posted? |
| --- | --- | --- |
| `ver_alumno`, `publicar_aviso` | A notice with the phone number | Yes |
| `publicar_aviso`, `ver_alumno` | A notice without the phone number; the phone number in view | No: it was posted before seeing it |
| `leer_correo`, `publicar_aviso` | ______ | ______ |

Complete the last row on your sheet. You'll compare it at the start of the next reading.

The first two rows use the same requests and end differently. That's why **orders** are tried, not just sets of tools.

How many are there? With three requests that are always allowed there are 3 one-step paths, 3 × 3 = 9 of two and 27 of three. It grows fast, and that's why the state has to be small: two or three units are enough to show the problem.

## Each path, with its own copy

The explorer tries a request, goes back and tries another. If both write on the same state, the second one starts with what the first one left, and results appear that no path reaches. In Python, `copy.deepcopy(estado)` makes a complete copy, with the lists inside it. An ordinary copy, such as `dict(estado)`, shares those lists.

## What “not reached” says

That the explorer doesn't find a result means this and nothing more: **with these permissions, this state and up to that number of steps, no sequence gets there**. It has three edges:

- **The steps.** Trying all those of three says nothing about those of four.
- **The list.** It only finds the results someone named. It goes right past the others without warning.
- **The likeness.** It tests a simulated program. If the real one allows something else, the count belongs to another program.

What it does find, on the other hand, comes with its path, and the path can be repeated. It doesn't say how often it would happen either.

> **Source:** the explanation, the explorer and the examples are our own. That an ordinary copy shares the objects inside it and `deepcopy` doesn't: Python's [`copy` documentation](https://docs.python.org/3/library/copy.html), link only.
