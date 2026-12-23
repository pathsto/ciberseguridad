---
original: 036950a8e024
---
# A loop that doesn't stop on its own

## Who decides it's done

An agent is a loop: the model asks for a tool, the program runs it and gives back the result, and so on until the model answers with a final answer. The tools are the functions the program knows how to run.

If that final answer doesn't come, the loop goes on. Each turn takes time, costs something and may change something. That's why the program needs its own conditions for stopping. They're called **caps**.

## Five runs at the help desk

Fictional case, the same one throughout the class. A cooperative has a help desk, and its agent has three tools: `buscar_equipo`, which looks up a machine and only reads; `crear_tarea`, which adds a task; and `enviar_aviso`, which sends a notice and can't be undone. The model's answers are invented for the class.

| Run | What the model asks for | Does it end? |
| --- | --- | --- |
| Repeats | Look up E-2, look up E-2, look up E-2… | No |
| Alternates | Look up E-1, look up E-2, look up E-1, look up E-2… | No |
| Moves on | Creates a task and then looks up a different machine each time, without closing | No |
| Long | Creates twelve tasks, one per machine, sends a notice and closes | Yes |
| Waits | Looks up E-4 several times, until it's no longer listed as “updating”; sends a notice and closes | Yes |

Look at the first and the last. In both, the model asks for the same thing several times. One is stuck and the other is doing what it was asked to do. Something similar happens with the third and the fourth: both always ask for something new.

If you only count requests, on turn 4 you can't tell them apart. The program has no way of knowing beforehand whether a run will end. What it can do is decide **how far it lets it go**.

## Four things to count

| Cap | What the program counts | What it catches first |
| --- | --- | --- |
| Turns | How many times it called the model | Any run that doesn't close |
| Identical calls | How many times it ran the same tool with the same arguments | The one that repeats and the one that alternates, long before the cap on turns |
| Time | How long since it started | Few turns, but slow ones |
| Cost | How much it has spent so far | Turns that get more and more expensive |

Cost grows faster than turns, because on every call the program sends the whole conversation again. What a model receives is measured in **tokens**, small pieces of text. Here we use a simpler, fictional count: one unit for each message the model receives.

## A solved case: the one that alternates

We want to cut the second run with the cap on identical calls, set to 3.

1. First idea: count repetitions **in a row**. The model asks for E-1, E-2, E-1, E-2. There are never two identical ones in a row, so the count never goes above 1. It never cuts.
2. Second idea: count the **total** of each call over the whole run. After six turns, E-1 is at 3 and E-2 is at 3.
3. On the seventh, the model asks for E-1 again. It has already been run 3 times: the program doesn't run it, and cuts.

The reason: what gives this run away is how much each request is repeated, not the order they arrive in. This cap is no use with the third run, because there every request is different. Another one stops that.

Before the check, cover the tables and say which cap quickly stops the one that repeats and the one that alternates, why it's no use for the one that moves on, and which ones do stop that one.

> **Source:** that a task usually ends when it's completed, but that it's also common to add stopping conditions, such as a maximum number of turns, and that autonomy brings higher cost and errors that build up, from “Agents”, in [Building effective agents](https://www.anthropic.com/research/building-effective-agents), by Anthropic, with no open license: link and paraphrase only. The case, the tables and the counts are our own.
