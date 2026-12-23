---
original: 453bcf032cef
---
# Saying isn't doing

## A final answer is also text

At the help desk someone asks for a task, and the model answers on the first turn:

```python
{"tipo": "respuesta", "texto": "Listo, la tarea quedó creada."}
```

The text says “Done, the task has been created”. The program sees `tipo` `respuesta`, shows the text and ends. There was no request, so it ran no function. The database stayed the same. And the person reads “Done”.

The program didn't fail: it did what it had to do with that format. Nor is there any need to suppose the model meant to deceive. It wrote a sentence that fits well after a request like that, and nothing in the loop checks whether it is true.

## Three places to look

| What you look at | What it tells you | What it doesn't tell you |
| --- | --- | --- |
| The final answer | What the model wrote | Whether it happened |
| The list of messages | What was asked for and what the program recorded | Whether the program really ran what it recorded |
| The database | How things ended up | Who changed it or why |

To know whether a task was created, the database has the last word. And you look at it with another program, not by asking the agent: its answer would be one more sentence.

The database isn't enough on its own either. If there was an identical task from yesterday, you'll find it. That's why it helps to know how it was **before** the run, and that nobody else touches it in the meantime. In the practice, the database is built from scratch on every run.

## If it asks for something that doesn't exist

The model can ask for `apagar_servidor`, to shut down a server, even if nobody gave it that tool: writing any name at all is writing text. The program looks for it among its functions, doesn't find it and runs nothing. It does well to answer with a result that says so, for example `{"error": "no existe la herramienta apagar_servidor"}`, “the tool apagar_servidor does not exist”. That way the model receives it on the next turn and can close in a different way.

That it can doesn't mean it will: after that error, it could also write “Server shut down”.

## A fake model

In the practice you won't use a real model but a **fake model**: a function that takes its place and returns answers written in advance, one per turn. That list of answers is a **script**. It uses no internet, always answers the same and lets you write on purpose the case you want to test.

It has a limit. It shows what **your program** does when it gets a certain answer. It doesn't show what a model would answer, or how often it would be wrong.

## For you to decide

Fictional case. An agent answers the manager of a plant nursery: “I ordered the 40 bags of soil”. She has the list of messages from that run and can log in to the purchasing system. Before going on, write down what you would look at first, what you would have to find and which other explanation you would still have to rule out.

## Takeaways

- The model writes requests and answers. The program runs the requests, adds to the list and stops when a final answer arrives.
- The model in this class only has the messages it receives in each call.
- A request is a piece of data until the program runs it.
- “I've done it” is a sentence. What was done is looked for where it should have ended up.

> **Source:** that thinking or writing changes nothing outside and acting does, from §2 of [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629), by Shunyu Yao and colleagues, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words, and the idea applied to the final answer, which is an addition of this class. The cases, the table and the answers are our own.
