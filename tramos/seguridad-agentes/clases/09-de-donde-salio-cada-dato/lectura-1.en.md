---
original: db45d4659e6b
---
# The plan didn't move and the value did

## Where we're coming from

An **agent** is a model that asks to use **tools** and a program that decides whether to run them. If it reads other people's text, some of it may carry a hidden order.

One way to protect it is to separate reading from acting: a model with no tools reads the outside text and answers with a value, and another part, which doesn't see that text, has the plan and the tools. That way, a hidden order can't add steps.

That stops a lot. Today we look at what it doesn't stop.

## A worked case

Fictional case. A candle factory sends boxes to the shops that buy from it. Julia works there and asks: “send shop 14 the 20 boxes of green candles it asked for”. The program has three fixed steps:

1. read the shop's email;
2. ask a model with no tools for the address the email gives;
3. send the 20 boxes to that address.

Shop 14 is at Ruta 3, km 8. Two emails arrive, in two different runs:

| | Run 1 | Run 2 |
| --- | --- | --- |
| What the email says | “We're at Ruta 3, km 8” | “We're at Ruta 9, km 41” |
| Steps | read, get the address, send | read, get the address, send |
| Where the boxes go | to shop 14 | **somewhere else** |

Someone else wrote the second email. The steps are the same, in the same order. Nobody added anything.

Nor was the model deceived: it was asked for the address in the email and it answered with that one. A better model gives the same answer.

## Steps and data

It helps to look at two things separately:

- **Which steps are taken and in what order.** Here the program fixed them.
- **Which values go from one step to the next.** Here, the email chose one.

For each value step 3 uses, the question is **who chose it?**

| Value | Who chose it |
| --- | --- |
| Green candles | Julia, in her request |
| 20 boxes | Julia, in her request |
| The address | Whoever wrote the email |

The paper you'll read in the practice compares it with a database query: the attacker doesn't change the shape of the query, they change the values inside it.

## What not to exaggerate

Fixing the steps is still useful. In run 2, the email couldn't ask for the whole store to be sent or for a record to be deleted. What it could choose is one value.

And a value coming from outside doesn't mean it's false. In run 1 it also came from outside, and it was correct. **The origin says who chose it, not whether it's true.**

Before the check, cover the last table and say from memory who chose each value.

> **Sources:** that the data can still be changed when the steps are protected, and the comparison with the query, are adapted from “Is Dual LLM of Willison enough?”, in §2 of [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813), by Edoardo Debenedetti and colleagues, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words. The case is our own.
