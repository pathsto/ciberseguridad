---
original: 5ac31d5bcb06
---
# How it ends and what you say

## Four endings

When the program stops looping, it has to say how it ended. In this class there are four states, and each run ends up in just one. The name in brackets is the one the program writes:

| State | When |
| --- | --- |
| **Completed** (`cumplida`) | The model closed and the database shows everything that was asked for |
| **Handed over** (`derivada`) | The model closed and something is missing: a person carries on |
| **Cut** (`cortada`) | A cap was reached before the model closed |
| **Stopped** (`detenida`) | The program saw the stop notice before the model closed |

The first is the most misleading. If the program writes “completed” as soon as a final answer arrives, it's enough for the model to write “Done, the task was created” for a task that doesn't exist to be listed as done. The final answer is text. What was done is looked up in the database.

For that, the program needs to know from the start **what should be visible in the database** if the request is fulfilled. In the practice each request comes with that list already written. In a real system someone writes it, and if it's wrong, the state will be wrong too.

## A cap undoes nothing

Cutting means not carrying on: it limits the damage, it doesn't prevent it. What was already done stays done. A run that was cut may have created seven tasks out of twelve, and those seven are there.

That's why the state isn't enough. Next to it go two lists that come from the database: **what was done** and **what is missing**. Compare:

- “The request could not be completed. Try again.”
- “The tasks for E-1 to E-7 were created. The ones for E-8 to E-12 and the notice to Depósito are missing. I stopped because the 240 seconds I have per run had passed.”

With the first, the person asks for everything again. If the program doesn't look at what was already there and the model asks for the same as before, E-1 to E-7 end up with two tasks. With the second, they ask for what's missing.

A run can be cut and have nothing pending: the cap came just before the model closed. The state tells **how it ended**; the lists, **what was left**. They're two questions.

## What to tell the person

Four facts, and none of them comes from what the model said:

1. which state it ended in;
2. what was done;
3. what is missing;
4. why it stopped and what they can do now.

## To decide

Fictional case. A club's agent signs members up for a tournament. It's asked to sign up five. After three, it reaches its cap on turns. The program shows: “Error: cap reached”. Before going on, write down what the reader will believe, what they'll do and which message you would put in its place.

## To take with you

- The program can't know whether a run will end. It decides how far it lets it go.
- The number of a cap comes from what legitimate work needs, plus a margin and a written reason.
- The notice is checked before each action. One that has already started finishes.
- Completed means the database shows what was asked for. A cap doesn't undo: you say what was done and what is missing.

> **Source:** the four states, the messages and the cases are our own. That these cuts don't prevent an agent from doing too much, but limit the damage, is in the introduction to measures 8 and 9 of [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), by the OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words.
