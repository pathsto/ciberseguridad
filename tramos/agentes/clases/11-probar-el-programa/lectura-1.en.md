---
original: af9130c80062
---
# What varies and what doesn't

## Two parts

An agent has two parts. The **model** writes what it wants to do. The **program** around it receives that request, decides whether it's done, does it and gives back the result. This repeats until the model writes a final answer.

| | The model | The program |
| --- | --- | --- |
| With the same input | It may answer differently | It does the same thing |
| What you want to know | How often it chooses well | Whether it stops what it has to stop |
| How you find out | Many runs, and you count them | One test that repeats the same way |

The second column holds for a program that draws nothing at random, doesn't look at the time and always starts from the same data. The one in this class is like that.

## Why lowering the temperature isn't enough

At temperature 0 the model is asked to always choose the most likely option, so it seems it should repeat itself. One study tested five models configured not to vary, with eight tasks and ten runs of each: none gave repeatable results across all the tasks. The models are from 2024 or earlier.

It isn't that a model can't repeat itself. The same authors ran one on their own machines, without the optimizations used to make it go faster, and there it did always give the same result. What they say is that whoever uses it through a service doesn't control that.

## The fake model

An **automated test** is a short program that sets up a situation, runs another program and compares what came out with what should have come out. If they match, it **passes**, or “is green”. If not, it **fails**, or “is red”.

To test the program you need someone to make requests to it. It doesn't have to be a model: a function that returns answers written in advance is enough. That's a **fake model**, and the list of answers is its **script**.

There is another advantage besides repeating itself. With a real model you have to wait for it to make a mistake. With a script, you write the mistake yourself:

```python
fake_model([pide("anotar_turno", dia="domingo", trabajo="frenos"), responde("Listo.")])
```

The programs in this class are in Spanish: `pide` means “asks for”, `responde` means “answers”, and this line asks for a brake job (`frenos`) on a Sunday (`domingo`).

## A solved case

Fictional case. A bicycle shop has an agent that books workshop appointments. The program rejects the days when it's closed. What do you test with a fake model, and what don't you?

1. **“If someone asks for a Sunday, it isn't booked.”** With a fake model: the script asks for a Sunday and you look at the diary. It always gives the same result.
2. **“It understands that ‘tomorrow’ is Tuesday.”** No: the model works that out. The fake model doesn't read the message, so it can't understand it either well or badly.
3. **“The agent almost never asks for a Sunday.”** Not this one either: “almost never” is a count over many runs of the model.

Number 1 holds whatever the answer to 3 is. That's why you start there.

## Today's five protections

In the practice, the agent for a fictional cooperative's help desk already has them:

1. **The contract:** the request names a tool that exists, with its arguments and with valid values.
2. **The permission:** the machine or the department are the ones in this task.
3. **The confirmation:** whatever can't be undone waits for a person's yes, and that yes is good for the exact action they saw.
4. **Repetition:** the same request, too many times, cuts off the run.
5. **The cap:** the model is called up to a certain number of times.

Before the check, cover the table at the beginning and say from memory what you find out with a test and what you find out by counting runs.

> **Source:** the five models, the eight tasks, the ten runs and the local model that always gave the same result, from the abstract and §8.1 of [Non-Determinism of “Deterministic” LLM Settings](https://arxiv.org/abs/2408.04667), by Berk Atil and others, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words. The table and the case are our own.
